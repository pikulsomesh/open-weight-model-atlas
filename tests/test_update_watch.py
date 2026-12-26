"""Unit tests for tools/update_watch.py (run gate, alerts, watchdog) and tools/live_not_added.py."""
import sys
from datetime import datetime, timezone
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))

import live_not_added  # noqa: E402
import update_watch as uw  # noqa: E402

TUE = datetime(2026, 12, 22, 12, 0, tzinfo=timezone.utc)
SAT = datetime(2026, 12, 26, 12, 0, tzinfo=timezone.utc)


def run(i, name, status="completed", conclusion="success", at="2026-12-26T06:00:00Z"):
    return {"id": i, "display_title": name, "status": status, "created_at": at,
            "conclusion": conclusion if status == "completed" else None}


def test_workflow_matches_the_constants():
    wf = (Path(__file__).resolve().parents[1] / ".github/workflows/monthly-refresh.yml").read_text()
    assert f'cron: "{uw.FULL_MINUTE} {uw.FULL_HOUR} * * 6"' in wf and uw.FULL_WEEKDAY == 5
    assert "run-name: monthly-refresh $" in wf and "'(full)' || '(live)'" in wf
    assert all(f'B="{p}' in wf for p in uw.PR_PREFIXES)


def test_gate_live():
    pr = {"number": 7, "head": {"ref": "data-refresh/2026-12-26-1"}, "created_at": "2026-12-21T06:00:00Z"}
    assert uw.gate_live([run(1, uw.LIVE_NAME, "in_progress")], [], "1", False, TUE) is None
    for st in ("queued", "in_progress", "pending"):
        assert "full rebuild" in uw.gate_live([run(2, uw.FULL_NAME, st)], [], "1", True, TUE)
    assert "#7" in uw.gate_live([run(2, uw.FULL_NAME)], [pr], "1", False, TUE)
    assert uw.gate_live([], [pr], "1", True, TUE) is None
    assert uw.gate_live([], [{"number": 8, "head": {"ref": "claude/x"}}], "1", False, TUE) is None


def test_no_daily_run_right_before_the_weekly_rebuild():
    at = lambda *a: datetime(2026, 12, *a, tzinfo=timezone.utc)  # noqa: E731
    gate = lambda now, runs=(), forced=False: uw.gate_live(list(runs), [], "1", forced, now)  # noqa: E731
    assert gate(at(25, 6, 41)) is None
    assert "weekly rebuild is due" in gate(at(25, 18, 41))
    assert gate(at(25, 18, 41), forced=True) is None
    assert "weekly rebuild is due" in gate(at(26, 9, 0))          # GitHub is late: keep waiting for it
    assert gate(at(26, 18, 41), [run(2, uw.FULL_NAME)]) is None   # it ran at 06:00
    assert gate(at(26, 18, 41)) is None                           # it never came: carry on


def test_last_full_slot():
    f = lambda *a: uw.last_full_slot(datetime(*a, tzinfo=timezone.utc)).strftime("%m-%d %H:%M")  # noqa: E731
    assert f(2026, 12, 26, 5, 16) == "12-19 05:17"
    assert f(2026, 12, 26, 5, 17) == "12-26 05:17"
    assert f(2027, 1, 1, 23, 0) == "12-26 05:17"


def test_full_already_ran():
    now = SAT
    assert uw.full_already_ran([run(1, uw.FULL_NAME, "in_progress")], "2", now)["id"] == 1
    assert uw.full_already_ran([run(1, uw.FULL_NAME)], "1", now) is None
    assert uw.full_already_ran([run(1, uw.FULL_NAME, conclusion="failure")], "2", now) is None
    assert uw.full_already_ran([run(1, uw.FULL_NAME, at="2026-12-25T06:00:00Z")], "2", now) is None


def test_a_run_that_published_counts_although_one_job_was_cancelled():
    # run 51942312593 (2026-12-26): one speed job hit its time limit, the data still reached main
    runs = [run(12, uw.FULL_NAME, conclusion="cancelled"), run(1, uw.LIVE_NAME)]
    log = "Build a -> b ([workflow run](https://github.com/o/r/actions/runs/12))."
    assert uw.watchdog(uw.published(runs, ["/actions/runs/123"]), None, SAT)["dispatch"] == "full"
    done = uw.published(runs, [log])
    assert uw.watchdog(done, None, SAT)["dispatch"] is None
    assert uw.full_already_ran(done, "2", SAT)["id"] == 12
    assert uw.published([run(12, uw.FULL_NAME, "in_progress")], [log])[0]["conclusion"] is None


def test_watchdog():
    live = run(1, uw.LIVE_NAME)
    assert uw.watchdog([live], "2026-12-25", SAT) == {"dispatch": "full", "stale": None}
    assert uw.watchdog([live, run(2, uw.FULL_NAME, conclusion="cancelled")], None, SAT)["dispatch"] == "full"
    # a failed rebuild is reported by its own alert, not restarted every few hours
    assert uw.watchdog([live, run(2, uw.FULL_NAME, conclusion="failure")], None, SAT)["dispatch"] is None
    assert uw.watchdog([live], None, SAT.replace(hour=8))["dispatch"] is None
    wed = datetime(2026, 12, 30, 12, 0, tzinfo=timezone.utc)
    assert uw.watchdog([live], None, wed)["dispatch"] == "live"
    assert uw.watchdog([live, run(2, uw.FULL_NAME, "in_progress")], None, wed)["dispatch"] is None
    assert uw.watchdog([], "2026-12-27", wed)["stale"] is None
    assert "4 days" in uw.watchdog([], "2026-12-26", wed)["stale"]


@pytest.mark.parametrize("results,landed,want", [
    ({"gate": "success", "catalog": "success", "publish": "success"}, "merged", None),
    ({"gate": "success", "catalog": "success", "publish": "skipped"}, "nochange", None),
    ({"gate": "success", "catalog": "skipped", "publish": "skipped"}, "", None),
    ({"gate": "success", "catalog": "success", "publish": "success"}, "superseded", None),
    ({"gate": "success", "catalog": "failure", "publish": "skipped"}, "", "catalog job"),
    ({"gate": "success", "catalog": "success", "publish": "success"}, "review", "review"),
    ({"gate": "success", "catalog": "success", "publish": "success"}, "unmerged", "could not be merged"),
    ({"gate": "success", "catalog": "success", "publish": "success"}, "", "without saying"),
])
def test_problem(results, landed, want):
    got = uw.problem("live", results, landed)
    assert got is None if want is None else want in got


def test_report_opens_once_and_closes(monkeypatch):
    monkeypatch.setenv("GITHUB_REPOSITORY", "o/r")
    issues, calls = [], []

    def fake(path, method="GET", body=None):
        calls.append((method, path))
        if path.startswith("issues?"):
            return [i for i in issues if i["state"] == "open"]
        if method == "GET":
            return []
        if (method, path) == ("POST", "issues"):
            issues.append({"number": 1, "state": "open", **body})
            return issues[-1]
        if method == "PATCH":
            issues[0].update(body)
        return {}

    monkeypatch.setattr(uw, "gh", fake)
    uw.report("live", "It broke.", "u")
    assert issues[0]["assignees"] == ["o"]
    calls.clear()
    uw.report("live", "It broke.", "u2")
    assert not [c for c in calls if c[0] != "GET"]
    uw.report("live", "Something else.", "u3")
    assert ("POST", "issues/1/comments") in calls
    uw.report("live", None, "u4")
    assert issues[0]["state"] == "closed"


def test_not_added_ledger():
    led = {"a/in": {"first_tried": "2026-12-01", "last_tried": "2026-12-01", "tries": 1, "reason": "x"},
           "a/again": {"first_tried": "2026-12-01", "last_tried": "2026-12-01", "tries": 1, "reason": "x"}}
    got = live_not_added.update(led, ["a/again", "a/gone", "a/ok"], {"a/in", "a/ok"}, {"a/again"},
                                {"a/again": "unknown size"}, "2026-12-22")
    assert set(got) == {"a/again", "a/gone"}
    assert got["a/again"] == {"first_tried": "2026-12-01", "last_tried": "2026-12-22", "tries": 2, "reason": "unknown size",
                              "had_override": False}
    assert "no details" in got["a/gone"]["reason"]


def test_a_held_pr_pauses_daily_runs_for_two_days_only():
    pr = {"number": 7, "head": {"ref": "data-live/2026-12-20-1"}, "created_at": "2026-12-20T12:01:00Z"}
    assert "#7" in uw.gate_live([], [pr], "1", False, TUE)
    assert uw.gate_live([], [pr | {"created_at": "2026-12-20T11:59:00Z"}], "1", False, TUE) is None


def test_outdated_prs_are_only_automated_ones_of_other_runs():
    pr = lambda n, ref, who="github-actions[bot]": {"number": n, "head": {"ref": ref}, "user": {"login": who}}  # noqa: E731
    prs = [pr(1, "data-live/2026-12-20-11"), pr(2, "data-refresh/2026-12-26-12"), pr(3, "data-live/2026-12-28-13"),
           pr(4, "claude/x"), pr(5, "data-refresh/2026-12-22-9", "someone")]
    assert uw.outdated(prs, "13") == [1, 2]


def test_token_problem():
    f = lambda status, exp=None: uw.token_problem("T", status, exp, TUE)  # noqa: E731
    assert f(200) is None and f(0) is None and f(200, "2027-06-01 00:00:00 UTC") is None
    assert "no longer accepted" in f(401)
    assert "expires on 2027-01-03" in f(200, "2027-01-03 00:00:00 UTC")


def test_review_alert_names_the_reason():
    why = uw.problem("full", {"publish": "success"}, "review", "text.chat loses 40 of 300 scores")
    assert "text.chat loses 40" in why and "2 days" in why


def test_a_run_queued_with_an_old_workflow_stops(monkeypatch, tmp_path, capsys):
    sha = {"old": "1", "main": "2"}
    def gh(path, *_):
        if path.startswith("contents/"):
            return {"sha": sha[path.rsplit("=", 1)[1]]}
        return {"workflow_runs": []} if path.startswith("actions/") else []
    monkeypatch.setattr(uw, "gh", gh)
    monkeypatch.setattr(uw, "full_is_due", lambda *_: False)
    monkeypatch.setenv("GITHUB_SHA", "old")
    monkeypatch.setenv("GITHUB_OUTPUT", str(tmp_path / "out"))
    assert uw.main(["gate", "--mode", "live"]) == 0
    assert (tmp_path / "out").read_text() == "go=false\n" and "workflow changed" in capsys.readouterr().out
    sha["old"] = "2"
    uw.main(["gate", "--mode", "live"])
    assert (tmp_path / "out").read_text().endswith("go=true\n")
