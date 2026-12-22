"""Turn planner: one user turn -> ordered steps (route, instruction, input) + pinned facts.

Three planners share one output format so they can be compared (docs/hotswap_design.md §3.1):

  rules   clause splitter + cue lexicon + attachment kinds; no model
  embed   same splitter, each clause routed by nearest route description (MiniLM, resident)
  llm     small resident instruct LLM, JSON-schema constrained (llama-server), validated
          against the route set; invalid or empty plans fall back to `embed`, then `rules`

Inputs of a step are symbolic so the engine can resolve them at run time:
  user:<kind>        the file the user attached this turn (image | audio)
  step:<id>          the output of an earlier step in this plan
  last:<kind>        the newest artifact of that kind in the session (image | audio | video)
  last:text          the newest assistant text in the session
  none
"""
from __future__ import annotations

import json
import re
import time
from dataclasses import asdict, dataclass, field

from .rules import find_steps, give_pasted, set_aside

# What each route reads and writes. Text routes read text and write text.
INPUT_KIND = {
    "vision.vqa": "image", "vision.ocr_document": "image", "vision.caption": "image",
    "speech.asr": "audio", "video.i2v": "image", "speech.tts": "text",
}
OUTPUT_KIND = {"imagegen.t2i": "image", "video.i2v": "video", "video.t2v": "video", "speech.tts": "audio"}
READS_FILE = {"speech.asr", "vision.ocr_document", "vision.vqa", "vision.caption"}
GENERATIVE = {"imagegen.t2i", "video.i2v", "video.t2v", "speech.tts"}

ROUTE_TEXT = {
    "text.chat": "Conversation, advice, explanations, writing, brainstorming or writing a prompt",
    "text.reasoning": "A math or logic problem that needs step-by-step calculation",
    "text.coding": "Writing, explaining or debugging program code or a function",
    "text.summarization": "Summarizing or condensing a given text into its key points",
    "speech.asr": "Turning an audio recording into written text (transcription)",
    "speech.tts": "Reading text aloud as spoken audio, voice over, narration",
    "vision.vqa": "Describing or answering a question about a photo or image",
    "vision.ocr_document": "Reading text, numbers or tables from a scanned document or receipt",
    "imagegen.t2i": "Creating a new picture, drawing, illustration or image from a description",
    "video.i2v": "Animating an image into a short video clip",
    "video.t2v": "Creating a short video clip from a description",
}

# Cue lexicon. Order matters: the first match wins.
CUES = [
    # a question about the conversation itself ("which style did we pick?") is for the chat model
    ("text.chat", r"^\W*(which|what|who|when|where|how)\b[^?]{0,60}\b(did|was|were|had|have) (i|we|you)\b"),
    ("text.chat", r"\b(write|give|suggest|help me (write|with|come up with)|come up with|draft|improve)\b[^.?!]{0,40}\bprompt\b"),
    ("video.i2v", r"\b(animat\w*|bring (it|this|that) to life|make (it|this|that) move|turn (it|this|that|the (image|picture|photo|illustration)) into a (short )?(video|clip|animation)|(video|clip|animation) (of|from) (it|this|that|the (image|picture|photo)))"),
    ("video.t2v", r"\b(make|create|generate|produce|render) (a|an|me a)? ?(short )?(video|clip|animation)\b"),
    ("speech.tts", r"\b(read (it|this|that|the \w+)?\s*(out )?(loud|aloud)|out loud|aloud|say (it|this|that)|text[- ]to[- ]speech|voice ?over|narrat\w*|speak (it|this|that)|audio (version|of))"),
    ("speech.asr", r"\b(transcri\w+|what (does|did) (the|this) (audio|recording|speaker) say|speech to text)"),
    ("imagegen.t2i", r"\b(draw|paint|sketch|illustrat\w*|(generate|create|make|render|produce|design)( me)? (it|the image|the picture|an? \w*\s?(image|picture|illustration|drawing|logo|icon|poster|photo))|(now )?(generate|create|make|render) (it|that|the image|the picture)\b|picture of|image of)"),
    ("vision.ocr_document", r"\b(this (document|scan|receipt|invoice|form|page)|in the (document|scan|receipt|invoice|form))\b"),
    ("vision.vqa", r"\b(this (photo|image|picture)|the (photo|image|picture) i (sent|attached|uploaded)|what('s| is) in (it|the photo|the image)|describe (it|this|the photo|the image))\b"),
    ("text.coding", r"\b(python|javascript|function|code|script|regex|sql|def |bug)\b|```"),
    ("text.summarization", r"\b(summar\w*|tl;?dr|condense|key points|one sentence)"),
    ("text.reasoning", r"\b(solve|calculate|how many|how much|equation|probability|percent)\b"),
]

SPLIT = re.compile(r"\s*(?:,?\s*\b(?:and then|then|after that|afterwards|next|finally|also)\b,?|,\s*and\b|;|[.!?]\s+(?=[A-Z]))\s*", re.IGNORECASE)
FILLER = re.compile(r"^((ok(ay)?|great|nice|cool|perfect|lovely|beautiful|amazing|thanks?( you)?|looks (good|great|nice|amazing)|love it|awesome|good|wow|yes|sure|hmm+)[\s!.,]*)+$", re.IGNORECASE)
PRONOUN = re.compile(r"\b(it|this|that|(the )?same (scene|thing|subject|picture|image)|the (image|picture|photo|illustration|description|text|summary|transcript|poem|prompt|video|audio|answer)|them)\b", re.IGNORECASE)


@dataclass
class Step:
    id: str
    route: str
    instruction: str
    input: str = "none"
    depends_on: list[str] = field(default_factory=list)


@dataclass
class Plan:
    steps: list[Step]
    facts: list[str]
    planner: str
    latency_ms: float
    raw: str | None = None

    def to_list(self) -> list[dict]:
        return [asdict(s) for s in self.steps]

    def routes(self) -> list[str]:
        return [s.route for s in self.steps]


# ------------------------------------------------------------------ shared helpers
def split_clauses(text: str) -> list[str]:
    parts = [p.strip(" ,.!") for p in SPLIT.split(text) if p and p.strip(" ,.!")]
    parts = [p for p in parts if not FILLER.match(p)] or parts
    # Merge fragments without a verb-like word into the previous clause ("in watercolor style").
    out: list[str] = []
    for p in parts:
        if out and len(p.split()) <= 3 and not re.search(r"\b(make|draw|read|say|turn|animate|write|describe|tell|give|create|generate|transcribe|summar\w*)\b", p, re.IGNORECASE):
            out[-1] += " " + p
        else:
            out.append(p)
    return out or [text.strip()]


def cue_route(clause: str) -> str | None:
    for route, pat in CUES:
        if re.search(pat, clause, re.IGNORECASE):
            return route
    return None


def extract_facts(text: str) -> list[str]:
    """Rule-based fact pinning: styles, names, explicit 'remember' and preference statements."""
    facts = []
    for m in re.finditer(r"\b(?:in (?:an? |the )?)?([\w-]+(?: [\w-]+)?) style\b", text, re.IGNORECASE):
        st = re.sub(r"^(an?|the) ", "", m.group(1).lower())
        if st not in {"the", "a", "same", "this", "that", "which", "what"}:
            facts.append(f"style: {st}")
    for m in re.finditer(r"\b(?:named|called)\s+([A-Z][\w-]+)", text):
        facts.append(f"name: {m.group(1)}")
    for m in re.finditer(r"\b(?i:my) (\w+)(?: is| was)? (?:named|called) ([A-Z][\w-]+)", text):
        facts.append(f"the user's {m.group(1)} is named {m.group(2)}")
    for m in re.finditer(r"\b(?:he|she|it|they)(?:'s| is| are) an? ([\w -]{3,30}?)(?:[.,!]|$| and)", text, re.IGNORECASE):
        facts.append(f"it is a {m.group(1).strip()}")
    for m in re.finditer(r"\b(?:remember|keep in mind|always|never)\b[^.!?]*", text, re.IGNORECASE):
        facts.append(m.group(0).strip())
    return list(dict.fromkeys(facts))


def _resolve_input(route: str, idx: int, steps: list[Step], attachments: list[str], clause: str) -> tuple[str, list[str]]:
    kind = INPUT_KIND.get(route)
    if kind is None:
        # A text or picture step after one that read the user's file works on what was read.
        src = next((s for s in reversed(steps) if OUTPUT_KIND.get(s.route, "text") == "text"), None)
        if src and src.route in READS_FILE:
            return f"step:{src.id}", [src.id]
        # text routes: chain on the previous step if the clause points back ("summarize it")
        if PRONOUN.search(clause):
            if src:
                return f"step:{src.id}", [src.id]
            if not steps:
                return "last:text", []
        return "none", []
    for s in reversed(steps):                       # produced earlier in this plan
        if OUTPUT_KIND.get(s.route, "text") == kind:
            return f"step:{s.id}", [s.id]
    if kind in attachments:
        return f"user:{kind}", []
    return f"last:{kind}", []


def _merge(rc: list[tuple[str, str]]) -> list[tuple[str, str]]:
    """Adjacent clauses with the same text route are one request ("My dog is X. Write a poem")."""
    out: list[tuple[str, str]] = []
    for r, c in rc:
        if out and out[-1][0] == r and r.startswith("text."):
            out[-1] = (r, out[-1][1] + ". " + c)
        else:
            out.append((r, c))
    return out


def _finish(routes_clauses: list[tuple[str, str]], attachments: list[str]) -> list[Step]:
    routes_clauses = _merge(routes_clauses)
    steps: list[Step] = []
    for i, (route, clause) in enumerate(routes_clauses):
        inp, dep = _resolve_input(route, i, steps, attachments, clause)
        steps.append(Step(id=f"p{i + 1}", route=route, instruction=clause, input=inp, depends_on=dep))
    return steps


def last_route(session) -> str | None:
    """Route of the newest assistant turn, so "make it darker" goes back to the image model."""
    for t in reversed(getattr(session, "turns", None) or []):
        if t.role == "assistant":
            return t.route
    return None


def _attachment_default(attachments: list[str]) -> str | None:
    if "audio" in attachments:
        return "speech.asr"
    if "image" in attachments:
        return "vision.vqa"
    return None


# ------------------------------------------------------------------ planners
class RulePlanner:
    name = "rules"

    def plan(self, text: str, attachments: list[str] | None = None, session=None) -> Plan:
        t0 = time.perf_counter()
        att = list(attachments or [])
        rc = find_steps(text, att, last_route(session))
        steps = _finish(rc, att)
        if steps[0].input == "last:text" and set_aside(text)[1]:
            steps[0].input = "none"           # work on the pasted words, not the last answer
        return Plan(steps, extract_facts(text), self.name, (time.perf_counter() - t0) * 1e3)


class EmbedPlanner:
    """Cue lexicon first (high precision), else nearest route description by MiniLM."""
    name = "embed"

    def __init__(self, embed=None, model: str = "sentence-transformers/all-MiniLM-L6-v2"):
        if embed is None:
            from sentence_transformers import SentenceTransformer
            st = SentenceTransformer(model, device="cpu")
            embed = lambda xs: st.encode(xs, normalize_embeddings=True).tolist()
        self.embed = embed
        self.routes = list(ROUTE_TEXT)
        self.route_vecs = self.embed([ROUTE_TEXT[r] for r in self.routes])

    def route(self, clause: str, attachments: list[str]) -> str:
        r = cue_route(clause)
        if r:
            return r
        q = self.embed([clause])[0]
        allowed = self.routes
        if not attachments:                   # nothing to look at or listen to
            allowed = [x for x in self.routes if INPUT_KIND.get(x) not in ("image", "audio") or x == "video.i2v"]
        best = max(allowed, key=lambda x: sum(a * b for a, b in zip(q, self.route_vecs[self.routes.index(x)])))
        return best

    def plan(self, text: str, attachments: list[str] | None = None, session=None) -> Plan:
        t0 = time.perf_counter()
        att = list(attachments or [])
        rc = []
        for i, c in enumerate(split_clauses(text)):
            r = cue_route(c) or (_attachment_default(att) if i == 0 else None) or self.route(c, att)
            rc.append((r, c))
        return Plan(_finish(rc, att), extract_facts(text), self.name, (time.perf_counter() - t0) * 1e3)


LLM_SYSTEM = """You plan which local AI models handle a user's message. List the steps needed to fulfil it, in order. Each step has one route from this list:
{routes}
Rules:
- Attached audio always starts with speech.asr. If the user wants more than the words, add the step that does it: a question or a reply is text.chat, a short version is text.summarization, a calculation is text.reasoning.
- An attached image starts with vision.ocr_document when the useful part is writing (sign, receipt, letter, screenshot, menu), otherwise vision.vqa. Add a text step when the writing must be translated, explained, summarized, answered or calculated with.
- Animating an attached or just-made picture is only video.i2v. A clip from a description is only video.t2v.
- Something to be heard ends with speech.tts. If the words do not exist yet, a text step comes first.
- A new version of the last picture ("make it darker") is imagegen.t2i again.
- Words can mislead: "paint a picture of the economy" and "draw a conclusion" are text.chat.
- Most messages need one step. Do not add steps for background information.
Also list facts to remember for later turns: names, styles, preferences, constraints (short phrases). Answer with JSON only."""


def _ex(text: str, steps: list[tuple[str, str]], facts: tuple[str, ...] = ()) -> tuple[str, dict]:
    return text, {"steps": [{"route": r, "instruction": i} for r, i in steps], "facts": list(facts)}


LLM_EXAMPLES = [
    _ex("Describe this photo, then read the description aloud. [attached: image]",
        [("vision.vqa", "Describe this photo"), ("speech.tts", "read the description aloud")]),
    _ex("My cat is called Miso. Write a haiku about her, in a calm tone.",
        [("text.chat", "Write a haiku about Miso the cat, in a calm tone")], ("the user's cat is named Miso", "calm tone")),
    _ex("Great, now make that picture, and keep it in pixel-art style",
        [("imagegen.t2i", "make that picture in pixel-art style")], ("style: pixel-art",)),
    _ex("When is the plumber coming? [attached: audio]",
        [("speech.asr", "transcribe the recording"), ("text.chat", "When is the plumber coming?")]),
    _ex("this is the parking sign, can I stay here on sunday? [attached: image]",
        [("vision.ocr_document", "read the parking sign"), ("text.chat", "Can I park here on Sunday?")]),
    _ex("If 3 pens cost 4.20, what do 11 cost? Tell me out loud.",
        [("text.reasoning", "If 3 pens cost 4.20, what do 11 cost?"), ("speech.tts", "say the answer")]),
    _ex("a short clip of snow falling on a harbour", [("video.t2v", "snow falling on a harbour")]),
    _ex("How do painters mix a natural skin tone?", [("text.chat", "How do painters mix a natural skin tone?")]),
]


class LLMPlanner:
    name = "llm"

    def __init__(self, server, fallback=None):
        """server: object with .chat(messages, max_tokens, stream, **kw) -> {'text': ...} (LlamaServer)."""
        self.server = server
        self.fallback = fallback or RulePlanner()
        routes = list(ROUTE_TEXT)
        self.schema = {
            "type": "object",
            "properties": {
                "steps": {"type": "array", "minItems": 1, "maxItems": 4, "items": {
                    "type": "object", "properties": {"route": {"type": "string", "enum": routes},
                                                     "instruction": {"type": "string"}},
                    "required": ["route", "instruction"]}},
                "facts": {"type": "array", "maxItems": 6, "items": {"type": "string"}}},
            "required": ["steps", "facts"]}
        self.system = LLM_SYSTEM.format(routes="\n".join(f"- {r}: {ROUTE_TEXT[r]}" for r in routes))

    def plan(self, text: str, attachments: list[str] | None = None, session=None) -> Plan:
        t0 = time.perf_counter()
        att = list(attachments or [])
        msg = text + (f" [attached: {', '.join(att)}]" if att else "")
        msgs = [{"role": "system", "content": self.system}]
        for u, a in LLM_EXAMPLES:
            msgs += [{"role": "user", "content": u}, {"role": "assistant", "content": json.dumps(a)}]
        prev = last_route(session)
        if prev:
            msg = f"[previous answer came from: {prev}] {msg}"
        msgs.append({"role": "user", "content": msg})
        raw = None
        try:
            out = self.server.chat(msgs, max_tokens=256, stream=False, cache_prompt=True,      # the rules and examples stay the same
                                   response_format={"type": "json_object", "schema": self.schema},
                                   chat_template_kwargs={"enable_thinking": False})
            raw = out["text"]
            d = json.loads(raw)
            rc = [(s["route"], s.get("instruction") or text) for s in d.get("steps", []) if s.get("route") in ROUTE_TEXT]
            if not rc:
                raise ValueError("empty plan")
            # Attachments are ground truth: a photo with a text-only plan gets a vision first step.
            first_need = _attachment_default(att)
            if first_need and not any(INPUT_KIND.get(r) in att for r, _ in rc):
                rc.insert(0, (first_need, text))
            # The model shortens the request, so words the user pasted must be put back.
            pasted = set_aside(text)[1]
            if len(rc) == 1:
                rc = [(rc[0][0], text)]
            if pasted:
                rc = give_pasted(rc, pasted, text)
            facts = [f for f in d.get("facts", []) if isinstance(f, str)]
            facts = list(dict.fromkeys(facts + extract_facts(text)))
            steps = _finish(rc, att)
            if pasted and steps[0].input == "last:text":
                steps[0].input = "none"
            return Plan(steps, facts, self.name, (time.perf_counter() - t0) * 1e3, raw)
        except Exception as e:  # noqa: BLE001
            p = self.fallback.plan(text, att, session)
            p.planner = f"{self.name}->fallback:{p.planner}"
            p.raw = f"{raw!r} / {type(e).__name__}: {e}"
            p.latency_ms = (time.perf_counter() - t0) * 1e3
            return p
