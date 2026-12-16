"""One hosted-API shard: IFEval or GPQA Diamond on a large open-weight model served by NVIDIA's API, with the same
prompts, decoding and scoring as the edge runs on GitHub runners.

  python nim/run.py --bench ifeval|gpqa --api-id meta/llama-3.3-70b-instruct --model-id M --mode nothink \
      --shard 0/2 --rep 0 --budget 1280 --out results/x.json [--limit N]

Same as the edge runs
  IFEval  google/IFEval (541 prompts), user turn only, 0-shot, greedy (temperature 0, top_p 1), seed 0,
          max 1,280 generated tokens, <think> blocks removed, scored with lm-eval's IFEval checker (ifeval/run.py).
  GPQA    the 198 Diamond questions, options shuffled with seed 1000+k, the simple-evals zero-shot CoT prompt,
          greedy, the last "Answer: X" letter, no letter = wrong (gpqa/run.py: TEMPLATE, ANSWER, load_items).
Differs from the edge runs (stated in every output row)
  - precision and serving stack are the provider's (not disclosed per request): MEASURED, "as served".
  - thinking on/off is requested with chat_template_kwargs; whether it took effect is recorded per item
    (reasoning_chars). forced mode cannot prefill the model's own turn through a chat API, so at the budget the
    partial reasoning is returned as the assistant turn and a follow-up user turn asks for the letter with
    thinking off ("forced_api"); the runner version closes the thinking block inside the same turn.
The API key comes from the environment and is never printed.
"""
from __future__ import annotations

import argparse
import concurrent.futures as cf
import datetime as dt
import importlib.util
import json
import os
import re
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BASE = os.environ.get("NIM_BASE", "https://integrate.api.nvidia.com/v1")
THINK = re.compile(r"<think>.*?(</think>|$)", re.S)
FORCE_MSG = ("You have run out of time to think. Based on your reasoning so far, give your final answer now. The last "
             "line of your response must be of the form 'Answer: $LETTER' where LETTER is one of ABCD.")


def _load(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    sys.path.insert(0, str(path.parent))
    spec.loader.exec_module(mod)
    sys.path.pop(0)
    return mod


def api_key() -> str:
    for k in ("NVIDIA_API_KEY", "NVIDIA_KEY", "NIM_API_KEY", "NVIDIA_NIM_API_KEY", "NGC_API_KEY"):
        if os.environ.get(k):
            return os.environ[k]
    raise SystemExit("no NVIDIA API key in the environment")


KEY = None
STATS = {"http_retries": 0, "decoding_fallbacks": 0, "thinking_kwargs_rejected": 0}


def chat(body: dict, timeout: int = 1800, tries: int = 16) -> dict:
    """POST /chat/completions with backoff on 429/5xx/network errors. Raises on other 4xx."""
    for k in range(tries):
        req = urllib.request.Request(BASE + "/chat/completions", data=json.dumps(body).encode(),
                                     headers={"Content-Type": "application/json", "Accept": "application/json",
                                              "Authorization": f"Bearer {KEY}"})
        try:
            with urllib.request.urlopen(req, timeout=timeout) as r:
                if body.get("stream"):
                    return read_stream(r)
                return json.loads(r.read())
        except urllib.error.HTTPError as e:
            msg = e.read().decode(errors="replace")[:300]
            if e.code in (429, 500, 502, 503, 504) and k < tries - 1:
                STATS["http_retries"] += 1
                wait = min(300, 10 * 2 ** k)
                print(f"HTTP {e.code}, retry in {wait}s: {msg[:120]}", flush=True)
                time.sleep(wait)
                continue
            raise RuntimeError(f"HTTP {e.code}: {msg}") from e
        except (urllib.error.URLError, TimeoutError, ConnectionError) as e:
            if k == tries - 1:
                raise
            STATS["http_retries"] += 1
            time.sleep(min(300, 10 * 2 ** k))
    raise RuntimeError("unreachable")


def read_stream(r) -> dict:
    """Assemble an OpenAI-style SSE stream into one non-streamed response (long generations behind a gateway
    time out as one request: HTTP 504 on Kimi at 16k tokens; streaming keeps the connection alive)."""
    content, reasoning, fin, model, usage, n = [], [], "", "", {}, 0
    for raw in r:
        line = raw.decode("utf-8", "replace").strip()
        if not line.startswith("data:"):
            continue
        data = line[5:].strip()
        if data == "[DONE]":
            break
        ev = json.loads(data)
        model = ev.get("model") or model
        usage = ev.get("usage") or usage
        for ch in ev.get("choices") or []:
            d = ch.get("delta") or {}
            if d.get("content"):
                content.append(d["content"])
                n += 1
            rc = d.get("reasoning_content") or d.get("reasoning")
            if rc:
                reasoning.append(rc)
                n += 1
            fin = ch.get("finish_reason") or fin
    if not usage:
        usage = {"completion_tokens": n}   # chunk count as a fallback (about one token per chunk)
    return {"model": model, "usage": usage, "choices": [{"finish_reason": fin, "message": {
        "content": "".join(content), "reasoning_content": "".join(reasoning)}}]}


class Client:
    """Greedy decoding as on the runners; if the endpoint rejects a field, drop it once and remember (recorded)."""

    def __init__(self, api_id: str, thinking: bool | None, stream: bool = False):
        self.stream = stream
        self.api_id = api_id
        self.decoding = {"temperature": 0, "top_p": 1, "seed": 0}
        self.kwargs = None if thinking is None else {"enable_thinking": thinking, "thinking": thinking}
        self.notes: list[str] = []

    def ask(self, messages: list[dict], max_tokens: int, thinking_override: bool | None = None) -> dict:
        while True:
            body = {"model": self.api_id, "messages": messages, "max_tokens": max_tokens, "stream": self.stream,
                    **self.decoding}
            if self.stream:
                body["stream_options"] = {"include_usage": True}
            kw = self.kwargs if thinking_override is None else {"enable_thinking": thinking_override,
                                                                "thinking": thinking_override}
            if kw is not None and self.kwargs is not None:
                body["chat_template_kwargs"] = kw
            try:
                return chat(body)
            except RuntimeError as e:
                s = str(e).lower()
                if not s.startswith("http 4"):
                    raise
                sent = {k: body[k] for k in ("temperature", "top_p", "seed") if k in body}
                if sent != self.decoding or ("chat_template_kwargs" in body and self.kwargs is None):
                    continue   # another thread already adapted the request: resend with the current settings
                if "chat_template_kwargs" in body and ("chat_template" in s or "extra" in s or "thinking" in s):
                    self.kwargs = None
                    STATS["thinking_kwargs_rejected"] += 1
                    self.notes.append(f"chat_template_kwargs rejected: {str(e)[:160]}")
                elif "seed" in s and "seed" in self.decoding:
                    self.decoding.pop("seed")
                    self.notes.append("seed rejected")
                elif "temperature" in s and self.decoding.get("temperature") == 0:
                    self.decoding.update(temperature=0.01, top_p=0.01)   # nearest-to-greedy the endpoint accepts
                    STATS["decoding_fallbacks"] += 1
                    self.notes.append(f"temperature 0 rejected -> 0.01/top_p 0.01: {str(e)[:160]}")
                elif "top_p" in s and "top_p" in self.decoding:
                    self.decoding.pop("top_p")
                    self.notes.append("top_p rejected")
                else:
                    raise


def split(resp: dict) -> tuple[str, str, str, int, str]:
    ch = resp["choices"][0]
    msg = ch.get("message") or {}
    text = msg.get("content") or ""
    reasoning = msg.get("reasoning_content") or msg.get("reasoning") or ""
    if "<think>" in text and not reasoning:
        reasoning = "".join(m.group(0) for m in THINK.finditer(text))
    return text, reasoning, ch.get("finish_reason") or "", int((resp.get("usage") or {}).get("completion_tokens") or 0), \
        resp.get("model", "")


def main() -> int:
    global KEY
    ap = argparse.ArgumentParser()
    ap.add_argument("--bench", required=True, choices=["ifeval", "gpqa"])
    ap.add_argument("--api-id", required=True)
    ap.add_argument("--model-id", required=True)
    ap.add_argument("--mode", default="nothink", choices=["nothink", "think", "forced", "forcedlong"])
    ap.add_argument("--reasoning", type=int, default=0, help="1 = the model has a thinking mode to switch")
    ap.add_argument("--shard", default="0/1")
    ap.add_argument("--rep", type=int, default=0)
    ap.add_argument("--budget", type=int, default=1280)
    ap.add_argument("--limit", type=int, default=0)
    ap.add_argument("--parallel", type=int, default=4)
    ap.add_argument("--deadline-min", type=float, default=300,
                    help="stop starting new items after this many minutes so the shard is saved before the job limit")
    ap.add_argument("--items", default="", help="comma list of item indices to ask (others skipped)")
    ap.add_argument("--prior-dir", default="", help="resume: skip items already answered in these result JSONs")
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    deadline = time.time() + 60 * a.deadline_min
    KEY = api_key()

    thinking = None if not a.reasoning else (a.mode != "nothink")
    cli = Client(a.api_id, thinking, stream=a.budget > 8192)   # long generations: stream (gateway 504s)
    if a.bench == "ifeval":
        from datasets import load_dataset
        from lm_eval.tasks.ifeval.utils import process_results

        ifr = _load("ifeval_run", ROOT / "ifeval" / "run.py")
        docs = ifr.retry(lambda: list(load_dataset("google/IFEval", split="train")))
        items, source = docs, "google/IFEval:train"
    else:
        gp = _load("gpqa_run", ROOT / "gpqa" / "run.py")
        items, source = gp.load_items()
    k, n = map(int, a.shard.split("/"))
    idx = list(range(len(items)))[k::n]
    if a.items:
        keep = {int(x) for x in a.items.split(",")}
        idx = [i for i in idx if i in keep]
    if a.limit:
        idx = idx[: a.limit]
    done = set()
    if a.prior_dir and Path(a.prior_dir).exists():
        want_mode = {"forced": "forced_api", "forcedlong": "forced_long_api"}.get(a.mode, a.mode)
        for p in Path(a.prior_dir).rglob("*.json"):
            try:
                d = json.loads(p.read_text())
            except Exception:  # noqa: BLE001
                continue
            if (d.get("bench"), d.get("model_id"), d.get("mode"), d.get("rep")) == (a.bench, a.model_id, want_mode, a.rep):
                done |= {r.get("i", r.get("k")) for r in d.get("rows", [])}
        print(f"resume: {len(done & set(idx))} of {len(idx)} items already answered in the prior run", flush=True)
        idx = [i for i in idx if i not in done]
        if not idx:
            print("nothing left to ask", flush=True)
            return 0

    def one(i: int) -> dict:
        t0 = time.time()
        if t0 > deadline:
            raise TimeoutError("deadline: item not started")
        if a.bench == "ifeval":
            d = items[i]
            r = cli.ask([{"role": "user", "content": d["prompt"]}], a.budget)
            text, reasoning, fin, ntok, served = split(r)
            res = process_results(d, [THINK.sub("", text).strip()])
            return {"i": i, "key": d["key"], "response": text, "reasoning_chars": len(reasoning), "finish": fin,
                    "tokens": ntok, "served_model": served, "s": round(time.time() - t0, 1),
                    "prompt_strict": bool(res["prompt_level_strict_acc"]),
                    "inst_strict": [bool(x) for x in res["inst_level_strict_acc"]],
                    "prompt_loose": bool(res["prompt_level_loose_acc"]),
                    "inst_loose": [bool(x) for x in res["inst_level_loose_acc"]]}
        it = items[i]
        prompt = gp.TEMPLATE.format(q=it["q"], a=it["opts"][0], b=it["opts"][1], c=it["opts"][2], d=it["opts"][3])
        msgs = [{"role": "user", "content": prompt}]
        r = cli.ask(msgs, a.budget)
        text, reasoning, fin, ntok, served = split(r)
        forced = False
        if a.mode in ("forced", "forcedlong") and fin == "length":
            partial = (reasoning + "\n" + THINK.sub("", text)).strip()
            r2 = cli.ask(msgs + [{"role": "assistant", "content": partial[-24000:]},
                                 {"role": "user", "content": FORCE_MSG}], 256,
                         thinking_override=False if a.reasoning else None)
            t2, _, _, n2, _ = split(r2)
            text, ntok, forced = text + "\n[forced]\n" + t2, ntok + n2, True
            final = THINK.sub("", t2)
        else:
            final = THINK.sub("", text)
        hits = gp.ANSWER.findall(final)
        pred = hits[-1].upper() if hits else None
        return {"k": it["k"], "gold": it["gold"], "pred": pred, "correct": pred == it["gold"], "finish": fin,
                "forced": forced, "tokens": ntok, "reasoning_chars": len(reasoning), "served_model": served,
                "s": round(time.time() - t0, 1), "tail": final[-300:]}

    t0, rows, errors, n_items = time.time(), [], [], len(idx)
    try:   # one item alone first, so any request field the endpoint rejects is adapted before the pool starts
        rows.append(one(idx[0]))
    except Exception as e:  # noqa: BLE001
        errors.append({"i": idx[0], "error": str(e)[:300]})
    idx = idx[1:]
    with cf.ThreadPoolExecutor(a.parallel) as ex:
        futs = {ex.submit(one, i): i for i in idx}
        for j, fu in enumerate(cf.as_completed(futs)):
            try:
                rows.append(fu.result())
            except Exception as e:  # noqa: BLE001 - an item the API refused: recorded, scored as missing
                errors.append({"i": futs[fu], "error": str(e)[:300]})
            if j % 20 == 0:
                print(f"[{j + 1}/{len(idx)}] ok={len(rows)} err={len(errors)} elapsed={time.time() - t0:.0f}s",
                      flush=True)
    rows.sort(key=lambda x: x.get("i", x.get("k", 0)))
    served = sorted({r.get("served_model") for r in rows if r.get("served_model")})
    out = {"bench": a.bench, "model_id": a.model_id, "api_id": a.api_id, "api_base": BASE, "served_model": served,
           "mode": {"forced": "forced_api", "forcedlong": "forced_long_api"}.get(a.mode, a.mode), "reasoning_model": bool(a.reasoning),
           "thinking_requested": thinking, "thinking_kwargs_sent": cli.kwargs is not None,
           "decoding": cli.decoding, "stream": cli.stream, "budget_tokens": a.budget, "shard": a.shard, "rep": a.rep, "limit": a.limit,
           "parallel": a.parallel, "source": source, "n_items": n_items, "n": len(rows), "errors": errors,
           "client_notes": cli.notes, "stats": STATS, "precision": "as served by the provider (not disclosed)",
           "evidence_level": "MEASURED", "machine_id": "nvidia_api_hosted", "run_url": os.environ.get("RUN_URL", ""),
           "date_utc": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
           "wall_s": round(time.time() - t0, 1), "rows": rows}
    Path(a.out).parent.mkdir(parents=True, exist_ok=True)
    Path(a.out).write_text(json.dumps(out))
    summ = {k_: v for k_, v in out.items() if k_ != "rows"}
    if a.bench == "gpqa":
        summ["acc"] = sum(r["correct"] for r in rows) / max(1, len(rows))
    else:
        summ["prompt_strict"] = sum(r["prompt_strict"] for r in rows) / max(1, len(rows))
    summ["think_seen"] = sum(1 for r in rows if r["reasoning_chars"])
    summ["truncated"] = sum(1 for r in rows if r["finish"] == "length")
    print("NIM_JSON_BEGIN")
    print(json.dumps(summ))
    print("NIM_JSON_END")
    return 0 if rows else 1


if __name__ == "__main__":
    sys.exit(main())
