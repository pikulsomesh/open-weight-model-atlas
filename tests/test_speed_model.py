"""Speed predictions (pipeline/speed_model.py), withheld speeds and the phone-format reason."""
import csv
import json

import pytest

from pipeline import speed_model as sm
from pipeline.common import ROOT, load_config

MODEL = json.loads(sm.MODEL_JSON.read_text())
TIERS = {t["id"]: t for t in load_config("compute_tiers.yaml")["tiers"]}


def test_range_brackets_value_on_every_tier():
    for tid, t in TIERS.items():
        if t.get("status") == "retired":
            continue
        for q in ("Q4_K_M", "Q8_0", "IQ2_XXS", "BF16"):
            p = sm.predict(MODEL, t, 4.4, q, 1.0)
            assert p["basis"] in MODEL["basis_text"]
            assert p and p["low"] < p["value"] < p["high"], (tid, q)


def test_moe_counts_only_active_weights():
    t = TIERS["cpu_4c_16g"]
    dense, moe = sm.predict(MODEL, t, 4.0, "Q4_K_M", 1.0), sm.predict(MODEL, t, 4.0, "Q4_K_M", 0.25)
    assert moe["value"] == pytest.approx(4 * dense["value"], rel=0.05)
    assert sm.predict(MODEL, t, 4.0, "Q4_K_M", None) is None


def test_active_share():
    assert sm.active_share(8e9, 8e9) == 1.0
    assert sm.active_share(3.3e9, None, 40, "ibm-granite/granite-3.1-3b-a800m-instruct") == pytest.approx(0.8 / 3.3)
    assert sm.active_share(7e9, None, 64, "allenai/OLMoE") is None


def test_no_gpu_prediction_for_small_files():
    assert sm.predict(MODEL, TIERS["gpu_8g"], 1.0, "Q4_K_M", 1.0) is None


def test_quant_classes():
    assert [sm.quant_class(q) for q in ("BF16", "Q8_0", "Q6_K", "Q4_K_M", "Q3_K_M", "IQ2_XXS")] == \
        ["16bit", "8bit", "5_6bit", "4bit", "2_3bit", "low_bit"]


def test_published_points_have_sources():
    rows = list(csv.DictReader(open(sm.PUBLISHED)))
    assert rows and all(r["source_url"].startswith("https://") and r["accessed"] for r in rows)


def test_withheld_runs_leave_no_measured_speed():
    from pipeline import estimate_speed as es
    held = {(r["run_id"], r["model_id"]) for r in csv.DictReader(open(ROOT / "bench" / "half_precision_runs.csv"))}
    assert held
    for r in es.load_rows(["bench/results/*.csv"]):
        assert not ((r["run_id"], r["model_id"]) in held and r["quant"] == "FP32"
                    and r["backend"].startswith("pytorch_cpu") and r["status"] == "ok")


def test_withheld_run_keeps_its_int8_row(tmp_path, monkeypatch):
    from pipeline import estimate_speed as es
    (tmp_path / "bench").mkdir()
    (tmp_path / "bench" / "half_precision_runs.csv").write_text("run_id,model_id,task,precision\n1,a/b,asr,fp16\n")
    (tmp_path / "rows.csv").write_text("run_id,model_id,backend,quant\n1,a/b,pytorch_cpu,FP32\n1,a/b,pytorch_cpu,INT8\n"
                                       "2,a/b,pytorch_cpu,FP32\n")
    monkeypatch.setattr(es, "ROOT", tmp_path)
    assert [(r["run_id"], r["quant"]) for r in es.load_rows(["rows.csv"])] == [("1", "INT8"), ("2", "FP32")]


def test_listed_runs_are_one_id_per_line():
    assert all(r["run_id"].isdigit() for r in csv.DictReader(open(ROOT / "bench" / "half_precision_runs.csv")))


def test_no_reason():
    from pipeline.build import no_reason
    v = lambda mem, fit: {"min_mem_gb": mem, "compute_fit": {"phone_8g": fit}}
    assert no_reason([v(1.0, "no")], "phone_8g", 4.0) == "format"
    assert no_reason([v(9.0, "no")], "phone_8g", 4.0) == "memory"
    assert no_reason([v(9.0, "no"), v(2.0, "fits")], "phone_8g", 4.0) == "low_bit_only"


def test_logged_rerun_replaces_a_speed_of_unknown_precision(tmp_path, monkeypatch):
    from pipeline import estimate_speed as es
    (tmp_path / "bench").mkdir()
    (tmp_path / "bench" / "unlogged_precision_models.csv").write_text("model_id,task\na/b,asr\n")
    monkeypatch.setattr(es, "ROOT", tmp_path)

    def row(value, notes):
        return {"model_id": "a/b", "task": "asr", "test": "rtfx_600s_en", "metric": "rtfx", "quant": "FP32", "status": "ok",
                "tier_id": "cpu_4c_16g", "machine_id": "gh_ubuntu_x64_4c", "backend": "pytorch_cpu (transformers)",
                "value_mean": value, "value_std": "0", "n_repeats": "3", "notes": notes, "measured_by": "project",
                "context_depth": "", "cpu_model": "c", "cores_logical": "4", "ram_gb": "16", "accelerator": "none", "date_utc": "2026-12-24",
                "run_id": "1", "evidence_level": "MEASURED", "variant_file": "", "variant_repo": "a/b", "_file": "f.csv"}

    old, new = row("9.0", ""), row("2.0", "loaded dtype float32 100%")
    (entry,) = [t["cpu_4c_16g"] for t in es.measured_entries([old, new]).values()]
    assert entry["value"] == 2.0 and "basis" not in entry
    (entry,) = [t["cpu_4c_16g"] for t in es.measured_entries([old]).values()]
    assert entry["value"] == 9.0 and entry["basis"] == "precision_not_logged"
