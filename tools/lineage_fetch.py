"""Collect the evidence for "which catalog entries are the same model, or made from another one".

    python tools/lineage_fetch.py [--atlas site/data/atlas.json] [--out data/lineage] [--full]

Runs in GitHub Actions (.github/workflows/lineage.yml); needs the Hugging Face Hub. Incremental: a repo
already in hub.jsonl is not fetched again unless --full is given. Nothing is decided here and
nothing in the catalog changes; tools/build_lineage.py turns this evidence into site/data/lineage.json.

Step 1, hub.jsonl: one Hub detail call per catalog model and, repeatedly, per declared base model that
is not in the catalog. Keeps the declared relations (base_model:<relation>:<id> tags), the plain
base_model of the card, the current repo id (a renamed repo answers under its new id) and the size and
SHA-256 of every weight file as the Hub stores it. Equal hashes mean the same file, byte for byte.

Step 2, pairs.jsonl: sampled weights, for pairs that hashes cannot settle (a re-saved or re-cast copy
has other hashes). Pairs compared, all safetensors: a model and its declared base with the same
parameter count; two repos with the same name; and a model without a declared base against up to three
others of exactly the same size (oldest, most downloaded, oldest with the most common publisher).
Up to K tensors present in both are picked by a hash of the tensor name (so the pick is the same in every
repo), and N consecutive values from the middle of each are read with HTTP range requests. If all K
agree, a second, larger sample is read before the pair is called equal.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import struct
import sys
import threading
import time
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import numpy as np
import requests

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from pipeline._env import get_key  # noqa: E402
from pipeline.common import USER_AGENT, log  # noqa: E402

HF = "https://huggingface.co"
WEIGHT_EXT = (".safetensors", ".bin", ".pt", ".pth", ".ckpt", ".onnx", ".gguf", ".nemo", ".h5", ".msgpack",
              ".tflite", ".task", ".litertlm")
MIN_FILE = 100_000                    # smaller LFS files (tokenizers, optimizer stubs) say nothing about weights
K1, K2, N = 10, 60, 2048              # tensors in the first and second sample, values per tensor
NP = {"F64": "<f8", "F32": "<f4", "F16": "<f2", "BF16": "<u2"}
WIDTH = {"F64": 8, "F32": 4, "F16": 2, "BF16": 2}


class Hub:
    """Threaded client with one request pace per kind of call (the Hub limits API and file calls apart)."""

    def __init__(self, token: str | None, api_s: float = 0.31, file_s: float = 0.08) -> None:
        self.h = {"User-Agent": USER_AGENT, **({"Authorization": f"Bearer {token}"} if token else {})}
        self.pace = {"api": api_s, "file": file_s}
        self.next = {"api": 0.0, "file": 0.0}
        self.lock = threading.Lock()
        self.local = threading.local()
        self.calls: Counter = Counter()

    def get(self, url: str, kind: str, rng: tuple[int, int] | None = None, **params) -> requests.Response | None:
        s = getattr(self.local, "s", None)
        if s is None:
            s = self.local.s = requests.Session()
            s.headers.update(self.h)
        hdr = {"Range": f"bytes={rng[0]}-{rng[1]}"} if rng else {}
        for attempt in range(5):
            with self.lock:
                t = max(time.time(), self.next[kind])
                self.next[kind] = t + self.pace[kind]
                self.calls[kind] += 1
            time.sleep(max(0.0, t - time.time()))
            try:
                r = s.get(url, headers=hdr, params=params or None, timeout=60, stream=bool(rng))
                if rng and r.status_code == 200:      # server ignored the range: do not pull the whole file
                    r.close()
                    return None
                if r.status_code in (200, 206):
                    _ = r.content
                    return r
                if r.status_code == 429 or r.status_code >= 500:
                    w = r.headers.get("Retry-After", "")
                    wait = float(w) if w.replace(".", "").isdigit() else 5 * 2 ** attempt
                    with self.lock:
                        self.next[kind] = max(self.next[kind], time.time() + min(wait, 300))
                    continue
                return None                            # 401 / 403 gated, 404 gone
            except requests.RequestException:
                time.sleep(2 * 2 ** attempt)
        return None


# ------------------------------------------------------------------------------------ step 1

def detail(hub: Hub, mid: str) -> dict:
    r = hub.get(f"{HF}/api/models/{mid}", "api", blobs="true")
    if r is None:
        return {"model_id": mid, "found": False}
    d = r.json()
    card = d.get("cardData") or {}
    rel: dict[str, list[str]] = defaultdict(list)
    for t in d.get("tags") or []:
        p = t.split(":", 2)
        if len(p) == 3 and p[0] == "base_model":
            rel[p[1]].append(p[2])
    cb = card.get("base_model")
    files = [[s["rfilename"], (s.get("lfs") or {}).get("size") or s.get("size") or 0,
              ((s.get("lfs") or {}).get("sha256") or "")[:24]]
             for s in d.get("siblings") or [] if s["rfilename"].lower().endswith(WEIGHT_EXT)]
    st = d.get("safetensors") or {}
    return {"model_id": mid, "found": True, "id": d.get("id") or mid, "sha": d.get("sha"),
            "created_at": (d.get("createdAt") or "")[:10] or None,
            "downloads": d.get("downloads"), "gated": bool(d.get("gated")),
            "pipeline_tag": d.get("pipeline_tag"), "library_name": d.get("library_name"),
            "relations": dict(rel), "relation_declared": card.get("base_model_relation"),
            "card_base": [cb] if isinstance(cb, str) else [str(x) for x in cb or []],
            "params_total": st.get("total"), "dtypes": st.get("parameters") or {},
            "files": [f for f in files if f[2] and f[1] >= MIN_FILE]}


def fetch_all(hub: Hub, ids: list[str], known: dict[str, dict], workers: int) -> dict[str, dict]:
    """Details of ids, then of every declared base not yet known, until the chains end."""
    out, todo = dict(known), [i for i in ids if i not in known]
    for depth in range(8):
        with ThreadPoolExecutor(workers) as ex:
            for i, row in enumerate(ex.map(lambda m: detail(hub, m), todo)):
                out[row["model_id"]] = row
                if i % 500 == 499:
                    log(f"lineage: depth {depth}: {i + 1}/{len(todo)}")
        bases = {b for r in out.values() for ids_ in [*(r.get("relations") or {}).values(), r.get("card_base") or []]
                 for b in ids_ if re.fullmatch(r"[\w.-]+/[\w.-]+", b)}
        todo = sorted(bases - set(out))
        log(f"lineage: depth {depth} done, {len(out)} repos, {len(todo)} new bases")
        if not todo:
            break
    return out


# ------------------------------------------------------------------------------------ step 2

def norm_name(mid: str) -> str:
    n = re.sub(r"[_.\s]+", "-", mid.split("/")[-1].lower())
    n = re.sub(r"^meta-(?=llama)", "", n)
    return re.sub(r"-(hf|diffusers|transformers|safetensors|fp16|bf16)$", "", n)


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


def size_key(row: dict) -> tuple | None:
    if (row.get("params_total") or 0) >= 1_000_000:
        return ("params", row["params_total"])
    mf = set(main_files(row))
    b = sum(f[1] for f in row.get("files") or [] if f[0] in mf)
    return ("bytes", b) if b >= 2_000_000 else None


def file_set(row: dict) -> set[str]:
    return {f[2] for f in row.get("files") or []}


def candidate_pairs(hub_rows: dict[str, dict], catalog: set[str]) -> dict[tuple[str, str], str]:
    """(model, other) -> why they are compared. Pairs whose main files already hash equal are skipped."""
    rows = {m: r for m, r in hub_rows.items() if r.get("found") and main_files(r)}
    pairs: dict[tuple[str, str], str] = {}

    def add(a: str, b: str, why: str) -> None:
        if a == b or a not in rows or b not in rows or (a, b) in pairs or (b, a) in pairs:
            return
        sa = {f[2] for f in rows[a]["files"] if f[0] in set(main_files(rows[a]))}
        if sa and sa == {f[2] for f in rows[b]["files"] if f[0] in set(main_files(rows[b]))}:
            return
        pairs[(a, b)] = why

    linked = set()
    for m in sorted(catalog & set(rows)):
        r = rows[m]
        bases = [b for v in r["relations"].values() for b in v] or r["card_base"]
        if bases:
            linked.add(m)
        for b in dict.fromkeys(bases):
            if b in rows and size_key(rows[b]) == size_key(r):
                add(m, b, "declared_base")
    names = defaultdict(list)
    for m in rows:
        names[norm_name(m)].append(m)
    for g in names.values():
        g = sorted(g, key=lambda m: (rows[m]["created_at"] or "9", -(rows[m]["downloads"] or 0)))
        for m in g:
            if m in catalog:
                for o in g[:4]:
                    add(m, o, "same_name")
    sizes = defaultdict(list)
    for m in rows:
        k = size_key(rows[m])
        if k:
            sizes[k].append(m)
    for g in sizes.values():
        if len(g) < 2:
            continue
        old = sorted(g, key=lambda m: (rows[m]["created_at"] or "9", -(rows[m]["downloads"] or 0)))
        pub = Counter(m.split("/")[0] for m in g).most_common(1)[0][0]
        anchors = list(dict.fromkeys([old[0], max(g, key=lambda m: rows[m]["downloads"] or 0),
                                      next(m for m in old if m.split("/")[0] == pub)]))
        for m in g:
            if m in catalog and m not in linked:
                for o in anchors:
                    add(m, o, "same_size")
    return pairs


PREFIX = re.compile(r"^(model|language_model|base_model|transformer|module|encoder_model)\.")


def canon(name: str) -> str:
    while PREFIX.match(name):
        name = PREFIX.sub("", name, count=1)
    return name


class Weights:
    """Lazy reader of a few values of a few tensors of one repo, by HTTP range request."""

    def __init__(self, hub: Hub, row: dict) -> None:
        self.hub, self.row, self.id = hub, row, row["id"]
        self.lock = threading.Lock()
        self.heads: dict[str, tuple[int, dict] | None] = {}
        self.vals: dict[str, tuple[str, tuple, np.ndarray] | None] = {}
        self.where: dict[str, tuple[str, str]] | None = None

    def url(self, f: str) -> str:
        return f"{HF}/{self.id}/resolve/{self.row.get('sha') or 'main'}/{f}"

    def head(self, f: str) -> tuple[int, dict] | None:
        if f not in self.heads:
            self.heads[f] = None
            r = self.hub.get(self.url(f), "file", (0, 131071))
            if r is not None and len(r.content) > 8:
                b = r.content
                n = struct.unpack("<Q", b[:8])[0]
                if n < 30_000_000:
                    if n + 8 > len(b):
                        r = self.hub.get(self.url(f), "file", (0, n + 7))
                        b = r.content if r is not None else b""
                    try:
                        self.heads[f] = (n + 8, json.loads(b[8:8 + n]))
                    except ValueError:
                        pass
        return self.heads[f]

    def names(self) -> dict[str, tuple[str, str]]:
        """canonical tensor name -> (file, tensor name)"""
        with self.lock:
            if self.where is None:
                w: dict[str, tuple[str, str]] = {}
                files = main_files(self.row)
                m = {}
                if len(files) > 1:
                    d = files[0].rsplit("/", 1)[0] + "/" if "/" in files[0] else ""
                    stem = "diffusion_pytorch_model" if "diffusion" in files[0] else "model"
                    r = self.hub.get(self.url(f"{d}{stem}.safetensors.index.json"), "file")
                    try:
                        m = {t: d + f for t, f in (r.json() if r is not None else {}).get("weight_map", {}).items()}
                    except ValueError:
                        m = {}
                if not m:
                    for f in files[:3]:
                        h = self.head(f)
                        m.update({t: f for t in (h[1] if h else {}) if t != "__metadata__"})
                for t, f in m.items():
                    if not re.search(r"norm|\bln_|bias$|rotary|position|inv_freq", t.lower()):
                        w[canon(t)] = (f, t)
                self.where = w
            return self.where

    def value(self, c: str):
        with self.lock:
            if c not in self.vals:
                self.vals[c] = None
                f, t = self.where[c]
                h = self.head(f)
                info = h[1].get(t) if h else None
                if info and info["dtype"] in NP and info["shape"]:
                    n = int(np.prod(info["shape"]))
                    w = WIDTH[info["dtype"]]
                    k = min(n, N)
                    off = h[0] + info["data_offsets"][0] + (n - k) // 2 * w
                    r = self.hub.get(self.url(f), "file", (off, off + k * w - 1))
                    if r is not None and len(r.content) == k * w:
                        self.vals[c] = (info["dtype"], tuple(info["shape"]), np.frombuffer(r.content, NP[info["dtype"]]))
            return self.vals[c]


def as_f32(dtype: str, a: np.ndarray) -> np.ndarray:
    if dtype == "BF16":
        return (a.astype("<u4") << 16).view("<f4")
    return a.astype("<f4")


def to_bf16(x: np.ndarray, truncate: bool) -> np.ndarray:
    u = x.astype("<f4").view("<u4")
    if truncate:
        return (u >> 16).astype("<u2")
    return ((u.astype("u8") + 0x7FFF + ((u >> 16) & 1)) >> 16).astype("<u2")


def same_values(da: str, a: np.ndarray, db: str, b: np.ndarray) -> bool:
    """Equal, or equal after the wider one is cast to the narrower type."""
    if da == db:
        return bool(np.array_equal(a, b))
    if WIDTH[da] < WIDTH[db]:
        da, a, db, b = db, b, da, a           # a is the wider one
    if WIDTH[da] == WIDTH[db]:                # F16 against BF16: no exact cast either way
        return False
    if db == "BF16":
        return any(np.mean(to_bf16(as_f32(da, a), t) == b) > 0.999 for t in (False, True))
    with np.errstate(over="ignore"):
        return bool(np.mean(a.astype(b.dtype) == b) > 0.999)


def compare(x: Weights, y: Weights, k: int) -> dict:
    nx, ny = x.names(), y.names()
    common = sorted(set(nx) & set(ny), key=lambda c: hashlib.md5(c.encode()).hexdigest())
    n_eq = n = n_shape = 0
    cos = []
    dt = set()
    for c in common[:k]:
        a, b = x.value(c), y.value(c)
        if a is None or b is None:
            continue
        if a[1] != b[1]:
            n_shape += 1
            continue
        n += 1
        dt.add((a[0], b[0]))
        n_eq += same_values(a[0], a[2], b[0], b[2])
        fa, fb = as_f32(a[0], a[2]).astype("f8"), as_f32(b[0], b[2]).astype("f8")
        d = np.linalg.norm(fa) * np.linalg.norm(fb)
        if d > 0 and np.isfinite(d):
            cos.append(float(fa @ fb / d))
    return {"tensors_a": len(nx), "tensors_b": len(ny), "tensors_common": len(common), "sampled": n,
            "shape_differs": n_shape, "equal": n_eq, "dtypes": sorted("/".join(d) for d in dt),
            "cos_median": round(float(np.median(cos)), 4) if cos else None,
            "cos_min": round(min(cos), 4) if cos else None}


def compare_pair(x: Weights, y: Weights) -> dict:
    r = compare(x, y, K1)
    if r["sampled"] >= 3 and r["equal"] == r["sampled"]:
        r = compare(x, y, K2)
    return r


# ------------------------------------------------------------------------------------ main

def read_jsonl(p: Path) -> list[dict]:
    return [json.loads(x) for x in p.read_text().splitlines() if x] if p.exists() else []


def write_jsonl(p: Path, rows: list[dict]) -> None:
    p.write_text("".join(json.dumps(r, ensure_ascii=False, separators=(",", ":")) + "\n" for r in rows))


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--atlas", default="site/data/atlas.json")
    ap.add_argument("--out", default="data/lineage")
    ap.add_argument("--full", action="store_true", help="fetch every repo again")
    ap.add_argument("--limit", type=int, default=0, help="test runs: only the first N catalog models")
    ap.add_argument("--workers", type=int, default=12)
    ap.add_argument("--max-minutes", type=float, default=150, help="stop comparing pairs after this long")
    a = ap.parse_args()
    t0 = time.time()
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    catalog = sorted({r["model_id"] for r in json.loads(Path(a.atlas).read_text())["records"]})
    if a.limit:
        catalog = catalog[:a.limit]
    hub = Hub(get_key("HF_TOKEN"))
    known = {} if a.full else {r["model_id"]: r for r in read_jsonl(out / "hub.jsonl") if r["found"]}
    rows = fetch_all(hub, catalog, known, a.workers)
    write_jsonl(out / "hub.jsonl", [rows[m] for m in sorted(rows)])

    # a pair stays valid while neither repo has a new commit
    done = {} if a.full else {(p["a"], p["b"]): p for p in read_jsonl(out / "pairs.jsonl")
                              if p.get("sha_a") == (rows.get(p["a"]) or {}).get("sha")
                              and p.get("sha_b") == (rows.get(p["b"]) or {}).get("sha")}
    todo = candidate_pairs(rows, set(catalog))
    log(f"lineage: {len(todo)} pairs {dict(Counter(todo.values()))}, {len(done)} already compared")
    readers = {m: Weights(hub, rows[m]) for p in todo for m in p}
    results = dict(done)

    def run(item):
        (x, y), why = item
        if (x, y) in done or time.time() - t0 > a.max_minutes * 60:
            return None
        try:
            r = compare_pair(readers[x], readers[y])
        except Exception as e:                       # one odd repo must not lose the whole run
            r = {"error": f"{type(e).__name__}: {e}"[:200]}
        return {"a": x, "b": y, "why": why, "sha_a": rows[x]["sha"], "sha_b": rows[y]["sha"], **r}

    with ThreadPoolExecutor(a.workers) as ex:
        for i, r in enumerate(ex.map(run, sorted(todo.items()))):
            if r:
                results[(r["a"], r["b"])] = r
            if i % 200 == 199:
                log(f"lineage: pairs {i + 1}/{len(todo)}, calls {dict(hub.calls)}, {time.time() - t0:.0f}s")
    write_jsonl(out / "pairs.jsonl", [results[k] for k in sorted(results)])
    log(f"lineage: {sum(r['found'] for r in rows.values())}/{len(rows)} repos found, {len(results)} of {len(todo)} "
        f"pairs compared, calls {dict(hub.calls)}, {time.time() - t0:.0f}s")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
