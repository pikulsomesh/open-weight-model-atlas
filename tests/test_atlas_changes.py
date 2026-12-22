"""Unit tests for the What's new ledger (tools/atlas_changes.py)."""
import json
import sys
import xml.etree.ElementTree as ET
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import atlas_changes as ac  # noqa: E402

META = {"areas": [{"sub_areas": [{"id": "text.chat", "name": "Chat"},
                                 {"id": "text.summarization", "name": "Summarization", "proxy_of": "text.chat"}]}],
        "tiers": [{"id": "cpu", "name": "CPU"}, {"id": "gpu", "name": "GPU"}]}


def atlas(built, scores, tiers=None, large=()):
    """scores: model -> score (None = unscored) or (score, speed); every model fits both devices, in both tasks."""
    recs, cells = [], []
    for m, s in scores.items():
        s, speed = s if isinstance(s, tuple) else (s, None)
        recs.append({"model_id": m, "quant_method": "none", "role": "reference" if m in large else "edge", "sub_area": "text.chat",
                     "params_total": 1e9, "release_date": "2026-12-01", "license_tier": (tiers or {}).get(m, "A"), "license_id": "x"})
        if m not in large:
            cells += [{"model_id": m, "sub_area": t, "compute_tier": d, "feasibility": "fits", "best_variant_id": m,
                       "norm_score": s, "evidence_level": "PUBLISHED", "speed": speed and {"value": speed}}
                      for t in ("text.chat", "text.summarization") for d in ("cpu", "gpu")]
    return {"generated_at": built, "records": recs, "cells": cells, "references": []}


def ledger(tmp_path, *builds):
    for kind, a in builds:
        ac.record(ac.extract(a), kind, ledger=tmp_path)
    return ac.load_entries(tmp_path)


def test_picks_follow_score_then_speed_and_skip_unscored():
    s = ac.extract(atlas("2026-12-01T00:00:00Z", {"o/a": (50, 1), "o/b": (50, 9), "o/c": None, "o/d": 40}))
    assert [p[0] for p in s["picks"]["text.chat"]["cpu"]] == ["o/b", "o/a", "o/d"]


def test_week_is_net_and_groups_devices_and_proxy_tasks(tmp_path):
    es = ledger(tmp_path,
                ("fix", atlas("2026-12-14T01:00:00Z", {"o/a": 50, "o/gone": 10})),
                ("live", atlas("2026-12-15T01:00:00Z", {"o/a": 50, "o/gone": 10, "o/tmp": 5})),
                ("full", atlas("2026-12-16T01:00:00Z", {"o/a": 50, "o/new": 70}, {"o/a": "D"})))
    (w,) = ac.weeks(es, {"text.summarization": "text.chat"})
    assert [m["id"] for m in w["added"]] == ["o/new"] and w["added"][0]["top"] == 1
    assert [m["id"] for m in w["removed"]] == ["o/gone"]  # o/tmp came and went inside the week
    (p,) = w["picks"]
    assert (p["now"][0], p["before"][0], p["why"], p["devices"], p["also"]) == \
        ("o/new", "o/a", "new", ["cpu", "gpu"], ["text.summarization"])
    assert w["picks_commercial"] == []  # same model as the overall pick, so not repeated
    assert w["licenses"][0]["before"] == ["A", "x"] and w["licenses"][0]["after"] == ["D", "x"]


def test_pick_that_moves_back_is_not_listed(tmp_path):
    es = ledger(tmp_path, ("fix", atlas("2026-12-14T01:00:00Z", {"o/a": 50, "o/b": 40})),
                ("fix", atlas("2026-12-15T01:00:00Z", {"o/a": 30, "o/b": 40})),
                ("fix", atlas("2026-12-16T01:00:00Z", {"o/a": 50, "o/b": 40})))
    assert ac.weeks(es)[0]["picks"] == []


def test_record_is_idempotent_and_unrecorded_build_shows_as_pending(tmp_path):
    a, b = atlas("2026-12-14T01:00:00Z", {"o/a": 50}), atlas("2026-12-15T01:00:00Z", {"o/a": 50, "o/b": 60})
    ledger(tmp_path, ("fix", a), ("live", a))
    assert ac.load_entries(tmp_path) == []
    data, feed = ac.render(b, META, datetime(2026, 12, 16, tzinfo=timezone.utc), tmp_path)
    assert data["weeks"][0]["added"][0]["id"] == "o/b" and feed is None and not data["feed"]
    assert ac.load_entries(tmp_path) == []  # render never writes the ledger
    assert json.loads((tmp_path / "state.json").read_text())["generated_at"] == a["generated_at"]


def test_feed_waits_for_the_week_to_close(tmp_path):
    ledger(tmp_path, ("fix", atlas("2026-12-14T01:00:00Z", {"o/a": 50})),
           ("live", atlas("2026-12-20T23:00:00Z", {"o/a": 50, "o/b&c": 60})))
    cur = atlas("2026-12-20T23:00:00Z", {"o/a": 50, "o/b&c": 60})
    items = lambda now: ET.fromstring(ac.render(cur, META, now, tmp_path, "https://x.example/")[1]).findall("channel/item")  # noqa: E731
    assert items(datetime(2026, 12, 21, 23, tzinfo=timezone.utc)) == []
    (it,) = items(datetime(2026, 12, 22, 1, tzinfo=timezone.utc))
    assert it.findtext("guid") == "atlas-week-2026-12-14"
    assert it.findtext("link") == "https://x.example/whats-new.html#week-2026-12-14"


def test_plain_names_are_read_from_the_site():
    names = ac.plain_names()
    assert names["tasks"]["text.chat"] and names["devices"]["cpu_4c_16g"]
