"""Why is a leaderboard-scored model missing from the catalog? (runs in Actions: needs the Hub)

For each id in docs/reports/recall_selected.tsv: was it in the raw ingest (raw/models.parquet),
dropped by classify (raw/dropped_models.json, with its reason), or never listed; and the Hub
facts the ingest filters look at (pipeline tag, downloads, likes, quantized / adapter /
re-upload flags, safetensors params). Output: docs/reports/recall_diagnose.tsv + a reason count.
"""
from __future__ import annotations

import json
import sys
from collections import Counter
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from pipeline._env import get_key  # noqa: E402
from pipeline.common import RAW, Http, load_config, log  # noqa: E402
from pipeline.ingest_hf import is_adapter, is_quantized_repo, is_reupload  # noqa: E402

HF = "https://huggingface.co"


def main() -> int:
    sel = pd.read_csv(ROOT / "docs/reports/recall_selected.tsv", sep="\t")
    mdf = pd.read_parquet(RAW / "models.parquet")
    in_raw = {m.lower(): m for m in mdf["model_id"]}
    dropped = {k.lower(): v for k, v in json.loads((RAW / "dropped_models.json").read_text()).items()} \
        if (RAW / "dropped_models.json").exists() else {}
    cfg = load_config("sources.yaml")["hf_inventory"]
    v1_tags = set(cfg.get("per_tag", {}))
    http = Http(token=get_key("HF_TOKEN"), min_interval_s=0.3)
    rows = []
    for r in sel.itertuples():
        mid = r.hf_id
        d = http.get_json(f"{HF}/api/models/{mid}") or {}
        tag = d.get("pipeline_tag") or (d.get("cardData") or {}).get("pipeline_tag")
        flags = [x for x, f in (("quantized", is_quantized_repo), ("adapter", is_adapter), ("reupload", is_reupload))
                 if d and f(d)]
        if mid.lower() in dropped:
            reason = "classify: " + dropped[mid.lower()]
        elif mid.lower() in in_raw:
            reason = "in raw ingest, not in atlas (build step)"
        elif not d:
            reason = "no Hub detail (gated/removed)"
        elif not tag:
            reason = "no pipeline_tag on the Hub"
        elif tag not in v1_tags:
            reason = f"pipeline_tag {tag} not listed"
        elif flags:
            reason = "ingest filter: " + ",".join(flags)
        else:
            reason = "not listed (below listing cut / thresholds)"
        rows.append({"hf_id": mid, "role": r.role, "reason": reason, "pipeline_tag": tag or "",
                     "downloads": d.get("downloads"), "likes": d.get("likes"),
                     "params": (d.get("safetensors") or {}).get("total"), "flags": ",".join(flags),
                     "tags": ",".join(t for t in d.get("tags", []) if not t.startswith(("arxiv", "region", "dataset")))[:300]})
    out = pd.DataFrame(rows)
    out.to_csv(ROOT / "docs/reports/recall_diagnose.tsv", sep="\t", index=False)
    log("recall_diagnose: " + json.dumps(Counter(x.split(":")[0] if x.startswith("classify") else x
                                                 for x in out.reason), indent=0))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
