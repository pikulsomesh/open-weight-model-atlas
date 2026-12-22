"""Hot-swap engine: plan a turn, load each step's model on demand, hand it the session context,
record outputs, and keep the session memory outside every model (docs/hotswap_design.md).

    eng = Engine.create(mode="real", policy="cost", prefetch="warm", memory="packet")
    res = eng.turn("s1", "Describe this photo, then read it aloud", [{"kind": "image", "path": "cat.jpg"}])
"""
from __future__ import annotations

import re
import shutil
import time
from dataclasses import asdict, dataclass, field
from pathlib import Path

from .errors import explain, no_model
from .kit import Kit, load_kit
from .planner import (
    INPUT_KIND,
    OUTPUT_KIND,
    EmbedPlanner,
    LLMPlanner,
    Plan,
    RulePlanner,
)
from .session import Artifact, Session, SessionStore, build_packet, n_tokens
from .slots import Markov, SlotManager, VirtualClock, warm_files
from .workers import make_launcher

SYSTEM = {
    "text.chat": "You are a helpful assistant running locally. Answer briefly and concretely. Use the session context: it is the conversation so far, including what other models produced.",
    "text.reasoning": "Solve the problem step by step, then give the final answer on its own line.",
    "text.coding": "You write correct, short code. Answer with one code block and at most two sentences.",
    "text.summarization": "Summarize faithfully and briefly. Do not add facts.",
    "vision.vqa": "Look at the image and answer briefly and concretely.",
    "vision.caption": "Describe the image in one or two sentences.",
    "vision.ocr_document": "Read the document image. If asked a question, answer with the exact text or number only. Otherwise copy the text exactly.",
    "speech.asr": "Transcribe the audio exactly.",
}
MAX_TOKENS = {"text.chat": 320, "text.reasoning": 3072, "text.coding": 384, "text.summarization": 160,
              "vision.vqa": 200, "vision.caption": 120, "vision.ocr_document": 400, "speech.asr": 400}
CLIP_WORDS = 55          # text-to-image prompts: CLIP reads 77 tokens; constraints go first


@dataclass
class StepResult:
    step: str
    route: str
    model: str | None
    input: str
    instruction: str
    text: str = ""
    artifact: dict | None = None
    hits: list[bool] = field(default_factory=list)       # per stage: already resident?
    load_s: float = 0.0
    waited_preload_s: float = 0.0
    run_s: float = 0.0
    ttft_s: float | None = None
    first_output_s: float | None = None                  # from turn start
    evicted: list[str] = field(default_factory=list)
    prefetched: list[str] = field(default_factory=list)
    packet_tokens: dict | None = None
    prompt_used: str | None = None
    note: str | None = None                              # something the user should know about the answer
    error: str | None = None


@dataclass
class TurnResult:
    session_id: str
    turn_id: str
    plan: list[dict]
    planner: str
    facts: list[str]
    plan_ms: float
    steps: list[StepResult]
    total_s: float
    resident_after: list[str]
    peak_rss_gb: float | None = None

    def to_dict(self) -> dict:
        return asdict(self)


def _first_words(text: str, n: int) -> str:
    text = re.sub(r"```.*?```", " ", text, flags=re.DOTALL)
    text = re.sub(r"[*#>`_]+", " ", text)
    # a chat model that "wrote a prompt" often wraps it: take the quoted part if there is one
    q = re.findall(r"[\"“]([^\"”]{25,})[\"”]", text)
    if q:
        text = max(q, key=len)
    else:
        text = re.sub(r"^(sure|here('s| is)|okay|certainly)[^:\n]*:\s*", "", text.strip(), flags=re.IGNORECASE)
    w = text.split()
    return " ".join(w[:n])


class Engine:
    def __init__(self, kit: Kit, slots: SlotManager, planner, store: SessionStore, memory: str = "packet",
                 embed=None, sampler=None, clock=time.perf_counter, log=print):
        self.kit, self.slots, self.planner, self.store = kit, slots, planner, store
        self.memory, self.embed, self.sampler, self.clock, self.log = memory, embed, sampler, clock, log
        self.lookahead: list[str] = []      # model keys of later turns (oracle policy in simulation only)

    # ------------------------------------------------------------ construction
    @classmethod
    def create(cls, mode: str = "real", policy: str = "cost", prefetch: str = "warm", memory: str = "packet",
               planner: str = "rules", kit: Kit | None = None, sessions_dir: str | Path = "sessions",
               budget_gb: float | None = None, markov: Markov | None = None, log=print, sample_rss: bool = True,
               **launcher_kw) -> Engine:
        kit = kit or load_kit(budget_gb=budget_gb)
        clock = VirtualClock() if mode == "sim" else time.perf_counter
        cache = None
        if mode in ("mock", "sim"):
            from .workers.mock import PageCache
            cache = launcher_kw.pop("page_cache", None) or PageCache(4.0, clock=clock if mode == "sim" else None)
            launcher = make_launcher(mode, page_cache=cache, **launcher_kw)
            warm_fn = cache.warm
        else:
            launcher = make_launcher("real", **launcher_kw)

            def warm_fn(spec):
                w = launcher(spec)
                warm_files(w.files())
        slots = SlotManager(kit, launcher, policy=policy, prefetch=prefetch, clock=clock, markov=markov,
                            warm_fn=warm_fn, log=lambda m: log(f"[slots] {m}"))
        if cache is not None:     # page cache = RAM not committed to model processes
            cache.capacity_fn = lambda: kit.budget_gb - kit.reserve_gb - slots.used_gb - (kit.budget_gb - kit.reserve_gb - kit.usable_gb)
        embed = None
        if mode == "real" and (planner in ("embed", "llm") or memory == "packet"):
            try:
                from sentence_transformers import SentenceTransformer
                st = SentenceTransformer(kit.embedder.get("hf", "sentence-transformers/all-MiniLM-L6-v2"), device="cpu")
                embed = lambda xs: st.encode(list(xs), normalize_embeddings=True).tolist()
            except Exception as e:  # noqa: BLE001 - optional: only the search over older turns needs it
                if planner == "embed":
                    raise
                kit.embedder = {**kit.embedder, "est_mem_gb": 0.0}
                log(f"older turns are not searched ({type(e).__name__}: sentence-transformers); everything else works")
        if planner == "llm" and kit.planner_key:
            slots.pin(kit.planner_key)
            p = LLMPlanner(slots.slots[kit.planner_key].worker, fallback=EmbedPlanner(embed) if embed else RulePlanner())
        elif planner == "embed" and embed is not None:
            p = EmbedPlanner(embed)
        else:
            p = RulePlanner()
        sampler = None
        if mode == "real" and sample_rss:
            from .memprobe import RssSampler
            sampler = RssSampler().start()
        return cls(kit, slots, p, SessionStore(sessions_dir), memory=memory, embed=embed, sampler=sampler,
                   clock=clock, log=log)

    def close(self) -> None:
        self.slots.shutdown()
        if self.sampler:
            self.sampler.stop()

    # ------------------------------------------------------------ model choice
    def pick(self, route: str) -> tuple[str | None, list[str]]:
        """First chain entry that fits the usable budget at all. Returns (entry, stage keys)."""
        for entry in self.kit.chain(route):
            stages = self.kit.stages(entry)
            if max(s.mem_gb for s in stages) <= self.kit.usable_gb:
                return entry, [s.key for s in stages]
        return None, []

    # ------------------------------------------------------------ input resolution
    def _resolve(self, s: Session, inp: str, outputs: dict, this_turn: dict) -> tuple[str | None, str | None]:
        """Returns (text, path) for a symbolic input; cross-turn references need memory."""
        if inp == "none":
            return None, None
        src, _, what = inp.partition(":")
        if src == "step":
            o = outputs.get(what) or {}
            return o.get("text"), o.get("path")
        if src == "user":
            a = this_turn.get(what)
            return None, (self.store.dir(s.session_id) / a.ref if a else None)
        if src == "last" and self.memory != "none":
            if what == "text":
                return s.last_assistant_text() or None, None
            a = s.latest(what)
            return (a.surrogate_text if a else None), (self.store.dir(s.session_id) / a.ref if a else None)
        return None, None

    def _gen_prompt(self, s: Session, route: str, instruction: str, in_text: str | None) -> str:
        """Prompt for a generation model, compiled from the session (it cannot read a transcript)."""
        base = instruction
        if in_text and route == "imagegen.t2i":
            base = _first_words(in_text, CLIP_WORDS)
        elif in_text and route.startswith("video."):
            base = instruction + ". " + _first_words(in_text, 30)
        if self.memory == "packet" and s.pinned_facts:
            cons = [f.split(":", 1)[1].strip() + " style" if f.startswith("style:") else f for f in s.pinned_facts
                    if f.startswith("style:") or route != "imagegen.t2i" or "named" not in f]
            base = ", ".join(cons[:4]) + ". " + base
        return " ".join(base.split()[:CLIP_WORDS + 15]) if route == "imagegen.t2i" else base

    # ------------------------------------------------------------ one turn
    def turn(self, sid: str, text: str, attachments: list[dict] | None = None, seed: int = 0,
             on_event=None, force_model: str | None = None) -> TurnResult:
        """on_event(dict) receives progress: plan, step_start, step_done (for SSE).
        force_model: a kit model key; skips the planner (one step on that model's first route)."""
        emit = on_event or (lambda ev: None)
        t_start = self.clock()
        if self.sampler:
            self.sampler.reset()
        s = self.store.get(sid)
        attachments = attachments or []
        this_turn: dict[str, Artifact] = {}
        arts = []
        for a in attachments:
            aid = s.new_artifact_id() if not arts else f"a{int(s.new_artifact_id()[1:]) + len(arts)}"
            dst = self.store.artifact_path(sid, f"{aid}{Path(a['path']).suffix}")
            if Path(a["path"]).resolve() != dst.resolve():
                shutil.copy(a["path"], dst)
            art = Artifact(id=aid, kind=a["kind"], ref=str(dst.relative_to(self.store.dir(sid))))
            arts.append(art)
            this_turn[a["kind"]] = art
        kinds = [a["kind"] for a in attachments]
        if force_model:
            from .planner import Step
            spec = self.kit.models.get(force_model)
            route = spec.routes[0] if spec and spec.routes else \
                next(r for r, c in self.kit.routes.items() if force_model in c)
            inp = f"user:{INPUT_KIND[route]}" if INPUT_KIND.get(route) in kinds else "none"
            plan = Plan([Step("p1", route, text, inp)], [], "forced", 0.0)
        else:
            plan = self.planner.plan(text, kinds, s)
        emit({"event": "plan", "plan": plan.to_list(), "planner": plan.planner})
        ut = s.add_turn("user", text, artifacts=arts, plan=plan.to_list())
        if self.memory == "packet":
            s.pin(plan.facts)
        picks = {st.id: self.pick(st.route) for st in plan.steps}
        if force_model:
            picks["p1"] = (force_model, [x.key for x in self.kit.stages(force_model)])
        future = [k for st in plan.steps for k in picks[st.id][1]]
        outputs: dict[str, dict] = {}
        failed: set[str] = set()
        results: list[StepResult] = []
        pos = 0
        for st in plan.steps:
            entry, stage_keys = picks[st.id]
            r = StepResult(step=st.id, route=st.route, model=entry, input=st.input, instruction=st.instruction)
            results.append(r)
            emit({"event": "step_start", "step": st.id, "route": st.route, "model": entry,
                  "resident": entry in self.slots.slots or all(k in self.slots.slots for k in stage_keys)})
            if entry is None:
                r.error = no_model(self.kit, st.route)
                failed.add(st.id)
                continue
            if failed & set(st.depends_on):
                r.error = "Skipped, because the step before it did not finish."
                failed.add(st.id)
                continue
            in_text, in_path = self._resolve(s, st.input, outputs, this_turn)
            if INPUT_KIND.get(st.route) in ("image", "audio") and not in_path:
                kind = {"image": "a picture", "audio": "a recording"}[INPUT_KIND[st.route]]
                r.error = f"This needs {kind}, and there is none in this conversation yet. Attach one and ask again."
                failed.add(st.id)
                s.add_turn("assistant", f"(I need an {INPUT_KIND[st.route]} for that.)", route=st.route, step=st.id)
                continue
            try:
                out = self._run_step(s, st, r, stage_keys, future, pos, in_text, in_path, seed, t_start)
            except Exception as e:  # noqa: BLE001 - one failed step must not end the session
                r.error = explain(e, self.kit.models[stage_keys[0]])
                failed.add(st.id)
                self.log(f"step {st.id} {st.route} failed: {type(e).__name__}: {str(e)[-1500:]}")
                out = {}
                for k in stage_keys:          # a failed or timed-out worker may be stuck: restart it next time
                    if k in self.slots.slots and k not in self.slots.pinned:
                        self.slots._evict(k)
            pos += len(stage_keys)
            outputs[st.id] = out
            self.slots.after_step(stage_keys[-1], st.route)
            # record in the session
            art = None
            if out.get("path") and OUTPUT_KIND.get(st.route):
                kind = OUTPUT_KIND[st.route]
                aid = s.new_artifact_id()
                sur = {"image": f"Image generated from the prompt: {r.prompt_used}",
                       "video": f"Short video animated from {st.input.split(':')[-1]} with: {r.prompt_used}",
                       "audio": f"Spoken audio reading: {(in_text or st.instruction)[:300]}"}[kind]
                art = Artifact(id=aid, kind=kind, ref=str(Path(out["path"]).relative_to(self.store.dir(sid))),
                               surrogate_text=sur, produced_by={"model": entry, "step": st.id}, spec=r.prompt_used)
                r.artifact = asdict(art)
            if st.route in ("vision.vqa", "vision.caption") and st.input.startswith("user:") and out.get("text"):
                this_turn["image"].surrogate_text = out["text"][:400]      # the photo's caption, for later text models
            if st.route == "speech.asr" and st.input.startswith("user:") and out.get("text"):
                this_turn["audio"].surrogate_text = "Transcript: " + out["text"][:600]
            r.text = out.get("text", "") or ""
            s.add_turn("assistant", r.text, route=st.route, model=entry, step=st.id, artifacts=[art] if art else [])
            emit({"event": "step_done", **asdict(r)})
        self.store.save(s)
        return TurnResult(session_id=sid, turn_id=ut.id, plan=plan.to_list(), planner=plan.planner, facts=plan.facts,
                          plan_ms=plan.latency_ms, steps=results, total_s=self.clock() - t_start,
                          resident_after=self.slots.resident(),
                          peak_rss_gb=self.sampler.peak() if self.sampler else None)

    def _run_step(self, s, st, r: StepResult, stage_keys, future, pos, in_text, in_path, seed, t_start) -> dict:
        sid = s.session_id
        out: dict = {}
        prev_path = None
        for i, key in enumerate(stage_keys):
            self.slots.set_future(future[pos + i:] + self.lookahead)
            nxt = stage_keys[i + 1] if i + 1 < len(stage_keys) else None
            w, info = self.slots.ensure(key, protect={nxt} if nxt else set())
            r.hits.append(info.hit)
            r.load_s += info.load_s
            r.waited_preload_s += info.waited_preload_s
            r.evicted += info.evicted
            later = [k for k in future[pos + i + 1:] if k != key]
            pf = self.slots.prefetch_next(later[0] if later else None)
            if pf:
                r.prefetched.append(pf)
            req = self._request(s, st, r, key, in_text, in_path, prev_path, seed, sid)
            t_run = self.clock() - t_start
            o = w.run(req)
            if self.slots.virtual:
                self.clock.advance(o.get("run_s", 0.0))
            r.run_s += o.get("run_s", 0.0)
            if o.get("ttft_s") is not None:
                r.ttft_s = o["ttft_s"]
            r.note = o.get("note") or r.note
            prev_path = o.get("path")
            out = o
        last_run = out.get("run_s", 0.0)
        r.first_output_s = t_run + (r.ttft_s if r.ttft_s is not None else last_run)
        return out

    # ------------------------------------------------------------ between turns
    def idle_prefetch(self) -> str | None:
        """While the user reads and types, warm (or preload) the model of the most likely next
        route given the last route (Markov table). Returns what was started."""
        if self.slots.prefetch == "none" or not self.slots.last_route:
            return None
        pn = self.slots.markov.p_next(self.slots.last_route, self.kit.all_routes())
        for route, _p in sorted(pn.items(), key=lambda x: -x[1]):
            _entry, keys = self.pick(route)
            if keys and keys[0] not in self.slots.slots:
                self.slots.set_future([keys[0]])
                return self.slots.prefetch_next(keys[0])
            if keys:
                return None
        return None

    def _request(self, s, st, r: StepResult, key, in_text, in_path, prev_path, seed, sid) -> dict:
        spec = self.kit.models[key]
        route = st.route
        adir = self.store.dir(sid) / "artifacts"
        stem = f"{st.id}_{len(s.turns)}"
        if spec.kind == "video_encode":
            r.prompt_used = self._gen_prompt(s, route, st.instruction, in_text)
            return {"prompt": r.prompt_used, "out": str(adir / f"{stem}_emb.pt"), "seed": seed}
        if spec.kind == "video_generate":
            return {"embeds": prev_path, "image": str(in_path) if in_path and route == "video.i2v" else None,
                    "out": str(adir / f"{stem}.gif"), "seed": seed}
        if route == "imagegen.t2i":
            r.prompt_used = self._gen_prompt(s, route, st.instruction, in_text)
            return {"prompt": r.prompt_used, "out": str(adir / f"{stem}.png"), "seed": seed}
        if route == "speech.tts":
            txt = in_text or st.instruction
            r.prompt_used = txt
            return {"text": txt, "out": str(adir / f"{stem}.wav")}
        if route == "speech.asr":
            return {"messages": [{"role": "system", "content": SYSTEM[route]},
                                 {"role": "user", "content": "Transcribe this audio."}],
                    "audio": str(in_path), "max_tokens": MAX_TOKENS[route]}
        # text and vision routes read a handoff packet
        instr = st.instruction
        if in_text and st.input.startswith(("step:", "last:text")):
            instr = f"{st.instruction}\n\nText to work on:\n{in_text}"
        max_new = MAX_TOKENS.get(route, 320)
        budget = min(spec.ctx, 6000) - max_new - (300 if in_path else 0)
        pk = build_packet(s, instr, strategy=self.memory, budget_tokens=budget,
                          system=SYSTEM.get(route, SYSTEM["text.chat"]), embed=self.embed)
        r.packet_tokens = {**pk.parts, "instruction": n_tokens(instr)}
        # Models that can think first do so only for maths and logic; elsewhere it just adds minutes on a CPU.
        req = {"messages": pk.messages(), "max_tokens": max_new, "think": route == "text.reasoning"}
        if in_path and INPUT_KIND.get(route) == "image":
            req["image"] = str(in_path)
        return req


def plan_keys(eng: Engine, text: str, kinds: list[str]) -> list[str]:
    """Model keys a turn would load (planner + pick), without running it."""
    plan = eng.planner.plan(text, kinds, None)
    return [k for st in plan.steps for k in eng.pick(st.route)[1]]
