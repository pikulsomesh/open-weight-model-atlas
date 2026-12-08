"""Local kit profile builder (kit/profile_from_atlas.py)."""
import importlib.util
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("pfa", ROOT / "kit/profile_from_atlas.py")
pfa = importlib.util.module_from_spec(spec)
spec.loader.exec_module(pfa)


def rec(mid, sub, v, tier="A", fmt="safetensors", fits=True, bits=16, quant="bf16", **kw):
    return {"id": f"{mid}::{quant}", "model_id": mid, "format": fmt, "license_tier": tier, "license_id": "x",
            "quant_bits": bits, "quant_type": quant, "variant_repo_id": kw.get("repo", mid), "variant_file": kw.get("file"),
            "min_mem_gb": kw.get("mem", 2.0), "disk_gb": 1.0, "params_total": 1e9,
            "compute_fit": {"cpu_4c_16g": "fits" if fits else "does_not_fit"},
            "norm_score": {sub: {"value": v, "evidence_level": "PUBLISHED"}}}


def test_filters_and_prefers_gguf():
    atlas = {"generated_at": "2026-12-08", "records": [
        rec("a/best-nc", "text.chat", 99, tier="D"),                       # non-commercial: dropped
        rec("a/too-big", "text.chat", 98, fits=False),                     # does not fit: dropped
        rec("a/abliterated-x", "text.chat", 97),                           # derivative: dropped
        rec("a/good", "text.chat", 90),
        rec("a/good", "text.chat", 70, fmt="gguf", bits=1.75, quant="IQ1_M", repo="g/good", file="good-IQ1_M.gguf"),
        rec("a/good", "text.chat", 88, fmt="gguf", bits=4.5, quant="Q4_K_M", repo="g/good", file="good-Q4_K_M.gguf"),
        rec("a/second", "text.chat", 80),
    ]}
    prof = pfa.build(atlas, "cpu_4c_16g", "commercial", 3)
    chain = prof["routes"]["text.chat"]
    assert [c["atlas_model_id"] for c in chain] == ["a/good", "a/second"]
    assert chain[0]["run"]["runner"] == "llama.cpp" and chain[0]["run"]["quant"] == "Q4_K_M"
    assert chain[0]["norm_score"] == 88  # score of the variant that runs
    assert chain[1]["run"]["runner"] == "auto"


def test_real_profiles_are_current_schema():
    import yaml
    for p in (ROOT / "kit/profiles").glob("*.yaml"):
        d = yaml.safe_load(p.read_text())
        assert d["schema"] == "atlas-kit-profile/0.1"
        for chain in d["routes"].values():
            for c in chain:
                assert c["license_tier"] in {"A", "B"} and c["run"]["repo"]
