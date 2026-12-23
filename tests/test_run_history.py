"""Unit tests for tools/run_history.py: what is read from a run's log."""
import json
import subprocess

import pytest

from tools import run_history
from tools.run_history import FIELDS, collect, describe, markdown, output_lines

T = "2026-12-20T12:00:00.0000000Z "
WATCH = T + "watch: listed 65679 repos; admitted 25 (+91 deferred); skipped {}"


def run(conclusion="success", title="monthly-refresh (live)"):
    return {"id": 5, "event": "schedule", "display_title": title, "created_at": "2026-12-20T11:00:00Z",
            "updated_at": "2026-12-20T12:00:00Z", "head_sha": "a" * 40, "conclusion": conclusion}


def pr(merged, state="closed", ref="data-live/2026-12-20-5"):
    return {"number": 9, "state": state, "merged_at": "x" if merged else None, "closed_at": "x", "merge_commit_sha": "b" * 40,
            "head": {"ref": ref}}


def test_script_source_is_not_output():
    assert output_lines(T + "\x1b[36;1mecho landed=merged\x1b[0m\n" + T + "LOCAL") == ["LOCAL"]


def test_published_run():
    r = describe(run(), [], {"catalog": WATCH, "publish": T + "- New models: 25 admitted, 10 in the rebuilt atlas"}, pr(True))
    assert (r["outcome"], r["tried"], r["waiting"], r["added"], r["pr"], r["main_commit"]) == (
        "published", "25", "91", "10", 9, "b" * 10)


@pytest.mark.parametrize("conclusion,jobs,log,p,outcome,reason", [
    ("success", [], "- Verdict: NOT LOCAL (needs review)\n- records: a/b::gguf (changed)", pr(False), "not published", "(records)"),
    ("success", [], "##[warning]Could not merge PR #9", pr(False), "not published", "could not merge"),
    ("success", [], "- Verdict: NOT LOCAL (needs review)", pr(False, "open"), "waiting for review", "safety check"),
    ("cancelled", [], "", None, "not published", "cancelled"),
    ("failure", [{"name": "catalog", "conclusion": "failure"}], "", None, "not published", "failed in: catalog"),
    ("success", [], "##[warning]Live update not started: the weekly rebuild is due", None, "not started", "weekly rebuild is due"),
    ("success", [], "##[notice]Another data update reached main during this run. x", None, "not published", "newer data"),
    ("success", [], "", None, "nothing to add", "no new model"),
])
def test_why_data_did_not_reach_main(conclusion, jobs, log, p, outcome, reason):
    text = "\n".join(T + x for x in log.splitlines())
    r = describe(run(conclusion), jobs, {"publish": text}, p)
    assert r["outcome"] == outcome and reason in r["reason"]


def test_weekly_run_and_table():
    r = describe(run(title="monthly-refresh (full)"), [], {}, pr(True, ref="data-refresh/2026-12-26-5"))
    assert r["kind"] == "weekly" and set(r) == set(FIELDS)
    assert "1 published" in markdown([r]) and "| weekly | schedule |" in markdown([r])


def fake_gh(log_error):
    """Stands in for the gh command: one finished run whose only log read ends with log_error (or works)."""
    def call(cmd, capture_output):
        path = cmd[-1]
        if path.endswith("/logs"):
            if log_error and "--allow-escape-sequences" not in cmd:
                return subprocess.CompletedProcess(cmd, 1, b"", log_error)
            return subprocess.CompletedProcess(cmd, 0, (WATCH + "\n").encode(), b"")
        body = ([] if "/pulls" in path else {"jobs": [{"id": 1, "name": "catalog", "conclusion": "success"}]} if "/jobs" in path
                else {"workflow_runs": [run() | {"status": "completed"}]})
        return subprocess.CompletedProcess(cmd, 0, json.dumps(body).encode(), b"")
    return call


def test_log_with_colours_is_read_with_newer_gh(monkeypatch, tmp_path):
    monkeypatch.setattr(run_history.subprocess, "run", fake_gh(b"escape sequences; pass --allow-escape-sequences to output it"))
    rows, unread = collect("o/r", tmp_path, {})
    assert rows[0]["tried"] == "25" and not unread and (tmp_path / "run_logs/5/catalog.log.gz").exists()


def test_unreadable_log_is_reported_and_tried_again(monkeypatch, tmp_path):
    monkeypatch.setattr(run_history.subprocess, "run", fake_gh(b"HTTP 502"))
    assert collect("o/r", tmp_path, {}) == ([], ["5"])
    monkeypatch.setattr(run_history.subprocess, "run", fake_gh(None))
    rows, unread = collect("o/r", tmp_path, {})
    assert len(rows) == 1 and not unread
