"""Run one catalog model on one task and record per-item correctness.

  python -m bench.router.quality --model qwen25_math_1p5b --task gsm8k --n 200 --out results/
"""
from __future__ import annotations

import argparse
import json
import os
import time
from pathlib import Path

from router.serve import LlamaServer, resolve_gguf
from router.tree import load_catalog

from .common import load_items, machine_info, score, write_json


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--model", required=True)
    ap.add_argument("--task", required=True, choices=["gsm8k", "humaneval"])
    ap.add_argument("--n", type=int, default=None)
    ap.add_argument("--max-tokens", type=int, default=768)
    ap.add_argument("--out", type=Path, default=Path("bench/router/results"))
    args = ap.parse_args()

    cat = load_catalog()
    m = cat["models"][args.model]
    path = resolve_gguf(m["gguf"], os.environ.get("HF_TOKEN"))
    items = load_items(args.task, args.n)
    rows, t_start = [], time.time()
    with LlamaServer(path, ctx=cat["context_tokens"]) as srv:
        for it in items:
            out = srv.chat([{"role": "user", "content": it["prompt"]}], max_tokens=args.max_tokens, stream=False)
            ok = score(it, out["text"])
            rows.append({"id": it["id"], "correct": ok, "n_tokens": out["n_tokens"], "total_s": round(out["total_s"], 3),
                         "text": out["text"][-1500:]})
            print(f"{it['id']}: {'ok ' if ok else 'bad'} {out['total_s']:.1f}s", flush=True)
        rss = srv.rss_gb()
    acc = sum(r["correct"] for r in rows) / len(rows)
    write_json(args.out / f"quality_{args.model}_{args.task}.json", {
        "model": args.model, "gguf": str(path.name), "task": args.task, "n": len(rows), "accuracy": acc,
        "load_s": srv.load_s, "rss_gb": rss, "wall_s": time.time() - t_start, "machine": machine_info(),
        "items": rows})
    print(f"{args.model} {args.task}: {acc:.3f} on {len(rows)}")


if __name__ == "__main__":
    main()
