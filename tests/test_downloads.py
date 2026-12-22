"""Data page files (tools/build_downloads.py): shape, withheld scores, checksums."""
import csv
import hashlib
import io
import json
import sys
import zipfile
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from tools import build_downloads as bd  # noqa: E402

META = {"tiers": [{"id": "cpu_4c_16g", "name": "4-core CPU, 16 GB RAM"}],
        "areas": [{"name": "Text", "sub_areas": [{"id": "text.chat", "name": "Chat", "definition": "Talk.", "metrics": [{"id": "open_m"}, {"id": "closed_m"}]}]}]}
CONFIG = {"sources": [
    {"name": "Open board", "url": "https://open.example", "redistributable": True, "terms": "CC0"},
    {"name": "Closed board", "url": "https://closed.example", "redistributable": None}]}
SECRET = 0.98765


def rec(model, metric, value, title, quant=None):
    score = {"value": value, "unit": "fraction", "higher_is_better": True, "evidence_level": "PUBLISHED", "settings": "s, with comma", "as_of": None, "source": "S2"}
    return {
        "id": f"{model}::{quant or 'bf16'}", "model_id": model, "variant_repo_id": f"q/{model.split('/')[1]}" if quant else model, "variant_file": None,
        "role": "edge", "sub_area": "text.chat", "secondary_sub_areas": [], "family": "f", "base_model": None, "release_date": "2026-01-01",
        "params_total": 1e9, "params_active": 1e9, "context_length": 4096, "license_id": "MIT", "license_tier": "A", "license_decision": "rule",
        "license_conditions": ["a", "b"], "license_use_cases": {"saas": "allowed"}, "gated_access": False, "last_checked": "2026-12-01",
        "format": "gguf", "quant_method": "gguf" if quant else "none", "quant_type": quant, "bits_per_weight": 4.5, "disk_gb": 1.0, "min_mem_gb": 1.5,
        "quality_retained_pct": None, "compute_fit": {"cpu_4c_16g": "fits"}, "evidence": {"params_total": "PUBLISHED"},
        "speed": {"cpu_4c_16g": {"value": 9.0, "metric": "gen_tok_s", "evidence_level": "PREDICTED"}},
        "raw_scores": {} if quant else {metric: score},
        "norm_score": {"text.chat": {"value": 76.54, "value_commercial": 76.54, "evidence_level": "PUBLISHED", "coverage": 0.5, "components": {metric: 76.54}}},
        "sources": [{"id": "S1", "title": "Hub", "url": "https://hub.example"}] + ([] if quant else [{"id": "S2", "title": title, "url": "https://src.example/x"}])}


@pytest.fixture
def out(tmp_path):
    ref = {"sub_area": "text.chat", "frontier": "overall", "reference_scope": "open_sota", "as_of": None}
    atlas = {"atlas_version": "2026-12", "generated_at": "2026-12-21T19:00:00Z", "cells": [],
             "records": [rec("a/open", "open_m", 0.5, "Open board"), rec("a/closed", "closed_m", SECRET, "Closed board"),
                         rec("a/closed", "closed_m", SECRET, "Closed board", "Q4_K_M")],
             "references": [{**ref, "metric": "open_m", "model_id": "a/open", "value": 0.5}, {**ref, "metric": "closed_m", "model_id": "a/closed", "value": SECRET}]}
    bd.build(atlas, META, CONFIG, tmp_path)
    return tmp_path


def table(out, name):
    return list(csv.DictReader((out / f"{name}.csv").open(newline="")))


def test_withheld_scores_never_leave(out):
    for p in out.iterdir():
        blob = p.read_bytes()
        if p.suffix == ".zip":
            z = zipfile.ZipFile(io.BytesIO(blob))
            blob = b"".join(z.read(n) for n in z.namelist())
        assert str(SECRET).encode() not in blob, p.name
    scores = {r["file_id"]: r for r in table(out, "task_scores")}
    assert scores["a/open::bf16"]["score"] == "76.54" and scores["a/open::bf16"]["withheld"] == "false"
    for fid in ("a/closed::bf16", "a/closed::Q4_K_M"):      # the quantized row inherits the original's source
        assert scores[fid]["score"] == scores[fid]["score_vs_commercial"] == ""
        assert (scores[fid]["withheld"], scores[fid]["source_name"]) == ("true", "Closed board")
    assert [(r["score"], r["withheld"]) for r in table(out, "best_models")] == [("0.5", "false"), ("", "true")]


def test_dictionary_matches_files(out):
    pkg = json.loads((out / "datapackage.json").read_text())
    for r in pkg["resources"]:
        rows = table(out, r["path"][:-4])
        fields = [f["name"] for f in r["schema"]["fields"]]
        assert all(f["description"] for f in r["schema"]["fields"])
        assert len(rows) == r["rows"] and (not rows or list(rows[0]) == fields)
        assert r["hash"] == "sha256:" + hashlib.sha256((out / r["path"]).read_bytes()).hexdigest()
        twin = json.loads((out / r["json"]["path"]).read_text())
        assert len(twin) == len(rows) and (not twin or list(twin[0]) == fields)
        keys = [tuple(x[k] for k in r["schema"]["primaryKey"]) for x in rows]
        assert len(keys) == len(set(keys)), r["name"]
    for line in (out / "SHA256SUMS").read_text().splitlines():
        digest, name = line.split("  ")
        assert digest == hashlib.sha256((out / name).read_bytes()).hexdigest()


def test_versions_and_lists(out):
    assert [r["version"] for r in table(out, "files")] == ["original", "original", "quantized_file"]
    m = {r["model_id"]: r for r in table(out, "models")}
    assert m["a/closed"]["quantized_files"] == "1" and m["a/open"]["license_conditions"] == "a;b" and m["a/open"]["parameters"] == "1000000000"


def test_a_cell_score_is_withheld_with_the_file_it_belongs_to():
    """score_variant_id names the scored file when the cell recommends another one (pipeline/build.py, pick_file)."""
    from tools import redistribution as rd
    q4 = rec("a/closed", "closed_m", SECRET, "Closed board", "Q4_K_M")
    q4["norm_score"] = {}                                # the recommended file has no score of its own
    cell = {"model_id": "a/closed", "sub_area": "text.chat", "compute_tier": "cpu_4c_16g", "best_variant_id": q4["id"],
            "score_variant_id": "a/closed::bf16", "norm_score": 76.54, "norm_score_commercial": 76.54, "alternatives": []}
    atlas = {"records": [rec("a/closed", "closed_m", SECRET, "Closed board"), q4], "cells": [cell], "references": []}
    public = rd.redact(atlas, CONFIG)
    assert public["cells"][0]["norm_score"] is None and public["cells"][0]["withheld"] is True
    assert rd.leaks(public, CONFIG) == []
    opened = {"records": [rec("a/open", "open_m", 0.5, "Open board"), {**q4, "id": "a/open::Q4_K_M", "model_id": "a/open"}], "references": [],
              "cells": [{**cell, "model_id": "a/open", "best_variant_id": "a/open::Q4_K_M", "score_variant_id": "a/open::bf16"}]}
    public = rd.redact(opened, CONFIG)
    assert public["cells"][0]["norm_score"] == 76.54 and rd.leaks(public, CONFIG) == []
