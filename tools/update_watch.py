"""Keeps the daily live update and the weekly full rebuild from racing, and says so when one needs help.

    python tools/update_watch.py gate --mode live|full        # may this run start now?
    python tools/update_watch.py alert --mode live|full ...   # open, update or close the alert issue
    python tools/update_watch.py watchdog                     # restart missed runs, report stale data

gate      live: stops while a full rebuild is running (its snapshot replaces the one a live run
          starts from) and, for scheduled runs, while a data PR waits for review (HOLD_DAYS at
          most, so that updates go on when nobody is there to review) or the weekly
          rebuild is due within QUIET_H hours (the rebuild picks up the same models). Also stops a
          run that waited in the queue while the workflow file changed on main: its old steps would
          run main's new scripts. The next run starts with both up to date.
          full: waits until live runs that already started have finished, so the rebuild starts
          from a main that holds every model they added.
alert     one open issue per kind of update, assigned to the repository owner (GitHub emails the
          assignee). It is commented on when the reason changes and closed by the next good run.
          Once data has landed, older automated data PRs are closed: they no longer apply.
watchdog  GitHub can drop or delay scheduled runs. Starts the weekly rebuild if Saturday's run is
          missing, starts a live run if none ran for LIVE_GAP_H hours, and raises an alert if no
          update reached main for STALE_DAYS days or an access token fails or is about to expire.

Uses GH_TOKEN and GITHUB_REPOSITORY (set by Actions) through the gh CLI. Tests: tests/test_update_watch.py.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import subprocess
import sys
import time
import urllib.error
import urllib.request
from datetime import datetime, timedelta, timezone
from pathlib import Path

WORKFLOW = "monthly-refresh.yml"
FULL_NAME, LIVE_NAME = "monthly-refresh (full)", "monthly-refresh (live)"   # run-name in the workflow
PR_PREFIXES = ("data-live/", "data-refresh/")
TITLES = {"live": "Daily atlas update needs attention", "full": "Weekly atlas rebuild needs attention",
          "stale": "Atlas data is not being updated", "token": "An access token of the atlas needs renewal",
          "snapshot": "Monthly atlas snapshot needs attention"}
FULL_WEEKDAY, FULL_HOUR, FULL_MINUTE = 5, 5, 17   # Saturday 05:17 UTC, as in the workflow
FULL_GRACE_H = 5       # GitHub started some scheduled runs up to 9 h late; a second full run is harmless
QUIET_H = 16           # no scheduled live run this long before the rebuild: with a runner backlog one took over 5 h
FULL_WAIT_MIN = 330    # how long the rebuild waits for a live run; the job itself may take 6 h
LIVE_GAP_H = 30
STALE_DAYS = 3
HOLD_DAYS = 2          # how long a data PR that waits for review keeps the daily runs paused
TOKEN_DAYS = 14        # warn this long before a token expires


# ---------------------------------------------------------------- decisions (pure)
def ts(s: str) -> datetime:
    return datetime.fromisoformat(s.replace("Z", "+00:00"))


def published(runs: list[dict], changelogs: list[str]) -> list[dict]:
    """The runs, with every run whose changelog is on main counted as a success. GitHub calls a whole run
    "cancelled" when one measurement job hits its time limit, although the run then publishes its data."""
    ids = {i for text in changelogs for i in re.findall(r"/actions/runs/(\d+)", text)}
    return [{**r, "conclusion": "success"} if r["status"] == "completed" and str(r["id"]) in ids else r for r in runs]


def active(runs: list[dict], name: str, me: str) -> list[dict]:
    return [r for r in runs if r["status"] != "completed" and r["display_title"] == name and str(r["id"]) != me]


def full_is_due(runs: list[dict], now: datetime) -> bool:
    """True from QUIET_H hours before the weekly slot until the rebuild has started (or is clearly not coming)."""
    if last_full_slot(now + timedelta(hours=QUIET_H)) > now:
        return True
    slot = last_full_slot(now)
    started = any(r["display_title"] == FULL_NAME and ts(r["created_at"]) >= slot for r in runs)
    return not started and now - slot <= timedelta(hours=FULL_GRACE_H + 7)


def gate_live(runs: list[dict], prs: list[dict], me: str, forced: bool, now: datetime) -> str | None:
    """Reason a live run must not start now, or None."""
    full = active(runs, FULL_NAME, me)
    if full:
        return f"a full rebuild is running (run {full[0]['id']})"
    waiting = [p["number"] for p in prs if p["head"]["ref"].startswith(PR_PREFIXES)
               and now - ts(p["created_at"]) < timedelta(days=HOLD_DAYS)]
    if waiting and not forced:
        return "data PR(s) " + ", ".join(f"#{n}" for n in waiting) + " wait for review; merge or close them to resume"
    if not forced and full_is_due(runs, now):
        return "the weekly rebuild is due and will pick up the same models"
    return None


def last_full_slot(now: datetime) -> datetime:
    slot = now.replace(hour=FULL_HOUR, minute=FULL_MINUTE, second=0, microsecond=0)
    slot -= timedelta(days=(now.weekday() - FULL_WEEKDAY) % 7)
    return slot if slot <= now else slot - timedelta(days=7)


def full_already_ran(runs: list[dict], me: str, now: datetime) -> dict | None:
    """This week's full rebuild, if another run is doing or did it (the watchdog starts one when
    GitHub is late, and the late scheduled run may still arrive)."""
    return next((r for r in runs if r["display_title"] == FULL_NAME and str(r["id"]) != me
                 and ts(r["created_at"]) >= last_full_slot(now)
                 and r.get("conclusion") in (None, "success")), None)


def watchdog(runs: list[dict], source_date: str | None, now: datetime) -> dict:
    """{'dispatch': 'full' | 'live' | None, 'stale': reason or None}"""
    out: dict = {"dispatch": None, "stale": None}
    slot = last_full_slot(now)
    # cancelled runs that published nothing do not count; failed ones do (the run's own alert reports them)
    good = [r for r in runs if r.get("conclusion") != "cancelled"]
    fulls = [r for r in good if r["display_title"] == FULL_NAME and ts(r["created_at"]) >= slot]
    lives = [r for r in good if r["display_title"] == LIVE_NAME]
    late = now - slot
    if not fulls and timedelta(hours=FULL_GRACE_H) <= late <= timedelta(days=2):
        out["dispatch"] = "full"
    elif not active(runs, FULL_NAME, "") and not any(
            ts(r["created_at"]) >= now - timedelta(hours=LIVE_GAP_H) for r in lives):
        out["dispatch"] = "live"
    if source_date:
        age = (now.date() - datetime.fromisoformat(source_date).date()).days
        if age > STALE_DAYS:
            out["stale"] = f"No update has reached main for {age} days (last one: {source_date})."
    return out


def outdated(prs: list[dict], run_id: str) -> list[int]:
    """Automated data PRs left over from other runs, now that this run's data is on main."""
    return [p["number"] for p in prs if p["head"]["ref"].startswith(PR_PREFIXES)
            and p["user"]["login"] == "github-actions[bot]" and not p["head"]["ref"].endswith(f"-{run_id}")]


def token_problem(name: str, status: int, expires: str | None, now: datetime) -> str | None:
    """status = HTTP answer to a call with the token; expires = GitHub's 'YYYY-MM-DD HH:MM:SS UTC' header."""
    if status == 401:   # 403 can also be a rate limit
        return f"{name} is no longer accepted."
    if expires and datetime.fromisoformat(expires[:10]).date() - now.date() <= timedelta(days=TOKEN_DAYS):
        return f"{name} expires on {expires[:10]}."
    return None


def problem(mode: str, results: dict, landed: str, why: str = "") -> str | None:
    """Why this run needs a person, or None. results = job name -> GitHub result."""
    for job in ("gate", "catalog", "publish"):
        if results.get(job) in ("failure", "cancelled"):
            return f"The {job} job ended with: {results[job]}."
    if landed == "review":
        return ("The new data waits as a pull request for review" + (f": {why}" if why else "") + ". Merge it within "
                f"{HOLD_DAYS} days to publish it. After that the daily updates go on without it, and the next run "
                "tries again.")
    if landed == "unmerged":
        return "The new data passed its checks but its pull request could not be merged."
    if results.get("publish") == "success" and not landed:
        return "The run finished without saying whether its data reached main."
    return None


# ---------------------------------------------------------------- GitHub
def gh(path: str, method: str = "GET", body: dict | None = None):
    cmd = ["gh", "api", "-X", method, f"repos/{os.environ['GITHUB_REPOSITORY']}/{path}"]
    p = subprocess.run(cmd + (["--input", "-"] if body is not None else []),
                       input=json.dumps(body) if body is not None else None, capture_output=True, text=True)
    if p.returncode:
        raise RuntimeError(f"gh api {method} {path}: {p.stderr.strip()[:300]}")
    return json.loads(p.stdout) if p.stdout.strip() else None


def main_runs() -> list[dict]:
    logs = [p.read_text() for d in ("docs/changelog", "docs/changelog/live") for p in sorted(Path(d).glob("20*.md"))[-8:]]
    return published(gh(f"actions/workflows/{WORKFLOW}/runs?branch=main&per_page=60")["workflow_runs"], logs)


def output(**kv) -> None:
    if os.environ.get("GITHUB_OUTPUT"):
        with open(os.environ["GITHUB_OUTPUT"], "a") as fh:
            fh.writelines(f"{k}={v}\n" for k, v in kv.items())


def report(kind: str, reason: str | None, run_url: str) -> None:
    """Open or update the alert issue of this kind, or close it when reason is None."""
    issues = [i for i in gh("issues?state=open&creator=github-actions%5Bbot%5D&per_page=100")
              if i["title"] == TITLES[kind] and "pull_request" not in i]
    if reason is None:
        for i in issues:
            gh(f"issues/{i['number']}/comments", "POST", {"body": f"Resolved by [this run]({run_url})."})
            gh(f"issues/{i['number']}", "PATCH", {"state": "closed"})
        return
    text = f"{reason}\n\n[Workflow run]({run_url}). How updates work: docs/live_updates.md.\n"
    if not issues:
        owner = os.environ["GITHUB_REPOSITORY"].split("/")[0]
        i = gh("issues", "POST", {"title": TITLES[kind], "body": text, "assignees": [owner]})
        print(f"opened issue #{i['number']}")
        return
    n = issues[0]["number"]
    seen = [issues[0].get("body") or ""] + [c["body"] for c in gh(f"issues/{n}/comments?per_page=100")]
    if not seen[-1].startswith(reason):    # same problem again: one notification is enough
        gh(f"issues/{n}/comments", "POST", {"body": text})


def workflow_changed() -> bool:
    """True if this run was queued with another version of the workflow file than the one on main now."""
    path = f".github/workflows/{WORKFLOW}"
    mine, main = (gh(f"contents/{path}?ref={ref}")["sha"] for ref in (os.environ["GITHUB_SHA"], "main"))
    return mine != main


def cmd_gate(a) -> int:
    me = os.environ.get("GITHUB_RUN_ID", "")
    if a.mode == "live":
        why = gate_live(main_runs(), gh("pulls?state=open&base=main&per_page=100"), me, a.forced,
                        datetime.now(timezone.utc))
        if not why and workflow_changed():
            why = "the update workflow changed while this run was queued; the next run uses the new version"
        output(go="false" if why else "true")
        if why:
            print(f"::{'error' if a.forced else 'warning'}::Live update not started: {why}")
        return 1 if why and a.forced else 0
    if a.scheduled:
        other = full_already_ran(main_runs(), me, datetime.now(timezone.utc))
        if other:
            output(go="false")
            print(f"::notice::This week's full rebuild is run {other['id']}; nothing to do")
            return 0
    deadline = time.monotonic() + 60 * a.wait_min
    while True:
        busy = active(main_runs(), LIVE_NAME, me)
        if not busy:
            output(go="true")
            return 0
        if time.monotonic() > deadline:
            print(f"::error::Live run {busy[0]['id']} still active after {a.wait_min} min; rebuild not started")
            return 1
        print(f"waiting for live run(s) {', '.join(str(r['id']) for r in busy)}", flush=True)
        time.sleep(60)


def cmd_alert(a) -> int:
    results = {k: v for k, _, v in (x.partition("=") for x in a.results.split(","))}
    why = problem(a.mode, results, a.landed, a.why)
    print(why or "nothing to report")
    # a live run that was held back or found nothing says nothing about an earlier problem
    if why or a.landed in ("merged", "nochange"):
        report(a.mode, why, a.run_url)
    if a.landed == "merged":
        for n in outdated(gh("pulls?state=open&base=main&per_page=100"), a.run_url.rstrip("/").rsplit("/", 1)[-1]):
            gh(f"issues/{n}/comments", "POST", {"body": f"Closed: newer data reached main in [this run]({a.run_url}), "
                                                "so this update no longer applies. Later runs pick up its changes."})
            gh(f"pulls/{n}", "PATCH", {"state": "closed"})
    return 0


def token_answer(url: str, token: str) -> tuple[int, str | None]:
    req = urllib.request.Request(url, headers={"Authorization": f"Bearer {token}", "User-Agent": "atlas-watchdog"})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            return r.status, r.headers.get("github-authentication-token-expiration")
    except urllib.error.HTTPError as e:
        return e.code, None
    except OSError:      # the service is down: says nothing about the token
        return 0, None


def cmd_watchdog(a) -> int:
    src = Path("data/live/raw_source.json")
    date = json.loads(src.read_text()).get("date") if src.exists() else None
    res = watchdog(main_runs(), date, datetime.now(timezone.utc))
    print(res)
    if res["dispatch"]:
        gh(f"actions/workflows/{WORKFLOW}/dispatches", "POST", {"ref": "main", "inputs": {"mode": res["dispatch"]}})
        print(f"::warning::Started the missed {res['dispatch']} run")
    report("stale", res["stale"], a.run_url)
    now = datetime.now(timezone.utc)
    bad = [token_problem(name, *token_answer(url, os.environ[name]), now) for name, url in (
        ("HF_TOKEN", "https://huggingface.co/api/whoami-v2"),
        ("TRAFFIC_TOKEN", f"https://api.github.com/repos/{os.environ['GITHUB_REPOSITORY']}/traffic/views"),
    ) if os.environ.get(name)]
    text = " ".join(filter(None, bad))
    print("tokens:", text or "ok")
    report("token", f"{text} Replace it under Settings > Secrets and variables > Actions." if text else None, a.run_url)
    return 0


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    g = sub.add_parser("gate")
    g.add_argument("--mode", choices=["live", "full"], required=True)
    g.add_argument("--forced", action="store_true", help="a person asked for this live run (force_ids)")
    g.add_argument("--scheduled", action="store_true", help="started by the schedule, not by a person")
    g.add_argument("--wait-min", type=int, default=FULL_WAIT_MIN)
    al = sub.add_parser("alert")
    al.add_argument("--mode", choices=["live", "full"], required=True)
    al.add_argument("--results", required=True, help="gate=success,catalog=failure,...")
    al.add_argument("--landed", default="", help="merged | review | unmerged | nochange | superseded")
    al.add_argument("--why", default="", help="what holds a weekly rebuild (tools/weekly_losses.py)")
    al.add_argument("--run-url", required=True)
    r = sub.add_parser("report", help="open, update or (empty reason) close an alert for another workflow")
    r.add_argument("--kind", choices=sorted(TITLES), required=True)
    r.add_argument("--reason", default="")
    r.add_argument("--run-url", required=True)
    w = sub.add_parser("watchdog")
    w.add_argument("--run-url", required=True)
    a = ap.parse_args(argv)
    if a.cmd == "report":
        report(a.kind, a.reason or None, a.run_url)
        return 0
    return {"gate": cmd_gate, "alert": cmd_alert, "watchdog": cmd_watchdog}[a.cmd](a)


if __name__ == "__main__":
    sys.exit(main())
