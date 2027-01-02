"""Release package: nothing withheld may leak, a cited snapshot never changes, the DOI lands everywhere."""
import copy
import gzip
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path

import pandas as pd
import pytest
import yaml

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from tools import build_release, zenodo_draft  # noqa: E402
from tools.redistribution import blank_report, leaks, load_sources, redact  # noqa: E402

SOURCES = {"sources": [
    {"id": "open", "name": "Open board", "url": "https://o", "redistributable": True},
    {"id": "unsure", "name": "Unsure board", "url": "https://u", "redistributable": None},
    {"id": "closed", "name": "Closed board", "url": "https://c", "redistributable": False}]}


def rec(rid, scores, norm, quant="none"):
    names = {"S1": "Open board", "S2": "Unsure board", "S3": "Closed board"}
    return {"id": rid, "model_id": rid.split("::")[0], "quant_method": quant,
            "sources": [{"id": k, "title": v, "url": f"https://{v[0]}"} for k, v in names.items()],
            "raw_scores": {m: {"value": v, "source": s} for m, (v, s) in scores.items()},
            "norm_score": {t: {"value": 50.0, "value_commercial": 60.0, "components": dict.fromkeys(ms, 50.0)}
                           for t, ms in norm.items()}}


@pytest.fixture
def atlas():
    return {
        "records": [
            rec("a/ok::bf16", {"good": (0.5, "S1")}, {"t1": ["good"]}),
            rec("a/mix::bf16", {"good": (0.6, "S1"), "bad": (0.7, "S2")}, {"t1": ["good", "bad"], "t2": ["good"]}),
            rec("a/mix::q4", {}, {"t1": ["bad"], "t2": ["good"]}, "gguf"),       # inherits its original's scores
            rec("a/card::bf16", {"card": (0.9, "S3")}, {"t1": ["card"]}),
            rec("a/lost::bf16", {}, {"t1": ["nowhere"]})],                         # source cannot be traced
        "cells": [{"model_id": m, "sub_area": t, "compute_tier": "pc", "best_variant_id": b, "norm_score": 50.0,
                   "norm_score_commercial": 60.0, "alternatives": []}
                  for m, t, b in [("a/ok", "t1", "a/ok::bf16"), ("a/mix", "t1", "a/mix::q4"), ("a/mix", "t2", "a/mix::q4")]],
        "references": [{"sub_area": "t1", "metric": m, "frontier": "overall", "model_id": i, "value": 1.0}
                       for m, i in [("good", "a/mix"), ("bad", "a/mix")]]}


def test_redact_blanks_everything_behind_an_uncleared_source(atlas):
    before = copy.deepcopy(atlas)
    assert leaks(atlas, SOURCES)
    pub = redact(atlas, SOURCES)
    assert atlas == before and leaks(pub, SOURCES) == []
    r = {x["id"]: x for x in pub["records"]}
    assert r["a/ok::bf16"] == atlas["records"][0]
    mix = r["a/mix::bf16"]
    assert mix["raw_scores"]["good"]["value"] == 0.6
    assert mix["raw_scores"]["bad"]["value"] is None
    assert mix["raw_scores"]["bad"]["withheld"] == {"source": "Unsure board", "url": "https://U"}
    assert mix["norm_score"]["t1"]["value"] is None and mix["norm_score"]["t1"]["withheld"] == ["bad"]
    assert mix["norm_score"]["t2"]["value"] == 50.0
    assert r["a/mix::q4"]["norm_score"]["t1"]["value_commercial"] is None
    assert r["a/card::bf16"]["raw_scores"]["card"]["value"] is None
    assert r["a/lost::bf16"]["norm_score"]["t1"]["value"] is None
    assert [c["norm_score"] for c in pub["cells"]] == [50.0, None, 50.0]
    assert [x["value"] for x in pub["references"]] == [1.0, None]


@pytest.mark.parametrize("spoil", [
    lambda p: p["records"][1]["raw_scores"]["bad"].update(value=0.7),
    lambda p: p["records"][2]["norm_score"]["t1"].update(value=1.0),
    lambda p: p["records"][1]["norm_score"]["t1"]["components"].update(bad=1.0),
    lambda p: p["cells"][1].update(norm_score=1.0),
    lambda p: p["references"][1].update(value=1.0)])
def test_leaks_finds_each_kind(atlas, spoil):
    pub = redact(atlas, SOURCES)
    spoil(pub)
    assert len(leaks(pub, SOURCES)) == 1


def raw_folder(tmp_path, **extra):
    raw = tmp_path / "raw"
    raw.mkdir()
    pd.DataFrame({"model_id": ["a/x"], "license": ["mit"], "model_index": ["[secret card score]"], **extra}).to_parquet(raw / "models.parquet")
    pd.DataFrame({"model_id": ["a/x"], "bytes": [1]}).to_parquet(raw / "variants.parquet")
    pd.DataFrame({"source": ["open", "unsure", "closed"], "value": [1.0, 2.0, 3.0]}).to_parquet(raw / "benchmarks.parquet")
    man = tmp_path / "manifest.tsv"
    man.write_text("path\tbytes\tsha256\n" + "".join(
        f"{p.name}\t0\t{hashlib.sha256(p.read_bytes()).hexdigest()}\n" for p in raw.iterdir()))
    return raw, man


def test_public_raw_keeps_only_cleared_rows_and_columns(tmp_path):
    raw, man = raw_folder(tmp_path)
    files, report = build_release.public_raw(raw, SOURCES, man)
    (tmp_path / "b.parquet").write_bytes(files["raw/benchmarks.parquet"])
    (tmp_path / "m.parquet").write_bytes(files["raw/models.parquet"])
    assert pd.read_parquet(tmp_path / "b.parquet")["source"].tolist() == ["open"]
    assert "model_index" not in pd.read_parquet(tmp_path / "m.parquet").columns
    assert [r["shared_rows"] for r in report] == [1, 1, 1]
    (raw / "variants.parquet").write_bytes(b"changed")
    with pytest.raises(SystemExit, match="not the archived input"):
        build_release.public_raw(raw, SOURCES, man)


def test_public_raw_stops_on_a_column_nobody_decided_about(tmp_path):
    raw, man = raw_folder(tmp_path, new_field=["?"])
    with pytest.raises(SystemExit, match="new_field"):
        build_release.public_raw(raw, SOURCES, man)


def test_archives_are_reproducible(tmp_path):
    for n in ("a", "b"):
        build_release.tar_gz(tmp_path / n, {"x/y": b"1", "z": b"2"}, 1_700_000_000)
    assert (tmp_path / "a").read_bytes() == (tmp_path / "b").read_bytes()


@pytest.mark.parametrize("snap,spec", yaml.safe_load((ROOT / "release" / "snapshots.yaml").read_text()).items())
def test_cited_snapshot_is_unchanged(snap, spec):
    path = ROOT / spec["file"]
    assert build_release.sha256(path) == spec["sha256"]
    assert spec["sha256"] in (path.parent / f"{path.name}.sha256").read_text()
    # the frozen Croissant record of the snapshot names the same bytes
    if not (path.parent / "croissant.json").exists():
        return
    dist = json.loads((path.parent / "croissant.json").read_text())["distribution"]
    for f in dist:
        name = f["contentUrl"].rsplit("/", 1)[1]
        local = path if name == path.name else ROOT / spec["frozen"] / name
        assert build_release.sha256(local) == f["sha256"], name


def test_set_doi_reaches_every_citation_and_the_checksums(tmp_path):
    stats = {"release_date": "2027-01-05", "build_date": "2026-12-11", "raw_note": "", "restore_note": "", "extra_rows": "", "full_sha256": "x",
             **dict.fromkeys(["variants", "models", "edge_models", "reference_models", "cells", "references",
                              "scores_shared", "scores_withheld", "norm_shared", "norm_withheld", "refs_withheld"], 1234)}
    (tmp_path / "croissant-s.json").write_text("{}")
    (tmp_path / "release_stats.json").write_text(json.dumps(stats))
    build_release.build_metadata(tmp_path, "s", stats, None)
    assert "DOI not assigned" in (tmp_path / "README.md").read_text()
    doi = "10.5281/zenodo.123"
    subprocess.run([sys.executable, "tools/build_release.py", "--snapshot", "s", "--out", str(tmp_path), "--set-doi", doi],
                   cwd=ROOT, check=True, capture_output=True)
    for f in ("README.md", "CITATION.cff", "croissant-s.json"):
        text = (tmp_path / f).read_text()
        assert doi in text and "not assigned" not in text and "{{" not in text
    assert yaml.safe_load((tmp_path / "CITATION.cff").read_text())["doi"] == doi
    for line in (tmp_path / "SHA256SUMS").read_text().splitlines():
        want, name = line.split("  ")
        assert hashlib.sha256((tmp_path / name).read_bytes()).hexdigest() == want


@pytest.mark.parametrize("gz", [False, True])
def test_load_snapshot_writes_back_left_out_cell_fields(tmp_path, gz):
    body = json.dumps({"cells": [{"model_id": "a", "alternatives": ["x"], "speed": 1}, {"model_id": "b"}]}).encode()
    path = tmp_path / ("s.json.gz" if gz else "s.json")
    path.write_bytes(gzip.compress(body, mtime=0) if gz else body)
    a, b = build_release.load_snapshot(path)["cells"]
    assert a.keys() == b.keys() >= {"quant_label", "norm_score", "norm_score_commercial"}
    assert b["alternatives"] == [] and b["speed"] is None and a["speed"] == 1


@pytest.mark.parametrize("snap,spec", yaml.safe_load((ROOT / "release" / "snapshots.yaml").read_text()).items())
def test_package_carries_the_fetch_script_only_when_the_snapshot_has_a_record(snap, spec):
    without = {k: v for k, v in spec.items() if k != "restore"}
    assert list(build_release.current_files(without)) == ["DATA_LICENSE", "tools/check_release_rebuild.py"]
    assert build_release.current_files(spec)["DATA_LICENSE"] == (ROOT / "DATA_LICENSE").read_bytes()
    assert "no script" in build_release.restore_note(snap, without)
    if spec.get("restore"):
        assert {"tools/restore_scores.py", spec["restore"]} <= set(build_release.current_files(spec))
        note = build_release.restore_note(snap, spec)
        assert f"atlas-{snap}.json" in note and "SNAP" not in note


def test_committed_reports_hold_no_score_of_an_uncleared_source():
    rows = pd.DataFrame({"source": ["open", "unsure", "closed"], "scores": ["m=1", "m=2", "m=3"]})
    assert blank_report(rows, SOURCES, ("scores", "absent"))["scores"].tolist() == ["m=1", "", ""]
    clear = {s["id"] for s in load_sources()["sources"] if s.get("redistributable") is True}
    for name, columns in (("unmatched_scored", ["value", "extra"]), ("recall_sweep", ["scores"])):
        d = pd.read_csv(ROOT / "docs" / "reports" / f"{name}.tsv", sep="\t", dtype=str, keep_default_na=False)
        assert (d.loc[~d["source"].isin(clear), columns] == "").all().all(), name


def test_every_model_column_has_a_sharing_decision():
    """A new column in raw/models.parquet stops the package, so decide on it when it is added, not at the release."""
    from pipeline.ingest_hf import detail_row

    class Hub:
        def get_json(self, *_, **__):
            return {"id": "a/b", "siblings": []}

    decided = build_release.RAW_KEEP["models.parquet"] | build_release.RAW_DROP["models.parquet"]
    assert set(detail_row(Hub(), "a/b", [])) <= decided, "add the column to RAW_KEEP or RAW_DROP in tools/build_release.py"


def test_package_has_every_repository_file_the_rebuild_reads():
    """A file missing from the package changes the rebuild without an error, because the pipeline then goes on without it."""
    not_inputs = ("raw", "cache", "docs", "site", "bench/catalog.json")
    rx = re.compile(r'\b(?:ROOT|CURATED\.parent)((?:\s*/\s*"[^"]+")+)')
    todo, code = ["match_models", "classify", "estimate_speed", "normalize", "build"], {}
    while todo:                                    # the build steps and every pipeline module they import
        name = todo.pop()
        if name not in code and (ROOT / "pipeline" / f"{name}.py").exists():
            code[name] = (ROOT / "pipeline" / f"{name}.py").read_text()
            todo += re.findall(r"from pipeline\.(\w+) import", code[name])
            todo += re.findall(r"from pipeline import (\w+)", code[name])
    used = {"/".join(re.findall(r'"([^"]+)"', m)) for text in code.values() for m in rx.findall(text)}
    used = {u for u in used if not u.startswith(not_inputs)}
    assert "data/license_scan/scan.jsonl.gz" in used
    for u in used:
        assert any(u == p or u.startswith(p + "/") for p in build_release.CODE_PATHS), f"add {u} to CODE_PATHS"
        assert not build_release.CODE_EXCLUDE.search(u), u


def test_license_scan_goes_out_without_quoted_texts():
    out = build_release.scan_fields((ROOT / build_release.LICENSE_SCAN).read_bytes())
    rows = [json.loads(x) for x in gzip.decompress(out).splitlines()]
    assert len(rows) > 5000 and set().union(*rows) == {"model_id", "license", "license_name", "base_model"}


def test_packaged_changelog_shows_only_this_versions_counts():
    repo = (ROOT / "snapshots" / "2026-12.2" / "CHANGELOG.md").read_text()
    out = build_release.without_earlier_counts(repo)
    assert "| models | 5,127 |\n" in out and "| records (all files) | 16,691 |\n" in out
    assert "5,225" not in out and "16,965" not in out and "| Before | After | Change |" not in out
    assert out.split("\n## ")[1:] == repo.split("\n## ")[1:]
    spec = yaml.safe_load((ROOT / "release" / "snapshots.yaml").read_text())["2026-12.2"]
    assert spec["counts_of_this_version_only"] is True


class FakeZenodo:
    """Enough of the deposit API to run tools/zenodo_draft.py; any other call fails the test."""

    def __init__(self, records):
        self.records, self.posts, self.files = records, 0, {"old.txt": b"x", "a.txt": b"before"}

    def _answer(self, body):
        return type("R", (), {"json": lambda self: body, "raise_for_status": lambda self: None})()

    def get(self, url, params=None, timeout=None):
        if url.endswith("/files"):
            return self._answer([{"id": n, "filename": n} for n in self.files])
        return self._answer(self.records if params else next(r for r in self.records if url.endswith(f"/{r['id']}")))

    def post(self, url, json, timeout=None):
        assert url == "api"
        self.posts += 1
        self.records.append(deposit(len(self.records) + 1, json["metadata"]["title"]))
        return self._answer(self.records[-1])

    def delete(self, url, timeout=None):
        del self.files[url.rsplit("/", 1)[1]]
        return self._answer(None)

    def put(self, url, data, timeout=None):
        assert url.startswith("bucket/")
        self.files[url.split("/")[1]] = data
        return self._answer({"checksum": "md5:" + hashlib.md5(data).hexdigest()})


def deposit(i, title, submitted=False):
    return {"id": i, "title": title, "submitted": submitted, "links": {"bucket": "bucket"},
            "metadata": {"title": title, "prereserve_doi": {"doi": f"10.5281/zenodo.{i}"}}}


def test_zenodo_draft_is_reused_so_its_doi_stays(tmp_path):
    meta = {"metadata": {"title": "Atlas s"}}
    z = FakeZenodo([deposit(1, "Another paper", submitted=True)])
    first = zenodo_draft.open_draft(z, "api", meta)
    again = zenodo_draft.open_draft(z, "api", meta)
    assert z.posts == 1 and first["metadata"]["prereserve_doi"] == again["metadata"]["prereserve_doi"]
    (tmp_path / "a.txt").write_bytes(b"after")
    zenodo_draft.fill_draft(z, "api", again, tmp_path)
    assert z.files == {"a.txt": b"after"}


@pytest.mark.parametrize("records", [[deposit(1, "Atlas s", submitted=True)], [deposit(1, "Atlas s"), deposit(2, "Atlas s")]])
def test_zenodo_draft_stops_when_published_or_unclear(records):
    with pytest.raises(SystemExit):
        zenodo_draft.open_draft(FakeZenodo(records), "api", {"metadata": {"title": "Atlas s"}})


@pytest.mark.parametrize("snap,spec", yaml.safe_load((ROOT / "release" / "snapshots.yaml").read_text()).items())
def test_extra_tables_name_only_models_of_the_snapshot(snap, spec):
    known = {r["model_id"] for r in build_release.load_snapshot(ROOT / spec["file"])["records"]}
    for name, about in (spec.get("extras") or {}).items():
        table = pd.read_csv((ROOT / spec["file"]).parent / name)
        assert table["model_id"].is_unique and set(table["model_id"]) <= known, name
        assert "\n" not in about, "the description is one row of a table in the README"


def test_reserved_doi_names_the_only_draft_to_fill():
    meta = {"metadata": {"title": "Atlas s"}}
    z = FakeZenodo([deposit(7, "Atlas s"), deposit(8, "Atlas s", submitted=True), deposit(9, "Another paper")])
    assert zenodo_draft.open_draft(z, "api", meta, "10.5281/zenodo.7")["id"] == 7
    for doi in ("10.5281/zenodo.8", "10.5281/zenodo.9", "10.9999/zenodo.7"):
        with pytest.raises(SystemExit):
            zenodo_draft.open_draft(z, "api", meta, doi)
    assert z.posts == 0


@pytest.mark.parametrize("status,want", [(200, 0), (403, 1)])
def test_zenodo_token_check_reads_only_and_prints_no_titles(status, want, capsys):
    class Session:
        def get(self, url, params=None, timeout=None):
            body = [deposit(7, "Secret title")] if params else {**deposit(7, "Secret title"), "message": "Permission denied."}
            return type("R", (), {"status_code": 200 if params else status, "json": lambda self: body, "text": ""})()

    assert zenodo_draft.check_access(Session(), "api", "10.5281/zenodo.7") == want
    out = capsys.readouterr().out
    assert "Secret title" not in out and ("Permission denied." in out) == (status == 403)


def test_citation_file_gives_the_doi_of_its_version():
    cff = yaml.safe_load((ROOT / "CITATION.cff").read_text())
    assert cff["doi"] == yaml.safe_load((ROOT / "release" / "snapshots.yaml").read_text())[cff["version"]]["doi"]
