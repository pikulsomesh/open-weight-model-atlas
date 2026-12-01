"""Build the GitHub Actions matrices for the quantization-retention workflow.

Lists each GGUF repo on the Hugging Face Hub, keeps the ladder quants it actually ships,
and writes two matrices to $GITHUB_OUTPUT (or stdout):

  eval: one job per (model, quant file, task) -> accuracy on a fixed task subset
  kld:  one job per model -> KL divergence of every quant against the BF16 reference

Usage: python retention/plan.py [--models all|id,id] [--quants all|Q4_K_M,...] [--tasks all|hellaswag,...]
       [--smoke]   (tiny task counts, for testing the harness itself)
"""
from __future__ import annotations

import argparse
import json
import os
import re
import sys
from pathlib import Path

import yaml

HERE = Path(__file__).resolve().parent
SHARD = re.compile(r"-\d{5}-of-\d{5}\.gguf$", re.I)


def pick_files(files: dict[str, int], quants: list[str]) -> dict[str, dict]:
    """Map quant label -> {file, bytes}. Same rule as the speed harness (bench/lib/common.py):
    name ends with [-_.]<QUANT>.gguf, split GGUFs skipped, top-level then shortest name wins."""
    out: dict[str, dict] = {}
    for q in quants:
        rx = re.compile(rf"[-_.]{re.escape(q)}\.gguf$", re.I)
        hits = sorted((f for f in files if rx.search(f) and not SHARD.search(f)),
                      key=lambda f: ("/" in f, len(f)))
        if hits:
            out[q] = {"file": hits[0], "bytes": files[hits[0]]}
    return out


def list_repo(repo: str) -> dict[str, int]:
    from huggingface_hub import HfApi
    api = HfApi(token=os.environ.get("HF_TOKEN") or None)
    return {e.path: getattr(e, "size", 0) or 0 for e in api.list_repo_tree(repo, recursive=True)
            if e.path.lower().endswith(".gguf")}


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--models", default="all")
    ap.add_argument("--quants", default="all")
    ap.add_argument("--tasks", default="all")
    ap.add_argument("--smoke", action="store_true")
    ap.add_argument("--max-gb", type=float, default=9.5, help="skip files larger than this (runner disk)")
    a = ap.parse_args()

    cfg = yaml.safe_load((HERE / "models.yaml").read_text())
    want_m = None if a.models == "all" else set(a.models.split(","))
    want_q = None if a.quants == "all" else {q.strip().upper() for q in a.quants.split(",")}
    tasks = list(cfg["tasks"]) if a.tasks == "all" else [t for t in a.tasks.split(",") if t in cfg["tasks"]]
    eval_jobs, kld_jobs, skipped = [], [], []

    for m in cfg["llm"]:
        if want_m and m["id"] not in want_m:
            continue
        ladder = cfg["ladders"][m["ladder"]]
        files = pick_files(list_repo(m["repo"]), ladder)
        ref_q = next((q for q in cfg["reference_quants"] if q in files), None)
        if not ref_q:
            skipped.append(f"{m['id']}: no unquantized GGUF in {m['repo']}")
            continue
        quants = [q for q in ladder if q in files and (not want_q or q in want_q or q == ref_q)]
        for q in ladder:
            if q not in files:
                skipped.append(f"{m['id']}: {q} not shipped by {m['repo']}")
        for q in quants:
            gb = files[q]["bytes"] / 1e9
            if gb > a.max_gb:
                skipped.append(f"{m['id']}: {q} is {gb:.1f} GB > {a.max_gb} GB")
                continue
            for t in tasks:
                eval_jobs.append({"model": m["id"], "model_id": m["model_id"], "repo": m["repo"],
                                  "quant": q, "file": files[q]["file"], "task": t,
                                  "reference": q == ref_q})
        others = {q: files[q]["file"] for q in quants if q != ref_q and files[q]["bytes"] / 1e9 <= a.max_gb}
        if others and files[ref_q]["bytes"] / 1e9 <= a.max_gb:
            kld_jobs.append({"model": m["id"], "model_id": m["model_id"], "repo": m["repo"],
                             "ref_quant": ref_q, "ref_file": files[ref_q]["file"],
                             "quants": json.dumps(others)})

    if len(eval_jobs) > 256:
        print(f"eval matrix has {len(eval_jobs)} jobs > 256 (GitHub limit); pass fewer --models",
              file=sys.stderr)
        return 1
    for s in skipped:
        print("skip:", s, file=sys.stderr)
    print(f"{len(eval_jobs)} eval jobs, {len(kld_jobs)} kld jobs", file=sys.stderr)
    out = {
        "eval": json.dumps({"include": eval_jobs}),
        "kld": json.dumps({"include": kld_jobs}),
        "has_eval": str(bool(eval_jobs)).lower(),
        "has_kld": str(bool(kld_jobs)).lower(),
        "smoke": str(a.smoke).lower(),
    }
    gh = os.environ.get("GITHUB_OUTPUT")
    with (open(gh, "a") if gh else sys.stdout) as f:
        for k, v in out.items():
            f.write(f"{k}={v}\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
