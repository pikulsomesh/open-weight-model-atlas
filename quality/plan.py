"""quality/models.yaml + filters -> GitHub Actions matrices.

Filters: --tasks (comma of asr,rerank,tts,seg,t2i or "all"), --models (comma of model slugs
or "all"), --limit N (smoke test: first N items per job; rows are tagged and never committed).
A commit message containing "[quality tasks=asr models=whisper-tiny limit=20]" sets the same.
Outputs: eval (matrix), prep (data kinds to build), has_eval, limit, max_parallel.
"""
from __future__ import annotations

import argparse
import json
import os
import re
from pathlib import Path

import yaml

HERE = Path(__file__).resolve().parent
TASKS = ["asr", "rerank", "tts", "seg", "t2i", "clone", "music", "edit"]


def parse_commit_filters(msg: str) -> dict:
    m = re.search(r"\[quality([^\]]*)\]", msg or "")
    return dict(kv.split("=", 1) for kv in m.group(1).split() if "=" in kv) if m else {}


def data_kind(task: str, handler: str) -> str:
    if task == "seg":
        return "seg_ade" if handler in ("semantic", "mask2former") else "seg_coco"
    return task


def build(cfg: dict, tasks: list[str], models: str, limit: int, skip: str = "", auto: str = "",
          split: bool = False) -> dict:
    sk = set(skip.split(",")) if skip else set()
    want = (lambda s: s not in sk) if models in ("", "all") else (lambda s: s in models.split(",") and s not in sk)
    hcfg, tpip = cfg["handlers"], cfg.get("task_pip", {})
    eval_jobs = []
    for t in tasks:
        entries = list(cfg.get(t) or [])
        if t in ("tts", "clone"):  # human-recording anchor: scored by the same judge, once per run
            entries.insert(0, {"id": "_human", "model_id": "_human/librispeech-test-clean", "handler": "human",
                               "record_id": ""})
        if t == "edit":  # "copy the source image" baseline: an anchor, not an atlas row
            entries.insert(0, {"id": "_copy_source", "model_id": "_copy_source/magicbrush", "handler": "copy_source",
                               "record_id": ""})
        for m in entries:
            if auto == "only" and not m.get("auto"):
                continue
            if not (want(m["id"]) or (m["id"] in ("_human", "_copy_source")
                                      and any(want(x["id"]) for x in cfg.get(t) or []))):
                continue
            h = hcfg[m["handler"]]
            variants, rids = ["original"], [m["record_id"]]
            if m.get("int8_record_id"):
                variants.append("int8dyn")
                rids.append(m["int8_record_id"])
            eval_jobs.append({
                "task": t, "id": m["id"], "model_id": m["model_id"], "handler": m["handler"],
                "variants": ",".join(variants), "record_ids": ",".join(rids),
                "opts": json.dumps(m.get("opts") or {}), "kind": data_kind(t, m["handler"]),
                "pip": " ".join(f"'{p}'" for p in list(tpip.get(t, [])) + list(h.get("pip", [])) + list(m.get("pip", []))),
                "prefetch": " ".join(list(h.get("prefetch", [])) + list(m.get("prefetch", []))),
                "stay_online": "1" if (m.get("stay_online") or h.get("stay_online")) else "0",
                "apt": " ".join(h.get("apt", [])),
                "pip_nodeps": " ".join(f"'{p}'" for p in h.get("pip_nodeps", [])),
                "timeout": int(m.get("timeout") or cfg["defaults"]["timeout_minutes"][t]),
                "item_shards": int(m.get("item_shards") or 1), "item_shard": "",
            })
    eval_jobs = split_items(eval_jobs, limit)
    if split:
        eval_jobs = split_variants(eval_jobs)
    eval_jobs = batch(eval_jobs, cfg["defaults"].get("batch", {}), cfg["defaults"].get("max_timeout", 350))
    prep = sorted({j["kind"] for j in eval_jobs})
    return {"eval": eval_jobs, "prep": prep}


def split_items(jobs: list[dict], limit: int) -> list[dict]:
    """A model with item_shards: n (too slow for one 6 h job) becomes n jobs that each score every
    n-th sentence; quality/merge.py joins them. Smoke runs (limit>0) stay one job."""
    out = []
    for j in jobs:
        n = j.pop("item_shards", 1)
        if n <= 1 or limit:
            out.append(j)
            continue
        for k in range(1, n + 1):
            out.append(j | {"id": f"{j['id']}-s{k}of{n}", "item_shard": f"{k}/{n}"})
    return out


def split_variants(jobs: list[dict]) -> list[dict]:
    """"[quality split=1]": a model scored as original + INT8 becomes one job per variant, each with
    the full timeout and never batched (FP32 and INT8 of one large model do not fit one 6 h job)."""
    out = []
    for j in jobs:
        vs, rs = j["variants"].split(","), j["record_ids"].split(",")
        if len(vs) < 2:
            out.append(j | {"solo": True})
            continue
        for v, r in zip(vs, rs + [""] * (len(vs) - len(rs))):
            out.append(j | {"id": f"{j['id']}-{v}", "variants": v, "record_ids": r, "solo": True})
    return out


LIST_KEYS = ("id", "model_id", "handler", "variants", "record_ids", "opts", "prefetch")


def batch(jobs: list[dict], sizes: dict, max_timeout: int) -> list[dict]:
    """Pack consecutive models with identical environments (task, data kind, pip, apt, online mode)
    into one job, up to sizes[task] models: saves the per-job setup (~5 min) and runner slots.
    Per-model fields become '|'-joined lists that run_job.sh iterates over."""
    out, groups = [], {}
    for j in jobs:
        k = (j["task"], j["kind"], j["pip"], j["apt"], j["stay_online"], j.get("pip_nodeps", ""))
        if j.pop("solo", False):  # split=1 jobs run alone, with the longest allowed timeout
            out.append([j | {"timeout": max_timeout}])
            continue
        if j.get("item_shard"):  # one item shard per job: never batched
            out.append([j])
            continue
        n = int(sizes.get(j["handler"], sizes.get(j["task"], 1)))  # a handler size overrides the task size
        g = groups.get(k)
        if n <= 1 or g is None or len(g) >= n:
            g = groups[k] = []
            out.append(g)
        g.append(j)
    merged = []
    for g in out:
        if len(g) == 1:
            merged.append(g[0])
            continue
        m = dict(g[0])
        for key in LIST_KEYS:
            m[key] = "|".join(str(x[key]) for x in g)
        m["timeout"] = min(max_timeout, sum(x["timeout"] for x in g))
        m["name"] = f"{g[0]['id']} +{len(g) - 1}"
        merged.append(m)
    for m in merged:
        m.setdefault("name", m["id"])
    return merged


def main() -> int:
    p = argparse.ArgumentParser()
    p.add_argument("--tasks", default="all")
    p.add_argument("--models", default="all")
    p.add_argument("--limit", default="0")
    p.add_argument("--commit-message", default="")
    p.add_argument("--catalog", default="", help="bench/catalog.json to auto-expand from (optional)")
    p.add_argument("--offline", action="store_true", help="skip Hub metadata lookups for catalog rules")
    a = p.parse_args()
    f = parse_commit_filters(a.commit_message)
    tasks_s = f.get("tasks", a.tasks or "all")
    tasks = TASKS if tasks_s == "all" else [t for t in tasks_s.split(",") if t in TASKS]
    limit = int(f.get("limit", a.limit or 0))
    cfg = yaml.safe_load((HERE / "models.yaml").read_text())
    use_cat = f.get("catalog", "1") != "0" and a.catalog and Path(a.catalog).exists()
    if use_cat:
        import sys

        sys.path.insert(0, str(HERE.parent))
        from quality.catalog_auto import expand

        add, skipped = expand(Path(a.catalog), cfg, online=not a.offline)
        for t, lst in add.items():
            cfg[t] = list(cfg.get(t) or []) + lst
        print(f"# catalog: +{sum(len(v) for v in add.values())} auto jobs {({k: len(v) for k, v in add.items()})}; "
              f"{len(skipped)} skipped")
        for sk in skipped:
            print(f"#   skip {sk['task']} {sk['model_id']}: {sk['reason']}")
    if f.get("batch"):  # "[quality ... batch=1]": one model per job (slow models that hit the job time limit together)
        cfg["defaults"]["batch"] = {t: int(f["batch"]) for t in cfg["defaults"].get("batch", {})}
    out = build(cfg, tasks, f.get("models", a.models or "all"), limit, f.get("skip", ""), f.get("auto", ""),
                f.get("split", "") == "1")
    # GitHub caps a matrix at 256 jobs: "[quality shard=1/2]" splits a big plan deterministically.
    k, n = (int(x) for x in f.get("shard", "1/1").split("/"))
    out["eval"] = [j for i, j in enumerate(out["eval"]) if i % n == k - 1]
    if len(out["eval"]) > 256:
        print(f"# WARNING: {len(out['eval'])} jobs > 256; keeping the first 256. Use shard=1/N.")
        out["eval"] = out["eval"][:256]
    out["prep"] = sorted({j["kind"] for j in out["eval"]})
    lines = [f"eval={json.dumps({'include': out['eval']})}",
             f"prep={json.dumps({'kind': out['prep']})}",
             f"has_eval={'true' if out['eval'] else 'false'}",
             f"limit={limit}", f"max_parallel={cfg['defaults']['max_parallel']}",
             f"merge_runs={f.get('merge_runs', '').replace(',', ' ')}",
             f"has_collect={'true' if out['eval'] or f.get('merge_runs') else 'false'}"]
    if os.environ.get("GITHUB_OUTPUT"):
        with open(os.environ["GITHUB_OUTPUT"], "a") as fh:
            fh.write("\n".join(lines) + "\n")
    print("\n".join(lines))
    print(f"# {len(out['eval'])} eval jobs; data kinds: {out['prep']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
