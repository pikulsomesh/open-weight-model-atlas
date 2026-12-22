#!/usr/bin/env python3
"""Write site/data/moe.json: 4-bit file sizes of the mixture-of-experts models plus the partial-memory rule.

Input: bench/moe/layout.json (bench/moe/layout.py, GGUF headers) and config/moe_rule.yaml.
Usage: python tools/build_moe_fit.py [layout.json] [out.json]
"""
import json
import pathlib
import sys

import yaml

ROOT = pathlib.Path(__file__).resolve().parents[1]


# A lookup table, not a computation: llama.cpp reads the few rows a token needs from the SSD (lazy mode, the
# default), so it needs no graphics memory and next to no main memory. Qwen4 and Gemma 3n/4 "E" models have one.
LOOKUP = "per_layer_token_embd.weight"


def build(layout: dict, rule: dict) -> dict:
    models = {}
    for r in layout["models"]:
        if r["status"] != "ok":
            continue
        lookup = sum(b for name, b in r["largest_other"] if name == LOOKUP)
        models[r["model_id"]] = {"file_gb": round(r["file_bytes"] / 1e9, 3), "expert_gb": round(r["expert_bytes"] / 1e9, 3),
                                 "lookup_gb": round(lookup / 1e9, 3),
                                 "active_share": round(r["expert_used"] / r["expert_count"], 5), "quant": r["quant"], "repo": r["repo"], "file": r["files"][0]}
    return {"generated_at": layout["generated_at"], "rule": rule, "models": models}


if __name__ == "__main__":
    src = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "bench/moe/layout.json"
    out = pathlib.Path(sys.argv[2]) if len(sys.argv) > 2 else ROOT / "site/data/moe.json"
    d = build(json.loads(src.read_text()), yaml.safe_load((ROOT / "config/moe_rule.yaml").read_text()))
    out.write_text(json.dumps(d, separators=(",", ":")))
    print(f"{out}: {len(d['models'])} models")
