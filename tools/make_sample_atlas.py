"""Write site/data/sample_atlas.json: FICTITIOUS data so the site renders
before the pipeline publishes data/atlas.json. Every model is example-org/*
and the site shows a "sample data" banner whenever it falls back to this file.
    python tools/make_sample_atlas.py
"""
import copy
import json
import random
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TIERS = ["cpu_4c_16g", "cpu_16c_32g", "apple_16g", "apple_32g", "apple_64g", "gpu_8g", "gpu_16g", "gpu_24g", "dc_80g", "node_8x80g"]
MEM = {"cpu_4c_16g": 16, "cpu_16c_32g": 32, "apple_16g": 16, "apple_32g": 32, "apple_64g": 64, "gpu_8g": 8, "gpu_16g": 16, "gpu_24g": 24, "dc_80g": 80, "node_8x80g": 640}
QUANTS = [("bf16", "none", None, 16), ("gguf-q8_0", "gguf", "Q8_0", 8.5), ("gguf-q4_k_m", "gguf", "Q4_K_M", 4.8), ("ternary", "ternary", "1.58-bit", 1.6)]
RETAIN = {16: 100.0, 8.5: 99.5, 4.8: 97.0, 1.6: 82.0}
MODELS = [  # id, sub_area, params (B), license tier, base score
    ("example-org/chat-1b", "text.chat", 1.2, "A", 52), ("example-org/chat-3b", "text.chat", 3.0, "A", 64),
    ("example-org/chat-8b", "text.chat", 8.0, "B", 78), ("example-org/chat-32b", "text.chat", 32.0, "C", 90),
    ("example-org/chat-moe-120b", "text.chat", 120.0, "D", 100),
    ("example-org/coder-1b", "text.coding", 1.5, "A", 48), ("example-org/coder-14b", "text.coding", 14.0, "A", 86),
    ("example-org/asr-tiny", "speech.asr", 0.04, "A", 61), ("example-org/asr-large", "speech.asr", 1.5, "A", 100),
    ("example-org/embed-small", "retrieval.embeddings", 0.03, "A", 70), ("example-org/embed-large", "retrieval.embeddings", 0.6, "B", 100),
]
USE = {"A": "allowed", "B": "conditional", "C": "conditional", "D": "prohibited", "E": "unclear"}
COND = {"A": [], "B": ["mau_cap", "aup"], "C": ["copyleft_scope"], "D": ["non_commercial"], "E": []}


def main() -> None:
    rnd = random.Random(7)
    base = json.loads((ROOT / "tests/fixtures/example_atlas.json").read_text())
    tmpl = base["records"][0]
    records, cells, refs = [], [], []
    for mid, sub, pb, tier, score in MODELS:
        recs = []
        for slug, method, qtype, bits in QUANTS:
            if slug == "ternary" and pb > 10:
                continue
            r = copy.deepcopy(tmpl)
            disk = round(pb * bits / 8 * 1.05, 2)
            r.update(id=f"{mid}::{slug}", model_id=mid, variant_repo_id=mid if slug == "bf16" else f"{mid}-{slug}",
                     family=mid.split("/")[1].rsplit("-", 1)[0], base_model=None, area=sub.split(".")[0], sub_area=sub,
                     params_total=pb * 1e9, params_active=pb * 1e9, quant_method=method, quant_type=qtype, quant_bits=bits,
                     bits_per_weight=bits, format="safetensors" if slug == "bf16" else "gguf", disk_gb=disk,
                     min_mem_gb=round(disk * 1.15 + 0.5, 2), license_id="example-license", license_tier=tier,
                     license_conditions=COND[tier], license_decision="rule",
                     license_use_cases={k: USE[tier] if k != "internal_tool" else "allowed" for k in tmpl["license_use_cases"]},
                     quality_retained_pct=None,
                     notes="FICTITIOUS SAMPLE for the site preview. None of these numbers describe a real model.")
            v = round(score * RETAIN[bits] / 100, 1)
            r["norm_score"] = {sub: {"value": v, "evidence_level": "PUBLISHED" if bits == 16 else "ESTIMATED", "coverage": 0.5, "method": "ratio_v1", "components": {}}}
            r["raw_scores"] = {}
            r["compute_fit"] = {}
            for t in TIERS:
                usable = MEM[t] * 0.85
                r["compute_fit"][t] = "fits" if r["min_mem_gb"] <= 0.9 * usable else "tight" if r["min_mem_gb"] <= usable else "no"
            r["speed"] = {}
            records.append(r)
            recs.append((r, bits))
        for t in TIERS:
            ok = [(r, b) for r, b in recs if r["compute_fit"][t] != "no"]
            if not ok:
                cells.append({"sub_area": sub, "model_id": mid, "compute_tier": t, "feasibility": "no", "best_variant_id": None,
                              "quant_label": None, "norm_score": None, "norm_score_commercial": None, "speed": None, "run": None,
                              "alternatives": [], "evidence_level": None})
                continue
            ok.sort(key=lambda x: (x[0]["compute_fit"][t] != "fits", -x[1]))
            r, b = ok[0]
            measured = t == "cpu_4c_16g" and pb <= 8
            tok = round(rnd.uniform(0.7, 1.3) * (60 if t.startswith(("gpu", "dc", "node")) else 25 if t.startswith("apple") else 12) * 4 / max(r["disk_gb"], 0.3), 1)
            speed = {"value": min(tok, 400.0), "metric": "rtfx" if sub == "speech.asr" else "gen_tok_s",
                     "evidence_level": "MEASURED" if measured else "ESTIMATED", "measured_by": "project" if measured else None,
                     "backend": "llama.cpp (sample)" if measured else None, "context_tokens": 512,
                     "hardware": "sample 4 vCPU runner" if measured else None, "source": "S2",
                     "machine_id": "gh_ubuntu_x64_4c" if measured else None}
            cells.append({"sub_area": sub, "model_id": mid, "compute_tier": t, "feasibility": r["compute_fit"][t],
                          "best_variant_id": r["id"], "quant_label": r["quant_type"] or "bf16",
                          "norm_score": r["norm_score"][sub]["value"], "norm_score_commercial": None, "speed": speed,
                          "run": {"backend": "llama.cpp", "command": "llama-cli -m <file.gguf> -c 4096"},
                          "alternatives": [x[0]["id"] for x in ok[1:]], "evidence_level": "ESTIMATED"})
    for sub in sorted({m[1] for m in MODELS}):
        best = max((m for m in MODELS if m[1] == sub), key=lambda m: m[4])
        refs.append({"sub_area": sub, "metric": "sample", "model_id": best[0], "value": 1.0, "as_of": "2026-11-30", "previous_model_id": None, "frontier": "overall"})
    out = {"schema_version": base["schema_version"], "atlas_version": "sample", "generated_at": base["generated_at"],
           "references": refs, "records": records, "cells": cells}
    (ROOT / "site/data/sample_atlas.json").write_text(json.dumps(out, separators=(",", ":")) + "\n")
    print(f"sample: {len(records)} records, {len(cells)} cells")


if __name__ == "__main__":
    main()
