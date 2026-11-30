"""End-to-end router: prompt -> decide sub-area -> pick a model that fits -> load -> answer -> unload.

  python -m router.cli "Write a Python function that reverses a linked list"
  python -m router.cli --dry-run "What is 17% of 240?"     # route only, no model load
"""
from __future__ import annotations

import argparse
import json
import os
import time

from .decide import make_router
from .memory import available_gb, choose
from .serve import LlamaServer, resolve_gguf
from .tree import build_tree, load_catalog, ROOT


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("prompt")
    ap.add_argument("--backend", default="auto", choices=["auto", "julia", "keyword"])
    ap.add_argument("--mode", default="hierarchical", choices=["hierarchical", "flat"])
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--max-tokens", type=int, default=512)
    args = ap.parse_args()

    catalog = load_catalog()
    tree = build_tree(ROOT / "site" / "data" / "atlas.json", catalog)
    router = make_router(tree, args.backend)
    d = router.decide(args.prompt, args.mode)
    chain = tree[d.area].sub_areas[d.sub_area].candidates
    free = available_gb()
    ch = choose(chain, free, catalog["reserve_gb"], prefer_large=(d.difficulty == 2))
    report = {"decision": d.__dict__, "free_gb": round(free, 2),
              "model": ch.candidate.key if ch.candidate else None, "reason": ch.reason, "skipped": ch.skipped}
    if args.dry_run or ch.candidate is None or ch.candidate.gguf is None:
        print(json.dumps(report, indent=2, default=str))
        return
    path = resolve_gguf(ch.candidate.gguf, os.environ.get("HF_TOKEN"))
    t0 = time.perf_counter()
    with LlamaServer(path, ctx=catalog["context_tokens"]) as srv:
        out = srv.chat([{"role": "user", "content": args.prompt}], max_tokens=args.max_tokens)
    report.update(load_s=round(srv.load_s, 2), ttft_s=out["ttft_s"], total_s=round(time.perf_counter() - t0, 2))
    print(out["text"])
    print(json.dumps(report, indent=2, default=str))


if __name__ == "__main__":
    main()
