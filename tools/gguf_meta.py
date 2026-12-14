"""Read GGUF header metadata (quantization type, importance-matrix calibration) of the files used in the ACL RQ2
quantization study, without downloading the weights: HTTP range requests on the Hugging Face resolve URL, then a
minimal parse of the GGUF key-value section (spec: ggml/docs/gguf.md). Runs on GitHub Actions (gguf-meta.yml).

  python tools/gguf_meta.py --out docs/reports/gguf_meta.csv

File list: every (repo, file) in curated/quant_retention_measured.csv, docs/reports/ifeval_recheck_run*.csv and
docs/reports/gpqa_run*.csv. Output columns: repo, file, file_type, quantization_version, imatrix_file,
imatrix_dataset, imatrix_entries, imatrix_chunks, has_imatrix, n_kv, status.
"""
from __future__ import annotations

import argparse
import csv
import glob
import os
import struct
import time
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
T_U8, T_I8, T_U16, T_I16, T_U32, T_I32, T_F32, T_BOOL, T_STR, T_ARR, T_U64, T_I64, T_F64 = range(13)
SIZES = {T_U8: 1, T_I8: 1, T_U16: 2, T_I16: 2, T_U32: 4, T_I32: 4, T_F32: 4, T_BOOL: 1, T_U64: 8, T_I64: 8, T_F64: 8}
FMT = {T_U8: "<B", T_I8: "<b", T_U16: "<H", T_I16: "<h", T_U32: "<I", T_I32: "<i", T_F32: "<f", T_BOOL: "<?",
       T_U64: "<Q", T_I64: "<q", T_F64: "<d"}
KEEP = {"general.file_type": "file_type", "general.quantization_version": "quantization_version",
        "quantize.imatrix.file": "imatrix_file", "quantize.imatrix.dataset": "imatrix_dataset",
        "quantize.imatrix.entries_count": "imatrix_entries", "quantize.imatrix.chunks_count": "imatrix_chunks"}


class Remote:
    """Reads a remote file in growing chunks (range requests)."""

    def __init__(self, url, token):
        self.url, self.token, self.buf, self.pos = url, token, b"", 0

    def _fetch(self, end):
        if end <= len(self.buf):
            return
        want = max(end, 2 * len(self.buf), 1 << 20)
        req = urllib.request.Request(self.url, headers={"Range": f"bytes={len(self.buf)}-{want - 1}"})
        if self.token:
            req.add_header("Authorization", f"Bearer {self.token}")
        for k in range(5):
            try:
                with urllib.request.urlopen(req, timeout=60) as r:
                    self.buf += r.read()
                return
            except Exception:  # noqa: BLE001
                if k == 4:
                    raise
                time.sleep(5 * 2 ** k)

    def read(self, n):
        self._fetch(self.pos + n)
        b = self.buf[self.pos:self.pos + n]
        self.pos += n
        return b

    def unpack(self, fmt):
        return struct.unpack(fmt, self.read(struct.calcsize(fmt)))[0]

    def string(self):
        return self.read(self.unpack("<Q")).decode("utf-8", "replace")


def value(r, t):
    if t == T_STR:
        return r.string()
    if t == T_ARR:
        et, n = r.unpack("<I"), r.unpack("<Q")
        if et == T_STR:
            for _ in range(n):
                r.string()
        elif et == T_ARR:
            raise ValueError("nested arrays not supported")
        else:
            r.read(SIZES[et] * n)        # skip (tokenizer vocab etc.); never kept
        return f"<array {n}>"
    return r.unpack(FMT[t])


def header(repo, file, token):
    r = Remote(f"https://huggingface.co/{repo}/resolve/main/{file}", token)
    if r.read(4) != b"GGUF":
        raise ValueError("not a GGUF file")
    ver = r.unpack("<I")
    r.unpack("<Q")                       # tensor count
    n_kv = r.unpack("<Q")
    out = {"gguf_version": ver, "n_kv": n_kv}
    for _ in range(n_kv):
        key = r.string()
        t = r.unpack("<I")
        v = value(r, t)
        if key in KEEP:
            out[KEEP[key]] = v
    return out


def files():
    seen = []
    p = ROOT / "curated" / "quant_retention_measured.csv"
    for row in csv.DictReader(p.open()):
        f = row["variant_file"]
        if f and f.endswith(".gguf"):
            seen.append((row["variant_repo_id"], f))
    for p in glob.glob(str(ROOT / "docs/reports/ifeval_recheck_run*.csv")):
        for row in csv.DictReader(open(p)):
            if row.get("variant_file", "").endswith(".gguf"):
                seen.append((row["variant_repo"], row["variant_file"]))
    for p in glob.glob(str(ROOT / "docs/reports/gpqa_run*.csv")):
        for row in csv.DictReader(open(p)):
            if row.get("file", "").endswith(".gguf"):
                seen.append((row["repo"], row["file"]))
    return sorted(set(seen))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    ap.add_argument("--limit", type=int, default=0)
    a = ap.parse_args()
    token = os.environ.get("HF_TOKEN") or None
    fl = files()[: a.limit or None]
    cols = ["repo", "file", "file_type", "quantization_version", "imatrix_file", "imatrix_dataset", "imatrix_entries",
            "imatrix_chunks", "has_imatrix", "n_kv", "status"]
    rows = []
    for repo, f in fl:
        try:
            h = header(repo, f, token)
            h.update(repo=repo, file=f, status="ok",
                     has_imatrix=any(k in h for k in ("imatrix_file", "imatrix_dataset", "imatrix_entries")))
        except Exception as e:  # noqa: BLE001
            h = {"repo": repo, "file": f, "status": f"error: {type(e).__name__}: {str(e)[:120]}"}
        rows.append(h)
        print(repo, f, h.get("has_imatrix"), h.get("imatrix_dataset", ""), h["status"], flush=True)
    Path(a.out).parent.mkdir(parents=True, exist_ok=True)
    with open(a.out, "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=cols, extrasaction="ignore")
        w.writeheader()
        w.writerows(rows)
    print(f"{len(rows)} files, {sum(1 for r in rows if r['status'] == 'ok')} ok")


if __name__ == "__main__":
    main()
