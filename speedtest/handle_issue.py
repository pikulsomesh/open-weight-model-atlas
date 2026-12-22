"""Run by .github/workflows/speed-report.yml when a speed report arrives.

  python -m speedtest.handle_issue check    read the event, write result/ (verdict.json, comment.md)
  python -m speedtest.handle_issue add      store the accepted report from result/verdict.json

Modes, from the repository variable SPEED_REPORTS:
  review (default, also for any unknown value)  every valid report waits for the label `speed-approved`
  auto    reports with nothing odd are added at once; odd ones wait
  off     the workflow does not run

The issue text comes from the event file, so nobody can swap it between the check and the save. A held
report gets a check code, and approval counts only for the report with that code: an edit made while a
maintainer was looking does not slip through.
"""
from __future__ import annotations

import datetime as dt
import hashlib
import json
import os
import re
import sys
import urllib.request
from pathlib import Path

from speedtest import reports
from speedtest.check_report import SCHEMA, check, errors

RESULT = Path("result")
BOT = "github-actions[bot]"
MAX_REPLIES = 5     # automatic comments on one issue, so that repeated edits cannot flood it
MAX_PER_DAY = 40    # reports answered in 24 hours, from everyone together
FOOTER = "\n\n<sub>Automatic check. How it works: speedtest/README.md in this repository.</sub>\n"


def api(path: str):
    req = urllib.request.Request("https://api.github.com/" + path, headers={
        "Authorization": "Bearer " + os.environ["GH_TOKEN"], "Accept": "application/vnd.github+json"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def code_of(report: dict) -> str:
    return hashlib.sha256(json.dumps(report, sort_keys=True).encode()).hexdigest()[:16]


def decide(verdict: str, reasons: list[str], report: dict | None, mode: str, approving: bool,
           bot_comments: list[str], today_count: int) -> tuple[str, list[str]]:
    """Turn the check's verdict into what happens: accept, hold, reject, or ignore (say and do nothing)."""
    if approving:  # someone with triage rights put the label on
        codes = [m.group(1) for c in bot_comments if (m := re.search(r"Check code: ([0-9a-f]{16})", c))]
        if verdict != "reject" and codes and codes[-1] == code_of(report):
            return "accept", []
        return (verdict, reasons) if verdict == "reject" else (
            "hold", reasons + ["The report changed after it was checked. Please look again."])
    if len(bot_comments) >= MAX_REPLIES or today_count >= MAX_PER_DAY:
        return "ignore", []
    if verdict == "accept" and mode != "auto":
        return "hold", ["Nothing looks wrong. Every report is looked at by a person for now."]
    return verdict, reasons


def comment(verdict: str, reasons: list[str], code: str = "") -> str:
    items = "".join(f"\n- {x}" for x in reasons)
    if verdict == "accept":
        text = ("Thank you. The report passed the checks and is now part of the atlas's user-reported speeds. "
                "The site shows it in a few minutes. To have it removed later, open a removal request.")
    elif verdict == "hold":
        text = "Thank you. The report is readable, but a maintainer needs to look at it before it is shown:" + items + f"\n\nCheck code: {code}"
    else:
        text = ("This report could not be added:" + items +
                "\n\nYou can edit the report above and it will be checked again.")
    return text + FOOTER


def do_check() -> int:
    event = json.loads(Path(os.environ["GITHUB_EVENT_PATH"]).read_text())
    issue, repo = event["issue"], os.environ["GITHUB_REPOSITORY"]
    login = issue["user"]["login"]
    if not re.fullmatch(r"[A-Za-z0-9-]+(\[bot\])?", login):
        raise SystemExit("unexpected account name")
    now = dt.datetime.now(dt.timezone.utc)
    when = lambda s: dt.datetime.fromisoformat(s.replace("Z", "+00:00"))  # noqa: E731
    age = (now - when(api(f"users/{login}")["created_at"])).days
    mine = [i for i in api(f"repos/{repo}/issues?state=all&per_page=100&creator={login}")
            if i["number"] != issue["number"] and SCHEMA in (i.get("body") or "")]
    recent = sum((now - when(i["created_at"])).days < 7 for i in mine)
    n = issue["number"]
    said = [c["body"] for c in api(f"repos/{repo}/issues/{n}/comments?per_page=100") if c["user"]["login"] == BOT]
    since = (now - dt.timedelta(days=1)).strftime("%Y-%m-%dT%H:%M:%SZ")
    today_count = sum(1 for i in api(f"repos/{repo}/issues?state=all&per_page=100&sort=created&since={since}")
                      if i["number"] != n and SCHEMA in (i.get("body") or "") and (now - when(i["created_at"])).days < 1)
    verdict, reasons, report = check(issue.get("body") or "", [o for o in reports.load() if o["issue"] != issue["number"]],
                                     account_days=age, recent=recent)
    approving = event.get("action") == "labeled" and event["label"]["name"] == "speed-approved"
    verdict, reasons = decide(verdict, reasons, report, os.environ.get("MODE", ""), approving, said, today_count)
    RESULT.mkdir(exist_ok=True)
    (RESULT / "verdict.json").write_text(json.dumps({
        "verdict": verdict, "issue": issue["number"], "report": report if verdict == "accept" else None,
        "replaces": [i["number"] for i in mine]}))
    (RESULT / "comment.md").write_text(comment(verdict, reasons, code_of(report) if report else ""))
    with open(os.environ["GITHUB_OUTPUT"], "a") as f:
        f.write(f"verdict={verdict}\n")
    print(verdict, reasons)
    return 0


def do_add() -> int:
    v = json.loads((RESULT / "verdict.json").read_text())
    # Checked again here: this job can write to the repository, so it trusts nothing handed to it.
    if v["verdict"] != "accept" or errors(v["report"], dt.datetime.now(dt.timezone.utc).date()):
        raise SystemExit("not an accepted report")
    kept = reports.add(v["report"], int(v["issue"]), replaces=tuple(v["replaces"]))
    print(f"{len(kept)} report(s) stored")
    return 0


if __name__ == "__main__":
    raise SystemExit({"check": do_check, "add": do_add}[sys.argv[1]]())
