"""Routing accuracy and router latency on labeled prompts.

Routes the GSM8K + HumanEval items used by quality.py (labels from the dataset) and the
hand-written multi-modality set in prompts.jsonl with each router configuration:

  blind       the router sees only the prompt text and picks one of 15 v1 sub-areas
  area_known  the modality is already known from the request (attachments: none -> text,
              audio -> speech, image -> vision...), so the router only picks the sub-area
              inside that area. This is the realistic setting for a local front end.
"""
from __future__ import annotations

import argparse
import json
import os
import statistics
import time
from pathlib import Path

from router.decide import EmbedRouter, JuliaRouter, KeywordRouter, LlmRouter, TrainedEmbedRouter
from router.tree import build_tree, load_catalog

from .common import load_items, machine_info, router_training_set, write_json


def area_of(tree, sub):
    return next(a.id for a in tree.values() if sub in a.sub_areas)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--n-gsm8k", type=int, default=200)
    ap.add_argument("--n-humaneval", type=int, default=None)
    ap.add_argument("--out", type=Path, default=Path("bench/router/results"))
    ap.add_argument("--no-julia", action="store_true")
    args = ap.parse_args()

    tree = build_tree()
    hand = load_items("prompts")
    items = hand + load_items("gsm8k", args.n_gsm8k) + load_items("humaneval", args.n_humaneval)
    meta = {}
    configs = [("keyword", "flat", KeywordRouter(tree))]

    if not args.no_julia:
        jr = JuliaRouter(tree)
        meta["julia_load_s"] = jr.load_s
        raw = jr.engine.predict(state=hand[0]["route_text"], questions={
            "q": {"type": "noul", "instructions": "Is this request about conversation?"}})
        print("RAW julia noul answer:", json.dumps(raw, default=str)[:1000], flush=True)
        # Format probe on the hand-written set (blind): option wording x instruction x mode.
        probe = []
        for style in ("taxonomy", "request", "examples"):
            for instr in ("Which kind of model should handle this request?", "Which team should handle this request?",
                          "What is the user asking for?"):
                jr.style, jr.instruction = style, instr
                for mode in ("flat", "hierarchical", "noul"):
                    try:
                        acc = sum(jr.decide(it["route_text"], mode).sub_area == it["label"] for it in hand) / len(hand)
                    except ValueError as e:   # e.g. an option over Julia-1's 48-token limit
                        print(f"PROBE {style} {mode} failed: {e}", flush=True)
                        acc = 0.0
                    probe.append({"style": style, "instruction": instr, "mode": mode, "acc": acc})
                    print(f"PROBE {style:8s} {mode:12s} {acc:.3f}  {instr}", flush=True)
        meta["format_probe"] = probe
        best = max(probe, key=lambda p: p["acc"])
        jr.style, jr.instruction = best["style"], best["instruction"]
        meta["chosen_format"] = best
        configs += [("julia", "flat", jr), ("julia", "hierarchical", jr), ("julia", "noul", jr)]
    try:
        er = EmbedRouter(tree)
        meta["embed_load_s"] = er.load_s
        configs.append(("embed", "flat", er))
        texts, labels = router_training_set()
        tr = TrainedEmbedRouter(tree, texts, labels)
        meta["embed_trained_load_s"] = tr.load_s
        meta["embed_trained_n_train"] = tr.n_train
        configs.append(("embed-trained", "flat", tr))
    except ImportError:
        print("sentence-transformers not installed; skipping embed baselines")
    lr = None
    if os.environ.get("LLAMA_SERVER"):
        from router.serve import resolve_gguf
        rm = load_catalog()["routers"]["qwen25_0p5b_instruct"]
        lr = LlmRouter(tree, resolve_gguf(rm["gguf"], os.environ.get("HF_TOKEN")))
        meta["llm_router_load_s"] = lr.load_s
        configs.append(("llm-0.5b", "flat", lr))

    decisions = []
    for name, mode, r in configs:
        for setting in ("blind", "area_known"):
            lat, start = [], len(decisions)
            for it in items:
                hint = area_of(tree, it["label"]) if setting == "area_known" else None
                try:
                    d = r.decide(it["route_text"], mode, area=hint)
                except Exception as e:  # count a router failure as a misroute, keep going
                    print(f"  {name} failed on {it['id']}: {e!r}"[:300], flush=True)
                    from router.decide import Decision
                    d = Decision("", "error", 0.0, None, name, mode, float("nan"), {})
                lat.append(d.latency_ms)
                decisions.append({"id": it["id"], "task": it["task"], "label": it["label"], "backend": name,
                                  "mode": mode, "setting": setting, "sub_area": d.sub_area, "area": d.area,
                                  "confidence": d.confidence, "difficulty": d.difficulty,
                                  "latency_ms": round(d.latency_ms, 2), "correct": d.sub_area == it["label"]})
            acc = sum(x["correct"] for x in decisions[start:]) / len(items)
            print(f"{name}/{mode}/{setting}: acc {acc:.3f}, median {statistics.median(lat):.1f} ms", flush=True)
    if lr:
        lr.close()
    write_json(args.out / "routing.json", {"machine": machine_info(), "meta": meta, "decisions": decisions})


if __name__ == "__main__":
    main()
