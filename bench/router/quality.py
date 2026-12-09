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
    ap.add_argument("--item-timeout", type=float, default=600)
    ap.add_argument("--out", type=Path, default=Path("bench/router/results"))
    args = ap.parse_args()

    cat = load_catalog()
    m = cat["models"][args.model]
    path = resolve_gguf(m["gguf"], os.environ.get("HF_TOKEN"))
    items = load_items(args.task, args.n)
    rows, t_start, rss = [], time.time(), None
    srv = LlamaServer(path, ctx=cat["context_tokens"])
    srv.start()
    load_s = srv.load_s
    try:
        for it in items:
            try:
                out = srv.chat([{"role": "user", "content": it["prompt"]}], max_tokens=args.max_tokens,
                               stream=False, timeout=args.item_timeout)
                ok, err = score(it, out["text"]), None
            except Exception as e:
                # A hung or crashed request counts as wrong; restart the server and go on.
                ok, err, out = False, repr(e)[:300], {"text": "", "n_tokens": None, "total_s": None}
                srv.stop()
                srv = LlamaServer(path, ctx=cat["context_tokens"])
                srv.start()
            rows.append({"id": it["id"], "correct": ok, "n_tokens": out["n_tokens"], "total_s": out["total_s"],
                         "text": out["text"][-1500:], "error": err})
            print(f"{it['id']}: {'ok ' if ok else 'bad'} {out['total_s'] or 0:.1f}s {err or ''}", flush=True)
            if len(rows) % 20 == 0:
                rss = srv.rss_gb() or rss
                save(args, path, rows, load_s, rss, t_start)
        rss = srv.rss_gb() or rss
    finally:
        srv.stop()
    save(args, path, rows, load_s, rss, t_start)
    print(f"{args.model} {args.task}: {sum(r['correct'] for r in rows) / len(rows):.3f} on {len(rows)}")


def save(args, path, rows, load_s, rss, t_start):
    write_json(args.out / f"quality_{args.model}_{args.task}.json", {
        "model": args.model, "gguf": str(path.name), "task": args.task, "n": len(rows),
        "accuracy": sum(r["correct"] for r in rows) / len(rows), "errors": sum(1 for r in rows if r.get("error")),
        "load_s": load_s, "rss_gb": rss, "wall_s": time.time() - t_start, "machine": machine_info(), "items": rows})


if __name__ == "__main__":
    main()
