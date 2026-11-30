"""Routing accuracy and router latency on labeled prompts.

Routes the GSM8K + HumanEval items used by quality.py (labels from the dataset) and the
hand-written multi-modality set in prompts.jsonl, with each backend and mode.
"""
from __future__ import annotations

import argparse
import statistics
import time
from pathlib import Path

from router.decide import JuliaRouter, KeywordRouter
from router.tree import build_tree

from .common import load_items, machine_info, write_json


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--n-gsm8k", type=int, default=200)
    ap.add_argument("--n-humaneval", type=int, default=None)
    ap.add_argument("--out", type=Path, default=Path("bench/router/results"))
    ap.add_argument("--no-julia", action="store_true")
    args = ap.parse_args()

    tree = build_tree()
    items = load_items("prompts") + load_items("gsm8k", args.n_gsm8k) + load_items("humaneval", args.n_humaneval)
    routers = [("keyword", "flat", KeywordRouter(tree))]
    julia_meta = None
    if not args.no_julia:
        t0 = time.perf_counter()
        jr = JuliaRouter(tree)
        julia_meta = {"load_s": time.perf_counter() - t0}
        routers += [("julia", "hierarchical", jr), ("julia", "flat", jr)]
    decisions = []
    for name, mode, r in routers:
        lat = []
        for it in items:
            d = r.decide(it["route_text"], mode)
            lat.append(d.latency_ms)
            decisions.append({"id": it["id"], "task": it["task"], "label": it["label"], "backend": name, "mode": mode,
                              "sub_area": d.sub_area, "area": d.area, "confidence": d.confidence,
                              "difficulty": d.difficulty, "latency_ms": round(d.latency_ms, 2),
                              "correct": d.sub_area == it["label"]})
        acc = sum(x["correct"] for x in decisions[-len(items):]) / len(items)
        print(f"{name}/{mode}: acc {acc:.3f}, median {statistics.median(lat):.1f} ms", flush=True)
    write_json(args.out / "routing.json", {"machine": machine_info(), "julia": julia_meta, "decisions": decisions})


if __name__ == "__main__":
    main()
