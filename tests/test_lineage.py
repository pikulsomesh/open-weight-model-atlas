"""Unit tests for duplicate and derivative detection (pipeline/duplicates.py, tools/lineage_fetch.py, tools/build_lineage.py)."""
import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))

import build_lineage as bl  # noqa: E402
import lineage_fetch as lf  # noqa: E402

from pipeline.duplicates import KnownWeights, main_files, same_weights, weight_files  # noqa: E402


def row(mid, sha="a", created="2025-01-01", rel=None, params=1_000_000_000, dl=10, dtypes=None, files=None):
    return {"model_id": mid, "found": True, "id": mid, "sha": "c", "created_at": created, "downloads": dl,
            "relations": rel or {}, "relation_declared": None, "card_base": [], "params_total": params,
            "dtypes": dtypes or {"BF16": params}, "files": files or [["model.safetensors", 2_000_000_000, sha]]}


def run(rows, pairs=(), curated=None, catalog=None):
    atlas = {"records": [{"model_id": m} for m in catalog or [r["model_id"] for r in rows]]}
    return bl.classify(atlas, {r["model_id"]: r for r in rows}, list(pairs), curated or {})


def pair(a, b, eq, n, cos, dt="BF16/BF16", ta=200, tb=200):
    return {"a": a, "b": b, "tensors_a": ta, "tensors_b": tb, "tensors_common": min(ta, 60 if n > 10 else 200), "sampled": n, "shape_differs": 0,
            "equal": eq, "dtypes": [dt], "cos_median": cos, "cos_min": cos}


def test_weight_files_and_same_weights():
    d = {"siblings": [{"rfilename": "model.safetensors", "size": 134, "lfs": {"sha256": "f" * 64, "size": 5_000_000}},
                      {"rfilename": "tokenizer.model", "size": 500_000, "lfs": {"sha256": "e" * 64, "size": 500_000}},
                      {"rfilename": "small.bin", "size": 10, "lfs": {"sha256": "d" * 64, "size": 10}}]}
    assert weight_files(d) == [["model.safetensors", 5_000_000, "f" * 24]]
    a = {"files": [["model.safetensors", 9, "x"], ["model.fp16.safetensors", 5, "y"]]}
    assert main_files(a) == ["model.safetensors"]
    assert same_weights(a, {"files": [["model.safetensors", 9, "x"]]})
    # a bundle that contains another model is not that model
    assert not same_weights({"files": [["model-00001-of-00002.safetensors", 9, "x"], ["model-00002-of-00002.safetensors", 9, "z"]]},
                            {"files": [["model.safetensors", 9, "x"]]})
    assert not same_weights({"files": []}, {"files": []})


def test_weights_in_a_tar_count():
    # a speech model that ships an unchanged language model beside its own weights is not a copy of it
    d = {"siblings": [{"rfilename": "model.pth.tar", "size": 9_000_000_000, "lfs": {"sha256": "ab" * 32, "size": 9_000_000_000}}]}
    assert [f[0] for f in weight_files(d)] == ["model.pth.tar"]


def test_known_weights_twin(tmp_path):
    p = tmp_path / "hub.jsonl"
    p.write_text(json.dumps(row("org/x", "a" * 24, "2026-05-01")) + "\n" + json.dumps(row("gone/y", "b" * 24)) + "\n")
    k = KnownWeights(p, {"org/x"})

    def twin(sha, created, mid="me/copy"):
        return k.twin(mid, created, [["model.safetensors", 2_000_000_000, sha * 24]])
    assert twin("a", "2026-06-01T00:00:00Z") == "org/x"
    assert twin("a", "2026-04-01T00:00:00Z") is None       # older than the cataloged one: the original
    assert twin("b", "2026-06-01T00:00:00Z") is None       # its twin is not cataloged
    assert twin("a", "2026-06-01T00:00:00Z", "org/x") is None


def test_reupload_by_hash_keeps_the_original_distinct():
    m = run([row("Qwen/Qwen3-0.6B", "a", "2025-04-27", dl=5), row("me/Qwen3-0.6B", "a", "2025-06-01", dl=99)])
    assert m["Qwen/Qwen3-0.6B"]["kind"] == "original" and m["Qwen/Qwen3-0.6B"]["same_as"] is None
    assert m["me/Qwen3-0.6B"] | {"kind": "reupload", "same_as": "Qwen/Qwen3-0.6B", "evidence": "hash"} == m["me/Qwen3-0.6B"]


def test_duplicates_of_an_uncataloged_model_leave_one_distinct():
    rows = [row("org/x", "a", "2025-01-01"), row("a/x", "a", "2025-02-01", dl=1), row("b/x", "a", "2025-02-02", dl=9)]
    m = run(rows, catalog=["a/x", "b/x"])
    assert m["b/x"]["same_as"] is None and m["a/x"]["same_as"] == "b/x"
    assert m["a/x"]["base"] == m["b/x"]["base"] == "org/x"


def test_declared_kinds_and_roots():
    rows = [row("Qwen/Qwen3-4B-Base", "a"), row("Qwen/Qwen3-4B", "b", rel={"finetune": ["Qwen/Qwen3-4B-Base"]}),
            row("x/Hermes-4", "c", rel={"finetune": ["Qwen/Qwen3-4B"]}),
            row("x/Mix", "d", rel={"merge": ["Qwen/Qwen3-4B", "x/Hermes-4"]}),
            row("x/Qwen3-4B-FP8", "e", rel={"quantized": ["Qwen/Qwen3-4B"]}, dtypes={"I8": 1, "BF16": 1}),
            row("x/Full", "f", rel={"quantized": ["Qwen/Qwen3-4B"]})]
    m = run(rows)
    assert [m[r["model_id"]]["kind"] for r in rows] == ["original", "finetune", "finetune", "merge", "copy", "finetune"]
    assert m["Qwen/Qwen3-4B"]["same_publisher"] and not m["x/Hermes-4"]["same_publisher"]
    h = m["x/Hermes-4"]
    assert (h["root"], h["steps"], h["family"]) == ("Qwen/Qwen3-4B-Base", 2, "Qwen")
    assert m["x/Qwen3-4B-FP8"]["same_as"] == "Qwen/Qwen3-4B" and m["x/Hermes-4"]["same_as"] is None
    assert m["x/Mix"]["bases"] == ["Qwen/Qwen3-4B", "x/Hermes-4"]


def test_sampled_weights():
    rows = [row("org/base", "a", "2024-01-01"), row("b/cast", "b", "2024-02-01"), row("c/tuned", "c", "2024-03-01"),
            row("d/other", "d", "2024-04-01"), row("e/head", "e", "2024-05-01")]
    pairs = [pair("b/cast", "org/base", 60, 60, 1.0, "BF16/F32"), pair("c/tuned", "org/base", 1, 10, 0.998),
             pair("d/other", "org/base", 0, 10, 0.01), pair("e/head", "org/base", 60, 60, 1.0, ta=200, tb=230)]
    m = run(rows, pairs)
    assert m["b/cast"] | {"kind": "copy", "same_as": "org/base", "evidence": "sampled"} == m["b/cast"]
    # close weights alone do not make a little-known model the base, only a relative
    assert m["c/tuned"] | {"kind": "finetune", "base": None, "related_to": "org/base", "evidence": "weights"} == m["c/tuned"]
    assert m["d/other"]["kind"] == "original"
    assert m["e/head"]["kind"] == "finetune" and m["e/head"]["same_as"] is None
    assert bl.pair_verdict(pair("a", "b", 3, 3, 1.0)) is None     # too few tensors to say anything


def test_close_weights_name_a_base_others_build_on():
    kids = [row(f"p{i}/kid", f"k{i}", rel={"finetune": ["org/base"]}) for i in range(bl.MIN_BUILDERS)]
    m = run([row("org/base", "a", "2024-01-01"), row("c/tuned", "c", "2024-03-01"), *kids],
            [pair("c/tuned", "org/base", 1, 10, 0.998)])
    assert m["c/tuned"]["base"] == "org/base" and "related_to" not in m["c/tuned"]


def test_reupload_of_a_conversion_is_a_copy():
    m = run([row("openai/whisper-base", "a"), row("x/faster-whisper-base", "b", "2023-01-01"),
             row("y/faster-whisper-base", "b", "2023-02-01")])
    assert m["y/faster-whisper-base"] | {"kind": "copy", "same_as": "openai/whisper-base"} == m["y/faster-whisper-base"]


def test_unknown_and_curated():
    m = run([row("someone/llama-mystery", "a"), row("org/thing", "b")],
            curated={"models": {"org/thing": {"kind": "copy", "base": "x/thing", "reason": "card"}}})
    assert m["someone/llama-mystery"]["kind"] == "unknown"
    assert m["org/thing"]["kind"] == "copy" and m["org/thing"]["same_as"] is None


def test_casts():
    x = np.random.default_rng(0).normal(0, 0.02, 2048).astype("<f4")
    b = lf.to_bf16(x, False)
    assert lf.same_values("F32", x, "BF16", b) and lf.same_values("BF16", lf.to_bf16(x, True), "F32", x)
    assert lf.same_values("F32", x, "F16", x.astype("<f2"))
    assert not lf.same_values("F32", x * np.float32(1.002), "BF16", b)


def test_family_rules_come_from_the_site():
    r = bl.family_rules()
    assert bl.family_of(r, "Qwen/Qwen3-0.6B") == "Qwen" and bl.family_of(r, "GSAI-ML/LLaDA-8B") is None


class FakeHub:
    """Serves in-memory safetensors files by byte range."""

    def __init__(self, files):
        self.files, self.calls = files, 0

    def get(self, url, kind, rng=None, **_):
        self.calls += 1
        b = self.files.get(url.split("/resolve/")[0].split(".co/")[1] + "/" + url.rsplit("/", 1)[1])
        if b is None:
            return None
        body = b[rng[0]:rng[1] + 1] if rng else b
        return type("R", (), {"content": body, "json": lambda self: json.loads(body)})()


def safetensors(tensors, dtype):
    head, blob = {}, b""
    for n, a in tensors.items():
        raw = lf.to_bf16(a, False).tobytes() if dtype == "BF16" else a.astype(lf.NP[dtype]).tobytes()
        head[n] = {"dtype": dtype, "shape": list(a.shape), "data_offsets": [len(blob), len(blob) + len(raw)]}
        blob += raw
    h = json.dumps(head).encode()
    return len(h).to_bytes(8, "little") + h + blob


def test_compare_reads_the_same_tensors_in_both_repos():
    g = np.random.default_rng(1)
    t = {f"model.layers.{i}.mlp.up_proj.weight": g.normal(0, 0.02, (64, 100)).astype("<f4") for i in range(20)}
    tuned = {n: a + g.normal(0, 0.001, a.shape).astype("<f4") for n, a in t.items()}
    other = {n: g.normal(0, 0.02, a.shape).astype("<f4") for n, a in t.items()}
    hub = FakeHub({"o/base/model.safetensors": safetensors(t, "F32"), "o/cast/model.safetensors": safetensors(
        {n.removeprefix("model."): a for n, a in t.items()}, "BF16"),
        "o/tuned/model.safetensors": safetensors(tuned, "F32"), "o/other/model.safetensors": safetensors(other, "F32")})
    w = {m: lf.Weights(hub, row(m)) for m in ("o/base", "o/cast", "o/tuned", "o/other")}
    v = {m: bl.pair_verdict(lf.compare_pair(w[m], w["o/base"])) for m in ("o/cast", "o/tuned", "o/other")}
    assert v == {"o/cast": "recast", "o/tuned": "related", "o/other": "different"}
    assert lf.compare_pair(w["o/cast"], w["o/base"])["sampled"] == 20      # all of them on the second pass


def test_model_page_links_use_the_lineage():
    import build_model_links as ml

    recs = [{"model_id": m, "quant_method": "none", "sub_area": "text.chat", "family": m, "base_model": None}
            for m in ("org/a", "me/a", "me/b", "me/c")]
    lin = {"org/a": {"kind": "original", "base": None, "evidence": "none"},
           "me/a": {"kind": "reupload", "base": "org/a", "evidence": "hash"},
           "me/b": {"kind": "finetune", "base": "org/a", "evidence": "declared"},
           "me/c": {"kind": "finetune", "base": None, "evidence": "weights", "related_to": "org/a"}}
    links = ml.build_links(recs, lineage=lin)
    assert links["me/a"]["origin"] == {"kind": "reupload", "base": "org/a", "evidence": "hash"}
    assert "origin" not in links["me/b"] and links["me/b"]["base"][0][0] == "org/a"
    assert links["org/a"]["derived"]["n"] == 2
    assert "base" not in links["me/c"] and links["me/c"]["origin"]["related"][0] == "org/a"
