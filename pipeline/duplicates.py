"""Which weight files a repo holds, and whether two repos hold the same ones.

The Hub gives the SHA-256 of every large file with the repo detail (?blobs=true), so a re-upload of
another repo's weights is found without downloading anything, whatever it is called and whether or not
its card names the source.
"""
from __future__ import annotations

import json
import re
from collections import Counter
from pathlib import Path

WEIGHT_EXT = (".safetensors", ".bin", ".pt", ".pth", ".ckpt", ".onnx", ".gguf", ".nemo", ".h5", ".msgpack",
              ".tflite", ".task", ".litertlm")
MIN_FILE = 100_000      # smaller LFS files (tokenizers, optimizer stubs) say nothing about weights


def weight_files(d: dict) -> list[list]:
    """[name, size, SHA-256 prefix] of every weight file in a Hub detail response (blobs=true)."""
    out = []
    for s in d.get("siblings") or []:
        lfs = s.get("lfs") or {}
        size = lfs.get("size") or s.get("size") or 0
        if s["rfilename"].lower().endswith(WEIGHT_EXT) and lfs.get("sha256") and size >= MIN_FILE:
            out.append([s["rfilename"], size, lfs["sha256"][:24]])
    return out


def main_files(row: dict) -> list[str]:
    """The safetensors files that hold the main network: root model files, else the Diffusers denoiser,
    else the largest file."""
    st = [f for f in row.get("files") or [] if f[0].endswith(".safetensors") and "lora" not in f[0].lower()]
    root = [f for f in st if re.fullmatch(r"(model|pytorch_model)(-\d+-of-\d+)?\.safetensors", f[0])]
    if root:
        sharded = [f for f in root if "-of-" in f[0]]
        return [f[0] for f in (sharded or root)]
    for d in ("transformer", "unet"):
        den = [f for f in st if re.fullmatch(d + r"/diffusion_pytorch_model(-\d+-of-\d+)?\.safetensors", f[0])]
        if den:
            sharded = [f for f in den if "-of-" in f[0]]
            return [f[0] for f in (sharded or den)]
    return [max(st, key=lambda f: f[1])[0]] if st else []


def file_set(row: dict) -> set[str]:
    return {f[2] for f in row.get("files") or []}


def main_hashes(row: dict) -> set[str]:
    st = set(main_files(row))
    if st:
        return {f[2] for f in row["files"] if f[0] in st}
    # no safetensors: every weight file of the most common format
    ext = Counter(f[0].rsplit(".", 1)[-1] for f in row.get("files") or []).most_common(1)
    return {f[2] for f in row.get("files") or [] if f[0].endswith("." + ext[0][0])} if ext else set()


def same_weights(a: dict, b: dict) -> bool:
    """The main weight files of each repo are, byte for byte, files of the other."""
    ma, mb = main_hashes(a), main_hashes(b)
    return bool(ma and mb) and ma <= file_set(b) and mb <= file_set(a)


class KnownWeights:
    """Weight files of the models already cataloged (data/lineage/hub.jsonl)."""

    def __init__(self, path: Path, catalog: set[str]) -> None:
        self.rows: dict[str, dict] = {}
        self.by_hash: dict[str, set[str]] = {}
        if path.exists():
            for line in path.read_text().splitlines():
                r = json.loads(line)
                if r.get("found") and r["model_id"] in catalog:
                    self.add(r)

    def add(self, row: dict) -> None:
        self.rows[row["model_id"]] = row
        for h in file_set(row):
            self.by_hash.setdefault(h, set()).add(row["model_id"])

    def twin(self, mid: str, created_at: str | None, files: list) -> str | None:
        """The cataloged model whose weights repo `mid` repeats. None when there is none, or when this repo
        is the older one (then it is the original, and belongs in the catalog)."""
        row = {"files": files}
        created = (created_at or "9")[:10]
        ids = {m for h in file_set(row) for m in self.by_hash.get(h, ()) if m != mid}
        ids = {m for m in ids if same_weights(row, self.rows[m])}
        if not ids or any(created < (self.rows[m].get("created_at") or "9") for m in ids):
            return None
        return min(ids, key=lambda m: (self.rows[m].get("created_at") or "9", m))
