"""Write a SYNTHETIC atlas, router summary and speed-calibration file for layout work.

Every value is random. The atlas is tagged atlas_version "fixture-demo", so
paper/figures.py watermarks every figure and wraps every number in \\PH{...}.
Use it only to check page layout before real snapshots exist:

    python paper/demo_atlas.py --out /tmp/demo
    python paper/figures.py --atlas /tmp/demo/atlas.json \\
        --router /tmp/demo/router_summary.json --calibration /tmp/demo/calibration.csv
"""
from __future__ import annotations

import argparse
import csv
import json
import math
import random
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
QUANTS = [("none", 16, "bf16"), ("gguf", 8.5, "Q8_0"), ("gguf", 6.6, "Q6_K"), ("gguf", 4.8, "Q4_K_M"),
          ("gguf", 3.9, "Q3_K_M"), ("gguf", 2.6, "Q2_K"), ("gguf", 1.75, "IQ1_M")]


def tmem(mem, tid):
    """Usable memory for a tier; tiers not listed get 75% of the GB in their id."""
    import re
    return mem.get(tid, 0.75 * int(re.search(r"(\d+)g$", tid).group(1)))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    ap.add_argument("--seed", type=int, default=0)
    a = ap.parse_args()
    rnd = random.Random(a.seed)
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    tax = yaml.safe_load((ROOT / "config/taxonomy.yaml").read_text())
    tiers = yaml.safe_load((ROOT / "config/compute_tiers.yaml").read_text())["tiers"]
    mem = {"cpu_4c_16g": 12, "cpu_16c_32g": 28, "apple_16g": 10.5, "apple_32g": 22, "apple_64g": 45,
           "gpu_8g": 7.2, "gpu_16g": 15, "gpu_24g": 23, "dc_80g": 78, "node_8x80g": 620}
    records, cells, refs = [], [], []
    for area in tax["areas"]:
        for s in area["sub_areas"]:
            if s["scope"] != "v1" or s.get("proxy_of"):
                continue
            metrics = s.get("primary_metrics") or []
            n = rnd.randint(8, 30)
            models = []
            for i in range(n):
                p = 10 ** rnd.uniform(8, 11.5)
                tier = rnd.choices("ABCDE", [45, 30, 3, 12, 10])[0]
                q = min(1.0, 0.25 + 0.17 * math.log10(p / 1e8) + rnd.gauss(0, 0.08))
                models.append((f"demo/{s['id'].replace('.', '-')}-{i}", p, tier, max(0.05, q)))
            best = max(m[3] for m in models)
            bestab = max([m[3] for m in models if m[2] in "AB"] or [best])
            for mid, p, tier, q in models:
                for qm, bits, qt in QUANTS:
                    loss = max(0, (16 - bits) / 16) ** 3 * (0.6 if p > 5e9 else 1.4) * (1.3 if area["id"] != "text" else 1)
                    ret = max(5, 100 * (1 - loss * rnd.uniform(0.3, 1.0)))
                    if bits == 16:
                        ret = 100
                    score = min(100, 100 * q / best * ret / 100)
                    scorec = min(100, 100 * q / bestab * ret / 100)
                    need = p * bits / 8 / 1e9 * 1.15 + 0.5
                    fit = {t["id"]: ("fits" if need <= 0.9 * tmem(mem, t["id"]) else "tight" if need <= tmem(mem, t["id"]) else "no")
                           for t in tiers}
                    rid = f"{mid}::{qt.lower()}"
                    records.append({
                        "id": rid, "model_id": mid, "area": area["id"], "sub_area": s["id"], "quant_method": qm,
                        "quant_bits": bits, "bits_per_weight": bits, "params_total": p, "license_tier": tier,
                        "license_decision": "rule", "license_treatment_note": None,
                        "norm_score": {s["id"]: {"value": score, "value_commercial": scorec,
                                                 "evidence_level": "PUBLISHED" if bits == 16 else "ESTIMATED"}},
                        "raw_scores": {} if bits != 16 else {
                            m["id"]: {"value": (1000 + 300 * q + rnd.gauss(0, 15)) if m["kind"] == "arena_elo"
                                      else (q * rnd.uniform(0.9, 1.1) if m.get("higher_is_better", True)
                                            else 0.3 * (1.05 - q)),
                                      "evidence_level": "PUBLISHED"} for m in metrics},
                        "quality_retained_pct": None if bits == 16 else {
                            "value": ret, "evidence_level": rnd.choice(["MEASURED", "PUBLISHED", "ESTIMATED"])},
                        "compute_fit": fit})
                for t in tiers:
                    cands = [r for r in records if r["model_id"] == mid and r["compute_fit"][t["id"]] != "no"]
                    if cands:
                        b = max(cands, key=lambda r: r["norm_score"][s["id"]]["value"])
                        cells.append({"sub_area": s["id"], "model_id": mid, "compute_tier": t["id"],
                                      "feasibility": b["compute_fit"][t["id"]], "best_variant_id": b["id"],
                                      "norm_score": b["norm_score"][s["id"]]["value"],
                                      "norm_score_commercial": b["norm_score"][s["id"]]["value_commercial"]})
                    else:
                        cells.append({"sub_area": s["id"], "model_id": mid, "compute_tier": t["id"],
                                      "feasibility": "no", "best_variant_id": None})
            for m in metrics:
                top = max(models, key=lambda x: x[3])
                topab = max([x for x in models if x[2] in "AB"] or [top], key=lambda x: x[3])
                scale = 1500 if m["kind"] == "arena_elo" else 1.0
                val = (lambda q: 1000 + 300 * q) if m["kind"] == "arena_elo" else (lambda q: q)
                if not m.get("higher_is_better", True):
                    val = lambda q: 0.3 * (1.05 - q)
                refs.append({"sub_area": s["id"], "metric": m["id"], "model_id": top[0], "value": val(top[3]),
                             "frontier": "overall"})
                refs.append({"sub_area": s["id"], "metric": m["id"], "model_id": topab[0], "value": val(topab[3]),
                             "frontier": "commercial"})
    atlas = {"schema_version": "0.2.0", "atlas_version": "fixture-demo", "generated_at": "2026-11-30T00:00:00Z",
             "references": refs, "records": records, "cells": cells}
    (out / "atlas.json").write_text(json.dumps(atlas))
    router = {"systems": {
        "oracle-routed specialists (1.5B each)": {"acc": 0.58, "ci": [0.53, 0.63], "delta_vs_7b": [-0.02, -0.07, 0.03]},
        "generalist 1.5B (same size)": {"acc": 0.45, "ci": [0.40, 0.50], "delta_vs_7b": [-0.15, -0.2, -0.1]},
        "generalist 7B (always loaded)": {"acc": 0.60, "ci": [0.55, 0.65], "delta_vs_7b": [0, 0, 0]},
        "embedding-routed specialists": {"acc": 0.55, "ci": [0.50, 0.60], "delta_vs_7b": [-0.05, -0.1, 0.0]}},
        "routing": {"julia/flat/blind/prompts": {"n": 63, "acc": 0.44, "ci": [0.32, 0.56]},
                    "embedding/knn/blind/prompts": {"n": 63, "acc": 0.62, "ci": [0.50, 0.73]},
                    "keyword/rule/blind/prompts": {"n": 63, "acc": 0.55, "ci": [0.43, 0.67]},
                    "qwen0.5b/grammar/blind/prompts": {"n": 63, "acc": 0.68, "ci": [0.56, 0.78]}},
        "session": {"ondemand_warm": {"first_token_med": 0.6, "max_rss_gb": 2.1},
                    "lru1": {"first_token_med": 1.1, "max_rss_gb": 2.1},
                    "big_resident": {"first_token_med": 1.9, "max_rss_gb": 8.4},
                    "ondemand_cold": {"first_token_med": 2.4, "max_rss_gb": 2.1}}}
    (out / "router_summary.json").write_text(json.dumps(router, indent=1))
    with open(out / "calibration.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["record_id", "compute_tier", "machine_id", "measured", "measured_sd", "n_runs", "estimated"])
        for i in range(24):
            t = rnd.choice(["cpu_4c_16g", "apple_16g"])
            m = 10 ** rnd.uniform(0, 2)
            w.writerow([f"demo/m{i}::q4", t, "demo", f"{m:.2f}", f"{m*0.05:.2f}", 3, f"{m*rnd.uniform(0.7,1.4):.2f}"])
    print(f"wrote synthetic demo inputs to {out}")


if __name__ == "__main__":
    main()
