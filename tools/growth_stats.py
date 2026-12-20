#!/usr/bin/env python3
"""Collect the atlas's growth record: catalog counts over time, every live update, and repository
engagement (GitHub traffic, stars, forks, release downloads, and site visits when a GoatCounter
token is set).

GitHub keeps repository traffic (views, clones, referrers, popular paths) for 14 days only, so
.github/workflows/growth-stats.yml runs this daily and commits the result to the `growth-stats`
branch, never to main. Every file is merged by key, so a rerun on the same day replaces that day's
rows and older days survive after GitHub drops them.

Usage (stdlib only):
    python tools/growth_stats.py --main . --out ../stats [--repo owner/name]

Environment:
    GH_TOKEN          token for the GitHub API (the Actions token is enough for everything but traffic)
    TRAFFIC_TOKEN     token with repository Administration: read, needed for the traffic endpoints
    GOATCOUNTER_CODE  GoatCounter site code (default: read from site/counter.js)
    GOATCOUNTER_TOKEN GoatCounter API token (Settings > API, "Read statistics"); site visits are
                      skipped without it

Outputs in --out (all CSV unless noted):
    atlas_builds.csv       one row per main commit that changed docs/reports/coverage.json
    live_updates.csv       one row per automated live-update PR (merged or superseded)
    refresh_runs.csv       every scheduled or dispatched monthly-refresh run on main
    traffic_views.csv      daily repository page views (count, uniques)
    traffic_clones.csv     daily git clones (count, uniques); most are CI checkouts, see SUMMARY.md
    traffic_referrers.csv  14-day top referrers, one block per collection day
    traffic_paths.csv      14-day popular paths, one block per collection day
    repo_daily.csv         stars, forks, watchers, open issues per collection day
    stars.csv              date of every star (no user names)
    releases.csv           download counts of release assets per collection day
    site_visits.csv        daily GoatCounter visits (when a token is set)
    site_referrers.csv     GoatCounter top referrers since launch, per collection day
    SUMMARY.md             the record in prose and tables
"""
from __future__ import annotations

import argparse
import csv
import datetime as dt
import json
import os
import re
import subprocess
import sys
import urllib.error
import urllib.request
from pathlib import Path

API = "https://api.github.com"
COVERAGE = "docs/reports/coverage.json"
LIVE_TITLE = re.compile(r"Live atlas update (\d{4}-\d{2}-\d{2}): (\d+) new model")
EV_KEYS = ["quality_MEASURED", "quality_PUBLISHED", "quality_PREDICTED", "speed_MEASURED",
           "speed_PREDICTED", "retention_MEASURED", "retention_PREDICTED"]


# ---------------------------------------------------------------- helpers
def today() -> str:
    return dt.datetime.now(dt.timezone.utc).date().isoformat()


def gh(path: str, token: str | None, accept: str = "application/vnd.github+json"):
    req = urllib.request.Request(API + path if path.startswith("/") else path)
    req.add_header("Accept", accept)
    req.add_header("X-GitHub-Api-Version", "2022-11-28")
    req.add_header("User-Agent", "atlas-growth-stats")
    if token:
        req.add_header("Authorization", f"Bearer {token}")
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.load(r)


def gh_pages(path: str, token: str | None, key: str | None = None, accept: str = "application/vnd.github+json"):
    out, page = [], 1
    sep = "&" if "?" in path else "?"
    while True:
        data = gh(f"{path}{sep}per_page=100&page={page}", token, accept)
        items = data[key] if key else data
        out.extend(items)
        if len(items) < 100:
            return out
        page += 1


def read_csv(p: Path) -> list[dict]:
    if not p.exists():
        return []
    with p.open(newline="") as f:
        return list(csv.DictReader(f))


def write_csv(p: Path, rows: list[dict], fields: list[str]) -> None:
    with p.open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields, extrasaction="ignore")
        w.writeheader()
        w.writerows(rows)


def merge(p: Path, new: list[dict], key: tuple[str, ...], fields: list[str], replace_where: dict | None = None) -> list[dict]:
    """Upsert rows by key. With replace_where, first drop old rows matching it (a block for one day)."""
    old = read_csv(p)
    if replace_where:
        old = [r for r in old if any(r.get(k) != str(v) for k, v in replace_where.items())]
    rows = {tuple(r.get(k, "") for k in key): r for r in old}
    for r in new:
        rows[tuple(str(r.get(k, "")) for k in key)] = {k: ("" if r.get(k) is None else r.get(k)) for k in fields}
    out = sorted(rows.values(), key=lambda r: tuple(str(r.get(k, "")) for k in key))
    write_csv(p, out, fields)
    return out


def git(main: Path, *args: str) -> str:
    return subprocess.run(["git", "-C", str(main), *args], check=True, capture_output=True, text=True).stdout


# ---------------------------------------------------------------- catalog history (from git)
def atlas_builds(main: Path, ref: str) -> list[dict]:
    log = git(main, "log", "--first-parent", "--reverse", "--format=%H%x09%cI%x09%s", ref, "--", COVERAGE)
    rows = []
    for line in log.splitlines():
        sha, when, subj = line.split("\t", 2)
        try:
            c = json.loads(git(main, "show", f"{sha}:{COVERAGE}"))
        except (subprocess.CalledProcessError, json.JSONDecodeError):
            continue
        ev = c.get("edge_models_by_evidence", {})
        edge, refm, rec = c.get("edge_models", 0), c.get("reference_models", 0), c.get("records", 0)
        m = LIVE_TITLE.search(subj)
        pr = re.search(r"\(#(\d+)\)\s*$", subj)
        kind = "live" if m else ("pipeline" if subj.startswith("data: pipeline build") else "manual")
        rows.append({
            "committed_at": when, "commit": sha[:7], "kind": kind, "pr": pr.group(1) if pr else "",
            "built_at": c.get("generated_at", ""), "records": rec, "models": edge + refm,
            "edge_models": edge, "reference_models": refm, "variant_records": max(rec - edge - refm, 0),
            "tasks_with_edge_models": c.get("edge_sub_areas", ""),
            "tasks_scored": sum(1 for v in c.get("sub_areas", {}).values() if isinstance(v, dict) and v.get("scored")),
            **{k: ev.get(k, "") for k in EV_KEYS},
            "subject": subj[:120],
        })
    return rows


# ---------------------------------------------------------------- live updates (from bot PRs)
def _row(body: str, label: str) -> tuple[str, str]:
    m = re.search(rf"^\|\s*{re.escape(label)}\s*\|\s*(\d+)\s*\|\s*(\d+)\s*\|", body, re.M)
    return (m.group(1), m.group(2)) if m else ("", "")


def live_updates(repo: str, token: str | None) -> list[dict]:
    prs = gh_pages(f"/repos/{repo}/pulls?state=all", token)
    rows = []
    for p in prs:
        if not p["head"]["ref"].startswith("data-live/"):
            continue
        body = p.get("body") or ""
        m = LIVE_TITLE.search(p["title"])
        run = p["head"]["ref"].rsplit("-", 1)[-1]
        added = re.search(r"^(\d+) edge models? added, (\d+) removed", body, re.M)
        state = "merged" if p.get("merged_at") else ("open" if p["state"] == "open" else "closed")
        r = {"pr": p["number"], "run_id": run, "opened_at": p["created_at"], "merged_at": p.get("merged_at") or "",
             "state": state, "admitted_records_title": m.group(2) if m else "",
             "edge_added": added.group(1) if added else "", "edge_removed": added.group(2) if added else ""}
        for label, key in [("records", "records"), ("edge models", "edge"), ("reference models", "reference"),
                           ("edge models with speed MEASURED", "speed_measured"),
                           ("edge models with quality MEASURED", "quality_measured")]:
            r[f"{key}_before"], r[f"{key}_after"] = _row(body, label)
        sp = re.search(r"Speed rows \(MEASURED[^)]*\): (\d+)", body)
        r["speed_rows"] = sp.group(1) if sp else ""
        rows.append(r)
    return sorted(rows, key=lambda r: r["opened_at"])


def refresh_runs(repo: str, token: str | None, live: list[dict]) -> list[dict]:
    runs = gh_pages(f"/repos/{repo}/actions/workflows/monthly-refresh.yml/runs?branch=main", token, key="workflow_runs")
    by_run = {r["run_id"]: r for r in live}
    rows = []
    for r in runs:
        if r["event"] not in ("schedule", "workflow_dispatch"):
            continue
        lu = by_run.get(str(r["id"]), {})
        rows.append({"run_id": r["id"], "started_at": r["created_at"], "event": r["event"],
                     "conclusion": r.get("conclusion") or r["status"], "pr": lu.get("pr", ""),
                     "outcome": ("merged" if lu.get("state") == "merged" else
                                 "superseded" if lu else "no new models" if r.get("conclusion") == "success" else
                                 (r.get("conclusion") or r["status"]))})
    return sorted(rows, key=lambda r: r["started_at"])


# ---------------------------------------------------------------- engagement
def traffic(repo: str, token: str | None, out: Path, day: str) -> str:
    if not token:
        return "skipped: no TRAFFIC_TOKEN"
    try:
        v = gh(f"/repos/{repo}/traffic/views", token)
        c = gh(f"/repos/{repo}/traffic/clones", token)
        refs = gh(f"/repos/{repo}/traffic/popular/referrers", token)
        paths = gh(f"/repos/{repo}/traffic/popular/paths", token)
    except urllib.error.HTTPError as e:
        return f"skipped: traffic API answered {e.code} (token needs Administration: read)"
    f3 = ["date", "count", "uniques"]
    merge(out / "traffic_views.csv", [{"date": x["timestamp"][:10], **x} for x in v["views"]], ("date",), f3)
    merge(out / "traffic_clones.csv", [{"date": x["timestamp"][:10], **x} for x in c["clones"]], ("date",), f3)
    merge(out / "traffic_referrers.csv", [{"collected_on": day, **x} for x in refs], ("collected_on", "referrer"),
          ["collected_on", "referrer", "count", "uniques"], {"collected_on": day})
    merge(out / "traffic_paths.csv", [{"collected_on": day, **x} for x in paths], ("collected_on", "path"),
          ["collected_on", "path", "title", "count", "uniques"], {"collected_on": day})
    return "ok"


def repo_stats(repo: str, token: str | None, out: Path, day: str) -> None:
    r = gh(f"/repos/{repo}", token)
    merge(out / "repo_daily.csv", [{"date": day, "stars": r["stargazers_count"], "forks": r["forks_count"],
                                     "watchers": r["subscribers_count"], "open_issues_and_prs": r["open_issues_count"]}],
          ("date",), ["date", "stars", "forks", "watchers", "open_issues_and_prs"])
    stars = gh_pages(f"/repos/{repo}/stargazers", token, accept="application/vnd.github.star+json")
    write_csv(out / "stars.csv", sorted(({"starred_at": s["starred_at"]} for s in stars), key=lambda s: s["starred_at"]),
              ["starred_at"])
    rel = gh_pages(f"/repos/{repo}/releases", token)
    rows = [{"collected_on": day, "tag": x["tag_name"], "published_at": x.get("published_at") or "",
             "asset": a["name"], "downloads": a["download_count"]} for x in rel for a in x.get("assets", [])]
    merge(out / "releases.csv", rows, ("collected_on", "tag", "asset"),
          ["collected_on", "tag", "published_at", "asset", "downloads"], {"collected_on": day})


def goatcounter(code: str, token: str | None, out: Path, day: str, start: str) -> str:
    if not token:
        return "skipped: no GOATCOUNTER_TOKEN"
    base = f"https://{code}.goatcounter.com/api/v0"

    def get(path):
        req = urllib.request.Request(base + path, headers={"Authorization": f"Bearer {token}",
                                                           "Content-Type": "application/json",
                                                           "User-Agent": "atlas-growth-stats"})
        with urllib.request.urlopen(req, timeout=60) as r:
            return json.load(r)

    end = (dt.date.fromisoformat(day) + dt.timedelta(days=1)).isoformat()
    q = f"start={start}T00:00:00Z&end={end}T00:00:00Z"
    try:
        tot = get(f"/stats/total?{q}")
    except urllib.error.HTTPError as e:
        return f"skipped: GoatCounter /stats/total answered {e.code}: {e.read()[:200]!r}"
    try:
        refs = get(f"/stats/toprefs?{q}&limit=50")
    except urllib.error.HTTPError as e:
        refs = {"stats": []}
        print(f"GoatCounter /stats/toprefs answered {e.code}: {e.read()[:200]!r}", file=sys.stderr)
    days = [{"date": s.get("day", "")[:10], "visits": s.get("daily", 0)} for s in tot.get("stats", [])]
    merge(out / "site_visits.csv", days, ("date",), ["date", "visits"])
    merge(out / "site_referrers.csv",
          [{"collected_on": day, "since": start, "referrer": x.get("name") or "(direct)", "visits": x.get("count", 0)}
           for x in refs.get("stats", [])], ("collected_on", "referrer"),
          ["collected_on", "since", "referrer", "visits"], {"collected_on": day})
    return "ok"


# ---------------------------------------------------------------- summary
def summary(out: Path, builds: list[dict], live: list[dict], runs: list[dict], notes: dict, launch: dict) -> None:
    def n(x):
        try:
            return f"{int(x):,}"
        except (TypeError, ValueError):
            return str(x)

    def at(date: str) -> dict:
        b = [r for r in builds if r["committed_at"][:10] <= date]
        return b[-1] if b else {}

    cur = builds[-1] if builds else {}
    merged = [r for r in live if r["state"] == "merged"]
    lines = ["# Atlas growth record", "",
             f"Generated {dt.datetime.now(dt.timezone.utc).strftime('%Y-%m-%d %H:%M')} UTC by "
             "`tools/growth_stats.py` (workflow `growth-stats`). Counts come from `docs/reports/coverage.json` "
             "at each commit on main; live updates from the automated pull requests.", "",
             "## Catalog at milestones", "",
             "| milestone | date | models | edge | reference | records (incl. quantized variants) | edge with MEASURED speed | edge with MEASURED quality |",
             "|---|---|---:|---:|---:|---:|---:|---:|"]
    for label, date in launch.items():
        b = at(date)
        if b:
            lines.append(f"| {label} | {date} | {n(b['models'])} | {n(b['edge_models'])} | {n(b['reference_models'])} | "
                         f"{n(b['records'])} | {n(b['speed_MEASURED'])} | {n(b['quality_MEASURED'])} |")
    if cur:
        lines.append(f"| now | {cur['committed_at'][:10]} | {n(cur['models'])} | {n(cur['edge_models'])} | "
                     f"{n(cur['reference_models'])} | {n(cur['records'])} | {n(cur['speed_MEASURED'])} | {n(cur['quality_MEASURED'])} |")
    lines += ["", "## Daily live updates", "",
              f"{len(runs)} scheduled or manual refresh runs on main; {len(merged)} merged an update, "
              f"{sum(r['outcome'] == 'superseded' for r in runs)} were superseded by the next run "
              "(it starts from the same base and redoes the same models), "
              f"{sum(r['outcome'] == 'no new models' for r in runs)} found nothing new.", "",
              "| merged (UTC) | PR | records admitted | edge added | edge before → after | reference before → after | speed rows measured |",
              "|---|---:|---:|---:|---|---|---:|"]
    for r in merged:
        lines.append(f"| {r['merged_at'][:16].replace('T', ' ')} | #{r['pr']} | {r['admitted_records_title']} | {r['edge_added']} | "
                     f"{n(r['edge_before'])} → {n(r['edge_after'])} | {n(r['reference_before'])} → {n(r['reference_after'])} | {r['speed_rows'] or 0} |")
    if merged:
        e = sum(int(r["edge_after"] or 0) - int(r["edge_before"] or 0) for r in merged)
        f = sum(int(r["reference_after"] or 0) - int(r["reference_before"] or 0) for r in merged)
        lines += ["", f"Live updates added {e:,} edge and {f:,} reference models in total."]

    def tot(name, col="count"):
        rows = read_csv(out / name)
        return sum(int(r[col] or 0) for r in rows), (rows[0]["date"] if rows else ""), (rows[-1]["date"] if rows else "")

    lines += ["", "## Engagement", ""]
    for name, label in [("traffic_views.csv", "Repository page views"), ("traffic_clones.csv", "Git clones")]:
        if (out / name).exists():
            s, a, b = tot(name)
            lines.append(f"- {label}, {a} to {b}: {s:,} (sum of daily counts).")
    if (out / "site_visits.csv").exists():
        s, a, b = tot("site_visits.csv", "visits")
        lines.append(f"- Site visits (GoatCounter), {a} to {b}: {s:,}.")
    rd = read_csv(out / "repo_daily.csv")
    if rd:
        lines.append(f"- Stars {rd[-1]['stars']}, forks {rd[-1]['forks']}, watchers {rd[-1]['watchers']} on {rd[-1]['date']}.")
    lines += ["", "Clones include the project's own GitHub Actions checkouts (every workflow job clones the "
              "repository), so they measure activity, not people. Views count github.com pages only; "
              "site visits are counted separately by GoatCounter from its start date.", "",
              "Collection status: " + "; ".join(f"{k} {v}" for k, v in notes.items()) + "."]
    (out / "SUMMARY.md").write_text("\n".join(lines) + "\n")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--main", type=Path, default=Path("."), help="git checkout of main with full history")
    ap.add_argument("--ref", default="HEAD")
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--repo", default=os.environ.get("GITHUB_REPOSITORY", ""))
    ap.add_argument("--site-live", default="2026-12-01", help="date the public site went live")
    ap.add_argument("--snapshot", default="2026-12-11", help="date the first monthly snapshot (2026-12) was frozen")
    ap.add_argument("--announced", default="2026-12-14", help="date of the public announcement")
    ap.add_argument("--visits-start", default="2026-12-14", help="first day of site visit counting")
    a = ap.parse_args()
    if not a.repo:
        sys.exit("--repo or GITHUB_REPOSITORY is required")
    a.out.mkdir(parents=True, exist_ok=True)
    tok = os.environ.get("GH_TOKEN") or os.environ.get("GITHUB_TOKEN")
    day = today()
    notes = {}

    builds = atlas_builds(a.main, a.ref)
    fields = list(builds[0].keys()) if builds else ["committed_at"]
    write_csv(a.out / "atlas_builds.csv", builds, fields)
    live = live_updates(a.repo, tok)
    write_csv(a.out / "live_updates.csv", live, list(live[0].keys()) if live else ["pr"])
    runs = refresh_runs(a.repo, tok, live)
    write_csv(a.out / "refresh_runs.csv", runs, ["run_id", "started_at", "event", "conclusion", "pr", "outcome"])
    repo_stats(a.repo, tok, a.out, day)
    notes["traffic"] = traffic(a.repo, os.environ.get("TRAFFIC_TOKEN") or None, a.out, day)
    code = os.environ.get("GOATCOUNTER_CODE")
    if not code:
        js = a.main / "site" / "counter.js"
        m = re.search(r"CODE\s*=\s*'([^']+)'", js.read_text()) if js.exists() else None
        code = m.group(1) if m else ""
    notes["site visits"] = goatcounter(code, os.environ.get("GOATCOUNTER_TOKEN") or None, a.out, day, a.visits_start) if code else "skipped: no site code"
    summary(a.out, builds, live, runs, notes, {"site live": a.site_live, "first monthly snapshot (2026-12)": a.snapshot,
                                              "public announcement": a.announced})
    print(json.dumps(notes))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
