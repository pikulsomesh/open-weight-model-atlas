"""Plan the IFEval re-measurement matrix: one job per (model, prompt shard).

Finds a Q8_0 GGUF for each model in ifeval/models.yaml (the listed `gguf` repo, else a Hub
search over GGUF repos named after the model, preferring the publisher and well-known
converters), and writes `jobs=<json>` / `has_jobs=` to $GITHUB_OUTPUT (or stdout).

Filters come from the head commit message, e.g. "[ifeval models=Qwen/Qwen2.5-0.5B-Instruct limit=20]":
  models=<ids>   comma list of model ids (default: all)
  limit=N        smoke test: first N prompts of each shard only (results are not committed)
  shards=N       override the shard count for every model
  only=0,2       run only these shard indices (re-run of failed shards)
  quant=Q4_K_M   GGUF quant type to run (default Q8_0); other types skip models without a published file
"""
from __future__ import annotations

import argparse
import json
import math
import os
import re
import sys
from pathlib import Path

import yaml

HERE = Path(__file__).resolve().parent
PREFERRED = ("bartowski", "unsloth", "lmstudio-community", "QuantFactory", "mradermacher", "second-state",
             "MaziyarPanahi", "NousResearch", "Qwen", "ggml-org", "TheBloke")
SPLIT = re.compile(r"-\d{5}-of-\d{5}\.gguf$", re.I)


def filters(msg: str) -> dict:
    m = re.search(r"\[ifeval([^\]]*)\]", msg or "")
    return dict(kv.split("=", 1) for kv in (m.group(1).split() if m else []) if "=" in kv)


def q8_file(api, repo: str, quant: str = "Q8_0") -> tuple[str, int] | None:
    try:
        files = [(e.path, getattr(e, "size", 0) or 0) for e in api.list_repo_tree(repo, recursive=True)]
    except Exception as e:  # noqa: BLE001 - missing / gated repo
        print(f"  {repo}: {type(e).__name__}", file=sys.stderr)
        return None
    hits = sorted((f for f in files if re.search(rf"[-_.]{re.escape(quant.lower())}\.gguf$", f[0], re.I) and not SPLIT.search(f[0])
                   and "mmproj" not in f[0].lower()), key=lambda f: ("/" in f[0], len(f[0])))
    return hits[0] if hits else None


def find_gguf(api, model_id: str, given: str | None, quant: str = "Q8_0") -> tuple[str, str, int] | None:
    org, name = model_id.split("/", 1)
    cands = [given] if given else []
    cands += [f"{org}/{name}-GGUF", f"bartowski/{name}-GGUF", f"bartowski/{org}_{name}-GGUF",
              f"unsloth/{name}-GGUF", f"lmstudio-community/{name}-GGUF", f"QuantFactory/{name}-GGUF",
              f"mradermacher/{name}-GGUF"]
    try:  # whatever else the Hub has, most-downloaded first
        found = [m.id for m in api.list_models(search=name, filter="gguf", sort="downloads", limit=40)]
    except Exception:  # noqa: BLE001
        found = []
    low = name.lower()
    found = [r for r in found if r.split("/", 1)[1].lower().replace("_", "-").startswith(
        (low, f"{org.lower()}-{low}")) and "i1-gguf" not in r.lower()]
    found.sort(key=lambda r: (r.split("/")[0] not in PREFERRED,))
    seen = set()
    for repo in cands + found:
        if not repo or repo in seen:
            continue
        seen.add(repo)
        hit = q8_file(api, repo, quant)
        if hit:
            return repo, hit[0], hit[1]
    return None


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--commit-message", default="")
    ap.add_argument("--max-gb", type=float, default=10.0)
    a = ap.parse_args()
    f = filters(a.commit_message)
    cfg = yaml.safe_load((HERE / "models.yaml").read_text())
    want = set(f["models"].split(",")) if f.get("models") else None
    quant = f.get("quant", "Q8_0")
    from huggingface_hub import HfApi

    api = HfApi(token=os.environ.get("HF_TOKEN") or None)
    jobs = []
    # pairs=<yaml>: {model_id: repo} so both precisions of a pair come from one repository (same-build re-runs)
    pin_repo = yaml.safe_load((HERE.parent / f["pairs"]).read_text()) if f.get("pairs") else {}
    if pin_repo:
        want = set(pin_repo) if want is None else want & set(pin_repo)
    revs = {}

    def revision(repo):
        if f.get("revision") != "pin" or not repo or repo in revs:
            return revs.get(repo, "")
        try:
            revs[repo] = api.model_info(repo).sha or ""
        except Exception:  # noqa: BLE001
            revs[repo] = ""
        return revs[repo]
    for m in cfg["models"]:
        if want and m["model_id"] not in want:
            continue
        g = (m["model_id"], "", int(m["params_b"] * (2e9 if m.get("dtype") == "bfloat16" else 4e9))) if m.get("backend") == "hf" else \
            find_gguf(api, m["model_id"], pin_repo.get(m["model_id"]) or m.get("gguf"), quant)
        if g and pin_repo.get(m["model_id"]) and g[0] != pin_repo[m["model_id"]]:
            print(f"::warning::{m['model_id']}: {quant} not in pinned repo {pin_repo[m['model_id']]}; skipped", file=sys.stderr)
            continue
        if not g and quant != "Q8_0":
            print(f"::warning::{m['model_id']}: no published {quant} GGUF; skipped", file=sys.stderr)
            continue
        if not g:  # convert the original weights to Q8_0 in the job (llama.cpp convert_hf_to_gguf.py)
            print(f"{m['model_id']}: no Q8_0 GGUF on the Hub; the job converts the original weights", file=sys.stderr)
            g = (m["model_id"], "", int(m["params_b"] * 1.07e9))
        repo, file, size = g
        if size / 1e9 > a.max_gb:
            print(f"::warning::{m['model_id']}: {file} is {size / 1e9:.1f} GB; skipped", file=sys.stderr)
            continue
        mt = m.get("max_tokens", cfg["defaults"]["max_tokens"])
        n = int(f.get("shards") or m.get("shards") or max(1, math.ceil(m["params_b"] / 1.4)) * (2 if mt > 1280 else 1))
        print(f"{m['model_id']}: {repo}/{file} ({size / 1e9:.1f} GB), {n} shard(s)", file=sys.stderr)
        only = {int(x) for x in f.get("only", "").split(",") if x}
        for k in range(n):
            if only and k not in only:
                continue
            jobs.append({"model_id": m["model_id"], "repo": repo, "file": file, "shard": f"{k}/{n}",
                         "max_tokens": mt, "chat": int(m.get("chat", cfg["defaults"]["chat"])),
                         "limit": int(f.get("limit", 0)), "backend": m.get("backend", "llama"),
                         "dtype": m.get("dtype", "float32"), "quant": quant, "revision": revision(repo) if file else ""})
    if len(jobs) > 256:
        print(f"::warning::{len(jobs)} jobs; only the first 256 run", file=sys.stderr)
        jobs = jobs[:256]
    out = f"jobs={json.dumps({'include': jobs})}\nhas_jobs={'true' if jobs else 'false'}\n"
    out += f"smoke={'true' if int(f.get('limit', 0)) else 'false'}\n"
    if os.environ.get("GITHUB_OUTPUT"):
        with open(os.environ["GITHUB_OUTPUT"], "a") as fh:
            fh.write(out)
    print(out[:2000])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
