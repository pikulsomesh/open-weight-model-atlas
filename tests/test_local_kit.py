"""Local kit: llama.cpp installer, model list for the kit, profile loading and error messages."""
import importlib.util
import io
import tarfile
import zipfile
from pathlib import Path

import pytest
import yaml

from router.hotswap.errors import KitError, check_disk, check_extra, explain, no_model
from router.hotswap.kit import load_profile
from router.hotswap.planner import RulePlanner

ROOT = Path(__file__).resolve().parents[1]


def _module(name: str):
    spec = importlib.util.spec_from_file_location(name, ROOT / f"kit/{name}.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


installer, pfa = _module("install_llama"), _module("profile_from_atlas")


@pytest.mark.parametrize("system,machine,wanted", [
    ("Darwin", "arm64", "llama-b9-bin-macos-arm64.tar.gz"),
    ("Linux", "x86_64", "llama-b9-bin-ubuntu-x64.tar.gz"),
    ("Linux", "aarch64", "llama-b9-bin-ubuntu-arm64.tar.gz"),
    ("Windows", "AMD64", "llama-b9-bin-win-cpu-x64.zip"),
])
def test_installer_picks_the_plain_build_and_skips_empty_releases(system, machine, wanted):
    names = ["llama-b9-bin-macos-arm64.tar.gz", "llama-b9-bin-macos-x64.tar.gz", "llama-b9-bin-ubuntu-vulkan-x64.tar.gz",
             "llama-b9-bin-ubuntu-x64.tar.gz", "llama-b9-bin-ubuntu-arm64.tar.gz", "llama-b9-bin-win-cuda-x64.zip",
             "llama-b9-bin-win-cpu-x64.zip"]
    releases = [{"tag_name": "b10", "assets": []}, {"tag_name": "b9", "assets": [{"name": n} for n in names]}]
    tag, asset = installer.find_asset(releases, installer.asset_pattern(system, machine))
    assert (tag, asset["name"]) == ("b9", wanted)


def test_installer_unpacks_both_archive_types(tmp_path):
    tar, zipped = io.BytesIO(), io.BytesIO()
    with tarfile.open(fileobj=tar, mode="w:gz") as t:
        info = tarfile.TarInfo("llama-b9/llama-server")
        info.size = 2
        t.addfile(info, io.BytesIO(b"hi"))
    with zipfile.ZipFile(zipped, "w") as z:
        z.writestr("build/bin/llama-server", "hi")
    for name, data in (("a.tar.gz", tar), ("a.zip", zipped)):
        exe = installer.unpack(name, data.getvalue(), tmp_path / name)
        assert exe.name == "llama-server" and exe.stat().st_mode & 0o100


@pytest.mark.parametrize("profile", ["edge-16gb", "laptop-8gb"])
def test_shipped_profiles_only_list_models_the_kit_can_start(profile):
    budget = {"edge-16gb": 13, "laptop-8gb": 5}[profile]
    kit = load_profile(ROOT / f"kit/profiles/{profile}.yaml", budget_gb=budget)
    assert not kit.skipped
    for route in ("text.chat", "text.reasoning", "text.coding", "text.summarization", "vision.vqa", "speech.asr", "speech.tts"):
        fits = [e for e in kit.chain(route) if max(m.mem_gb for m in kit.stages(e)) <= kit.usable_gb]
        assert fits, f"{profile}: nothing fits for {route}"
    assert "commercial use" in no_model(kit, "video.i2v")


def test_short_entries_from_the_site_load(tmp_path):
    p = tmp_path / "kit.yaml"
    p.write_text(yaml.safe_dump({"schema": "atlas-kit-profile/0.1", "compute_tier": "cpu_4c_16g", "routes": {"text.chat": [
        {"m": "a/b", "s": 80, "ev": "PUBLISHED", "lic": "A", "run": "llama.cpp", "repo": "g/b", "file": "b.gguf", "q": "Q4_K_M", "disk": 2.0, "mem": 2.5},
        {"m": "a/c", "run": "auto", "repo": "a/c", "disk": 2.0}]}}))
    kit = load_profile(p, budget_gb=8)
    assert [kit.models[k].name for k in kit.chain("text.chat")] == ["a/b"]
    assert kit.skipped == ["text.chat:a/c"]


def test_profile_ranks_unscored_files_by_the_original_and_leaves_out_retunes():
    def rec(mid, value, repo=None, fmt="gguf", level="PUBLISHED", **kw):
        return {"id": f"{mid}::{fmt}", "model_id": mid, "format": fmt, "license_tier": "A", "license_id": "x",
                "quant_bits": 4.5 if fmt == "gguf" else 16, "quant_type": "Q4_K_M" if fmt == "gguf" else "bf16",
                "variant_repo_id": repo or mid, "variant_file": "f-Q4_K_M.gguf" if fmt == "gguf" else None,
                "min_mem_gb": 3.0, "disk_gb": 2.0, "params_total": 4e9, "compute_fit": {"cpu_4c_16g": "fits"},
                "norm_score": {"text.chat": {"value": value, "evidence_level": level}} if value else {}, **kw}
    atlas = {"generated_at": "2026-12-22", "records": [
        rec("Qwen/Good", 90, fmt="safetensors"), rec("Qwen/Good", None, repo="g/Good-GGUF"),
        rec("Qwen/Other", 80)]}
    chain = pfa.for_kit(atlas, "cpu_4c_16g", "commercial", 3)["routes"]["text.chat"]
    assert [c["atlas_model_id"] for c in chain] == ["Qwen/Good", "Qwen/Other"]
    assert chain[0]["score_of"] == "original" and chain[0]["norm_score"] == 90


class _Spec:
    name, hf_id, extra = "Some model", "org/some", "speech"


@pytest.mark.parametrize("error,says", [
    (RuntimeError("llama-server not found"), "atlas-local setup"),
    (OSError("[Errno 28] No space left on device"), "disk is full"),
    (RuntimeError("GatedRepoError: 401 Client Error"), "https://huggingface.co/org/some"),
    (ConnectionError("Max retries exceeded"), "internet connection"),
    (RuntimeError("ggml: failed to allocate buffer"), "ran out of memory"),
    (TimeoutError("timed out"), "too long"),
    (KitError("Shown as it is."), "Shown as it is."),
])
def test_errors_say_what_to_do(error, says):
    text = explain(error, _Spec)
    assert says in text and "Traceback" not in text


def test_missing_extra_and_full_disk(monkeypatch, tmp_path):
    monkeypatch.setattr("router.hotswap.errors.importlib.util.find_spec", lambda name: None)
    with pytest.raises(KitError, match="atlas-local add speech"):
        check_extra(_Spec)
    with pytest.raises(KitError, match="ATLAS_LOCAL_HOME"):
        check_disk(tmp_path / "not" / "there", 1e9, "Some model")


@pytest.mark.parametrize("text,att,routes", [
    ("Write a python function to add two numbers, then summarize it", [], ["text.coding", "text.summarization"]),
    ("Write a function that sorts a list and explain how it works.", [], ["text.coding"]),
    ("Paint me a picture of how the economy works", [], ["text.chat"]),
    ("In one sentence, what is the capital of France known for?", [], ["text.chat"]),
    ("In one sentence, what does this article say?", [], ["text.summarization"]),
    ("Transcribe my recording", [], ["speech.asr"]),
    ("Summarize this: \"Draw a cat, then animate it, he said.\"", [], ["text.summarization"]),
    ("What does she say in this? Give me the short version.", ["audio"], ["speech.asr", "text.summarization"]),
])
def test_planner_on_wordings_outside_the_benchmark(text, att, routes):
    assert RulePlanner().plan(text, att).routes() == routes


def test_thinking_stops_after_the_limit_and_the_answer_is_asked_for_directly(monkeypatch):
    from router.hotswap.workers.llama import LlamaWorker
    calls = []

    class Server:
        def chat(self, msgs, **kw):
            calls.append({**kw, "asked": msgs[-1]["content"]})
            return {"text": "" if kw["chat_template_kwargs"]["enable_thinking"] else "205", "n_tokens": 1,
                    "thinking": "3 h 25 min"}

    w = LlamaWorker.__new__(LlamaWorker)
    w.srv = Server()
    monkeypatch.setenv("HOTSWAP_THINK_S", "7")
    out = w.run({"messages": [{"role": "user", "content": "How long?"}], "think": True})
    assert "check this result" in out["note"]
    assert out["text"] == "205" and calls[0]["first_text_s"] == 7 and "first_text_s" not in calls[1]
    assert "3 h 25 min" in calls[1]["asked"] and "3 h 25 min" not in calls[0]["asked"]


def test_a_downloaded_model_starts_without_internet(monkeypatch, tmp_path):
    from types import SimpleNamespace

    pytest.importorskip("psutil")            # a kit requirement; the data checks run without it
    from router import serve
    from router.hotswap.workers.llama import LlamaWorker
    (tmp_path / "g/b").mkdir(parents=True)
    (tmp_path / "g/b/b.gguf").write_text("x")
    monkeypatch.setattr(serve, "MODELS_DIR", tmp_path)
    monkeypatch.setattr(serve, "resolve_gguf", lambda *a, **k: tmp_path / "g/b/b.gguf")
    spec = SimpleNamespace(key="b_q4", name="b", gguf={"repos": ["g/b"], "quant": ["b.gguf"], "mmproj": False}, opts={})
    LlamaWorker(spec).resolve()

    def offline(*a, **k):
        raise ConnectionError("offline")
    monkeypatch.setattr(serve, "resolve_gguf", offline)
    assert LlamaWorker(spec).resolve()[0] == (tmp_path / "g/b/b.gguf").resolve()


def test_planner_model_is_optional_and_needs_16_gb():
    path = ROOT / "kit/profiles/edge-16gb.yaml"
    plain, with_model = load_profile(path, budget_gb=12.6), load_profile(path, budget_gb=12.6, planner="llm")
    assert plain.planner_key is None and with_model.models[with_model.planner_key].name.startswith("Qwen3-4B")
    assert with_model.usable_gb < plain.usable_gb
    for route in ("text.chat", "text.coding", "text.reasoning", "vision.vqa", "speech.asr"):
        assert any(max(m.mem_gb for m in with_model.stages(e)) <= with_model.usable_gb for e in with_model.chain(route)), route
    with pytest.raises(ValueError, match="16 GB"):
        load_profile(ROOT / "kit/profiles/laptop-8gb.yaml", budget_gb=5, planner="llm")


def test_planner_model_keeps_the_words_the_user_pasted():
    import json

    from router.hotswap.planner import LLMPlanner

    class Server:
        def __init__(self, *steps):
            self.steps = [{"route": r, "instruction": i} for r, i in steps]

        def chat(self, messages, **kw):
            return {"text": json.dumps({"steps": self.steps, "facts": []})}

    notice = "The library will close for repairs from 3 to 17 May."
    ask = f"Summarize this in one sentence, then read it aloud:\n\n{notice}"
    one = LLMPlanner(Server(("text.summarization", "Summarize this in one sentence"))).plan(f"Summarize this:\n\n{notice}")
    two = LLMPlanner(Server(("text.summarization", "Summarize in one sentence"), ("speech.tts", "read it aloud"))).plan(ask)
    assert notice in one.steps[0].instruction and one.steps[0].input == "none"
    assert notice in two.steps[0].instruction and notice not in two.steps[1].instruction and two.steps[1].depends_on == ["p1"]
