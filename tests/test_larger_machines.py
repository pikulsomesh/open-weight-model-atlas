"""24 GB / 32 GB machines: file choice, memory rule and the wall between them and the atlas counts."""
import importlib.util
import json
from pathlib import Path

from pipeline.common import load_config, load_yaml

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("larger_machines", ROOT / "tools/larger_machines.py")
lm = importlib.util.module_from_spec(spec)
spec.loader.exec_module(lm)
CFG, PIPE = load_yaml(lm.CONFIG_FILE), load_config("pipeline.yaml")


def rec(mid, params, disk, mem, role="reference", score=80.0, **kw):
    return {"id": mid + "::bf16", "model_id": mid, "variant_repo_id": mid, "variant_file": None, "role": role,
            "area": "text", "sub_area": "text.chat", "secondary_sub_areas": [], "params_total": params,
            "quant_method": "none", "quant_type": "bf16", "quant_bits": 16, "bits_per_weight": 16, "format": "safetensors",
            "disk_gb": disk, "min_mem_gb": mem, "context_length": 32768, "license_tier": "A",
            "norm_score": {"text.chat": {"value": score, "evidence_level": "PUBLISHED"}}, **kw}


def atlas(*recs):
    return {"generated_at": "2026-12-22T00:00:00Z", "atlas_version": "2026-12", "records": list(recs)}


def files(*pairs, **kw):
    return {"repo": "x/m-GGUF", "files": [{"type": t, "file": t + ".gguf", "bytes": int(gb * 1e9)} for t, gb in pairs], **kw}


def build(recs, stored=None):
    return lm.build(atlas(*recs), stored or {}, CFG, PIPE)


def test_keeps_most_bits_that_fit_and_marks_unmeasured_loss():
    out = build([rec("o/m-32B", 32e9, 64, 66)], {"o/m-32B": files(("Q6_K", 26.2), ("Q4_K_M", 19.5))})
    m = out["models"]["o/m-32B"]
    pick = lambda t: m["versions"][m["fit"][t][0]]["label"]  # noqa: E731
    assert pick("gpu_32g") == "Q6_K" and pick("gpu_24g") == "Q4_K_M"
    assert "apple_24g" not in m["fit"]        # 16 GB usable
    assert "version_score" not in out["tasks"]["text.chat"][0]
    assert out["status_text"]["full_size_only"] == "Scored at full size, loss not measured"


def test_model_that_fits_16gb_is_not_counted_as_needing_more():
    out = build([rec("o/m-14B", 14e9, 28, 29.5)], {"o/m-14B": files(("Q4_K_M", 8.6), ("Q8_0", 15))})
    assert out["models"]["o/m-14B"]["fits_16gb"] is True
    assert out["counts"]["pc_24g"]["needs_this_machine_class"] == 0


def test_32gb_count_includes_24gb():
    c = json.loads((ROOT / "site/data/larger.json").read_text())["counts"]
    for k in ("pc", "apple", "gpu"):
        assert c[f"{k}_32g"]["needs_this_machine_class"] >= c[f"{k}_24g"]["needs_this_machine_class"]


def test_low_bit_files_and_unknown_memory_are_left_out():
    out = build([rec("o/m-60B", 60e9, 120, 122)], {"o/m-60B": files(("Q3_K_S", 25.5))})   # 3.4 bits
    assert "o/m-60B" not in out["models"]
    out = build([rec("o/m-32B", 32e9, 64, None)], {"o/m-32B": files(("Q4_K_M", 19.5))})
    assert out["larger_memory_unknown"] == 1 and not out["models"]


def test_image_encoder_file_counts_toward_memory():
    a = build([rec("o/m-32B", 32e9, 64, 66)], {"o/m-32B": files(("Q4_K_M", 19.5), encoder_bytes=1_500_000_000)})
    v = a["models"]["o/m-32B"]["versions"][0]
    assert v["need"] == 23.0


def test_wrong_size_files_are_rejected():
    assert not lm.plausible(1e9, 32e9, 4.89)      # a draft or partial file
    assert lm.plausible(19.5e9, 32e9, 4.89)


def test_atlas_is_read_only_and_separate(tmp_path):
    src = (ROOT / "tools/larger_machines.py").read_text()
    assert "ATLAS.write" not in src and "write_atomic(ATLAS" not in src
    ids = {t["id"] for t in load_config("compute_tiers.yaml")["tiers"] if t.get("status") != "retired"}
    assert not ids & {t["id"] for t in CFG["tiers"]}      # no bigger machine is an active atlas tier
