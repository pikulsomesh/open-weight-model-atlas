"""paper/license_drift.py: tier changes between two builds and their causes."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "paper"))
import license_drift as ld  # noqa: E402


def rec(i, tier, lic, quant="none", decision="rule", note=None, repo=None):
    return {"id": i, "model_id": i.split("::")[0], "family": i.split("::")[0], "quant_method": quant,
            "variant_repo_id": repo or i.split("::")[0], "license_id": lic, "license_tier": tier,
            "license_conditions": [], "license_decision": decision, "gated_access": False,
            "license_treatment_note": note}


def test_causes_and_counts():
    prev = [rec("a/x::bf16", "A", "Apache-2.0"), rec("b/y::bf16", "E", "LicenseRef-unknown", decision="default_e"),
            rec("c/z::gguf-q8_0", "E", "MIT", quant="gguf", note=ld.FLAG + " ...", repo="d/q"),
            rec("e/w::bf16", "B", "llama3.2", decision="curated"), rec("gone/m::bf16", "A", "MIT")]
    cur = [rec("a/x::bf16", "D", "CC-BY-NC-4.0"), rec("b/y::bf16", "D", "CC-BY-NC-4.0"),
           rec("c/z::gguf-q8_0", "A", "MIT", quant="gguf", repo="d/q"),
           rec("e/w::bf16", "B", "llama3.2", decision="curated"), rec("new/m::bf16", "A", "MIT"),
           {**rec("hand/r::bf16", "A", "MIT"), "hand_resolved": True}]
    R = ld.compare({"records": cur}, {r["id"]: ld.row(r) for r in prev})
    causes = {c["id"]: c["cause"] for c in R["changes"]}
    assert causes == {"a/x::bf16": "retag", "b/y::bf16": "tagged", "c/z::gguf-q8_0": "repackage"}
    assert len(R["both"]) == 4 and R["only_prev"] == ["gone/m::bf16"] and R["only_cur"] == ["new/m::bf16"]
    assert R["trans"][("B", "B")] == 1


def test_quoted_clauses_are_verbatim():
    ld.check_clauses()
