"""Add newly admitted Hub models to an existing raw snapshot (the live, per-model update).

    python tools/live_ingest.py --ids refresh/watch/admitted.txt [--raw raw]

For each id: one Hub detail call (same code as the full ingest, pipeline.ingest_hf.detail_row)
replaces or adds its row in raw/models.parquet, and its quantized GGUF / MLX / AWQ / GPTQ children
(pipeline.ingest_hf.fetch_variants) replace its rows in raw/variants.parquet. Every other row of
the snapshot is left as it was, so a rebuild changes only the sub-areas the new models fall in.
Run `python -m pipeline.ingest_benchmarks --only hf_model_index --append` afterwards so the new
models' self-reported model-card scores are read too.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))


def merge_rows(old, new, key: str = "model_id"):
    """old rows minus every row whose key is in new, plus new (pandas DataFrames)."""
    import pandas as pd

    if new is None or new.empty:
        return old
    if old is None or old.empty:
        return new.reset_index(drop=True)
    return pd.concat([old[~old[key].isin(set(new[key]))], new], ignore_index=True)


def carry_ingest_date(raw: Path, raw_source: Path) -> str | None:
    """Keep raw/ingest_date.txt with the snapshot. Raw snapshots made before the file existed take
    the date of the full build named in data/live/raw_source.json (a data-build or full refresh
    ingests on the day it runs); after a live hop that date is no longer known, so nothing is written."""
    p = raw / "ingest_date.txt"
    if p.exists():
        return p.read_text().strip()[:10] or None
    try:
        src = json.loads(raw_source.read_text())
    except (OSError, ValueError):
        return None
    if src.get("mode") in ("data-build", "full") and src.get("date"):
        p.write_text(str(src["date"])[:10] + "\n")
        return str(src["date"])[:10]
    return None


def main(argv: list[str] | None = None) -> int:
    import pandas as pd

    from pipeline._env import get_key
    from pipeline.common import Http, load_config, log
    from pipeline.ingest_hf import detail_row, fetch_variants

    ap = argparse.ArgumentParser()
    ap.add_argument("--ids", required=True, help="file with one model id per line")
    ap.add_argument("--raw", default="raw")
    ap.add_argument("--raw-source", default="data/live/raw_source.json",
                    help="names the build the raw snapshot came from (for its ingest date)")
    a = ap.parse_args(argv)

    ids = [x.strip() for x in Path(a.ids).read_text().splitlines() if x.strip() and not x.startswith("#")]
    raw = Path(a.raw)
    mp, vp = raw / "models.parquet", raw / "variants.parquet"
    if not mp.exists():
        log(f"live_ingest: {mp} missing (no raw snapshot to update)")
        return 2
    carry_ingest_date(raw, Path(a.raw_source))
    cfg = load_config("sources.yaml")["hf_inventory"]
    http = Http(token=get_key("HF_TOKEN"), min_interval_s=cfg.get("min_interval_s", 0.35), max_age_s=0)
    rows = [r for r in (detail_row(http, mid, ["live_watch"]) for mid in ids) if r]
    new = pd.DataFrame(rows)
    old = pd.read_parquet(mp)
    for c in old.columns:                       # keep the snapshot's column set and order
        if c not in new.columns:
            new[c] = None
    new = new[list(old.columns) + [c for c in new.columns if c not in old.columns]] if not new.empty else new
    merge_rows(old, new).to_parquet(mp, index=False)
    variants = pd.DataFrame(fetch_variants(http, new, cfg["variants"], max_models=max(1, len(new))))
    vold = pd.read_parquet(vp) if vp.exists() else pd.DataFrame()
    if not vold.empty and not new.empty:
        vold = vold[~vold["model_id"].isin(set(new["model_id"]))]
    merge_rows(vold, variants).to_parquet(vp, index=False)
    # the committed inventory lists every ingested model; add the new ones (same columns as ingest_hf)
    from pipeline.common import KNOWLEDGE

    inv = KNOWLEDGE / "20_model_inventory.csv"
    if inv.exists() and not new.empty:
        cols = list(pd.read_csv(inv, nrows=0).columns)
        old_inv = pd.read_csv(inv)
        add = new[[c for c in cols if c in new.columns]].reindex(columns=cols)
        merge_rows(old_inv, add).sort_values("downloads", ascending=False).to_csv(inv, index=False)
    log(f"live_ingest: {len(rows)}/{len(ids)} models fetched, {len(variants)} variant rows; "
        f"raw now {len(old) - old['model_id'].isin(set(new.get('model_id', []))).sum() + len(new)} models")
    return 0 if rows or not ids else 1


if __name__ == "__main__":
    raise SystemExit(main())
