"""Extra tasks, kept beside the atlas's own 24 (data/extra/tasks.yaml).

    python tools/extra_tasks.py --fetch     # runner only: read the leaderboards and the Hub
    python tools/extra_tasks.py             # build site/data/extra_tasks.json, no network

Reads the published site/data/atlas.json (to say which models it already lists) and never writes it:
no headline count, reference score or dated snapshot changes. Scores are other people's published
numbers. Tables are never merged, because they use different tests. --fetch downloads only result
files that changed and model pages not read in the last --max-age-days, and leaves the stored files
as they were when a source cannot be read.
"""
from __future__ import annotations

import argparse
import ast
import csv
import datetime as dt
import io
import json
import math
import re
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from pipeline.common import load_config, load_yaml, log, now_iso, today  # noqa: E402
from tools.larger_machines import usable_gb, write_atomic  # noqa: E402

ATLAS = ROOT / "site/data/atlas.json"
CONFIG_FILE = ROOT / "data/extra/tasks.yaml"      # not in config/: a change there starts a full catalog build
SCORES = ROOT / "data/extra/scores.json"
HUB = ROOT / "data/extra/hub.json"
OUT = ROOT / "site/data/extra_tasks.json"
HF = "https://huggingface.co"
GIFT = "Salesforce/GIFT-Eval"
GIFT_METRIC = "eval_metrics/MASE[0.5]"
GIFT_KEEP = {"pretrained", "zero-shot"}      # not agentic (several models), fine-tuned, or classical methods
OPENCLIP = "https://raw.githubusercontent.com/mlfoundations/open_clip/main/"
LIST_FIELDS = ("downloads", "likes", "pipeline_tag", "tags", "createdAt", "gated")
Q4_BITS = 4.85                               # bits per weight of a Q4_K_M file


def read_json(path: Path, default):
    return json.loads(path.read_text()) if path.exists() else default


# ---------------------------------------------------------------- leaderboards

def repo_from_link(link: str | None) -> str | None:
    """https://huggingface.co/org/name[/...] -> org/name; anything else (a paper, a dataset) -> None."""
    m = re.match(r"https?://(?:www\.)?huggingface\.co/([\w.-]+)/([\w.-]+)", link or "")
    return None if not m or m[1] in {"spaces", "datasets", "papers", "collections"} else f"{m[1]}/{m[2]}"


def gift_values(body: str) -> dict[str, float]:
    return {r["dataset"]: float(r[GIFT_METRIC]) for r in csv.DictReader(io.StringIO(body)) if r.get(GIFT_METRIC)}


def relative_error(values: dict[str, float], baseline: dict[str, float]) -> float | None:
    """Geometric mean of the ratio to the seasonal guess, as the leaderboard does. None unless every test is there."""
    if not baseline or any(not values.get(k) or values[k] <= 0 or not math.isfinite(values[k]) for k in baseline):
        return None
    return math.exp(sum(math.log(values[k] / b) for k, b in baseline.items()) / len(baseline))


def fetch_gift(http, old: dict) -> dict | None:
    tree = http.get_json(f"{HF}/api/spaces/{GIFT}/tree/main/results", params={"recursive": "true", "limit": 1000})
    if not tree:
        return None
    oid = {f["path"]: f["oid"] for f in tree if f["type"] == "file"}
    stored = old.get("entries", {})
    out = {}
    for path in sorted(p for p in oid if p.endswith("/all_results.csv")):
        name, cfg = path.split("/")[1], path.replace("all_results.csv", "config.json")
        key = f"{oid[path]}:{oid.get(cfg)}"
        if stored.get(name, {}).get("key") == key:
            out[name] = stored[name]
            continue
        base = f"{HF}/spaces/{GIFT}/resolve/main/"
        body, conf = http.get(base + path), http.get_json(base + cfg) if cfg in oid else {}
        if body is None or conf is None:
            if name in stored:
                out[name] = stored[name]
            continue
        out[name] = {"key": key, "model": conf.get("model"), "type": conf.get("model_type"), "link": conf.get("model_link"),
                     "saw_test_data": conf.get("testdata_leakage") == "Yes",
                     "values": {k: round(v, 6) for k, v in gift_values(body.decode()).items()}}
    return {"accessed": today(), "entries": out}


def gift_scores(raw: dict, links: dict) -> dict[str, float]:
    base = raw["entries"].get("Seasonal_Naive", {}).get("values", {})
    out: dict[str, float] = {}
    for name, e in raw["entries"].items():
        if e["type"] not in GIFT_KEEP or e["saw_test_data"]:
            continue
        repo = links[e["model"]] if e["model"] in links else links[name] if name in links else repo_from_link(e["link"])
        v = relative_error(e["values"], base)
        if repo and v is not None:
            out[repo] = min(v, out.get(repo, v))
    return out


def openclip_repos(source: str) -> dict[tuple[str, str], str]:
    """(architecture, weights) -> Hub repository, read from open_clip's pretrained.py without running it."""
    def weights(call: ast.Call) -> dict[str, str]:
        out = {}
        for kw in call.keywords:
            if isinstance(kw.value, ast.Call):
                hub = next((k.value.value for k in kw.value.keywords
                            if k.arg == "hf_hub" and isinstance(k.value, ast.Constant)), None)
                if hub:
                    out[kw.arg] = "/".join(hub.strip("/").split("/")[:2])
        return out

    groups, out = {}, {}
    for node in ast.parse(source).body:
        if not (isinstance(node, ast.Assign) and isinstance(node.targets[0], ast.Name)):
            continue
        name, val = node.targets[0].id, node.value
        if isinstance(val, ast.Call) and getattr(val.func, "id", "") == "dict":
            groups[name] = weights(val)
        elif name == "_PRETRAINED" and isinstance(val, ast.Dict):
            for k, v in zip(val.keys, val.values):
                group = groups.get(v.id, {}) if isinstance(v, ast.Name) else weights(v) if isinstance(v, ast.Call) else {}
                out |= {(k.value, w): hub for w, hub in group.items()}
    # "-quickgelu" names are the same weights under a second architecture name
    return out | {(f"{arch}-quickgelu", w): hub for (arch, w), hub in out.items() if (f"{arch}-quickgelu", w) not in out}


def fetch_openclip(http, old: dict) -> dict | None:
    body = http.get(OPENCLIP + "docs/openclip_results.csv", auth=False)
    src = http.get(OPENCLIP + "src/open_clip/pretrained.py", auth=False)
    if not body or not src:
        return None
    repos = openclip_repos(src.decode())
    rows = [{"arch": r["name"], "weights": r["pretrained"], "params_m": float(r["params (M)"]),
             "score": float(r["Average perf. on 38 datasets"]), "repo": repos.get((r["name"], r["pretrained"]))}
            for r in csv.DictReader(io.StringIO(body.decode()))]
    return {"accessed": today(), "rows": rows}


def openclip_scores(raw: dict, links: dict) -> dict[str, float]:
    out: dict[str, float] = {}
    for r in raw["rows"]:
        repo = links.get(f"{r['arch']}|{r['weights']}", r["repo"])
        if repo:
            out[repo] = max(100 * r["score"], out.get(repo, 0))
    return out


LOADERS = {"gift_eval": (fetch_gift, gift_scores), "openclip": (fetch_openclip, openclip_scores)}


def table_scores(table: dict, stored: dict) -> dict[str, float]:
    if "loader" not in table:
        return dict(table["scores"])
    raw = stored.get(table["loader"])
    return LOADERS[table["loader"]][1](raw, table.get("links") or {}) if raw else {}


# ---------------------------------------------------------------- Hub

def fetch(cfg: dict, max_age_days: int | None) -> None:
    from pipeline._env import get_key
    from pipeline.common import Http
    from pipeline.ingest_hf import detail_row, is_adapter, is_quantized_repo, is_reupload, lic_tag

    http = Http(token=get_key("HF_TOKEN"), min_interval_s=0.35)
    t0, scores, hub = time.time(), read_json(SCORES, {}), read_json(HUB, {"lists": {}, "models": {}})
    for t in cfg["tasks"]:
        for tb in t["tables"]:
            if "loader" in tb:
                new = LOADERS[tb["loader"]][0](http, scores.get(tb["loader"], {}))
                if new is None:
                    log(f"extra_tasks: {tb['loader']} not reachable, kept the stored copy")
                else:
                    scores[tb["loader"]] = new
    write_atomic(SCORES, scores)

    for t in cfg["tasks"]:
        found: dict[str, dict] = {}
        for q in t["hub"]:
            params = list({**q, "sort": "downloads", "direction": "-1", "limit": cfg["hub"]["list_limit"]}.items())
            rows = http.get_json(f"{HF}/api/models", params=params + [("expand[]", f) for f in LIST_FIELDS])
            if rows is None:
                break
            for m in rows:
                if passes(m, cfg["bar"]) and not (is_quantized_repo(m) or is_adapter(m) or is_reupload(m)):
                    found[m["id"]] = {"downloads": m["downloads"], "likes": m["likes"], "license": lic_tag(m)}
        else:
            hub["lists"][t["id"]] = {"accessed": today(), "models": dict(sorted(found.items()))}

    age = cfg["hub"]["max_age_days"] if max_age_days is None else max_age_days
    oldest = (dt.date.today() - dt.timedelta(days=age)).isoformat()
    wanted = {m for t in cfg["tasks"] for tb in t["tables"] for m in table_scores(tb, scores)}
    todo = sorted((m for m in wanted if hub["models"].get(m, {}).get("accessed", "") < oldest),
                  key=lambda m: hub["models"].get(m, {}).get("accessed", ""))
    done = 0
    for mid in todo:
        if time.time() - t0 > cfg["hub"]["time_limit_s"]:
            log(f"extra_tasks: time limit, {len(todo) - done} model pages wait for the next run")
            break
        d = detail_row(http, mid, [])
        done += 1
        if d is None:      # renamed, removed or a network error: keep an older copy, never invent one
            continue
        hub["models"][mid] = {k: d[k] for k in ("license", "license_name", "gated", "downloads", "likes", "created_at",
                                                "params_total", "weights_bytes_files", "accessed")}
    write_atomic(HUB, {"source": "Hugging Face Hub (PUBLISHED metadata)", "updated": today(),
                       "lists": dict(sorted(hub["lists"].items())), "models": dict(sorted(hub["models"].items()))})
    log(f"extra_tasks: read {done} of {len(todo)} model pages; {len(hub['models'])} of {len(wanted)} scored models known")


def passes(m: dict, bar: dict) -> bool:
    return (m.get("downloads") or 0) >= bar["min_downloads"] and (m.get("likes") or 0) >= bar["min_likes"]


# ---------------------------------------------------------------- build (no network)

def memory(params: float | None, nbytes: float | None, compressible: bool, usable: float) -> dict:
    """Does the published file fit a 16 GB PC? A calculation: file size, a tenth extra and 1 GB to run in."""
    gb = nbytes / 1e9 if nbytes else None
    if gb is None:
        return {"gb": None, "fits_16gb": None}
    if gb * 1.1 + 1 <= usable:
        fit = "yes"
    elif compressible and params and params * Q4_BITS / 8 / 1e9 * 1.1 + 1 <= usable:
        fit = "compressed"
    else:
        fit = "no"
    return {"gb": round(gb, 3 if gb < 0.1 else 2), "fits_16gb": fit}


def build(cfg: dict, scores: dict, hub: dict, atlas: dict, pipe: dict, licenser) -> dict:
    originals = {r["model_id"]: r for r in reversed(atlas["records"])}
    originals.update({r["model_id"]: r for r in atlas["records"] if r["variant_repo_id"] == r["model_id"] and not r.get("variant_file")})
    usable = usable_gb({"class": "cpu", "memory_gb": 16}, pipe["fit_fallback"]["by_class"])
    tasks, models, left_out = [], {}, []
    for t in cfg["tasks"]:
        tables, scored = [], set()
        for tb in t["tables"]:
            rows = []
            for mid, value in table_scores(tb, scores).items():
                m = hub["models"].get(mid)
                if not m or not passes(m, cfg["bar"]):
                    continue
                if mid not in models:
                    a = originals.get(mid)
                    lic = a or licenser.classify("", m["license"], mid)
                    models[mid] = {"params": m["params_total"], "released": m["created_at"], "gated": m["gated"] != "false",
                                   "license": lic["license_tier"], "license_id": lic["license_id"],
                                   "license_note": lic.get("license_treatment_note"), "in_atlas": a is not None,
                                   **memory(m["params_total"], m["weights_bytes_files"], bool(t.get("compressible")), usable)}
                rows.append({"model_id": mid, "score": value})
                scored.add(mid)
            rows.sort(key=lambda r: ((-1 if tb["higher_is_better"] else 1) * r["score"], models[r["model_id"]]["params"] or 0,
                                     r["model_id"]))
            for r in rows:      # ranked before rounding
                r["score"] = round(r["score"], tb["digits"])
            if rows:
                tables.append({k: tb.get(k) for k in ("id", "title", "unit", "higher_is_better", "digits", "explain", "run_by",
                                                      "url", "where")}
                              | {"as_of": tb.get("as_of") or scores[tb["loader"]]["accessed"], "rows": rows})
        listed = set(hub["lists"].get(t["id"], {}).get("models", {})) | scored
        if len(listed) < cfg["bar"]["min_open_models"] or len(scored) < cfg["bar"]["min_scored"]:
            left_out.append({"id": t["id"], "open_models": len(listed), "scored": len(scored)})
            continue
        tasks.append({"id": t["id"], "name": t["name"], "plain": t["plain"], "evidence": "PUBLISHED",
                      "counts": {"open_models": len(listed), "scored": len(scored),
                                 "scored_not_in_atlas": sum(m not in originals for m in scored)}, "tables": tables})
    used = {r["model_id"] for t in tasks for tb in t["tables"] for r in tb["rows"]}
    return {"schema": 1, "generated_at": now_iso(), "atlas_generated_at": atlas["generated_at"], "bar": cfg["bar"],
            "hub_accessed": hub.get("updated"), "usable_gb_16": usable, "tasks": tasks, "left_out": left_out,
            "models": {m: models[m] for m in sorted(used)}}


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--fetch", action="store_true", help="read the leaderboards and the Hub first")
    ap.add_argument("--max-age-days", type=int, default=None, help="re-read model pages older than this")
    a = ap.parse_args()
    from pipeline.classify import Licenser
    cfg = load_yaml(CONFIG_FILE)
    if a.fetch:
        fetch(cfg, a.max_age_days)
    out = build(cfg, read_json(SCORES, {}), read_json(HUB, {"lists": {}, "models": {}}), json.loads(ATLAS.read_text()),
                load_config("pipeline.yaml"), Licenser())
    if not out["tasks"]:
        log("extra_tasks: no task passes the bar, output not written")
        return 1
    write_atomic(OUT, out)
    for t in out["tasks"]:
        log(f"extra_tasks: {t['id']} {t['counts']}")
    log(f"extra_tasks: left out {out['left_out']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
