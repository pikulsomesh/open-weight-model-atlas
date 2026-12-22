"""Remember the models the live update picked but the build left out, and why.

    python tools/live_not_added.py --ids refresh/watch/admitted.txt --atlas site/data/atlas.json \
        --raw raw --ledger data/live/not_added.json

Without this the watcher picked the same rejected models on every run, ahead of new ones: on
2026-12-21 they took 11 of 25 places. tools/watch_releases.py skips a listed model for
watch.retry_days after its last try (its metadata may be completed later); force_ids ignores the
list, and so does a new entry in curated/model_overrides.yaml. A model that has since entered the atlas is dropped from it.
"""
from __future__ import annotations

import argparse
import json
from datetime import date
from pathlib import Path


def update(ledger: dict, ids: list[str], in_atlas: set[str], fetched: set[str], dropped: dict, day: str,
           overrides: set[str] = frozenset()) -> dict:
    out = {m: e for m, e in ledger.items() if m not in in_atlas}
    for m in ids:
        if m in in_atlas:
            continue
        why = dropped.get(m) or ("left out by the build" if m in fetched
                                 else "the Hub returned no details (deleted, private or renamed)")
        old = out.get(m, {})
        out[m] = {"first_tried": old.get("first_tried", day), "last_tried": day,
                  "tries": old.get("tries", 0) + 1, "reason": why, "had_override": m in overrides}
    return dict(sorted(out.items()))


def main(argv: list[str] | None = None) -> int:
    import sys

    import pandas as pd

    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
    from pipeline.common import CURATED, load_yaml

    ap = argparse.ArgumentParser()
    ap.add_argument("--ids", required=True)
    ap.add_argument("--atlas", required=True)
    ap.add_argument("--raw", default="raw")
    ap.add_argument("--ledger", default="data/live/not_added.json")
    a = ap.parse_args(argv)
    ids = [x.strip() for x in Path(a.ids).read_text().splitlines() if x.strip()]
    led, raw = Path(a.ledger), Path(a.raw)
    old = json.loads(led.read_text()) if led.exists() else {}
    in_atlas = {r["model_id"] for r in json.loads(Path(a.atlas).read_text())["records"]}
    fetched = set(pd.read_parquet(raw / "models.parquet", columns=["model_id"])["model_id"])
    dropped = json.loads((raw / "dropped_models.json").read_text())
    new = update(old, ids, in_atlas, fetched, dropped, date.today().isoformat(),
                 {o["model_id"] for o in (load_yaml(CURATED / "model_overrides.yaml") or {}).get("overrides") or []})
    led.parent.mkdir(parents=True, exist_ok=True)
    led.write_text(json.dumps(new, indent=1) + "\n")
    print(f"not added: {len(new)} listed; this run left out {len([m for m in ids if m not in in_atlas])} of {len(ids)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
