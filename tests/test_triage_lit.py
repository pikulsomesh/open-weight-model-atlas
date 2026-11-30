"""Offline tests for the heuristic triage layer."""
from pipeline.triage_lit import heuristic_label, score


def test_gguf_eval_is_core():
    t = "An empirical evaluation of GGUF quantization of small language models on consumer laptops"
    a = "We benchmark llama.cpp k-quants (2-bit to 8-bit) for accuracy and tokens per second on CPU."
    s, dims = score(t, a)
    assert "quantization" in dims and "compute" in dims
    assert heuristic_label(t, a, s, dims) == "CORE"


def test_offtopic_dropped():
    t = "Deep learning for clinical radiology reports"
    a = "We fine-tune a transformer on patient data."
    s, dims = score(t, a)
    assert heuristic_label(t, a, s, dims) == "DROP"
