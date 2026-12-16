"""Plan hosted-API jobs: resolve atlas reference models to live NVIDIA API ids and emit the job matrix.

Filters come from the head commit message, e.g.
  "[nim benches=ifeval,gpqa models=all gpqa_modes=nothink,forced,think repeats=1 shards=4 limit=0]"
  models=all|<hf ids, comma>   default all models in nim/models.yaml (anchors included)
  benches=ifeval,gpqa          default both
  gpqa_modes=...               nothink (thinking off, 4,096 tokens), forced (thinking on, 4,096 tokens, then the
                               answer is asked for), think (thinking on, 32,768 tokens, truncated = wrong);
                               non-reasoning models run one plain mode ("nothink") whatever is asked
  ifeval_modes=nothink         nothink (default, as the edge runs) and/or think
  repeats=N                    independent repeats of the same greedy request (serving determinism), default 1
  shards=N                     item shards per (model, bench, mode, repeat), default 4
  think_shards=N               shards for GPQA think mode (long generations), default 8
  think_models=<hf ids>|all    models that run GPQA think mode (default: the GPQA reference only)
  items=1,2,..                 only these item indices (e.g. a long-budget forced re-ask of truncated items)
  resume=<run id>              ask only items the given earlier nim-eval run did not answer; the merge pools both runs
  limit=N                      smoke test: first N items of each shard (results not committed)
  ref_repeats=N                repeats for the two reference models (IFEval and GPQA refs), default = repeats

Writes nim_catalog.json (the live /v1/models list, as returned) for provenance.
The API key is read from the first of KEY_NAMES that is set; only secret names are printed.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import sys
import urllib.request
from pathlib import Path

import yaml

HERE = Path(__file__).resolve().parent
BASE = os.environ.get("NIM_BASE", "https://integrate.api.nvidia.com/v1")
KEY_NAMES = ("NVIDIA_API_KEY", "NVIDIA_KEY", "NIM_API_KEY", "NVIDIA_NIM_API_KEY", "NGC_API_KEY")
REFS = {"meta-llama/Llama-3.3-70B-Instruct", "moonshotai/Kimi-K3.1-Pro"}


def filters(msg: str) -> dict:
    m = re.search(r"\[nim([^\]]*)\]", msg or "")
    return dict(kv.split("=", 1) for kv in (m.group(1).split() if m else []) if "=" in kv)


def norm(s: str) -> str:
    return re.sub(r"[^a-z0-9]", "", s.split("/")[-1].lower().replace("_", "."))


def catalog(key: str) -> list[dict]:
    req = urllib.request.Request(BASE + "/models", headers={"Authorization": f"Bearer {key}"} if key else {})
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.loads(r.read())["data"]


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--commit-message", default="")
    ap.add_argument("--catalog-out", default="nim_catalog.json")
    a = ap.parse_args()
    f = filters(a.commit_message)
    names = [k for k in KEY_NAMES if os.environ.get(k)]
    print(f"API key secrets present (names only): {names or 'none'}", file=sys.stderr)
    if not names:
        print(f"::error::no NVIDIA API key secret found (looked for {', '.join(KEY_NAMES)})")
        return 1
    key = os.environ[names[0]]
    cfg = yaml.safe_load((HERE / "models.yaml").read_text())
    d = cfg["defaults"]
    cat = catalog(key)
    Path(a.catalog_out).write_text(json.dumps(cat, indent=1))
    ids = {c["id"].lower(): c["id"] for c in cat}
    by_norm = {}
    for c in cat:
        by_norm.setdefault(norm(c["id"]), []).append(c["id"])
    print(f"live catalog: {len(cat)} models", file=sys.stderr)
    for c in sorted(cat, key=lambda c: c["id"]):
        print(f"  catalog: {c['id']} owned_by={c.get('owned_by', '')} created={c.get('created', '')}", file=sys.stderr)

    want = f.get("models", "all")
    sel = [m for m in cfg["models"] if want == "all" or m["model_id"] in want.split(",")]
    benches = f.get("benches", "ifeval,gpqa").split(",")
    reps, shards, limit = int(f.get("repeats", 1)), int(f.get("shards", 4)), int(f.get("limit", 0))
    ref_reps = int(f.get("ref_repeats", reps))
    jobs, resolved = [], {}
    for m in sel:
        api_id = next((ids[c.lower()] for c in m.get("nim", []) if c.lower() in ids), None)
        how = "listed id"
        if not api_id:
            hits = by_norm.get(norm(m["model_id"]), [])
            if len(hits) == 1:
                api_id, how = hits[0], "normalized-name match"
        if not api_id:
            print(f"::warning::{m['model_id']}: not in the live NVIDIA catalog (tried {m.get('nim')}); skipped",
                  file=sys.stderr)
            continue
        resolved[m["model_id"]] = api_id
        print(f"{m['model_id']} -> {api_id} ({how})", file=sys.stderr)
        r = ref_reps if m["model_id"] in REFS else reps
        for bench in benches:
            if bench not in m.get("benches", []):
                continue
            if bench == "gpqa":
                modes = f.get("gpqa_modes", "nothink,forced,think").split(",") if m.get("reasoning") else ["nothink"]
                tm = f.get("think_models", "moonshotai/Kimi-K3.1-Pro")
                if tm != "all" and m["model_id"] not in tm.split(","):
                    modes = [x for x in modes if x not in ("think", "forcedlong")]
            else:
                modes = f.get("ifeval_modes", "nothink").split(",") if m.get("reasoning") else ["nothink"]
            for mode in dict.fromkeys(modes):
                n = int(f.get("think_shards", 8)) if mode in ("think", "forcedlong") else shards
                budget = (d["ifeval_max_tokens"] if bench == "ifeval" else
                          d["gpqa_think_budget"] if mode in ("think", "forcedlong") else d["gpqa_budget"])
                for rep in range(1 if mode in ("think", "forcedlong") else r):   # think mode: one repeat (cost)
                    jobs += [{"model_id": m["model_id"], "api_id": api_id, "bench": bench, "mode": mode,
                              "rep": rep, "shard": f"{k}/{n}", "budget": budget, "limit": limit,
                              "reasoning": bool(m.get("reasoning")), "anchor": bool(m.get("anchor")), "items": f.get("items", "")}
                             for k in range(n)]
    # pack: one runner job per (model, repeat) runs all its tasks concurrently (nim/run_pack.py)
    packs = {}
    for j in jobs:
        packs.setdefault((j["model_id"], j["rep"]), []).append(j)
    jobs = [{"model_id": m, "api_id": ts[0]["api_id"], "rep": r, "n_tasks": len(ts), "tasks": ts}
            for (m, r), ts in packs.items()]
    if len(jobs) > 256:
        print(f"::error::{len(jobs)} jobs > 256 matrix limit: narrow models= or benches=", file=sys.stderr)
        return 1
    out = f"jobs={json.dumps({'include': jobs})}\nhas_jobs={'true' if jobs else 'false'}\n"
    out += f"smoke={'true' if limit else 'false'}\n"
    out += f"resume={f.get('resume', '')}\n"
    if os.environ.get("GITHUB_OUTPUT"):
        with open(os.environ["GITHUB_OUTPUT"], "a") as fh:
            fh.write(out)
    print(f"{len(jobs)} packed jobs ({sum(j['n_tasks'] for j in jobs)} tasks); resolved {len(resolved)}/{len(sel)} models")
    print(json.dumps(resolved, indent=1))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
