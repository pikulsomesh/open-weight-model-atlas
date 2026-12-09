import importlib.util
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.append(str(ROOT / "bench"))  # appended: bench/router must not shadow the router package


def _audit():
    spec = importlib.util.spec_from_file_location("coverage_audit", ROOT / "tools" / "coverage_audit.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def test_failure_reason_buckets():
    fr = _audit().failure_reason
    assert fr("OSError: You are trying to access a gated repo. 403") == "gated repo"
    assert fr("ModuleNotFoundError: No module named 'xformers'") == "missing dependency"
    assert fr("ValueError: does not recognize this architecture") == "architecture not supported by runner"
    assert fr("AssertionError: Input height (224) doesn't match model (448).").startswith("input size mismatch")
    assert fr("TypeError: forward() missing 1 required positional argument") == "other failure"


def test_harness_lookup():
    h = _audit().harness_for
    assert "retention" in h("text.chat")
    assert h("speech.s2s") == ""


def test_catalog_only_filter():
    from catalog_matrix import build

    runners = {"linux-x64": {"runs_on": "ubuntu-24.04", "machine_id": "x"}}
    cat = [{"model_id": m, "sub_area": "retrieval.embeddings", "params_total": 1e8, "hf_downloads": 1,
            "variants": []} for m in ("a/one", "b/two")]
    chunks, _ = build(cat, runners, lambda r: True, 0, only={"b/two"})
    assert [j["model_id"] for c in chunks for j in c] == ["b/two"]
    chunks, _ = build(cat, runners, lambda r: True, 0)
    assert len([j for c in chunks for j in c]) == 2
