"""Unit tests for tools/atlas_counts.py: what is a model, a file, a setting; and the live atlas agrees with the build report."""
import json
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

import atlas_counts as ac  # noqa: E402

from pipeline.atlas_file import present  # noqa: E402

META = {"edge": {"fit_tiers": ["cpu_4c_16g"]}, "tiers": [{"id": "cpu_4c_16g", "name": "PC"}, {"id": "phone_8g", "name": "Phone"}],
        "areas": [{"name": "Text", "sub_areas": [{"id": "text.chat", "name": "Chat", "proxy_of": None}]}]}


def rec(mid, method="none", repo=None, role="edge", **kw):
    return {"model_id": mid, "variant_repo_id": repo or mid, "quant_method": method, "role": role, "license_tier": "A",
            "params_total": 5e8, "release_date": "2026-01-02", "quant_bits": 4.89 if repo else 16, "norm_score": {}, "speed": {}, **kw}


def cell(mid, fit, tier="cpu_4c_16g", score=None):
    return {"model_id": mid, "sub_area": "text.chat", "compute_tier": tier, "feasibility": fit, "norm_score": score}


def atlas():
    pub = {"text.chat": {"value": 50, "evidence_level": "PUBLISHED"}}
    pred = {"text.chat": {"value": 45, "evidence_level": "PREDICTED"}}
    cpu = {"cpu_4c_16g": {"evidence_level": "MEASURED"}}
    return {"atlas_version": "2026-12", "generated_at": "2026-12-21T00:00:00Z", "records": [
        rec("a/one", norm_score=pub, speed=cpu), rec("a/one", "gguf", "q/one-GGUF", norm_score=pred, speed=cpu),
        rec("a/one", "gguf", "q/one-GGUF", norm_score=pred), rec("a/one", "torch_dynamic"),
        rec("b/two", license_tier="E"), rec("b/big", role="reference", params_total=7e10, norm_score=pub)],
        "cells": [cell("a/one", "fits", score=45), cell("a/one", "no", "phone_8g"), cell("b/two", "unknown")]}


def test_models_files_and_settings_are_separate():
    t = ac.compute(atlas(), META)["totals"]
    assert (t["models"], t["small_models"], t["reference_models"]) == (3, 2, 1)
    assert (t["quantized_files"], t["models_with_quantized_files"], t["int8_settings"], t["entries"]) == (2, 1, 1, 6)


def test_a_model_counts_once_and_unknown_memory_is_not_a_fit():
    c = ac.compute(atlas(), META)
    t = c["totals"]
    assert (t["scored"], t["speed_measured"], t["speed_measured_entries"]) == (1, 1, 2)   # reference models never count as scored
    assert (t["fit_pc16"], t["memory_unknown"]) == (1, 1)
    assert [s["models"] for s in c["funnel"]] == [2, 1, 1, 1, 1]
    assert {d["id"]: d["fit"] for d in c["devices"]} == {"cpu_4c_16g": 1}


def test_score_of_the_original_does_not_carry_to_the_version_that_fits():
    a = atlas()
    a["cells"][0]["norm_score"] = None
    c = ac.compute(a, META)
    assert (c["totals"]["scored"], c["totals"]["fit_pc16_scored"], c["totals"]["fit_pc16_full_size_only"]) == (1, 0, 1)
    assert c["funnel"][3]["models"] == 0


def test_two_originals_is_an_error():
    a = atlas()
    a["records"].append(rec("b/two"))
    with pytest.raises(SystemExit):
        ac.compute(a, META)


def test_lineage_drops_only_copies_of_listed_models():
    lin = {"models": {"a/one": {"kind": "original"}, "b/two": {"kind": "reupload", "same_as": "a/one"}}}
    c = ac.compute(atlas(), META, lin)
    assert c["totals"]["distinct_models"] == 2 and {k["id"]: k["models"] for k in c["kinds"]} == {"original": 1, "reupload": 1, "unknown": 1}
    lin["models"]["b/two"]["same_as"] = "x/gated-original-not-listed"
    assert ac.compute(atlas(), META, lin)["totals"]["distinct_models"] == 3
    assert ac.compute(atlas(), META)["totals"]["distinct_models"] is None


def test_bigger_machines_and_extra_tasks_stay_outside_the_totals():
    larger = {"atlas_generated_at": "2026-12-21T00:00:00Z", "larger_memory_unknown": 4, "tiers": [{"id": "pc_24g", "name": "PC, 24 GB"}],
              "counts": {"pc_24g": {"needs_this_machine_class": 3, "of_these_commercial_ab": 2, "of_these_scored": 1}}}
    extra = {"atlas_generated_at": "2026-12-21T00:00:00Z", "models": {"a/one": {"in_atlas": True}, "z/new": {"in_atlas": False}},
             "tasks": [{"id": i, "name": i, "evidence": "PUBLISHED", "counts": {"open_models": 9, "scored": 2, "scored_not_in_atlas": 1}} for i in ("x", "y")]}
    plain, c = ac.compute(atlas(), META), ac.compute(atlas(), META, None, larger, extra)
    assert c["totals"] == plain["totals"] and plain["larger_machines"] is None and plain["extra_tasks"] is None
    assert c["larger_machines"]["machines"] == [{"id": "pc_24g", "name": "PC, 24 GB", "models": 3, "commercial_ab": 2, "scored": 1}]
    assert (c["extra_tasks"]["scored_models"], c["extra_tasks"]["scored_models_not_in_atlas"]) == (2, 1)   # a model in two tasks counts once
    larger["counts"]["pc_24g"]["of_these_scored"] = 5
    with pytest.raises(SystemExit):
        ac.compute(atlas(), META, None, larger, extra)


def test_live_atlas_matches_build_report():
    atlas_p, cov_p = ROOT / "site/data/atlas.json", ROOT / "docs/reports/coverage.json"
    if not present(atlas_p) or not cov_p.exists():
        pytest.skip("no built atlas")
    data, cov = json.loads(atlas_p.read_text()), json.loads(cov_p.read_text())
    if data["generated_at"] != cov["generated_at"]:
        pytest.skip("report is from another build")
    c = ac.compute(data, json.loads((ROOT / "site/data/meta.json").read_text()))
    t, ev = c["totals"], cov["edge_models_by_evidence"]
    assert (t["entries"], t["small_models"], t["reference_models"]) == (cov["records"], cov["edge_models"], cov["reference_models"])
    assert (t["scored_published"], t["scored_measured"], t["speed_measured"]) == (ev["quality_PUBLISHED"], ev["quality_MEASURED"], ev["speed_MEASURED"])
    assert ac.markdown(c).count("\n## ") >= 7
