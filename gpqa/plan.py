"""Plan GPQA Diamond jobs: one per (model, question shard).

Filters come from the head commit message, e.g. "[gpqa models=Qwen/Qwen3.5-9B quant=Q4_K_M shards=20 budget=4096]":
  models=<ids>   comma list of Hub model ids (required)
  quant=Q4_K_M   GGUF quant type (a published file is required)
  shards=N       question shards per model (default 20)
  budget=N       max generated tokens per question, thinking included (default 4096)
  only=7,12      run only these shard indices (re-run of failed shards)
  parts=M        split each shard into M jobs (every M-th item; for shards that hit the job time limit)
  pairs=<yaml>   {model_id: repo}: take every precision from this one repository (paired runs)
  revision=pin   pin the repository's current commit for the whole run
  subset=N       fixed seeded subset of N items (same items for every model and precision)
  limit=N        smoke test: first N questions of each shard (results not committed)
"""
from __future__ import annotations

import argparse
import json
import os
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "ifeval"))
from plan import find_gguf  # noqa: E402  (ifeval/plan.py)


def filters(msg: str) -> dict:
    m = re.search(r"\[gpqa([^\]]*)\]", msg or "")
    return dict(kv.split("=", 1) for kv in (m.group(1).split() if m else []) if "=" in kv)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--commit-message", default="")
    a = ap.parse_args()
    f = filters(a.commit_message)
    from huggingface_hub import HfApi

    api = HfApi(token=os.environ.get("HF_TOKEN") or None)
    quant, n = f.get("quant", "Q4_K_M"), int(f.get("shards", 20))
    jobs = []
    pin_repo = {}
    if f.get("pairs"):
        import yaml
        pin_repo = yaml.safe_load((Path(__file__).resolve().parents[1] / f["pairs"]).read_text()) or {}
    parts = int(f.get("parts", 1))
    only = {int(x) for x in f.get("only", "").split(",") if x}
    for mid in [x for x in f.get("models", "").split(",") if x]:
        g = find_gguf(api, mid, pin_repo.get(mid), quant)
        if g and pin_repo.get(mid) and g[0] != pin_repo[mid]:
            print(f"::warning::{mid}: no {quant} in pinned repo {pin_repo[mid]}; skipped", file=sys.stderr)
            continue
        if not g:
            print(f"::warning::{mid}: no published {quant} GGUF; skipped", file=sys.stderr)
            continue
        repo, file, size = g
        rev = ""
        if f.get("revision") == "pin":
            try:
                rev = api.model_info(repo).sha or ""
            except Exception:  # noqa: BLE001
                rev = ""
        print(f"{mid}: {repo}/{file} ({size / 1e9:.1f} GB), {n} shards", file=sys.stderr)
        jobs += [{"model_id": mid, "repo": repo, "file": file, "quant": quant, "shard": f"{k}/{n}",
                  "budget": int(f.get("budget", 4096)), "limit": int(f.get("limit", 0)), "mode": mode, "revision": rev,
                  "subset": int(f.get("subset", 0)), "part": f"{j}/{parts}"}
                 for k in range(n) if (not only or k in only) for mode in f.get("modes", "think").split(",")
                 for j in range(parts)]
    out = f"jobs={json.dumps({'include': jobs})}\nhas_jobs={'true' if jobs else 'false'}\n"
    out += f"smoke={'true' if int(f.get('limit', 0)) else 'false'}\n"
    if os.environ.get("GITHUB_OUTPUT"):
        with open(os.environ["GITHUB_OUTPUT"], "a") as fh:
            fh.write(out)
    print(out[:2000])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
