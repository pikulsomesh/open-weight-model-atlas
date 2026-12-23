"""Unit tests for tools/freeze_snapshot.py: which rebuild becomes the snapshot, and what the entry says."""
import pytest
import yaml

from tools import freeze_snapshot as fs
from tools.freeze_snapshot import due, entry, manifest, unpackaged


def b(commit, mode, date):
    return {"commit": commit, "mode": mode, "date": date, "run_id": 7}


BUILDS = [b("a", "full", "2026-12-26"), b("b", "live", "2027-01-01"), b("c", "full", "2027-01-02"),
          b("d", "full", "2027-01-09"), b("e", "full", "2027-02-13")]


def test_first_full_rebuild_of_each_month_once():
    assert due(BUILDS[:2], set()) is None                   # December was frozen by hand; a daily update is no snapshot
    assert due(BUILDS, set()) == {"snapshot": "2027-01", "commit": "c", "run": "7", "date": "2027-01-02"}
    assert due(BUILDS, {"2027-01"})["commit"] == "e"         # also when the first one of the month came late
    assert due(BUILDS, {"2027-01", "2027-02"}) is None


def test_entry_is_what_build_release_reads():
    e = yaml.safe_load(entry("2027-01", "ab", "c0ffee1", "123", "2027-01-02"))["2027-01"]
    assert e["file"] == "snapshots/2027-01/atlas-2027-01.json.gz" and e["build_run"] == "123"
    assert {"sha256", "frozen", "documents", "raw_manifest", "build_commit", "build_date", "raw_artifact"} <= set(e)


def test_incomplete_raw_inputs_stop_it(tmp_path):
    (tmp_path / "models.parquet").write_bytes(b"x")
    with pytest.raises(SystemExit, match="variants.parquet"):
        manifest(tmp_path)


def test_snapshots_without_a_package():
    specs = ["2026-12.2", "2027-01", "2027-02"]
    assert unpackaged(specs, {"atlas-2027-01"}) == ["2027-02"]
    assert unpackaged(specs, {"atlas-2027-01", "atlas-2027-02"}) == []


@pytest.mark.parametrize("prs,same,want", [([], True, "merged"), ([{"head": {"sha": "head"}}], True, "head"),
                                           ([{"head": {"sha": "head"}}], False, None)])
def test_code_comes_from_the_rebuild_itself(monkeypatch, prs, same, want):
    monkeypatch.setenv("GITHUB_REPOSITORY", "o/r")
    monkeypatch.setattr(fs, "gh", lambda path: prs)
    monkeypatch.setattr(fs, "git", lambda *a: b"")
    monkeypatch.setattr(fs, "atlas_at", lambda c: b"x" if same else c.encode())
    if want:
        assert fs.built_commit("merged", "2027-01-02", "7") == want
    else:
        with pytest.raises(SystemExit):
            fs.built_commit("merged", "2027-01-02", "7")
