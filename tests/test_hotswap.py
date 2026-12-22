"""Offline tests for the hot-swap engine (router/hotswap): planner, session packet, slot
policies, engine in simulation mode, and the HTTP server with mock workers."""
import json
import threading
import urllib.request

import pytest

from router.hotswap.engine import Engine
from router.hotswap.kit import load_kit
from router.hotswap.planner import RulePlanner, split_clauses
from router.hotswap.session import Session, build_packet
from router.hotswap.slots import SlotManager, VirtualClock
from router.hotswap.workers.mock import MockWorker, PageCache


@pytest.mark.parametrize("text,att,routes", [
    ("Help me write a prompt for an image of a lighthouse in watercolor style.", [], ["text.chat"]),
    ("Great, now generate the image.", [], ["imagegen.t2i"]),
    ("Looks good. Now turn it into a short video where the waves crash.", [], ["video.i2v"]),
    ("What's in this photo?", ["image"], ["vision.vqa"]),
    ("Transcribe this.", ["audio"], ["speech.asr"]),
    ("Say the summary out loud.", [], ["speech.tts"]),
    ("Describe this photo, then make a watercolor style illustration of the same scene, and read the description aloud.",
     ["image"], ["vision.vqa", "imagegen.t2i", "speech.tts"]),
    ("Write a Python function that returns his name.", [], ["text.coding"]),
    ("What is the total on this receipt?", ["image"], ["vision.ocr_document"]),
])
def test_rule_planner_routes(text, att, routes):
    assert RulePlanner().plan(text, att).routes() == routes


def test_plan_dataflow_and_facts():
    p = RulePlanner().plan("Describe this photo, then read the description aloud", ["image"])
    assert [s.input for s in p.steps] == ["user:image", "step:p1"]
    f = RulePlanner().plan("My dog is named Biscuit. Draw him in pixel-art style.").facts
    assert "style: pixel-art" in f and any("Biscuit" in x for x in f)
    assert split_clauses("ok thanks. Draw a cat") == ["Draw a cat"]


def _session():
    s = Session("t")
    s.pin(["style: watercolor"])
    for i in range(8):
        s.add_turn("user", f"question {i} " + "word " * 40)
        s.add_turn("assistant", f"answer {i} " + "word " * 40, route="text.chat")
    s.add_turn("user", "which style?")
    return s


@pytest.mark.parametrize("strategy", ["none", "last", "full", "packet"])
def test_packet_fits_budget(strategy):
    pk = build_packet(_session(), "which style?", strategy=strategy, budget_tokens=500)
    assert sum(pk.parts.values()) <= 500
    if strategy == "packet":
        assert "watercolor" in pk.context          # pinned facts survive trimming
    if strategy == "none":
        assert pk.context == ""


def _slots(policy, prefetch="none", budget=16.0):
    kit = load_kit(budget_gb=budget)
    cache = PageCache(4.0)
    return SlotManager(kit, lambda s: MockWorker(s, cache, sleep=False), policy=policy, prefetch=prefetch,
                       clock=VirtualClock(), warm_fn=cache.touch)


def test_policies_respect_budget():
    seq = ["qwen3_4b", "sd_turbo", "ltx_te", "ltx_dit", "qwen3_4b", "internvl3_2b", "kokoro_82m", "qwen25_coder_7b"]
    for pol in ("cold", "lru1", "lru", "group", "cost", "belady"):
        sm = _slots(pol)
        for i, k in enumerate(seq):
            sm.set_future(seq[i:])
            sm.ensure(k)
            assert sm.used_gb <= sm.kit.usable_gb + 1e-9, pol
            sm.after_step(k, None)
        if pol == "cold":
            assert sm.resident() == []
        if pol == "lru1":
            assert len(sm.resident()) == 1


def test_belady_and_cost_beat_cold_on_repeats():
    seq = ["qwen3_4b", "kokoro_82m", "qwen3_4b", "kokoro_82m", "qwen3_4b"] * 3
    tot = {}
    for pol in ("cold", "lru", "cost", "belady"):
        sm = _slots(pol)
        for i, k in enumerate(seq):
            sm.set_future(seq[i:])
            sm.ensure(k)
            sm.after_step(k, None)
        tot[pol] = sm.clock()
    assert tot["belady"] <= tot["cost"] <= tot["cold"]
    assert tot["lru"] < tot["cold"]


def test_preload_in_virtual_time():
    sm = _slots("lru", prefetch="preload")
    sm.ensure("qwen3_4b")
    sm.prefetch_next("kokoro_82m")
    t0 = sm.clock()
    _, info = sm.ensure("kokoro_82m")
    assert info.hit and sm.clock() - t0 <= sm.kit.models["kokoro_82m"].load_cold_s + 1e-9


def test_engine_sim_session(tmp_path):
    img = tmp_path / "p.png"
    img.write_bytes(b"\x89PNG fake")
    e = Engine.create(mode="sim", sessions_dir=tmp_path / "s", log=lambda m: None)
    e.turn("s1", "Help me write a prompt for an image of a lighthouse in watercolor style.")
    r2 = e.turn("s1", "Great, now generate the image.")
    r3 = e.turn("s1", "Now animate it.")
    r4 = e.turn("s1", "Describe this photo, then read the description aloud", [{"kind": "image", "path": str(img)}])
    assert [s.route for s in r2.steps] == ["imagegen.t2i"] and r2.steps[0].artifact
    assert "watercolor" in r2.steps[0].prompt_used
    assert r3.steps[0].model == "ltx_video" and len(r3.steps[0].hits) == 2 and not r3.steps[0].error
    assert [s.route for s in r4.steps] == ["vision.vqa", "speech.tts"]
    s = e.store.get("s1")
    assert s.pinned_facts == ["style: watercolor"]
    assert json.loads((tmp_path / "s" / "s1" / "session.json").read_text())["schema"] == "atlas-session/0.1"


def test_memory_none_breaks_cross_turn_reference(tmp_path):
    e = Engine.create(mode="sim", memory="none", sessions_dir=tmp_path, log=lambda m: None)
    e.turn("s", "Make a picture of a red fox.")
    r = e.turn("s", "Now animate it.")
    assert r.steps[0].error and "needs a picture" in r.steps[0].error


def test_server_mock_roundtrip(tmp_path):
    from http.server import ThreadingHTTPServer

    from router.hotswap.server import make_handler
    e = Engine.create(mode="mock", sessions_dir=tmp_path / "s", log=lambda m: None, speed=0.0)
    srv = ThreadingHTTPServer(("127.0.0.1", 0), make_handler(e, set(), tmp_path))
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    base = f"http://127.0.0.1:{srv.server_address[1]}"

    def post(path, obj):
        req = urllib.request.Request(base + path, json.dumps(obj).encode(), {"Content-Type": "application/json"})
        return json.loads(urllib.request.urlopen(req).read())

    r = post("/v1/chat/completions", {"model": "auto", "atlas": {"session_id": "k1"},
                                      "messages": [{"role": "user", "content": "Draw a castle in pixel-art style"}]})
    assert r["atlas"]["route"] == "imagegen.t2i" and r["atlas"]["artifacts"]
    art = r["atlas"]["artifacts"][0]["id"]
    assert urllib.request.urlopen(f"{base}/atlas/artifact/k1/{art}").status == 200
    st = json.loads(urllib.request.urlopen(base + "/atlas/status").read())
    assert "sd_turbo" in [m["key"] for m in st["resident"]]
    d = post("/atlas/route", {"text": "transcribe this then summarize it", "attachments": ["audio"]})
    assert [s["route"] for s in d["plan"]] == ["speech.asr", "text.summarization"]
    srv.shutdown()


PROFILE = """schema: atlas-kit-profile/0.1
routes:
  text.chat:
  - atlas_model_id: microsoft/Phi-4-mini-instruct
    license_id: MIT
    run: {runner: llama.cpp, repo: bartowski/microsoft_Phi-4-mini-instruct-GGUF,
          file: microsoft_Phi-4-mini-instruct-Q4_K_M.gguf, quant: Q4_K_M, disk_gb: 2.5, min_mem_gb: 3.5}
  vision.vqa:
  - atlas_model_id: OpenGVLab/InternVL2_5-4B
    run: {runner: llama.cpp, repo: x/InternVL2_5-4B-GGUF, file: InternVL2_5-4B-Q4_K_M.gguf, quant: Q4_K_M, disk_gb: 2.6}
  speech.tts:
  - atlas_model_id: KittenML/kitten-tts-nano-0.8
    run: {runner: auto}
"""


def test_profile_and_static_and_data_url(tmp_path):
    from http.server import ThreadingHTTPServer

    from router.hotswap.kit import load_profile
    from router.hotswap.server import make_handler
    (tmp_path / "p.yaml").write_text(PROFILE)
    kit = load_profile(tmp_path / "p.yaml", budget_gb=8)
    assert kit.routes["text.chat"] == ["microsoft_phi_4_mini_instruct_q4_k_m"]
    assert kit.models["opengvlab_internvl2_5_4b_q4_k_m"].gguf["mmproj"] is True
    assert kit.skipped == ["speech.tts:KittenML/kitten-tts-nano-0.8"]
    site = tmp_path / "site"
    (site / "demo").mkdir(parents=True)
    (site / "demo" / "index.html").write_text("<p>demo</p>")
    e = Engine.create(mode="mock", kit=kit, sessions_dir=tmp_path / "s", log=lambda m: None, speed=0.0)
    srv = ThreadingHTTPServer(("127.0.0.1", 0), make_handler(e, set(), tmp_path, site))
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    base = f"http://127.0.0.1:{srv.server_address[1]}"
    assert b"demo" in urllib.request.urlopen(base + "/demo/").read()
    body = {"model": "auto", "messages": [{"role": "user", "content": "What's in this photo?"}],
            "atlas": {"session_id": "k2", "attachments": [{"kind": "image", "name": "x.png",
                                                            "data_url": "data:image/png;base64,iVBORw0KGgo="}]}}
    req = urllib.request.Request(base + "/v1/chat/completions", json.dumps(body).encode(), {"Content-Type": "application/json"})
    r = json.loads(urllib.request.urlopen(req).read())
    assert r["atlas"]["route"] == "vision.vqa" and r["atlas"]["model"] == "opengvlab_internvl2_5_4b_q4_k_m"
    srv.shutdown()
