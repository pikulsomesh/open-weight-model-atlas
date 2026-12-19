"""One GPQA Diamond shard on a GGUF file: serve it with llama-server, answer zero-shot with chain of thought under a
fixed token budget, and score the final "Answer: X" letter.

  python gpqa/run.py --server llama-bin/llama-server --repo R --file F --model-id M --quant Q4_K_M \
      --shard 0/20 --budget 4096 --out results/x.json [--limit N]

Protocol (stated in the output): the 198 GPQA Diamond questions (Rein et al., 2023), the four options shuffled with a
fixed per-question seed, the simple-evals zero-shot prompt, greedy decoding, the model's own chat template with its
default thinking mode, and at most --budget generated tokens (thinking + answer). A reply that hits the budget or has
no parseable letter is scored wrong; the truncation rate is reported. Chance is 25%.
"""
from __future__ import annotations

import argparse
import concurrent.futures as cf
import datetime as dt
import json
import os
import random
import re
import subprocess
import sys
import zlib
import time
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "ifeval"))
from run import post, retry, wait_ready  # noqa: E402  (ifeval/run.py helpers)

THINK = re.compile(r"<think>.*?(</think>|$)", re.S)
ANSWER = re.compile(r"(?i)answer\s*[:：]\s*\(?\s*([ABCD])\b")
TEMPLATE = ("Answer the following multiple choice question. The last line of your response should be of the following "
            "format: 'Answer: $LETTER' (without quotes) where LETTER is one of ABCD. Think step by step before "
            "answering.\n\n{q}\n\nA) {a}\nB) {b}\nC) {c}\nD) {d}")
# The official dataset is gated; the job uses HF_TOKEN. The source actually used is recorded in the output.
SOURCES = [("Idavidrein/gpqa", "gpqa_diamond", "train")]


def load_items() -> tuple[list[dict], str]:
    from datasets import load_dataset

    last = None
    for repo, cfg, split in SOURCES:
        try:
            ds = retry(lambda: load_dataset(repo, cfg, split=split, token=os.environ.get("HF_TOKEN") or None), tries=3)
            items = []
            for k, r in enumerate(ds):
                opts = [r["Correct Answer"], r["Incorrect Answer 1"], r["Incorrect Answer 2"], r["Incorrect Answer 3"]]
                order = list(range(4))
                random.Random(1000 + k).shuffle(order)
                items.append({"k": k, "q": r["Question"].strip(), "opts": [opts[i].strip() for i in order],
                              "gold": "ABCD"[order.index(0)]})
            return items, f"{repo}:{cfg}:{split}"
        except Exception as e:  # noqa: BLE001
            last = e
            print(f"dataset {repo} unavailable: {type(e).__name__}: {str(e)[:200]}", flush=True)
    raise RuntimeError(f"no GPQA source available: {last}")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--server", required=True)
    ap.add_argument("--repo", required=True)
    ap.add_argument("--file", required=True)
    ap.add_argument("--model-id", required=True)
    ap.add_argument("--quant", default="Q4_K_M")
    ap.add_argument("--shard", default="0/1")
    ap.add_argument("--budget", type=int, default=4096)
    ap.add_argument("--limit", type=int, default=0)
    ap.add_argument("--subset", type=int, default=0,
                    help="evaluate only a fixed random subset of N items (permutation seed 0, same for every model)")
    ap.add_argument("--parallel", type=int, default=2)
    ap.add_argument("--mode", default="think", choices=["think", "forced", "nothink"],
                    help="think: default thinking, truncated = wrong; forced: at the budget, close the thinking and "
                         "force 'Answer:' (budget forcing); nothink: thinking disabled in the chat template")
    ap.add_argument("--revision", default="", help="Hugging Face commit of --repo (pinned by plan.py)")
    ap.add_argument("--part", default="0/1", help="j/m: only every m-th item of the shard from j (splits a shard that "
                    "times out; item ids are unchanged, so merge.py pools the parts)")
    ap.add_argument("--out", required=True)
    a = ap.parse_args()

    from huggingface_hub import hf_hub_download

    items, source = load_items()
    k, n = map(int, a.shard.split("/"))
    pool = list(range(len(items)))
    if a.subset:
        import random

        rng = random.Random(0)
        rng.shuffle(pool)
        pool = sorted(pool[: a.subset])
    idx = pool[k::n]
    pj, pm = map(int, a.part.split("/"))
    idx = idx[pj::pm]
    if a.limit:
        idx = idx[: a.limit]
    path = retry(lambda: hf_hub_download(a.repo, a.file, revision=a.revision or None, token=os.environ.get("HF_TOKEN") or None))
    # Per slot: the budget plus room for the longest GPQA prompt and the forced answer tail (1024 was too
    # small for long questions in forced mode: run 48671266704 shard 7 hit HTTP 400 on the tail call).
    ctx = a.parallel * (a.budget + 2048)
    port = 8091
    cmd = [a.server, "-m", path, "--host", "127.0.0.1", "--port", str(port), "-c", str(ctx), "-np", str(a.parallel),
           "-t", str(os.cpu_count() or 4), "--jinja", "-ngl", "0"]
    Path(a.out).parent.mkdir(parents=True, exist_ok=True)
    log = open(Path(a.out).with_suffix(".server.log"), "w")
    print(" ".join(cmd), flush=True)
    t_start = time.time()
    proc = subprocess.Popen(cmd, stdout=log, stderr=subprocess.STDOUT)
    base = f"http://127.0.0.1:{port}"
    rows = []
    def write_out(partial: bool) -> dict:
        out = {"model_id": a.model_id, "repo": a.repo, "file": a.file, "quant": a.quant, "shard": a.shard, "revision": a.revision,
               "budget_tokens": a.budget, "mode": a.mode, "subset": a.subset, "forced": sum(1 for x in rows if x.get("forced")), "parallel": a.parallel, "limit": a.limit, "source": source,
               "protocol": "simple-evals zero-shot CoT prompt, options shuffled (seed 1000+k), greedy, chat template "
                           f"mode={a.mode} (think: default thinking, truncated = wrong; forced: at the budget the thinking is closed "
                           "and 'Answer:' is forced; nothink: thinking disabled), budget = max generated tokens; no letter = wrong",
               "n": len(rows), "correct": sum(x["correct"] for x in rows),
               "truncated": sum(1 for x in rows if x["finish"] == "length"),
               "llama_build": build, "machine_id": os.environ.get("RUNNER_DESC", ""), "run_url": os.environ.get("RUN_URL", ""),
               "date_utc": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
               "wall_s": round(time.time() - t_start, 1), "rows": rows}
        out["part"], out["partial"] = a.part, partial
        tmp = Path(a.out).with_suffix(".tmp")
        tmp.write_text(json.dumps(out))
        tmp.replace(a.out)
        return out

    try:
        wait_ready(base, proc)
        try:
            build = json.loads(urllib.request.urlopen(base + "/props", timeout=10).read()).get("build_info", "")
        except Exception:  # noqa: BLE001
            build = ""

        def loopiness(text: str) -> dict:
            """Repetition of the generated trace: how often its last 120 characters occur in it (a stuck loop repeats
            its tail many times) and the zlib compression ratio of the last 8,000 characters (low = repetitive)."""
            t = text.rstrip()
            tail = t[-120:]
            occ = t.count(tail) if len(t) >= 240 else 1
            w = t[-8000:].encode()
            zr = round(len(zlib.compress(w)) / len(w), 3) if w else 1.0
            return {"rep": occ, "zr": zr, "loop": occ >= 3}

        def ask_forced(it: dict, prompt: str, t0: float) -> dict:
            """Budget forcing: generate up to the budget from the templated prompt; if the limit is hit, close the
            thinking block and ask for the letter with a few more tokens."""
            raw = post(base + "/apply-template", {"messages": [{"role": "user", "content": prompt}]})["prompt"]
            r = post(base + "/completion", {"prompt": raw, "n_predict": a.budget, "temperature": 0, "top_k": 1,
                                            "seed": 0, "cache_prompt": True})
            text = r.get("content") or ""
            limited = r.get("stop_type") == "limit" or bool(r.get("stopped_limit"))
            used = int(r.get("tokens_predicted") or 0)
            forced = ""
            if limited:
                tail = ("\n</think>\n\n" if "<think>" in raw + text and "</think>" not in text else "\n") + "Answer:"
                try:
                    r2 = post(base + "/completion", {"prompt": raw + text + tail, "n_predict": 6, "temperature": 0,
                                                     "top_k": 1, "seed": 0, "cache_prompt": True})
                except urllib.error.HTTPError as e:  # context overflow: score the item as unanswered, keep going
                    print(f"forced tail failed for item {it['k']}: HTTP {e.code}", flush=True)
                    r2 = {"content": ""}
                forced = tail + (r2.get("content") or "")
                used += int(r2.get("tokens_predicted") or 0)
            final = THINK.sub("", text + forced) if "</think>" in text + forced else (text + forced).split("</think>")[-1]
            hits = ANSWER.findall(final)
            pred = hits[-1].upper() if hits else None
            return {"k": it["k"], "gold": it["gold"], "pred": pred, "correct": pred == it["gold"],
                    "finish": "length" if limited else "stop", "forced": bool(forced), "tokens": used,
                    "reasoning_chars": len(text), "s": round(time.time() - t0, 1), "tail": final[-300:],
                    **loopiness(text)}

        def ask(i: int) -> dict:
            it = items[i]
            prompt = TEMPLATE.format(q=it["q"], a=it["opts"][0], b=it["opts"][1], c=it["opts"][2], d=it["opts"][3])
            t0 = time.time()
            if a.mode == "forced":
                return ask_forced(it, prompt, t0)
            extra = {"chat_template_kwargs": {"enable_thinking": False}} if a.mode == "nothink" else {}
            r = post(base + "/v1/chat/completions", {"messages": [{"role": "user", "content": prompt}],
                                                     "temperature": 0, "top_k": 1, "max_tokens": a.budget, "seed": 0,
                                                     **extra})
            ch = r["choices"][0]
            text = ch["message"].get("content") or ""
            reasoning = ch["message"].get("reasoning_content") or ""
            final = THINK.sub("", text)
            hits = ANSWER.findall(final)
            pred = hits[-1].upper() if hits else None
            return {"k": it["k"], "gold": it["gold"], "pred": pred, "correct": pred == it["gold"],
                    "finish": ch.get("finish_reason"), "tokens": r["usage"]["completion_tokens"],
                    "reasoning_chars": len(reasoning), "s": round(time.time() - t0, 1), "tail": final[-300:],
                    **loopiness(reasoning + text)}

        t0 = time.time()
        with cf.ThreadPoolExecutor(a.parallel) as ex:
            for j, r in enumerate(ex.map(ask, idx)):
                rows.append(r)
                write_out(partial=j + 1 < len(idx))   # checkpoint: a job killed at the time limit keeps its rows
                acc = sum(x["correct"] for x in rows) / len(rows)
                print(f"[{j + 1}/{len(idx)}] acc={acc:.3f} tokens={r['tokens']} finish={r['finish']} "
                      f"elapsed={time.time() - t0:.0f}s", flush=True)
    finally:
        proc.terminate()
        try:
            proc.wait(30)
        except subprocess.TimeoutExpired:
            proc.kill()
    out = write_out(partial=False)
    print("GPQA_JSON_BEGIN")
    print(json.dumps({k_: v for k_, v in out.items() if k_ != "rows"}))
    print("GPQA_JSON_END")
    return 0


if __name__ == "__main__":
    sys.exit(main())
