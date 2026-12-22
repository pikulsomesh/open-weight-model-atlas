import pathlib
import struct
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "bench" / "moe"))
import layout  # noqa: E402


def _s(x):
    b = x.encode()
    return struct.pack("<Q", len(b)) + b


class _File:
    def __init__(self, data):
        self.data, self.pos, self.size = data, 0, len(data)

    def read(self, n):
        self.pos += n
        return self.data[self.pos - n:self.pos]


def test_header_splits_expert_and_other_bytes():
    tensors = [("token_embd.weight", 0), ("blk.0.ffn_down_exps.weight", 64), ("blk.0.ffn_down_shexp.weight", 320)]
    kv = _s("general.architecture") + struct.pack("<I", 8) + _s("qwen3moe") + _s("qwen3moe.expert_count") + struct.pack("<II", 4, 128)
    kv += _s("tokenizer.ggml.scores") + struct.pack("<IIQ", 9, 6, 5000) + b"\0" * 20000
    head = b"GGUF" + struct.pack("<IQQ", 3, len(tensors), 3) + kv
    for name, off in tensors:
        head += _s(name) + struct.pack("<I", 1) + struct.pack("<Q", 8) + struct.pack("<IQ", 0, off)
    head += b"\0" * (-len(head) % 32)
    meta, got = layout.read_header(_File(head + b"\0" * 352))
    assert meta["qwen3moe.expert_count"] == 128
    assert dict(got) == {"token_embd.weight": 64, "blk.0.ffn_down_exps.weight": 256, "blk.0.ffn_down_shexp.weight": 32}
    assert [bool(layout.EXPERT.search(n)) for n, _ in tensors] == [False, True, False]   # the shared expert is always used


def test_pick_file_prefers_q4_k_m_and_whole_shard_sets():
    assert layout.pick_file(["a-Q8_0.gguf", "a-Q4_0.gguf", "a-Q4_K_M.gguf", "mmproj-Q4_K_M.gguf"]) == ("Q4_K_M", ["a-Q4_K_M.gguf"])
    assert layout.pick_file(["a-Q4_K_M-00001-of-00002.gguf", "a-IQ4_XS.gguf"]) == ("IQ4_XS", ["a-IQ4_XS.gguf"])
    two = ["q/a-Q4_K_M-00001-of-00002.gguf", "q/a-Q4_K_M-00002-of-00002.gguf"]
    assert layout.pick_file(two[::-1]) == ("Q4_K_M", two)
    assert layout.pick_file(["a-F16.gguf"]) is None
    assert layout.pick_file(["MTP/dflash-a-Q4_K_M.gguf", "a-UD-Q4_K_XL.gguf"]) == ("UD-Q4_K_XL", ["a-UD-Q4_K_XL.gguf"])


def test_site_file_keeps_only_readable_models():
    sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
    from tools.build_moe_fit import build
    ok = {"model_id": "a/b", "status": "ok", "file_bytes": 20_000_000_000, "expert_bytes": 18_000_000_000, "expert_used": 8, "expert_count": 128,
          "quant": "Q4_K_M", "repo": "a/b-GGUF", "files": ["b-Q4_K_M.gguf"], "largest_other": [["per_layer_token_embd.weight", 1_500_000_000], ["output.weight", 200_000_000]]}
    d = build({"generated_at": "2026-12-22T00:00:00Z", "models": [ok, {"model_id": "c/d", "status": "no 4-bit GGUF found"}]}, {"min_cached_share": 0.5})
    assert list(d["models"]) == ["a/b"]
    assert d["models"]["a/b"] | {} == {"file_gb": 20.0, "expert_gb": 18.0, "lookup_gb": 1.5, "active_share": 0.0625, "quant": "Q4_K_M", "repo": "a/b-GGUF", "file": "b-Q4_K_M.gguf"}
