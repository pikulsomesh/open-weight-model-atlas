"""Unit tests for pure helpers in the Phase 3 pipeline (no network)."""
from pipeline.classify import family_of, is_native_low_bit, kv_gb, usable_mem
from pipeline.ingest_hf import GGUF_BITS, is_quantized_repo, is_reupload, parse_gguf_files, weight_bytes
from pipeline.match_models import key, strip_chat
from pipeline.normalize import canonical_ok, per_metric, size_bucket


def test_family_of():
    assert family_of("meta-llama/Llama-3.1-8B-Instruct") == "meta-llama/llama-3.1"
    assert family_of("Qwen/Qwen2.5-7B-Instruct") == "qwen/qwen2.5"
    assert family_of("google/gemma-3-27b-it") == "google/gemma-3"
    assert family_of("Qwen/Qwen3-235B-A22B") == "qwen/qwen3"
    assert family_of("SupersonicLabs/Julia-1") == "supersoniclabs/julia-1"


def test_native_low_bit():
    assert is_native_low_bit("microsoft/bitnet-b1.58-2B-4T", [])[0] == "ternary"
    assert is_native_low_bit("Qwen/Qwen2.5-7B", ["text-generation"])[0] is None


def test_gguf_parse_and_shards():
    tree = [
        {"type": "file", "path": "M-Q4_K_M.gguf", "size": 4_000_000_000},
        {"type": "file", "path": "M-IQ2_XS.gguf", "lfs": {"size": 2_000_000_000}, "size": 135},
        {"type": "file", "path": "Q8_0/M-Q8_0-00001-of-00002.gguf", "size": 5},
        {"type": "file", "path": "Q8_0/M-Q8_0-00002-of-00002.gguf", "size": 7},
        {"type": "file", "path": "mmproj-M-f16.gguf", "size": 1},
        {"type": "file", "path": "M-TQ1_0.gguf", "size": 3},
    ]
    q = parse_gguf_files(tree)
    assert q["Q4_K_M"]["bytes"] == 4_000_000_000
    assert q["IQ2_XS"]["bytes"] == 2_000_000_000
    assert q["Q8_0"]["bytes"] == 12 and q["Q8_0"]["file"].endswith("00001-of-00002.gguf")
    assert "TQ1_0" in q and "F16" not in q  # mmproj skipped
    assert all(k in GGUF_BITS for k in q)


def test_quantized_and_reupload_detection():
    assert is_quantized_repo({"id": "a/b-GGUF", "tags": ["gguf", "base_model:quantized:x/b"]}) == "gguf"
    assert is_quantized_repo({"id": "Qwen/Qwen2.5-7B-Instruct", "tags": ["safetensors"]}) is None
    assert is_reupload({"id": "unsloth/Llama-3.2-1B", "tags": ["base_model:finetune:meta-llama/Llama-3.2-1B"]})
    assert not is_reupload({"id": "Qwen/Qwen2.5-7B-Instruct", "tags": ["base_model:finetune:Qwen/Qwen2.5-7B"]})


def test_weight_bytes_prefers_safetensors_and_fp16():
    sib = [{"rfilename": "model.safetensors", "size": 10}, {"rfilename": "pytorch_model.bin", "size": 20},
           {"rfilename": "onnx/model.onnx", "size": 30}]
    assert weight_bytes(sib) == 10
    diff = [{"rfilename": "model_index.json", "size": 1},
            {"rfilename": "unet/diffusion_pytorch_model.safetensors", "size": 40},
            {"rfilename": "unet/diffusion_pytorch_model.fp16.safetensors", "size": 20},
            {"rfilename": "vae/diffusion_pytorch_model.safetensors", "size": 4},
            {"rfilename": "sd_xl_base_1.0.safetensors", "size": 70}]
    assert weight_bytes(diff) == 24


def test_kv_and_fit():
    kv = {"n_layers": 28, "n_kv_heads": 4, "head_dim": 128}
    assert abs(kv_gb(kv, 4096, 2) - 2 * 28 * 4 * 128 * 4096 * 2 / 1e9) < 1e-9
    assert kv_gb({"n_layers": 2}, 4096, 2) is None
    fb = {"by_class": {"cpu": {"reserve_gb": 4}, "apple": {"share": 0.5}}}
    assert usable_mem({"class": "cpu", "memory_gb": 16, "usable_mem_gb": {"value": None}}, fb) == 12
    assert usable_mem({"class": "apple", "memory_gb": 16, "usable_mem_gb": {"value": 11}}, fb) == 11


def test_per_metric_formulas():
    assert per_metric(0.8, 0.8, "accuracy", True) == 100
    assert round(per_metric(0.4, 0.8, "accuracy", True), 6) == 50
    assert round(per_metric(0.10, 0.05, "error_rate", False), 6) == 50
    assert round(per_metric(1300, 1400, "arena_elo", True), 1) == 72.0  # table in 05_normalization.md
    assert per_metric(0.9, 0.8, "accuracy", True) == 100  # clipped


def test_canonical_and_buckets():
    assert canonical_ok("X", "X") and canonical_ok("X; votes 3", "X")
    assert not canonical_ok("Xy", "X") and not canonical_ok(None, "X") and not canonical_ok("X", None)
    assert size_bucket(5e8) == "lt1b" and size_bucket(3e9) == "1-4b" and size_bucket(7e9) == "4-15b"


def test_match_keys():
    assert key("Qwen3.8-27B") == key("Qwen/Qwen3.8-27B")
    assert key("Gemma 4 31B (High)") == key("gemma-4-31b")
    assert key(strip_chat("google/gemma-4-31b-it")) == key("Gemma 4 31B")


def test_licenser_size_specific_pattern_beats_family(monkeypatch):
    from pipeline import classify
    lic = classify.Licenser.__new__(classify.Licenser)
    fam = {"family": "qwen/qwen2.5", "tier": "A", "repo_id_patterns": ["Qwen/Qwen2.5-*"]}
    small = {"family": "qwen/qwen2.5@3b", "tier": "D", "repo_id_patterns": ["Qwen/Qwen2.5-3B*"]}
    lic.curated = {f["family"]: f for f in (fam, small)}
    lic.patterns = [(p.lower(), f) for f in (fam, small) for p in f["repo_id_patterns"]]
    assert lic.lookup("qwen/qwen2.5", "Qwen/Qwen2.5-3B-Instruct")["tier"] == "D"
    assert lic.lookup("qwen/qwen2.5", "Qwen/Qwen2.5-7B-Instruct")["tier"] == "A"
    assert lic.lookup("qwen/qwen2.5", None)["tier"] == "A"


def test_size_band_edges():
    from pipeline.common import size_band
    assert size_band(1.44e8) == "lt1b"
    assert size_band(1e9) == "1-2b"
    assert size_band(2e9) == "1-2b"
    assert size_band(4e9) == "2-4b"
    assert size_band(4.1e9) == "4-10b"
    assert size_band(9.2e9) == "4-10b"
    assert size_band(1.1e10) is None
    assert size_band(None) is None


def _rec(rid, fit):
    return {"id": rid, "compute_fit": {"cpu_4c_16g": fit}, "role": "edge", "size_band": "4-10b", "notes": None}


def test_prune_mid_band_keeps_only_fitting_variants():
    from pipeline.classify import prune_mid_band
    recs = [_rec("other::bf16", "fits"), _rec("m::bf16", "no"), _rec("m::gguf-q8", "tight"), _rec("m::gguf-q4", "fits")]
    prune_mid_band(recs, 1, ["cpu_4c_16g"], "note")
    assert [r["id"] for r in recs] == ["other::bf16", "m::bf16", "m::gguf-q4"]
    assert recs[1]["role"] == "edge" and recs[1]["notes"] == "note"


def test_prune_mid_band_demotes_when_nothing_fits():
    from pipeline.classify import prune_mid_band
    recs = [_rec("m::bf16", "no"), _rec("m::gguf-q8", "tight")]
    prune_mid_band(recs, 0, ["cpu_4c_16g"], "note")
    assert [r["id"] for r in recs] == ["m::bf16"]
    assert recs[0]["role"] == "reference" and recs[0]["size_band"] is None


def test_taxonomy_doc_matches_yaml():
    from pipeline import validate
    r = validate.Report()
    validate.check_taxonomy_doc(r)
    assert not r.errors, r.errors


def test_anonymize_repo_urls():
    from pipeline.build import REPO_URL, anonymize_repo_urls
    t = anonymize_repo_urls(f'["{REPO_URL}/actions/runs/1","{REPO_URL}","https://huggingface.co/x"]')
    assert t == '["repo:actions/runs/1","repo:","https://huggingface.co/x"]'


def test_name_params():
    from pipeline.classify import name_params
    assert name_params("NousResearch/Hermes-4-14B") == 1.4e10
    assert name_params("Qwen/Qwen3-30B-A3B") == 3.0e10       # active size ignored
    assert name_params("HuggingFaceTB/SmolLM2-360M-Instruct") == 3.6e8
    assert name_params("mistralai/Mixtral-8x7B-v0.1") is None
    assert name_params("BAAI/bge-m3") is None


def test_match_key_keeps_dated_release_tags():
    from pipeline.match_models import key
    assert key("Qwen3-235B-A22B-Instruct (2507)") == key("Qwen/Qwen3-235B-A22B-Instruct-2507")
    assert key("Qwen3-235B-A22B-Instruct (2507)") != key("Qwen/Qwen3-235B-A22B-Instruct")
    assert key("DeepSeek-R1 (0528)") == key("deepseek-ai/DeepSeek-R1-0528")
    assert key("GLM-4.5 (high)") == key("zai-org/GLM-4.5")  # effort notes are still dropped


def test_text_metrics_match_multimodal_llms():
    # Qwen3.5-9B / Gemma 3 4B are tagged image-text-to-text on the Hub but scored on text boards
    from pipeline.match_models import area_tags, key
    assert "image-text-to-text" in area_tags({"text-generation"})
    assert area_tags({"text-to-image"}) == {"text-to-image"}
    assert area_tags(None) is None
    assert key("Gemma 3 4B IT") == key("google/gemma-3-4b-it")
    assert key("Qwen3.5-9B") == key("Qwen/Qwen3.5-9B")


def test_quantized_filter_keeps_misdeclared_originals():
    # recall sweep 2026-12-09: these originals were filtered as "quantized"
    smol = {"id": "HuggingFaceTB/SmolLM2-1.7B-Instruct",
            "tags": ["transformers", "safetensors", "base_model:quantized:HuggingFaceTB/SmolLM2-1.7B"]}
    tiny = {"id": "TinyLlama/TinyLlama-1.1B-Chat-v0.6", "tags": ["safetensors", "gguf", "llama"]}
    assert is_quantized_repo(smol) is None
    assert is_quantized_repo(tiny) is None
    # real repackages stay filtered
    assert is_quantized_repo({"id": "x/M-FP8-dynamic", "tags": ["safetensors", "base_model:quantized:o/M"]}) == "fp8"
    assert is_quantized_repo({"id": "x/M", "tags": ["safetensors", "compressed-tensors",
                                                     "base_model:quantized:o/M"]}) == "other"
    assert is_quantized_repo({"id": "x/M", "tags": ["safetensors", "awq"]}) == "awq"
    assert is_quantized_repo({"id": "x/M", "tags": ["gguf", "base_model:quantized:o/M"]}) == "gguf"


def test_originals_released_in_low_precision_are_kept():
    # the Hub tags FP8 / MXFP4 originals "8-bit" / "4-bit"; these flagships were dropped as repackages
    for r in ({"id": "openai/gpt-oss-120b", "tags": ["safetensors", "8-bit", "mxfp4"]},
              {"id": "deepseek-ai/DeepSeek-V3.1", "tags": ["safetensors", "8-bit", "fp8",
               "base_model:deepseek-ai/DeepSeek-V3.1-Base", "base_model:finetune:deepseek-ai/DeepSeek-V3.1-Base"]},
              {"id": "moonshotai/Kimi-K3", "tags": ["safetensors", "compressed-tensors", "4-bit"]}):
        assert is_quantized_repo(r) is None, r["id"]
    # someone else's low-bit copy, a declared quantization, and toolkit outputs stay filtered
    assert is_quantized_repo({"id": "x/DeepSeek-V3.1", "tags": ["safetensors", "8-bit",
                              "base_model:finetune:deepseek-ai/DeepSeek-V3.1"]}) == "bnb"
    assert is_quantized_repo({"id": "o/M-small", "tags": ["safetensors", "8-bit", "base_model:quantized:o/M"]}) == "bnb"
    assert is_quantized_repo({"id": "x/M", "tags": ["safetensors", "4-bit", "bitsandbytes"]}) == "bnb"


def test_infer_pipeline_tag():
    from pipeline.ingest_hf import infer_pipeline_tag
    assert infer_pipeline_tag(["mistral"], {"architectures": ["MistralForCausalLM"]}) == "text-generation"
    assert infer_pipeline_tag(["t5", "text2text-generation"], None) == "text2text-generation"
    assert infer_pipeline_tag(["chatglm"], {"architectures": ["ChatGLMModel"], "model_type": "chatglm"}) == "text-generation"
    assert infer_pipeline_tag([], {"architectures": ["Qwen2VLForConditionalGeneration"]}) == "image-text-to-text"
    assert infer_pipeline_tag([], {"architectures": ["WhisperForConditionalGeneration"]}) is None


def test_infer_audio_llm_tag():
    from pipeline.ingest_hf import infer_pipeline_tag
    assert infer_pipeline_tag([], {"architectures": ["Qwen2AudioForConditionalGeneration"]}) == "audio-text-to-text"


def test_pinned_variant_keeps_its_license_tag():
    """A pinned GGUF repo outside the listing must still carry its own license tag."""
    from pipeline import ingest_hf as ih

    class H:
        def get_json(self, url, params=None):
            assert url.endswith("/api/models/someone/tuned-gguf")
            return {"tags": ["gguf", "license:cc-by-nc-4.0"], "downloads": 3}

    k = ih.pinned_info(H(), "someone/tuned-gguf")
    assert ih.lic_tag(k) == "cc-by-nc-4.0" and k["id"] == "someone/tuned-gguf"


def test_estimate_speed_parses_config_once(tmp_path, monkeypatch):
    """estimate() runs per record and tier, so it must not parse the config on every call,
    and must still see a file that changed."""
    import os

    from pipeline import estimate_speed as es

    p = tmp_path / "x.json"
    p.write_text('{"a": 1}')
    first = es.load_cached(p)
    assert first == {"a": 1} and es.load_cached(p) is first
    p.write_text('{"a": 2}')
    os.utime(p, ns=(1, 1))
    assert es.load_cached(p) == {"a": 2}


def test_shared_names_settle_only_with_evidence():
    from pipeline.match_models import narrow
    it, base = "google/gemma-2-9b-it", "google/gemma-2-9b"
    assert narrow([it, "unsloth/gemma-2-9b-it"], "Gemma 2 9B IT", None) == [it]
    assert narrow([base, it], "Gemma 2 9B", "gemma-2-9b-it") == [it]
    assert narrow([base, it], "Gemma 2 9B", None) == [base, it]            # still goes to review
    assert narrow(["Qwen/Qwen1.5-4B-Chat", "Qwen/Qwen1.5-4B"], "Qwen1.5-4B-Chat", None) == ["Qwen/Qwen1.5-4B-Chat"]
    assert narrow(["unsloth/a", "NousResearch/a"], "a", None) == ["unsloth/a", "NousResearch/a"]


def test_renamed_repos_change_the_name_not_the_model():
    import yaml
    ren = yaml.safe_load(open("curated/renamed_repos.yaml"))
    assert not {k.lower() for k in ren} & {v.lower() for v in ren.values()}


def test_compressed_files_follow_their_model_into_tasks():
    from pipeline.normalize import join_tasks_by_evidence
    tax = {"text.chat": {"area": "text", "scope": "v1"}, "text.reasoning": {"area": "text", "scope": "v1"},
           "text.long_context": {"area": "text", "scope": "v1"}, "audio.understanding": {"area": "audio", "scope": "v1"}}
    owner = {"gpqa": {"text.reasoning"}, "ruler": {"text.long_context"}, "mmau": {"audio.understanding"}}

    def rec(variant, scores, **kw):
        return {"model_id": "a/m", "is_variant": variant, "is_base_checkpoint": False, "area": "text", "sub_area": "text.chat",
                "secondary_sub_areas": [], "raw_scores": scores, **kw}

    def sc(canonical=True):
        return {"_canonical": canonical, "evidence_level": "PUBLISHED"}
    recs = [rec(False, {"gpqa": sc(), "ruler": sc(), "mmau": sc(False)}), rec(True, {})]
    join_tasks_by_evidence(recs, tax, owner)
    assert recs[0]["secondary_sub_areas"] == ["text.reasoning", "text.long_context"]
    assert recs[1]["secondary_sub_areas"] == ["text.reasoning"]      # 128k documents need more memory than the 4k estimate
    base = [rec(False, {"gpqa": sc()}, is_base_checkpoint=True), rec(True, {})]
    join_tasks_by_evidence(base, tax, owner)
    assert not base[0]["secondary_sub_areas"] and not base[1]["secondary_sub_areas"]


def test_measured_scores_keep_their_interval():
    import csv
    import json
    from pathlib import Path

    from pipeline.normalize import score_interval

    assert score_interval(0.05, {"ci95": [0.04, 0.06], "n": 500}) == {"ci95": [0.04, 0.06], "n": 500}
    for bad in ({}, {"ci95": None}, {"ci95": [0.06, 0.07]}, {"ci95": [0.04]}):
        assert score_interval(0.05, bad) == {}
    for f in (Path(__file__).resolve().parent.parent / "data/measured/quality").glob("*.csv"):
        for r in csv.DictReader(f.open()):
            assert score_interval(float(r["value"]), json.loads(r["extra"])), (f.name, r["source_model"], r["metric"])


def test_atlas_size_check():
    from pipeline import validate as v

    got = []
    for mb in (85, 97, 103):
        r = v.Report()
        v.check_size(r, int(mb * 1e6))
        got.append((len(r.errors), len(r.warnings)))
    assert got == [(0, 0), (0, 1), (1, 0)]


def test_task_from_name_fixes_hub_tags():
    from pipeline.classify import extra_tasks, task_from_name

    assert task_from_name("2Noise/ChatTTS", "audio.music_gen") == "speech.tts"
    assert task_from_name("facebook/musicgen-small", "audio.music_gen") == "audio.music_gen"
    assert task_from_name("microsoft/VibeVoice-ASR-HF", "audio.understanding") == "speech.asr"
    assert task_from_name("BAAI/bge-reranker-large", "retrieval.embeddings") == "retrieval.reranking"
    assert task_from_name("Qwen/Qwen3-Reranker-4B", "retrieval.reranking") == "retrieval.reranking"
    assert extra_tasks("Qwen/Qwen2.5-Coder-3B", "text.chat") == ["text.coding"]
    assert extra_tasks("infly/OpenCoder-8B-Base", "text.chat") == ["text.coding"]
    assert extra_tasks("LiquidAI/LFM2.5-Encoder-350M-Diffusion", "text.chat") == []
    assert extra_tasks("SWivid/F5-TTS", "speech.tts") == ["speech.voice_cloning"]
    assert extra_tasks("hexgrad/Kokoro-82M", "speech.tts") == []




def test_tasks_scored_on_different_tests_are_flagged():
    from tools.build_site_meta import mixed_tests

    def rec(i, sub, *tests):
        return {"model_id": f"a/{i}", "variant_repo_id": f"a/{i}",
                "norm_score": {sub: {"value": 50.0, "components": {t: 50.0 for t in tests}}}}
    apart = [rec(i, "asr", "x") for i in range(3)] + [rec(i, "asr", "y") for i in range(3, 6)] + [rec(9, "asr", "x", "y")]
    shared = [rec(i, "chat", "x", "y") for i in range(5)] + [rec(i, "chat", "x") for i in range(5, 7)] + [rec(8, "chat", "y"), rec(9, "chat", "y")]
    one = [rec(i, "ocr", "x") for i in range(3)] + [rec(4, "ocr", "y")]
    assert mixed_tests(apart + shared + one) == ["asr"]


def test_gguf_files_beside_the_original_weights_are_listed():
    """A model whose author ships GGUF files in the model's own repository has small files too."""
    import json

    import pandas as pd

    from pipeline import ingest_hf as ih

    class H:
        def get_json(self, url, params=None):
            if url.endswith("/api/models/me/Tuna-8B/tree/main"):
                return [{"type": "file", "path": "GGUF/tuna-Q4_K_M.gguf", "size": 5_000_000_000}]
            return []

    files = [["model.safetensors", 16_000_000_000, "aa"], ["GGUF/tuna-Q4_K_M.gguf", 5_000_000_000, "bb"]]
    row = {"model_id": "me/Tuna-8B", "pipeline_tag": "text-generation", "params_total": 8e9, "params_by_dtype": '{"BF16": 8000000000}',
           "weights_bytes_files": 16e9, "weights_bytes_dtype": 16e9, "weights_bytes_components": None, "downloads": 5,
           "tags": '["license:mit"]', "weight_files": json.dumps(files)}
    vcfg = {"pipeline_tags": ["text-generation"], "max_models": 5, "gguf_types": ["Q4_K_M"], "max_repos_per_method": 1,
            "repo_bit_labels": []}
    got = ih.fetch_variants(H(), pd.DataFrame([row]), vcfg)
    assert [(v["variant_repo_id"], v["quant_type"], v["variant_license"]) for v in got] == [("me/Tuna-8B", "Q4_K_M", "mit")]
    row["weight_files"] = json.dumps(files[:1])
    assert ih.fetch_variants(H(), pd.DataFrame([row]), vcfg) == []


def test_lmarena_reads_the_second_address_when_the_first_fails():
    import io

    import pandas as pd

    from pipeline import ingest_benchmarks as ib

    buf = io.BytesIO()
    pd.DataFrame([{"model_name": "tuna-8b", "category": "overall", "license": "MIT", "rating": 1200.0, "rating_lower": 1190.0,
                   "rating_upper": 1210.0, "vote_count": 9, "leaderboard_publish_date": "2026-12-15"}]).to_parquet(buf)
    src = {"id": "lmarena", "url": "https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset", "feeds": [{"config": "text", "metric": "lmarena_text"}], "canonical_settings": {"lmarena_text": "x"}}
    for works in ("/resolve/main/text/latest-", "/api/datasets/"):
        class H:
            def get(self, url, **kw):
                return buf.getvalue() if works in url else None
        assert [r["value"] for r in ib.adapter_lmarena(H(), src)] == [1200.0]
