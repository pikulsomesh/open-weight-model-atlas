#!/usr/bin/env python3
"""Read how each mixture-of-experts (MoE) model's 4-bit GGUF file splits between expert and other weights.

For every MoE model in the atlas (params_active below params_total, or unknown because the config lists
experts), find a 4-bit GGUF file on the Hub and read only its header with ranged requests. The header gives
the exact bytes of the expert tensors, the bytes of everything else, and how many experts each token uses.
Those are the inputs of the partial-memory fit rule (docs/moe_partial_memory.md). No weights are downloaded.

Usage: python bench/moe/layout.py site/data/atlas.json bench/moe/layout.json [--only id,id] [--reuse bench/moe/layout.json]
--reuse keeps the sizes already read, so a routine refresh only asks the Hub about new models.
"""
from __future__ import annotations

import argparse
import concurrent.futures as cf
import datetime as dt
import json
import os
import re
import struct
import time
import urllib.error
import urllib.parse
import urllib.request

HF = "https://huggingface.co"
AREAS = ("text", "vision", "multimodal")
TASKS = ("text.", "vision.vqa", "vision.reasoning", "vision.ocr_document", "multimodal.")
MIN_PARAMS, MAX_PARAMS = 5e9, 2.0e11   # up to a 4-bit file of about 120 GB, past any memory size offered
# First match wins; all are about 4 to 5 bits per weight.
PREFS = ("Q4_K_M", "UD-Q4_K_XL", "Q4_K_XL", "Q4_K_S", "UD-Q4_K_M", "Q4_K_L", "Q4_0", "IQ4_XS", "IQ4_NL", "IQ4_M", "MXFP4", "F16")
# The tensors llama.cpp's --cpu-moe moves to system memory, plus the older one-tensor-per-expert files.
EXPERT = re.compile(r"\.ffn_(up|down|gate|gate_up)_(ch)?exps|\.ffn_(up|down|gate)\.\d+\.weight")


def _open(url: str, headers: dict | None = None, tries: int = 5):
    h = {"User-Agent": "open-weight-model-atlas"} | (headers or {})
    tok = os.environ.get("HF_TOKEN")
    if tok:
        h["Authorization"] = f"Bearer {tok}"
    for i in range(tries):
        try:
            return urllib.request.urlopen(urllib.request.Request(url, headers=h), timeout=60)
        except urllib.error.HTTPError as e:
            if e.code not in (429, 500, 502, 503, 504) or i == tries - 1:
                raise
        except (urllib.error.URLError, TimeoutError):
            if i == tries - 1:
                raise
        time.sleep(5 * 2 ** i)


def get_json(url: str):
    with _open(url) as r:
        return json.load(r)


class Remote:
    """Sequential reader over ranged requests (4 MiB at a time)."""
    STEP = 4 << 20

    def __init__(self, url):
        self.url, self.buf, self.start, self.pos, self.size = url, b"", 0, 0, None

    def read(self, n: int) -> bytes:
        while self.pos + n > self.start + len(self.buf):
            if self.pos > self.start:   # drop what is already parsed
                self.buf, self.start = self.buf[self.pos - self.start:], self.pos
            a = self.start + len(self.buf)
            with _open(self.url, {"Range": f"bytes={a}-{a + max(self.STEP, n) - 1}"}) as r:
                if r.status != 206:
                    raise ValueError("server ignored the range request")
                self.size = int(r.headers["Content-Range"].rsplit("/", 1)[1])
                got = r.read()
            if not got:
                raise EOFError(self.url)
            self.buf += got
        o = self.pos - self.start
        self.pos += n
        return self.buf[o:o + n]


SCALAR = {0: "<B", 1: "<b", 2: "<H", 3: "<h", 4: "<I", 5: "<i", 6: "<f", 7: "<?", 10: "<Q", 11: "<q", 12: "<d"}


def read_header(f) -> tuple[dict, list[tuple[str, int]]]:
    """(metadata, [(tensor name, bytes)]) of one GGUF file. Tensor bytes come from offset differences."""
    u32 = lambda: struct.unpack("<I", f.read(4))[0]
    u64 = lambda: struct.unpack("<Q", f.read(8))[0]
    string = lambda: f.read(u64()).decode("utf-8", "replace")

    def value(t):
        if t in SCALAR:
            return struct.unpack(SCALAR[t], f.read(struct.calcsize(SCALAR[t])))[0]
        if t == 8:
            return string()
        if t == 9:
            et, n = u32(), u64()
            if et in SCALAR and n > 4096:
                f.read(n * struct.calcsize(SCALAR[et]))
                return None
            out = [value(et) for _ in range(n)]
            return out if n <= 4096 else None
        raise ValueError(f"unknown GGUF value type {t}")

    if f.read(4) != b"GGUF":
        raise ValueError("not a GGUF file")
    if u32() < 2:
        raise ValueError("GGUF v1 is not supported")
    n_tensors, n_kv = u64(), u64()
    meta = {}
    for _ in range(n_kv):
        k = string()
        meta[k] = value(u32())
    infos = []
    for _ in range(n_tensors):
        name = string()
        f.read(8 * u32())
        u32()
        infos.append((u64(), name))
    align = meta.get("general.alignment") or 32
    data_start = (f.pos + align - 1) // align * align
    infos.sort()
    ends = [o for o, _ in infos[1:]] + [f.size - data_start]
    return meta, [(name, end - off) for (off, name), end in zip(infos, ends)]


def pick_file(files: list[str]) -> tuple[str, list[str]] | None:
    """(4-bit label, shard names) of the preferred 4-bit file in a repository listing."""
    g = [f for f in files if f.lower().endswith(".gguf") and not re.search(r"mmproj|imatrix|draft|dflash|eagle|mtp[-_./]|-ple-", f, re.I)]
    for p in PREFS:
        if p == "F16" and not any("gpt-oss" in f.lower() for f in g):
            continue   # gpt-oss "F16" files keep the native 4-bit experts
        hit = sorted(f for f in g if re.search(rf"(?<![A-Za-z0-9]){re.escape(p)}(?![A-Za-z0-9_])", f, re.I))
        if not hit:
            continue
        m = re.search(r"-00001-of-(\d+)\.gguf$", hit[0])
        if m:
            stem = hit[0][:m.start()]
            shards = [f for f in hit if f.startswith(stem + "-0")]
            if len(shards) != int(m.group(1)):
                continue
            return p, shards
        singles = [f for f in hit if not re.search(r"-\d{5}-of-\d{5}\.gguf$", f)]
        if singles:
            return p, [min(singles, key=len)]
    return None


def gguf_repos(mid: str) -> list[str]:
    q = urllib.parse.urlencode([("filter", f"base_model:quantized:{mid}"), ("filter", "gguf"), ("sort", "downloads"), ("limit", "12")])
    out = [m["id"] for m in get_json(f"{HF}/api/models?{q}")]
    return [mid] + out


def layout(mid: str) -> dict:
    status = "no 4-bit GGUF found"
    for repo in gguf_repos(mid):
        try:
            info = get_json(f"{HF}/api/models/{repo}")
        except urllib.error.HTTPError:
            continue
        pick = pick_file([s["rfilename"] for s in info.get("siblings") or []])
        if not pick:
            continue
        label, shards = pick
        meta, tensors, size = {}, [], 0
        try:
            for s in shards:
                f = Remote(f"{HF}/{repo}/resolve/{info['sha']}/{urllib.parse.quote(s)}")
                m, t = read_header(f)
                meta = meta or m
                tensors += t
                size += f.size
        except (urllib.error.HTTPError, ValueError, EOFError) as e:
            print(f"  {repo}: {type(e).__name__} {e}", flush=True)
            continue
        arch = meta.get("general.architecture")
        n, used = meta.get(f"{arch}.expert_count"), meta.get(f"{arch}.expert_used_count")
        exp = sum(b for name, b in tensors if EXPERT.search(name))
        if not exp or not n or not used:
            print(f"  {repo}: {shards[0]} has no expert tensors (arch {arch}, {n} experts)", flush=True)
            status = "no expert tensors in the GGUF"
            continue   # a draft model or a helper file; try the next repository
        rest = sorted(((b, name) for name, b in tensors if not EXPERT.search(name)), reverse=True)
        return {"model_id": mid, "status": "ok", "repo": repo, "revision": info["sha"], "files": shards, "quant": label, "arch": arch,
                "file_bytes": size, "expert_bytes": exp, "other_bytes": size - exp, "expert_count": n, "expert_used": used,
                "layers": meta.get(f"{arch}.block_count"), "largest_other": [[name, b] for b, name in rest[:4]]}
    return {"model_id": mid, "status": status}


def candidates(atlas: dict) -> list[str]:
    out = {}
    for r in atlas["records"]:
        p, a = r.get("params_total"), r.get("params_active")
        if r["quant_method"] != "none" or r["area"] not in AREAS or not p or not MIN_PARAMS <= p <= MAX_PARAMS:
            continue
        if not any(s.startswith(TASKS) for s in [r["sub_area"], *(r.get("secondary_sub_areas") or [])]):
            continue
        if a is None or a < p:
            out[r["model_id"]] = 1
    return sorted(out)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("atlas")
    ap.add_argument("out")
    ap.add_argument("--only", default="")
    ap.add_argument("--reuse", default="")
    a = ap.parse_args()
    known = {r["model_id"]: r for r in json.load(open(a.reuse))["models"] if r["status"] == "ok"} if a.reuse else {}
    ids = [i for i in a.only.split(",") if i] or candidates(json.load(open(a.atlas)))

    def one(mid):
        if mid in known:
            return known[mid]
        try:
            return layout(mid)
        except Exception as e:  # one unreadable repository must not lose the rest
            return {"model_id": mid, "status": f"error: {type(e).__name__}: {e}"}

    with cf.ThreadPoolExecutor(6) as ex:
        rows = list(ex.map(one, ids))
    for r in rows:
        print(r["model_id"], r["status"], r.get("quant"), *(round(r[k] / 1e9, 2) for k in ("file_bytes", "expert_bytes", "other_bytes") if k in r), flush=True)
    doc = {"generated_at": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"), "evidence_level": "PUBLISHED",
               "source": "GGUF file headers on the Hugging Face Hub", "models": rows}
    json.dump(doc, open(a.out, "w"), indent=1)
    # Printed too, because the job log is readable where artifacts are not.
    print("LAYOUT_BEGIN")
    for r in rows:
        print("LAYOUT " + json.dumps(r, separators=(",", ":")))
    print("LAYOUT_END " + doc["generated_at"], flush=True)


if __name__ == "__main__":
    main()
