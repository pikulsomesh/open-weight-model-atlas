"""A lasting record of every daily and weekly atlas update run on main: what it tried, what reached the
atlas, and why a run's data did not.

    python tools/run_history.py --out ../stats [--repo owner/name] [--notes data/live/run_notes.json]

GitHub deletes run logs after 90 days, so .github/workflows/growth-stats.yml calls this twice a day and commits
the result to the `growth-stats` branch. A finished run is read once; its pull request is looked up again until
it is merged or closed. Rows are never removed, also when GitHub no longer lists the run.

Outputs in --out:
    update_runs.csv            one row per run (columns: FIELDS below)
    UPDATE_RUNS.md             the same as a summary and a table
    run_logs/<run>/jobs.json   every job of the run: name, result, start and end
    run_logs/<run>/<job>.log.gz  full log of the jobs that decide the outcome (LOGGED)

`reason` is read from the run's own log. data/live/run_notes.json adds the cause where a person found one later.
"""
from __future__ import annotations

import argparse
import csv
import gzip
import json
import os
import re
import subprocess
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LOGGED = ("gate", "catalog", "publish", "alert")
FIELDS = ["run_id", "kind", "trigger", "started_at", "finished_at", "code_commit", "result", "outcome", "reason", "note",
          "hub_repos_listed", "tried", "waiting", "added", "pr", "pr_closed_at", "main_commit"]
NOT_FINAL = ("waiting for review",)


# ---------------------------------------------------------------- reading a run (pure)
def output_lines(log: str) -> list[str]:
    """What the steps printed: no timestamps, and not the script source GitHub echoes (in cyan)."""
    out = []
    for line in log.splitlines():
        if "\x1b[36;1m" not in line:
            out.append(re.sub(r"^\ufeff?\d{4}-\d\d-\d\dT[\d:.]+Z ", "", line))
    return out


def first(pattern: str, lines: list[str]) -> re.Match | None:
    rx = re.compile(pattern)
    return next((m for m in map(rx.search, lines) if m), None)


def describe(run: dict, jobs: list[dict], logs: dict[str, str], pr: dict | None) -> dict:
    text = {k: output_lines(v) for k, v in logs.items()}
    every = [x for k in LOGGED for x in text.get(k, [])]
    row = {f: "" for f in FIELDS}
    title = run.get("display_title") or ""
    ref = (pr or {}).get("head", {}).get("ref", "")
    full = title.endswith("(full)") or ref.startswith("data-refresh/")
    row |= {"run_id": str(run["id"]), "kind": "weekly" if full else "daily", "trigger": run["event"],
            "started_at": run["created_at"], "finished_at": run["updated_at"], "code_commit": run["head_sha"][:10],
            "result": run["conclusion"]}
    if m := first(r"watch: listed (\d+) repos; admitted (\d+) \(\+(\d+) deferred\)", every):
        row |= {"hub_repos_listed": m[1], "tried": m[2], "waiting": m[3]}
    if m := first(r"^- New models: \d+ admitted, (\d+) in the rebuilt atlas", every):
        row["added"] = m[1]
    if pr:
        row |= {"pr": pr["number"], "pr_closed_at": pr.get("closed_at") or ""}
    bad = [j["name"] for j in jobs if j["name"] in LOGGED and j.get("conclusion") in ("failure", "timed_out")]
    held = first(r"(?:Live update not started|Live update skipped): (.+)", every)
    if pr and pr.get("merged_at"):
        row |= {"outcome": "published", "main_commit": (pr.get("merge_commit_sha") or "")[:10]}
    elif pr:
        row["outcome"] = "not published" if pr["state"] == "closed" else "waiting for review"
        if first(r"Verdict: NOT LOCAL", every):
            what = Counter(x.split(":")[0][2:] for x in every if re.match(r"- (records|references|cells|models)\b.*:", x))
            row["reason"] = ("the safety check found changes to data that the new models should not touch"
                             + (f" ({', '.join(what)})" if what else ""))
        elif first(r"Could not merge PR", every):
            row["reason"] = "passed the safety check, but GitHub could not merge it into the newer main"
        elif full:
            held_for = first(r"^Weekly check: held: (.+)", every)
            row["reason"] = f"the weekly check asked for a person: {held_for[1]}" if held_for else "waited for a person"
    elif run["conclusion"] == "cancelled":
        row |= {"outcome": "not published", "reason": "the run was cancelled"}
    elif bad:
        row |= {"outcome": "not published", "reason": f"failed in: {', '.join(bad)}"}
    elif held:
        row |= {"outcome": "not started", "reason": held[1].strip()}
    elif first(r"Another data update reached main during this run", every):
        row |= {"outcome": "not published", "reason": "newer data reached main first; the next run tries its models again"}
    elif first(r"^LANDED=merged|landed=merged", every):
        row["outcome"] = "published"
    elif run["conclusion"] == "success":
        row |= {"outcome": "nothing to add", "reason": "no new model qualified"}
    else:
        row |= {"outcome": "not published", "reason": f"ended with: {run['conclusion']}"}
    return row


def markdown(rows: list[dict]) -> str:
    n = Counter(r["outcome"] for r in rows)
    done = [r for r in rows if r["outcome"] == "published"]
    per_day = Counter(r["started_at"][:10] for r in done)
    out = ["# Every update run of the atlas", "",
           f"{len(rows)} finished runs on main from {rows[0]['started_at'][:10]} to {rows[-1]['started_at'][:10]}: "
           + ", ".join(f"{v} {k}" for k, v in n.most_common()) + f". Data was published on {len(per_day)} days.", "",
           "Daily runs add new models; weekly runs rebuild everything. Changes merged by hand are in atlas_builds.csv, "
           "not here. Full logs: run_logs/. Written by tools/run_history.py.", "",
           "| Started (UTC) | Kind | Trigger | Tried | New in its build | Still waiting | Outcome | Why | Run | Pull request |",
           "|---|---|---|---:|---:|---:|---|---|---|---|"]
    for r in reversed(rows):
        why = "; ".join(x for x in (r["reason"], r["note"]) if x)
        out.append(f"| {r['started_at'][:16].replace('T', ' ')} | {r['kind']} | {r['trigger'].replace('workflow_dispatch', 'by hand or watchdog')} "
                   f"| {r['tried']} | {r['added']} | {r['waiting']} | {r['outcome']} | {why.replace('|', '/')} "
                   f"| {r['run_id']} | {'#' + str(r['pr']) if r['pr'] else ''} |")
    return "\n".join(out) + "\n"


# ---------------------------------------------------------------- GitHub
def gh(path: str) -> bytes:
    p = subprocess.run(["gh", "api", path], capture_output=True)
    if p.returncode and b"--allow-escape-sequences" in p.stderr:   # newer gh refuses coloured logs without it
        p = subprocess.run(["gh", "api", "--allow-escape-sequences", path], capture_output=True)
    if p.returncode:
        raise RuntimeError(f"gh api {path}: {p.stderr.decode()[:300]}")
    return p.stdout


def pages(path: str, key: str | None = None) -> list[dict]:
    out, page = [], 1
    while True:
        d = json.loads(gh(f"{path}{'&' if '?' in path else '?'}per_page=100&page={page}"))
        items = d[key] if key else d
        out += items
        if len(items) < 100:
            return out
        page += 1


def collect(repo: str, out: Path, notes: dict) -> tuple[list[dict], list[str]]:
    """All rows, and the runs left out this time because a log could not be read (tried again next time)."""
    unread = []
    p = out / "update_runs.csv"
    rows = {}
    if p.exists():
        with p.open(newline="") as fh:
            rows = {r["run_id"]: r for r in csv.DictReader(fh)}
    prs = {x["head"]["ref"].rsplit("-", 1)[-1]: x for x in pages(f"repos/{repo}/pulls?state=all")
           if x["head"]["ref"].startswith(("data-live/", "data-refresh/"))}
    for run in pages(f"repos/{repo}/actions/workflows/monthly-refresh.yml/runs?branch=main", "workflow_runs"):
        rid = str(run["id"])
        if run["event"] not in ("schedule", "workflow_dispatch") or run["status"] != "completed":
            continue
        d = out / "run_logs" / rid
        if rid in rows and rows[rid]["outcome"] not in NOT_FINAL and any(d.glob("*.log.gz")):
            continue
        d.mkdir(parents=True, exist_ok=True)
        jobs = pages(f"repos/{repo}/actions/runs/{rid}/jobs", "jobs")
        (d / "jobs.json").write_text(json.dumps(
            [{k: j.get(k) for k in ("id", "name", "conclusion", "started_at", "completed_at")} for j in jobs], indent=1) + "\n")
        logs, failed = {}, False
        for j in jobs:
            if j["name"] not in LOGGED or j.get("conclusion") == "skipped":
                continue
            f = d / f"{j['name']}.log.gz"
            if not f.exists():
                try:
                    f.write_bytes(gzip.compress(gh(f"repos/{repo}/actions/jobs/{j['id']}/logs"), 9, mtime=0))
                except RuntimeError as e:
                    print(f"::warning::{e}")
                    failed |= not re.search(r"HTTP (404|410)", str(e))   # a cancelled job may have no log
                    continue
            logs[j["name"]] = gzip.decompress(f.read_bytes()).decode("utf-8", "replace")
        if failed:
            unread.append(rid)
            continue
        rows[rid] = describe(run, jobs, logs, prs.get(rid))
    for rid, r in rows.items():
        r["note"] = notes.get(rid, "")
    res = sorted(rows.values(), key=lambda r: r["started_at"])
    with p.open("w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=FIELDS, extrasaction="ignore")
        w.writeheader()
        w.writerows(res)
    if res:
        (out / "UPDATE_RUNS.md").write_text(markdown(res))
    return res, unread


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True, type=Path)
    ap.add_argument("--repo", default=os.environ.get("GITHUB_REPOSITORY", "pikulsomesh/open-weight-model-atlas"))
    ap.add_argument("--notes", type=Path, default=ROOT / "data" / "live" / "run_notes.json")
    a = ap.parse_args(argv)
    a.out.mkdir(parents=True, exist_ok=True)
    notes = json.loads(a.notes.read_text()) if a.notes.exists() else {}
    rows, unread = collect(a.repo, a.out, notes)
    print(f"run_history: {len(rows)} runs; {dict(Counter(r['outcome'] for r in rows))}")
    if unread:
        print(f"::error::Logs of {len(unread)} runs could not be read: {', '.join(unread)}")
    return 1 if unread else 0


if __name__ == "__main__":
    sys.exit(main())
