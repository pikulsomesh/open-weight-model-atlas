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
    try:
        return {e.path: getattr(e, "size", 0) or 0 for e in api.list_repo_tree(repo, recursive=True)
                if e.path.lower().endswith(".gguf")}
    except Exception as e:   # missing / gated repo: treat as empty, plan reports the skip
        print(f"warn: cannot list {repo}: {type(e).__name__}", file=sys.stderr)
        return {}


def choose_reference(m: dict, cfg: dict, files: dict, max_gb: float) -> tuple[str | None, dict | None, str | None]:
    """(quant label, {file, bytes}, download repo or None) of the reference.
    1. an unquantized file (reference_quants) in the model's own repo that fits the runner disk;
    2. the same from the model's ref_repos (another publisher's conversion of the same weights);
    3. reference_fallback (Q8_0) from the own repo, for models whose BF16 file exceeds the
       runner disk (7-9B). Retention is then relative to Q8_0, recorded in reference_quant."""
    def fits(info): return info["bytes"] / 1e9 <= max_gb
    for q in cfg["reference_quants"]:
        if q in files and fits(files[q]):
            return q, files[q], None
    for rr in m.get("ref_repos") or []:
        rf = pick_files(list_repo(rr), cfg["reference_quants"])
        for q in cfg["reference_quants"]:
            if q in rf and fits(rf[q]):
                return q, rf[q], rr
    for q in cfg.get("reference_fallback") or []:
        if q in files and fits(files[q]):
            return q, files[q], None
    return None, None, None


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
        ref_q, ref_info, ref_repo = choose_reference(m, cfg, files, a.max_gb)
        if not ref_q:
            skipped.append(f"{m['id']}: no usable reference GGUF in {m['repo']} or {m.get('ref_repos') or '-'}")
            continue
        files[ref_q] = ref_info
        ref_rank = ladder.index(ref_q) if ref_q in ladder else -1
        quants = [q for q in ladder if q in files and ladder.index(q) >= ref_rank
                  and (not want_q or q in want_q or q == ref_q)]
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
                                  "dl_repo": ref_repo if (q == ref_q and ref_repo) else "",
                                  "quant": q, "file": files[q]["file"], "task": t,
                                  "reference": q == ref_q})
        others = {q: files[q]["file"] for q in quants if q != ref_q and files[q]["bytes"] / 1e9 <= a.max_gb}
        if others:
            kld_jobs.append({"model": m["id"], "model_id": m["model_id"], "repo": m["repo"],
                             "ref_quant": ref_q, "ref_file": ref_info["file"], "ref_repo": ref_repo or "",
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
