"""Plan paired quantization evaluations: one job per (task, model, mode, shard[, runner]); every requested quant
of the model is scored inside that job, from one GGUF repo pinned to one Hub revision.

Trigger (head commit message on a claude/** branch, never in a commit body):
  [qeval task=ifeval set=ladder]                 a named set from qeval/models.yaml
  [qeval task=gpqa models=qwen3-4b quants=Q8_0,Q4_K_M modes=nothink,forced shards=20]
  options: set= models= quants= modes= shards= only=0,3 (shard indices) limit=N (smoke, not committed)
           runners=x64,arm64 (speed only) budget=4096 (gpqa) langs=en,sw (gmmlu)
Writes jobs=<json>, has_jobs=, smoke= to $GITHUB_OUTPUT and the resolved file manifest to qeval-manifest.json.
"""
from __future__ import annotations

import argparse
import json
import math
import os
import re
import sys
import time
from pathlib import Path

import yaml

HERE = Path(__file__).resolve().parent
RUNNERS = {"x64": ("ubuntu-24.04", "gh_ubuntu_x64_4c"), "arm64": ("ubuntu-24.04-arm", "gh_ubuntu_arm64_4c")}
SPLIT = re.compile(r"-\d{5}-of-\d{5}\.gguf$", re.I)


def filters(msg: str) -> dict:
    m = re.search(r"\[qeval([^\]]*)\]", msg or "")
    return dict(kv.split("=", 1) for kv in (m.group(1).split() if m else []) if "=" in kv)


def retry(fn, tries: int = 6):
    for k in range(tries):
        try:
            return fn()
        except Exception as e:  # noqa: BLE001
            if k == tries - 1:
                raise
            print(f"retry after {type(e).__name__}: {str(e)[:160]}", file=sys.stderr)
            time.sleep(min(120, 10 * 2 ** k))


ALIASES = {"BF16": ["F16"], "Q3_K_M": ["Q3_K_L"]}  # same-repo stand-ins when a repo lacks the rung


def resolve(api, m: dict, quants: list[str]) -> dict | None:
    """Pin the GGUF repo to its current commit and find one file per quant there (no mixing of repos).
    A missing rung may be replaced by its same-repo alias (BF16 -> F16, Q3_K_M -> Q3_K_L); the file's real
    quant label is what gets recorded."""
    try:
        info = retry(lambda: api.model_info(m["repo"], files_metadata=True))
    except Exception as e:  # noqa: BLE001
        print(f"::warning::{m['repo']}: {type(e).__name__}; skipped", file=sys.stderr)
        return None
    files = {}
    for s in info.siblings or []:
        name = s.rfilename
        if not name.lower().endswith(".gguf") or SPLIT.search(name) or "mmproj" in name.lower():
            continue
        for q in {x for q in quants for x in [q, *ALIASES.get(q, [])]}:
            if re.search(rf"[-_.]{re.escape(q.lower())}\.gguf$", name.lower()):
                prev = files.get(q)
                if prev is None or ("/" in prev["file"], len(prev["file"])) > ("/" in name, len(name)):
                    lfs = getattr(s, "lfs", None)
                    files[q] = {"quant": q, "file": name, "size": getattr(s, "size", None) or (lfs.size if lfs else None),
                                "sha256": (lfs.sha256 if lfs else None) or getattr(s, "blob_id", None)}
    for q in quants:
        if q not in files:
            alt = next((x for x in ALIASES.get(q, []) if x in files), None)
            if alt:
                files[q] = files[alt]
    missing = [q for q in quants if q not in files]
    if missing:
        print(f"::warning::{m['repo']}@{info.sha[:8]}: no file for {missing}; those quants are skipped", file=sys.stderr)
    base_rev = None
    try:
        base_rev = retry(lambda: api.model_info(m["model_id"]).sha, tries=2)
    except Exception as e:  # noqa: BLE001 - gated originals (meta-llama) may refuse
        print(f"  {m['model_id']}: base revision unavailable ({type(e).__name__})", file=sys.stderr)
    return {"repo": m["repo"], "revision": info.sha, "base_revision": base_rev,
            "files": list({files[q]["file"]: files[q] for q in quants if q in files}.values())}


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--commit-message", default="")
    a = ap.parse_args()
    f = filters(a.commit_message)
    cfg = yaml.safe_load((HERE / "models.yaml").read_text())
    only = {int(x) for x in f.get("only", "").split(",") if x}
    limit = int(f.get("limit", 0))
    from huggingface_hub import HfApi

    api = HfApi(token=os.environ.get("HF_TOKEN") or None)
    jobs, manifest = [], {}
    # set=a,b runs several named sets in one workflow run (one max-parallel cap); without set=, task= + models=
    runs = []
    for name in [x for x in f.get("set", "").split(",") if x] or [""]:
        st = cfg["sets"].get(name, {})
        runs.append((f.get("task") or st.get("task"),
                     f["models"].split(",") if f.get("models") else st.get("models", []),
                     f["quants"].split(",") if f.get("quants") else st.get("quants", ["Q8_0", "Q4_K_M"]),
                     f["modes"].split(",") if f.get("modes") else st.get("modes", ["nothink"]), st.get("repos", {})))
    tasks = []
    for task, ids, quants, modes, repos in runs:
      tasks.append(task)
      for mid in ids:
          m = cfg["models"].get(mid)
          if not m or not task:
              print(f"::warning::unknown model {mid} or no task; skipped", file=sys.stderr)
              continue
          if m and mid in repos:  # per-set repo (a repo that ships the whole ladder)
              m = {**m, "repo": repos[mid]}
          r = resolve(api, m, quants)
          if not r or not r["files"]:
              continue
          manifest[f"{task}:{mid}"] = {**m, **r}
          for mode in modes:
              if task != "speed" and ((mode == "nothink" and m["think"] == "always") or
                                      (mode in ("think", "forced") and m["think"] == "none")):
                  print(f"  {mid}: mode {mode} does not apply (think={m['think']}); skipped", file=sys.stderr)
                  continue
              key = f"gpqa_{mode}" if task == "gpqa" else task
              hours = m["params_b"] * cfg["task_hours_per_b"][key] * sum(cfg["cost"].get(x["quant"], 1.0) for x in r["files"])
              n = int(f.get("shards") or max(1, math.ceil(hours / cfg["max_job_hours"])))
              # speed: one job per quant (16k-token prefill of a 9B Q8_0 takes ~1 h per repeat set)
              groups = [[x] for x in r["files"]] if task == "speed" else [r["files"]]
              if task == "speed":
                  n = 1
              runners = f.get("runners", "x64,arm64").split(",") if task == "speed" else ["x64"]
              for rn in runners:
                for files in groups:
                  for k in range(n):
                      if only and k not in only:
                          continue
                      jobs.append({"task": task, "id": mid, "model_id": m["model_id"], "repo": r["repo"],
                                   "revision": r["revision"], "base_revision": r["base_revision"] or "",
                                   "files": json.dumps(files), "quants": ",".join(x["quant"] for x in files),
                                   "mode": mode, "shard": f"{k}/{n}", "limit": limit, "think": m["think"],
                                   "budget": int(f.get("budget", 4096)), "langs": f.get("langs", ",".join(cfg["gmmlu_languages"])),
                                   "runs_on": RUNNERS[rn][0], "machine_id": RUNNERS[rn][1]})
              print(f"{mid} {mode}: {r['repo']}@{r['revision'][:8]} {[x['quant'] for x in r['files']]} "
                    f"~{hours:.1f} runner-h -> {n} shard(s)", file=sys.stderr)
    if len(jobs) > 256:
        print(f"::warning::{len(jobs)} jobs; only the first 256 run (use only= / models= for the rest)", file=sys.stderr)
        jobs = jobs[:256]
    Path("qeval-manifest.json").write_text(json.dumps(manifest, indent=1))
    out = f"jobs={json.dumps({'include': jobs})}\nhas_jobs={'true' if jobs else 'false'}\nsmoke={'true' if limit else 'false'}\n"
    out += f"task={'+'.join(t for t in tasks if t)}\n"
    if os.environ.get("GITHUB_OUTPUT"):
        with open(os.environ["GITHUB_OUTPUT"], "a") as fh:
            fh.write(out)
    print(f"{len(jobs)} jobs")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
