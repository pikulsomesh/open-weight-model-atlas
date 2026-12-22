"""24 GB and 32 GB machines, kept beside the 16 GB atlas (data/larger/machines.yaml).

    python tools/larger_machines.py --fetch     # runner only: read GGUF file lists from the Hub
    python tools/larger_machines.py             # build site/data/larger.json, no network

Reads the published site/data/atlas.json and never writes it: the 16 GB definition of a small
model, every count, reference score and dated snapshot stay as they are. --fetch stores one GGUF
repository per model in data/larger/files.json and asks the Hub only about models it has not read
yet (or read more than --max-age-days ago), so a daily run costs a few requests.
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import sys
import time
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from pipeline.common import load_config, load_yaml, log, now_iso, today  # noqa: E402

ATLAS = ROOT / "site/data/atlas.json"
CONFIG_FILE = ROOT / "data/larger/machines.yaml"      # not in config/: a change there starts a full catalog build
FILES = ROOT / "data/larger/files.json"
OUT = ROOT / "site/data/larger.json"
HF = "https://huggingface.co"
PC16 = "cpu_4c_16g"
FULL_SIZE_ONLY = "Scored at full size, loss not measured"
LLAMA_AREAS = {"text", "vision", "video", "audio", "multimodal"}


def write_atomic(path: Path, obj) -> None:
    """Whole file or nothing: a run that stops half way leaves the last good file in place."""
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(".tmp")
    tmp.write_text(json.dumps(obj, ensure_ascii=False, separators=(",", ":")) + "\n")
    os.replace(tmp, path)


def is_original(r: dict) -> bool:
    return r["variant_repo_id"] == r["model_id"] and r["quant_method"] != "torch_dynamic" and not r.get("variant_file")


def bits_of(r: dict) -> float:
    return r.get("bits_per_weight") or r.get("quant_bits") or 16


def by_model(atlas: dict) -> dict[str, list[dict]]:
    out = defaultdict(list)
    for r in atlas["records"]:
        out[r["model_id"]].append(r)
    return dict(out)


# ---------------------------------------------------------------- file lists (network)

def wants_files(orig: dict, max_params: float) -> bool:
    """Models the atlas lists without quantized files because they are above its 16 GB scope."""
    return bool(orig["role"] == "reference" and orig["area"] in LLAMA_AREAS and orig.get("context_length")
                and orig.get("params_total") and orig["params_total"] <= max_params)


def plausible(nbytes: float, params: float, nominal_bits: float | None) -> bool:
    """The file's size matches its label. Rejects files of another model, drafts, and partial shards."""
    if not nominal_bits or not params or not nbytes:
        return False
    return 0.75 <= nbytes * 8 / params / nominal_bits <= 1.35


def pick_files(tree: list[dict], params: float, keep: set[str], parse, bits: dict) -> list[dict]:
    return [{"type": q, "file": f["file"], "bytes": f["bytes"]}
            for q, f in sorted(parse(tree).items(), key=lambda kv: -bits.get(kv[0], 0))
            if q in keep and plausible(f["bytes"], params, bits.get(q))]


def image_encoder_bytes(tree: list[dict]) -> int | None:
    """Smallest 16-bit mmproj file (the image encoder llama.cpp loads beside the model)."""
    sizes = [((f.get("lfs") or {}).get("size") or f.get("size") or 0, f["path"].lower()) for f in tree
             if f.get("type") == "file" and f["path"].lower().endswith(".gguf") and "mmproj" in f["path"].lower()]
    best = [s for s, p in sizes if s and "f16" in p] or [s for s, _ in sizes if s]
    return min(best) if best else None


def fetch(cfg: dict, max_age_days: int | None) -> int:
    from pipeline._env import get_key
    from pipeline.common import Http
    from pipeline.ingest_hf import GGUF_BITS, is_quantized_repo, lic_tag, parse_gguf_files

    vcfg = load_config("sources.yaml")["hf_inventory"]["variants"]
    prefer = [a.lower() for a in vcfg.get("gguf_preferred_authors", [])]
    keep = {q for q in vcfg["gguf_types"] if GGUF_BITS.get(q, 0) >= cfg["min_cell_bits"]}
    exclude = set(vcfg.get("gguf_exclude") or {})
    pins = vcfg.get("gguf_repo_overrides") or {}
    store = json.loads(FILES.read_text())["models"] if FILES.exists() else {}
    age = cfg["files"]["max_age_days"] if max_age_days is None else max_age_days
    oldest = (dt.date.today() - dt.timedelta(days=age)).isoformat()
    todo = []
    for mid, recs in by_model(json.loads(ATLAS.read_text())).items():
        o = next((r for r in recs if is_original(r)), None)
        if o and wants_files(o, cfg["max_params"]) and mid not in exclude \
                and (store.get(mid) or {}).get("accessed", "") < oldest:
            todo.append(o)
    http = Http(token=get_key("HF_TOKEN"), min_interval_s=0.35)
    t0, done = time.time(), 0
    for o in sorted(todo, key=lambda r: r["params_total"]):
        if time.time() - t0 > cfg["files"]["time_limit_s"]:
            log(f"larger_machines: time limit, {len(todo) - done} models wait for the next run")
            break
        mid = o["model_id"]
        kids = http.get_json(f"{HF}/api/models", params={"filter": f"base_model:quantized:{mid}", "sort": "downloads",
                                                         "direction": "-1", "limit": 50})
        if kids is None:      # request failed: ask again next time, keep what we had
            continue
        rank = lambda k: (k["id"] != pins.get(mid),  # noqa: E731
                          prefer.index(k["id"].split("/")[0].lower()) if k["id"].split("/")[0].lower() in prefer
                          else len(prefer), -(k.get("downloads") or 0))
        entry = {"accessed": today(), "repo": None, "files": []}
        for k in sorted((k for k in kids if is_quantized_repo(k) == "gguf"), key=rank)[:4]:
            tree = http.get_json(f"{HF}/api/models/{k['id']}/tree/main", params={"recursive": "true"}) or []
            files = pick_files(tree, o["params_total"], keep, parse_gguf_files, GGUF_BITS)
            if files:
                entry.update(repo=k["id"], license=lic_tag(k), files=files, encoder_bytes=image_encoder_bytes(tree))
                break
        store[mid] = entry
        done += 1
    write_atomic(FILES, {"source": "Hugging Face Hub file listings (PUBLISHED sizes)", "updated": today(),
                         "models": dict(sorted(store.items()))})
    log(f"larger_machines: read {done} of {len(todo)} models; {sum(bool(v['files']) for v in store.values())} of "
        f"{len(store)} have a usable GGUF file")
    return 0


# ---------------------------------------------------------------- build (no network)

def usable_gb(tier: dict, by_class: dict) -> float:
    c = by_class[tier["class"]]
    return tier["memory_gb"] * c["share"] if "share" in c else tier["memory_gb"] - c.get("reserve_gb", 0)


def candidates(recs: list[dict], stored: dict | None, min_bits: float) -> list[dict]:
    """Every version of one model with its memory need: catalog records, plus the stored GGUF files."""
    o = next((r for r in recs if is_original(r)), recs[0])
    out = []
    for r in recs:
        if r["quant_method"] == "torch_dynamic" or not (r.get("native_low_bit") or bits_of(r) >= min_bits):
            continue
        orig = r is o
        out.append({"label": "original" if orig else (r.get("quant_type") or "").upper(), "bits": bits_of(r), "orig": orig,
                    "repo": r["variant_repo_id"], "file": r.get("variant_file"), "format": r["format"],
                    "method": r["quant_method"], "gb": r.get("disk_gb"), "need": r.get("min_mem_gb"),
                    "norm": r.get("norm_score") or {}})
    if stored and stored.get("files") and o.get("min_mem_gb") is not None and o.get("disk_gb") is not None:
        # conversation memory + runtime overhead do not depend on the compression of the weights
        extra = o["min_mem_gb"] - o["disk_gb"] + (stored.get("encoder_bytes") or 0) / 1e9
        for f in stored["files"]:
            gb = f["bytes"] / 1e9
            bpw = f["bytes"] * 8 / o["params_total"]
            if bpw >= min_bits:
                out.append({"label": f["type"], "bits": round(bpw, 2), "orig": False, "repo": stored["repo"],
                            "file": f["file"], "format": "gguf", "method": "gguf", "gb": round(gb, 2),
                            "need": round(gb + extra, 2), "norm": {}})
    return out


def runs_on(c: dict, cls: str, pipe: dict) -> bool:
    return c["format"] in pipe["format_support"][cls] and not (
        c["method"] in pipe["gpu_only_quant"] and cls not in pipe["cuda_classes"]) and not (
        c["format"] == "mlx" and cls != "apple")


def best_version(cands: list[dict], tier: dict, usable: float, pipe: dict) -> dict | None:
    """The version that keeps the most bits. No quality loss was measured for these files, so more bits
    is the only order the data supports."""
    ok = [c for c in cands if c["need"] is not None and c["need"] <= usable and runs_on(c, tier["class"], pipe)]
    return max(ok, key=lambda c: (c["bits"], c["orig"])) if ok else None


def build(atlas: dict, stored: dict, cfg: dict, pipe: dict, commercial=("A", "B")) -> dict:
    by_class = pipe["fit_fallback"]["by_class"]
    tiers = [{**t, "usable_gb": round(usable_gb(t, by_class), 2)} for t in cfg["tiers"]]
    pc16_usable = usable_gb({"class": "cpu", "memory_gb": 16}, by_class)
    pc16 = {"class": "cpu"}
    frac = cfg["fits_fraction"]
    models, tasks = {}, defaultdict(list)
    need_bigger, unknown = defaultdict(set), 0
    for mid, recs in by_model(atlas).items():
        o = next((r for r in recs if is_original(r)), recs[0])
        cands = candidates(recs, stored.get(mid) if o["role"] == "reference" else None, cfg["min_cell_bits"])
        if not any(c["need"] is not None for c in cands):
            unknown += o["role"] == "reference"
            continue
        on16 = best_version(cands, pc16, pc16_usable, pipe) is not None
        fit = {}
        for t in tiers:
            b = best_version(cands, t, t["usable_gb"], pipe)
            if b:
                fit[t["id"]] = b
                if not on16:
                    need_bigger[t["id"]].add(mid)
        if not fit:
            continue
        norm = o.get("norm_score") or {}
        subs = dict.fromkeys([o["sub_area"], *(o.get("secondary_sub_areas") or []), *norm])
        scored = {s: norm[s] for s in subs if (norm.get(s) or {}).get("value") is not None}
        if o["role"] == "edge" and on16 and not scored:
            continue      # small models that fit 16 GB and have no score are already on the main page
        versions, index = [], {}
        for t, b in fit.items():
            key = (b["repo"], b["file"], b["label"])
            if key not in index:
                index[key] = len(versions)
                versions.append({k: b[k] for k in ("label", "bits", "orig", "repo", "file", "gb", "need")})
        models[mid] = {"params": o["params_total"], "active": o.get("params_active"), "license": o["license_tier"],
                       "license_id": o.get("license_id"), "gated": o.get("gated_access"), "released": o.get("release_date"),
                       "small": o["role"] == "edge", "fits_16gb": on16, "versions": versions,
                       "fit": {t: [index[(b["repo"], b["file"], b["label"])],
                                   "fits" if b["need"] <= frac * next(x["usable_gb"] for x in tiers if x["id"] == t) else "tight"]
                               for t, b in fit.items()}}
        for s in subs:
            row = {"model_id": mid}
            if s in scored:
                row |= {"score": round(scored[s]["value"], 1), "evidence": scored[s].get("evidence_level")}
                own = {}
                for t, b in fit.items():
                    v = (b["norm"].get(s) or {}).get("value")
                    if v is not None and not b["orig"]:
                        own[t] = [round(v, 1), b["norm"][s].get("evidence_level")]
                if own:
                    row["version_score"] = own
            tasks[s].append(row)
    for rows in tasks.values():
        rows.sort(key=lambda r: (-r.get("score", -1), models[r["model_id"]]["params"] or 0, r["model_id"]))

    def larger_only(ids):
        return sorted(m for m in ids if m in models)

    counts = {t["id"]: {"needs_this_machine_class": len(need_bigger[t["id"]]),
                        "of_these_commercial_ab": sum(models[m]["license"] in commercial for m in larger_only(need_bigger[t["id"]])),
                        "of_these_scored": sum(any(r["model_id"] == m and "score" in r for rows in tasks.values() for r in rows)
                                               for m in larger_only(need_bigger[t["id"]]))} for t in tiers}
    return {"schema": 1, "generated_at": now_iso(), "atlas_generated_at": atlas["generated_at"],
            "atlas_version": atlas["atlas_version"], "tiers": tiers, "min_bits": cfg["min_cell_bits"],
            "status_text": {"full_size_only": FULL_SIZE_ONLY}, "counts": counts, "larger_memory_unknown": unknown,
            "models": models, "tasks": dict(sorted(tasks.items()))}


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--fetch", action="store_true", help="read missing file lists from the Hub first")
    ap.add_argument("--max-age-days", type=int, default=None, help="re-read lists older than this (weekly run)")
    a = ap.parse_args()
    cfg = load_yaml(CONFIG_FILE)
    if a.fetch:
        fetch(cfg, a.max_age_days)
    stored = json.loads(FILES.read_text())["models"] if FILES.exists() else {}
    out = build(json.loads(ATLAS.read_text()), stored, cfg, load_config("pipeline.yaml"))
    write_atomic(OUT, out)
    log(f"larger_machines: {len(out['models'])} models, {OUT.stat().st_size / 1e3:.0f} kB, counts {out['counts']}")
    by = Counter(s for s, rows in out["tasks"].items() for r in rows if "score" in r)
    log(f"larger_machines: scored rows per task {dict(by)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
