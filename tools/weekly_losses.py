"""What a weekly rebuild would take off the site, and whether it may be published without a person.

    python tools/weekly_losses.py --old main_atlas.json --new site/data/atlas.json --raw raw --md lost.md

The weekly pull request shows the result. A leaderboard that moved or stopped answering returns no rows and
the build still passes, so many scores lost in one task is the sign of a dead source. holds() names every reason
why a person has to look; none = the workflow merges the pull request (output `safe`). Always exits 0.
"""
from __future__ import annotations

import argparse
import json
import os
import sys
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from tools.live_locality import lost_models  # noqa: E402
from tools.score_changes import compare, scores  # noqa: E402

RENAMED = "renamed on the Hub to "   # pipeline/ingest_hf.py moved_reason

LISTED = 20   # models named per task; the count is always complete
FIRST_UNATTENDED = "2026-12-26"   # the trial rebuild before that Saturday is always reviewed
MAX_DELETED = 25       # models gone from the Hub that may leave unattended; the changelog lists each one
MAX_LOST_SCORES = 2    # per task, or MAX_LOST_SHARE of the task's scores if that is more
MAX_LOST_SHARE = 0.1


def holds(old: dict, new: dict, moved: dict, today: str) -> list[str]:
    """Reasons not to publish this rebuild unattended. moved = model -> what the Hub says happened to it."""
    out = [] if today >= FIRST_UNATTENDED else ["the first weekly rebuild is always reviewed"]
    now = {r["model_id"] for r in new.get("records", [])}
    gone = lost_models(old, new)
    renamed = {m for m in gone if moved.get(m, "").startswith(RENAMED) and moved[m][len(RENAMED):] in now}
    deleted = [m for m in gone if moved.get(m, "").startswith("deleted")]
    other = [m for m in gone if m not in renamed and m not in deleted]
    if other:
        out.append(f"{len(other)} published models are missing without a confirmed reason ({', '.join(other[:3])})")
    if len(deleted) > MAX_DELETED:
        out.append(f"{len(deleted)} models are gone from the Hub ({', '.join(deleted[:3])})")
    had = Counter(task for (task, _), x in scores(old).items() if x["value"] is not None)
    for task, d in sorted(compare(old, new).items()):
        n = sum(x[0] not in gone for x in d["lost"])
        if n > max(MAX_LOST_SCORES, MAX_LOST_SHARE * had[task]):
            out.append(f"{task} loses {n} of {had[task]} scores")
    return out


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
    moved, dropped = (json.loads(f.read_text()) if f.exists() else {}   # written by the ingest and by classify
                      for f in (a.raw / "moved_models.json", a.raw / "dropped_models.json"))
    old, new = json.loads(a.old.read_text()), json.loads(a.new.read_text())
    md, models, lost = report(old, new, moved | dropped)
    why = holds(old, new, moved, f"{datetime.now(timezone.utc):%F}")
    a.md.write_text(("## Waits for a person\n\n" + "".join(f"- {w}\n" for w in why) + "\n" if why else "") + md)
    if models or lost:
        print(f"::warning::{models} published models and {lost} scores are missing from this rebuild; "
              "check the lists in the pull request")
    print("Weekly check: " + ("held: " + "; ".join(why) if why else "passed"))
    if os.environ.get("GITHUB_OUTPUT"):
        with open(os.environ["GITHUB_OUTPUT"], "a") as fh:
            fh.write(f"safe={'false' if why else 'true'}\nwhy={'; '.join(why)}\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
