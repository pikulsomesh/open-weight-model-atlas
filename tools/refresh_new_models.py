"""Pick the models a full (weekly) refresh should measure: the ones that are new since the last
catalog and have not been measured yet.

Inputs : the previous bench/catalog.json (from main), the freshly built one, the speed rows
         in bench/results/**.csv and the quality rows in data/measured/quality/*.csv.
Outputs: <out>/catalog_speed.json and <out>/catalog_quality.json (same shape as
         bench/catalog.json, so bench/plan_matrix.py and quality/plan.py read them unchanged)
         and <out>/new_models.json (the lists, for the changelog).

"New" = in the new catalog, not in the old one. A model counts as already measured for speed
if any bench row names it (ok, skipped or failed: a failure is not retried every month), and
for quality if any atlas_measured row names it. --backfill drops the "not in the old catalog"
condition, so models that were cataloged earlier but never measured are picked up too.
Lists are sorted by Hub downloads and capped (--max-speed / --max-quality); the rest wait for
the next refresh and are counted in new_models.json.
"""
from __future__ import annotations

import argparse
import csv
import glob
import json
import os
import sys
from pathlib import Path

csv.field_size_limit(sys.maxsize)

SPEED_GLOBS = ["bench/results/*.csv", "bench/results/community/*.csv"]
QUALITY_GLOB = "data/measured/quality/*.csv"
# sub-areas the quality harness covers (quality/catalog_auto.py SUB)
QUALITY_SUBS = ("speech.asr", "speech.tts", "retrieval.reranking", "vision.segmentation", "imagegen.t2i")


def load_catalog(path: str | Path) -> dict:
    p = Path(path)
    if not p.exists() or p.stat().st_size == 0:
        return {"models": []}
    data = json.loads(p.read_text())
    return data if isinstance(data, dict) else {"models": data}


def ids_in_csvs(patterns: list[str], columns: tuple[str, ...]) -> set[str]:
    seen: set[str] = set()
    for pat in patterns:
        for f in glob.glob(pat):
            with open(f, newline="") as fh:
                for row in csv.DictReader(fh):
                    seen.update(row[c] for c in columns if row.get(c))
    return seen


def speed_runnable(m: dict) -> bool:
    """Same routing as bench/catalog_matrix.py: skip sub-areas without a runner and GGUF-only
    tasks without a GGUF variant, so the cap is not spent on jobs the plan would drop."""
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "bench"))
    from catalog_matrix import pick_gguf, route

    task, backend = route(m.get("sub_area", ""))
    return bool(task) and (backend != "gguf" or bool(pick_gguf(m.get("variants", []))))


def pick(new: dict, old: dict, measured: set[str], backfill: bool, cap: int, subs=None,
         keep=None) -> tuple[list, int]:
    old_ids = {m["model_id"] for m in old.get("models", [])}
    cands, seen = [], set()
    for m in new.get("models", []):
        mid = m["model_id"]
        if mid in seen or mid in measured or (not backfill and mid in old_ids):
            continue
        if subs and not m.get("sub_area", "").startswith(subs):
            continue
        if keep and not keep(m):
            continue
        seen.add(mid)
        cands.append(m)
    cands.sort(key=lambda m: -(m.get("hf_downloads") or 0))
    return cands[:cap], max(0, len(cands) - cap)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--old", required=True, help="previous bench/catalog.json")
    ap.add_argument("--new", required=True, help="freshly built bench/catalog.json")
    ap.add_argument("--out", required=True)
    ap.add_argument("--max-speed", type=int, default=400)
    ap.add_argument("--max-quality", type=int, default=60)
    ap.add_argument("--backfill", action="store_true")
    ap.add_argument("--only-ids", help="file with model ids: measure only these (live update)")
    a = ap.parse_args(argv)

    old, new = load_catalog(a.old), load_catalog(a.new)
    old_ids = {m["model_id"] for m in old.get("models", [])}
    new_ids = {m["model_id"] for m in new.get("models", [])}
    if a.only_ids:
        only = {x.strip() for x in Path(a.only_ids).read_text().splitlines() if x.strip()}
        new = {**new, "models": [m for m in new.get("models", []) if m["model_id"] in only]}
    speed_done = ids_in_csvs(SPEED_GLOBS, ("model_id",))
    quality_done = ids_in_csvs([QUALITY_GLOB], ("source_model", "match_hint"))
    speed, speed_left = pick(new, old, speed_done, a.backfill, a.max_speed, keep=speed_runnable)
    # curated quality/models.yaml entries are run by their own dispatches; the refresh only adds auto ones
    qcfg = Path("quality/models.yaml")
    curated = set()
    if qcfg.exists():
        import yaml

        cfg = yaml.safe_load(qcfg.read_text()) or {}
        curated = {e.get("model_id") for v in cfg.values() if isinstance(v, list) for e in v if isinstance(e, dict)}
    quality, quality_left = pick(new, old, quality_done | curated, a.backfill, a.max_quality, QUALITY_SUBS)

    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    base = {k: v for k, v in new.items() if k != "models"}
    (out / "catalog_speed.json").write_text(json.dumps({**base, "models": speed}, indent=1))
    (out / "catalog_quality.json").write_text(json.dumps({**base, "models": quality}, indent=1))
    summary = {
        "backfill": a.backfill,
        "catalog_old": len(old_ids), "catalog_new": len(new_ids),
        "added": sorted(new_ids - old_ids), "removed": sorted(old_ids - new_ids),
        "speed": [m["model_id"] for m in speed], "speed_deferred": speed_left,
        "quality": [m["model_id"] for m in quality], "quality_deferred": quality_left,
    }
    (out / "new_models.json").write_text(json.dumps(summary, indent=1))
    print(f"catalog {len(old_ids)} -> {len(new_ids)} (+{len(summary['added'])} / -{len(summary['removed'])}); "
          f"to measure: speed {len(speed)} (+{speed_left} deferred), quality {len(quality)} (+{quality_left} deferred)")
    if os.environ.get("GITHUB_OUTPUT"):
        with open(os.environ["GITHUB_OUTPUT"], "a") as fh:
            fh.write(f"has_speed={'true' if speed else 'false'}\nhas_quality={'true' if quality else 'false'}\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
