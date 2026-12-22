"""Run by .github/workflows/speed-report.yml when a speed report arrives.

  python -m speedtest.handle_issue check    read the event, write result/ (verdict.json, comment.md)
  python -m speedtest.handle_issue add      store the accepted report from result/verdict.json

The issue text comes from the event file, so nobody can swap it between the check and the save.
"""
from __future__ import annotations

import datetime as dt
import json
import os
import re
import sys
import urllib.request
from pathlib import Path

from speedtest import reports
from speedtest.check_report import SCHEMA, check

RESULT = Path("result")
FOOTER = "\n\n<sub>Automatic check. How it works: speedtest/README.md in this repository.</sub>\n"


def api(path: str):
    req = urllib.request.Request("https://api.github.com/" + path, headers={
        "Authorization": "Bearer " + os.environ["GH_TOKEN"], "Accept": "application/vnd.github+json"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def comment(verdict: str, reasons: list[str]) -> str:
    items = "".join(f"\n- {x}" for x in reasons)
    if verdict == "accept":
        text = ("Thank you. The report passed the checks and is now part of the atlas's user-reported speeds. "
                "The site shows it in a few minutes. To have it removed later, open a removal request.")
    elif verdict == "hold":
        text = "Thank you. The report is readable, but a maintainer needs to look at it before it is shown:" + items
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
    verdict, reasons, report = check(issue.get("body") or "", [o for o in reports.load() if o["issue"] != issue["number"]],
                                     account_days=age, recent=recent)
    # Only people with triage rights can add a label. Approval lifts a hold, never a rejection.
    if verdict == "hold" and event.get("action") == "labeled" and event["label"]["name"] == "speed-approved":
        verdict, reasons = "accept", []
    RESULT.mkdir(exist_ok=True)
    (RESULT / "verdict.json").write_text(json.dumps({
        "verdict": verdict, "issue": issue["number"], "report": report if verdict == "accept" else None,
        "replaces": [i["number"] for i in mine]}))
    (RESULT / "comment.md").write_text(comment(verdict, reasons))
    with open(os.environ["GITHUB_OUTPUT"], "a") as f:
        f.write(f"verdict={verdict}\n")
    print(verdict, reasons)
    return 0


def do_add() -> int:
    v = json.loads((RESULT / "verdict.json").read_text())
    kept = reports.add(v["report"], int(v["issue"]), replaces=tuple(v["replaces"]))
    print(f"{len(kept)} report(s) stored")
    return 0


if __name__ == "__main__":
    raise SystemExit({"check": do_check, "add": do_add}[sys.argv[1]]())
