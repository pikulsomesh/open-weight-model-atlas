"""Causes of wrong records found in the 2026-12-22 audit, each kept from returning (no network)."""
import pytest

from pipeline.build import pick_file
from pipeline.classify import hub_params, name_params, release_date, settle_params
from pipeline.ingest_hf import parse_gguf_files, weight_bytes, weight_bytes_by_component
from pipeline.variant_match import helper_file, plausible_size, same_model


def f(path, size):
    return {"type": "file", "path": path, "size": size}


def s(name, size=0):
    return {"rfilename": name, "size": size}


@pytest.mark.parametrize("model, repo", [
    ("meta-llama/Llama-3.2-1B-Instruct", "bartowski/Llama-3.2-1B-Instruct-GGUF"),
    ("google/gemma-3-1b-it", "bartowski/google_gemma-3-1b-it-GGUF"),
    ("Qwen/Qwen3-8B", "Qwen/Qwen3-8B-AWQ"),
    ("Qwen/Qwen3-8B", "mlx-community/Qwen3-8B-4bit"),
])
def test_same_model_accepts_repackaged_copies(model, repo):
    assert same_model(model, repo)


@pytest.mark.parametrize("model, repo", [
    ("meta-llama/Llama-3.2-1B", "QuantFactory/Dolphin3.0-Llama3.2-1B-GGUF"),
    ("NousResearch/Meta-Llama-3-8B", "NousResearch/Hermes-2-Pro-Llama-3-8B-GGUF"),
    ("meta-llama/Llama-3.2-1B", "bartowski/Llama-3.2-1B-Instruct-GGUF"),    # chat model under its base
    ("Qwen/Qwen3-8B", "Qwen/Qwen3-4B-GGUF"),
])
def test_same_model_rejects_other_models(model, repo):
    assert not same_model(model, repo)


def test_helper_files_are_not_the_model():
    assert helper_file("MTP/mtp-gemma-4-E2B-it-Q8_0.gguf", "google/gemma-4-E2B-it")
    assert not helper_file("gemma-4-E2B-it-Q8_0.gguf", "google/gemma-4-E2B-it")
    assert not helper_file("ettin-encoder-150m-Q8_0.gguf", "jhu-clsp/ettin-encoder-150m")   # its own name


def test_gguf_repo_with_helpers_and_several_sizes():
    q = parse_gguf_files([f("MTP/mtp-Foo-1B-Q8_0.gguf", 5), f("Foo-1B-Q8_0.gguf", 100), f("Foo-7B-Q8_0.gguf", 700)],
                         "org/Foo-1B")
    assert q["Q8_0"]["file"] == "Foo-1B-Q8_0.gguf" and q["Q8_0"]["bytes"] == 100


def test_file_size_must_match_its_label():
    assert plausible_size(4.9, 4.89, True)
    assert not plausible_size(0.001, 4.89, True)
    assert not plausible_size(69, 4.89, True)
    assert plausible_size(2.0, 4.89, False)      # the language part of a vision model


def test_weight_bytes_count_one_copy():
    assert weight_bytes([s("model.safetensors", 10), s("checkpoint-500/model.safetensors", 10),
                         s("checkpoint-500/optimizer.pt", 20), s("training_args.bin", 1)]) == 10
    assert weight_bytes([s("model-00001-of-00002.safetensors", 5), s("model-00002-of-00002.safetensors", 5),
                         s("model.safetensors", 10)]) == 10
    assert weight_bytes([s("model.safetensors", 100), s("hf/model.safetensors", 100)]) == 100
    assert weight_bytes([s("model.safetensors", 100), s("speech_tokenizer/model.safetensors", 30)]) == 130
    assert weight_bytes([s("pytorch_model.bin", 10), s("optimizer.pt", 20)]) == 10
    # several releases of one size in a folder, named copies, weights kept in checkpoints/
    assert weight_bytes([s("RWKV-7B-a.pth", 100), s("RWKV-7B-b.pth", 100)]) == 100
    assert weight_bytes([s("model.safetensors", 100), s("sapiens_seg.safetensors", 100)]) == 100
    assert weight_bytes([s("high_noise.safetensors", 100), s("low_noise.safetensors", 100)]) == 200
    assert weight_bytes([s("vae/vae.pth", 5), s("checkpoints/dit.pth", 100)]) == 105
    assert weight_bytes([s("model_index.json"), s("transformer/a.safetensors", 100), s("transformer_ode/a.safetensors", 100),
                         s("transformer_2/a.safetensors", 100)]) == 200
    # equal files that the Hub's tensor count says are all needed
    assert weight_bytes([s(f"layer{i}.safetensors", 100) for i in range(9)], expected=900) == 900
    # a Diffusers pipeline keeps its components
    assert weight_bytes_by_component([s("model_index.json"), s("vae/a.safetensors", 1), s("unet/a.safetensors", 8),
                                      s("unet/a.non_ema.safetensors", 8), s("whole.safetensors", 9)]) == {"vae": 1, "unet": 8}


def test_parameter_counts():
    assert name_params("Qwen/Qwen-1_8B") == 1.8e9 and name_params("stabilityai/stablelm-2-1_6b") == 1.6e9
    assert settle_params("Qwen/Qwen3-8B", 8.2e9, 16.4e9) == (8.2e9, False, None)
    assert settle_params("microsoft/Orca-2-7b", None, 26.95e9)[:2] == (7e9, True)      # FP32
    assert settle_params("allenai/MolmoE-1B-0924", None, 28.9e9)[:2] == (14.45e9, True)
    assert settle_params("OpenGVLab/InternVL3_5-GPT-OSS-20B", 0.392e9, 42e9)[:2] == (20e9, True)
    assert settle_params("a/draft-for-70B", None, 1e9)[:2] == (0.5e9, True)      # files beat a larger name
    assert hub_params(4e5, {"BF16": 14_768_307_200}) == 14_768_307_200 and hub_params(8e9, {"BF16": 8e9}) == 8e9
    assert settle_params("x/Qwen4-35B-A3B-EXL3-v2-12GB", 6.3e9, 12.6e9)[:2] == (35e9, True)
    assert settle_params("org/pixart", 0.6e9, 21.8e9, pipeline=True)[0] == 0.6e9
    assert settle_params("a/unknown", None, None) == (None, False, None)


def test_hub_placeholder_date_is_not_a_release_date():
    assert release_date("2022-03-02") is None and release_date("2022-03-03") == "2022-03-03"


def test_file_pick_follows_the_guide():
    def v(q, b, m="gguf", fit="fits", score=None, ev=None, speed=None):
        return {"quant_method": m, "quant_type": q, "quant_bits": b, "compute_fit": {"pc": fit},
                "norm_score": {"text.chat": {"value": score, "evidence_level": ev}},
                "speed": {"pc": {"value": speed}} if speed else {}}

    def best(files, sid="text.chat"):
        return pick_file(files, sid, "pc")[0][0]["quant_type"]
    files = [v("Q3_K_M", 3.91, speed=30), v("Q5_K_M", 5.69), v("Q8_0", 8.5), v("Q4_K_M", 4.89), v("Q3_K_L", 4.27)]
    assert best(files) == "Q4_K_M"                                       # not the fastest file
    assert best(files, "text.reasoning") == "Q8_0"
    assert best([f for f in files if f["quant_type"] != "Q4_K_M"]) == "Q5_K_M"
    assert best([v("Q3_K_M", 3.91), v("Q2_K", 3.16)]) == "Q3_K_M"
    assert best([v("Q4_K_M", 4.89, fit="tight"), v("IQ4_XS", 4.25), v("Q3_K_M", 3.91)]) == "IQ4_XS"
    # scores do not choose the file; a real score stays on the cell and names its file
    q4, bf16 = v("Q4_K_M", 4.89, score=50, ev="PREDICTED"), v("bf16", 16, "none", score=60, ev="PUBLISHED")
    iq4 = v("IQ4_XS", 4.25, score=51, ev="PREDICTED")
    order, scored = pick_file([bf16, iq4, q4], "text.chat", "pc")
    assert order[0] is q4 and scored is bf16
    order, scored = pick_file([iq4, q4], "text.chat", "pc")
    assert order[0] is q4 and scored is q4
    assert pick_file([v("Q4_K_M", 4.89)], "text.chat", "pc")[1] is None
    # no GGUF files: score, then speed
    assert best([v("f32", 32, "none", speed=1), v("INT8", 8, "torch_dynamic", speed=2)]) == "INT8"


def test_helper_repositories_are_told_apart_from_models():
    from pipeline.helper_repos import helper_kind

    assert helper_kind("someone/Qwen5-9B-DFlash2") == "draft"
    assert helper_kind("someone/FLUX.3-ControlNet-Canny") == "addon"
    assert helper_kind("someone/bigvgan_v3") == "part"
    for full in ("SG161222/Realistic_Vision_V5.1_noVAE", "fixie-ai/ultravox-v0_5-llama-3_2-1b",
                 "NVEagle/Eagle-X5-7B", "mlabonne/NeuralBeagle14-7B", "Qwen/Qwen3-8B",
                 "Lykon/AnyLoRA", "Uminosachi/realisticVisionV51_v51VAE-inpainting"):
        assert helper_kind(full) is None, full


def test_cataloged_helper_leaves_only_with_approval(monkeypatch):
    from pipeline import helper_repos as h

    listed = {"a/x-DFlash": "draft"}
    monkeypatch.setattr(h, "_curated", lambda: (listed, frozenset(), False))
    assert not h.refused("a/x-DFlash", in_catalog=True)
    assert h.refused("a/x-DFlash", in_catalog=False)
    monkeypatch.setattr(h, "_curated", lambda: (listed, frozenset(), True))
    assert h.refused("a/x-DFlash", in_catalog=True)
    assert not h.refused("a/y-DFlash", in_catalog=True)


def test_quality_runs_are_planned_only_for_models_they_can_test():
    from quality.catalog_auto import rule

    assert rule("seg", "nvidia/segformer-b0-finetuned-ade-512-512", 4e6, {})[0] == "semantic"
    assert rule("seg", "Xpitfire/segformer-finetuned-segments-cmp-facade", 4e6, {})[0] is None
    assert rule("seg", "facebook/sam3", 8e8, {})[0] == "sam3_tracker"
    assert rule("seg", "vil-uob/sam3-litetext-s0", 8e8, {})[0] is None
    assert rule("rerank", "AQ-MedAI/Diver-Retriever-0.6B", 6e8, {})[0] is None
    assert rule("rerank", "BAAI/bge-reranker-base", 3e8, {})[0] == "crossencoder"


def test_invalid_measurements_are_left_out():
    from pipeline.common import load_config
    from pipeline.ingest_benchmarks import adapter_atlas_measured

    src = next(s for s in load_config("sources.yaml")["sources"] if s["id"] == "atlas_measured")
    names = {r["source_model"] for r in adapter_atlas_measured(None, src)}
    assert "openai/whisper-tiny" in names
    assert "Xpitfire/segformer-finetuned-segments-cmp-facade" not in names


def test_one_repository_takes_one_leaderboard_row():
    import pandas as pd

    from pipeline.match_models import wrong_links

    hub = "https://huggingface.co/"
    rows = pd.DataFrame([
        ("Mantis-8B-siglip-llama3", hub + "TIGER-Lab/Mantis-8B-siglip-llama3"),
        ("MiniCPM-V-2.6", hub + "TIGER-Lab/Mantis-8B-siglip-llama3"),
        ("360VL-70B", hub + "openbmb/MiniCPM-Llama3-V-2_5"),
        ("MiniCPM-Llama3-V2.5", hub + "openbmb/MiniCPM-Llama3-V-2_5"),
        ("Valley-Eagle", hub + "bytedance-research/Valley-Eagle-7B"),
        ("valley2", hub + "bytedance-research/Valley-Eagle-7B"),
        ("LLaVA-v1.5-7B", hub + "liuhaotian/llava-v1.5-7b"),
        ("LLaVA-v1.5-7B (QLoRA)", hub + "liuhaotian/llava-v1.5-7b"),
        ("LLaVA-InternLM2-7B (QLoRA)", hub + "xtuner/llava-internlm2-7b"),
    ], columns=["source_model", "match_hint"])
    assert wrong_links(rows) == {"MiniCPM-V-2.6", "360VL-70B", "valley2", "LLaVA-v1.5-7B (QLoRA)"}


def test_family_named_model_with_its_own_family_license_is_not_a_lineage_suspect():
    from tools.check_snapshot_rules import check
    rec = {"id": "x/Llama-Tool::bf16", "model_id": "x/Llama-Tool", "variant_repo_id": "x/Llama-Tool", "quant_method": "none",
           "params_total": 1e9, "role": "edge", "sub_area": "text.chat", "area": "text", "is_variant": False,
           "license_tier": "B", "license_decision": "rule", "license_id": "apache-2.0", "base_model": None}

    def suspects(**kw):
        return check({"records": [{**rec, **kw}], "cells": [], "references": []})["R4_license_lineage_suspects"]
    assert suspects()
    assert not suspects(license_id="LicenseRef-llama3.1")
    assert not suspects(license_treatment_note="* Also built from Llama 3.1 (llama3.1).")


def test_an_authors_own_gguf_file_is_not_the_original():
    """GGUF files that sit beside the original weights share the model's repository id."""
    from pipeline.build import is_original
    rec = {"model_id": "me/Tuna-8B", "variant_repo_id": "me/Tuna-8B", "quant_method": "none", "variant_file": None}
    assert is_original(rec)
    assert not is_original({**rec, "quant_method": "gguf", "variant_file": "GGUF/tuna-Q4_K_M.gguf"})
