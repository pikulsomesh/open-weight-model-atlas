"""What a weekly rebuild would take off the site: published models that are gone and scores that are gone.

    python tools/weekly_losses.py --old main_atlas.json --new site/data/atlas.json --raw raw --md lost.md

The weekly pull request shows the result. A leaderboard that moved or stopped answering returns no rows and
the build still passes, so many scores lost in one task is the sign of a dead source. Always exits 0: a person
decides, because the weekly pull request is never merged by itself.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from tools.live_locality import lost_models  # noqa: E402
from tools.score_changes import compare  # noqa: E402

LISTED = 20   # models named per task; the count is always complete


def report(old: dict, new: dict, why: dict) -> tuple[str, int, int]:
    gone = lost_models(old, new)
    out = [f"## Published models missing from this rebuild: {len(gone)}", ""]
    out += [f"- `{m}`: {why.get(m, 'no reason recorded; look it up on the Hub before merging')}" for m in gone]
    missing = set(gone)
    lost = {task: [x[0] for x in d["lost"] if x[0] not in missing] for task, d in compare(old, new).items()}
    lost = {task: ids for task, ids in sorted(lost.items()) if ids}
    n = sum(map(len, lost.values()))
    out += ["", f"## Scores missing from this rebuild: {n}", ""]
    if lost:
        out += ["Models still in the atlas that had a score in the task before. Many in one task usually means that a",
                "score source stopped answering: look for its warning in the run before merging.", "",
                "| Task | Scores lost | Models |", "|---|---:|---|"]
        for task, ids in lost.items():
            more = f" and {len(ids) - LISTED} more" if len(ids) > LISTED else ""
            out.append(f"| {task} | {len(ids)} | {', '.join(f'`{m}`' for m in ids[:LISTED])}{more} |")
    return "\n".join(out) + "\n", len(gone), n


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--old", required=True, type=Path)
    ap.add_argument("--new", required=True, type=Path)
    ap.add_argument("--raw", required=True, type=Path)
    ap.add_argument("--md", required=True, type=Path)
    a = ap.parse_args(argv)
    why: dict = {}
    for name in ("moved_models.json", "dropped_models.json"):   # written by the ingest and by classify
        f = a.raw / name
        why |= json.loads(f.read_text()) if f.exists() else {}
    md, models, scores = report(json.loads(a.old.read_text()), json.loads(a.new.read_text()), why)
    a.md.write_text(md)
    if models or scores:
        print(f"::warning::{models} published models and {scores} scores are missing from this rebuild; "
              "check the lists in the pull request")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
