"""Fetching the scores that the release leaves out: the snapshot comes back byte for byte, and the published record of
where to fetch them gives no score away."""
import json
import re
import sys
from pathlib import Path

import pytest
import yaml

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from tools import build_release, restore_scores as rs  # noqa: E402
from tools.redistribution import load_sources, redact  # noqa: E402

SPECS = {k: v for k, v in yaml.safe_load((ROOT / "release" / "snapshots.yaml").read_text()).items() if v.get("restore")}


@pytest.fixture(scope="module", params=SPECS)
def snapshot(request):
    spec = SPECS[request.param]
    full = build_release.load_snapshot(ROOT / spec["file"])
    return spec, full, json.loads((ROOT / spec["restore"]).read_text())


def test_filling_in_the_scores_restores_the_exact_snapshot(snapshot):
    spec, full, pins = snapshot
    public = redact(full, load_sources())
    need = rs.needed(public)
    values = {(r["model_id"], m): sc["value"] for r in full["records"] for m, sc in r["raw_scores"].items()
              if (r["model_id"], m) in need}
    assert values and all(v is not None for v in values.values())
    want = rs.dump(full)
    assert rs.sha(want) == pins["restored_sha256"]
    assert rs.dump(public) != want
    tax = yaml.safe_load((ROOT / spec["frozen"] / "taxonomy.yaml").read_text())
    assert rs.dump(rs.fill(public, values, tax)) == want
    # the record names a row for every left-out score, and its checksums are those of the snapshot's scores
    rows = {(model, metric): s["name"] for s in pins["sources"].values() for model, metric, _ in s["rows"]}
    assert rows == {k: e["source"] for k, e in need.items()}
    for s in pins["sources"].values():
        if "digest" in s:
            assert rs.digest({k: v for k, v in values.items() if need[k]["source"] == s["name"]}) == s["digest"]


def test_the_record_gives_no_score_away(snapshot):
    pins = snapshot[2]
    assert pins["complete"] is True
    for sid, s in pins["sources"].items():
        assert set(s) <= {"name", "scores", "rows", "digest", "url", "save_as", "also", "sha256", "revisions"}, sid
        assert all(len(row) == 3 and all(isinstance(x, str) for x in row) for row in s["rows"])
        assert s["scores"] == len(s["rows"])
        assert ("digest" in s) == (len(s["rows"]) >= rs.MIN_DIGEST), sid
        # without a checksum over the scores, the file must be a fixed version with its own checksum
        assert "digest" in s or (s["sha256"] and re.search(r"/[0-9a-f]{40}/|web\.archive\.org/web/\d{14}", s["url"])), sid


ROWS = [{"source_model": "A", "metric": "m", "value": v, "settings": s, "higher_is_better": True}
        for v, s in [(0.9, "other"), (0.5, "used"), (0.6, "used")]]


def test_pick_takes_the_recorded_row_and_settings():
    need = {("x/a", "m"): {"source": "S", "settings": "used"}}
    assert rs.pick(ROWS, [["x/a", "m", "A"]], need) == {("x/a", "m"): 0.6}
    need["x/a", "m"]["settings"] = "gone"
    assert rs.pick(ROWS, [["x/a", "m", "A"]], need) == {("x/a", "m"): 0.9}
    assert rs.pick(ROWS, [["x/a", "m", "renamed"]], need) == {}


def test_check_reports_missing_changed_and_replaced():
    need, web = {("x/a", "m"): {}}, rs.Web({})
    good = {("x/a", "m"): 0.6}
    large = {"digest": rs.digest(good)}
    assert rs.check(large, web, good, need) == ""
    assert "missing" in rs.check(large, web, {}, need)
    assert "changed" in rs.check(large, web, {("x/a", "m"): 0.61}, need)
    web.seen = "aa"
    assert rs.check({"sha256": "aa"}, web, good, need) == ""
    assert "not the pinned one" in rs.check({"sha256": "bb"}, web, good, need)


def test_saved_files_are_used_and_kept(tmp_path):
    (tmp_path / "in").mkdir()
    (tmp_path / "in" / "f.json").write_text('{"a": 1}')
    web = rs.Web({"url": "https://invalid.invalid/f", "save_as": "f.json"}, tmp_path / "in", tmp_path / "out")
    assert web.get_json("ignored") == {"a": 1} and web.seen == rs.sha(b'{"a": 1}')
    assert (tmp_path / "out" / "f.json").read_text() == '{"a": 1}'


def test_model_index_is_read_from_the_card_header():
    assert rs.model_index(b"---\nmodel-index:\n- name: x\n---\n# Card") == [{"name": "x"}]
    assert rs.model_index(b"# No header") is None and rs.model_index(None) is None


def test_every_source_without_clear_terms_has_an_address():
    left_out = {s["id"] for s in load_sources()["sources"] if s.get("redistributable") is not True}
    known = set(yaml.safe_load((ROOT / "release" / "restore" / "addresses.yaml").read_text()))
    assert left_out <= known, "say in release/restore/addresses.yaml where these scores can be read again"


def test_only_a_source_that_overwrites_its_file_may_change():
    need = {("a/b", "m"): {}, ("a/c", "m"): {}}
    live, fixed = {"url": "https://x.hf.space/config", "digest": "0"}, {"url": f"https://raw/{'a' * 40}/x.json", "digest": "0"}
    web = rs.Web(live)
    for got in ({("a/b", "m"): 1.0, ("a/c", "m"): 2.0}, {("a/b", "m"): 1.0}):      # another value; a row that is gone
        why = rs.check(live, web, got, need)
        assert rs.expected(live, why) and not rs.expected(fixed, why)
        assert not rs.expected({"revisions": {}, "digest": "0"}, why)
    assert not rs.expected(live, rs.check(live, web, {}, need))      # a page we can't read any more is a failure
    web.note = "HTTP 404 from https://x.hf.space/config"
    assert not rs.expected(live, rs.check(live, web, {}, need))
