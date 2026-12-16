"""Run many nim/run.py tasks (bench x mode x shard) of one model concurrently inside one job.

API jobs need no CPU, and one job per shard queues for hours behind the shared 20-job runner pool, so the plan packs
all tasks of a (model, repeat) into one job and this driver runs them as parallel subprocesses.
  TASKS='[{...}, ...]' python nim/run_pack.py --max-tasks 8 --out-dir results
Each task dict holds the run.py arguments (bench, api_id, model_id, mode, reasoning, shard, rep, budget, limit).
"""
from __future__ import annotations

import argparse
import concurrent.futures as cf
import json
import os
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
PRIOR = os.environ.get("NIM_PRIOR_DIR", "")


def run(t: dict, out_dir: Path, parallel: int, deadline: float) -> tuple[str, int]:
    slug = f"{t['bench']}_{t['model_id']}_{t['mode']}_r{t['rep']}_{t['shard']}".replace("/", "_")
    cmd = [sys.executable, str(HERE / "run.py"), "--bench", t["bench"], "--api-id", t["api_id"], "--model-id",
           t["model_id"], "--mode", t["mode"], "--reasoning", str(int(t["reasoning"])), "--shard", t["shard"],
           "--rep", str(t["rep"]), "--budget", str(t["budget"]), "--limit", str(t["limit"]), "--parallel",
           str(parallel), "--deadline-min", str(deadline), "--out", str(out_dir / f"{slug}.json")] + (["--prior-dir", PRIOR] if PRIOR else []) + (["--items", t["items"]] if t.get("items") else [])
    with open(out_dir / f"{slug}.log", "w") as log:
        rc = subprocess.run(cmd, stdout=log, stderr=subprocess.STDOUT).returncode
    lines = (out_dir / f"{slug}.log").read_text().splitlines()
    summ = ""
    for k, ln in enumerate(lines):
        if ln == "NIM_JSON_BEGIN" and k + 1 < len(lines):
            try:
                d = json.loads(lines[k + 1])
                summ = (f"n={d['n']}/{d['n_items']} score={d.get('acc', d.get('prompt_strict'))} "
                        f"trunc={d['truncated']} think_seen={d['think_seen']} retries={d['stats']['http_retries']} "
                        f"errors={len(d['errors'])} first_error={(d['errors'] or [{}])[0].get('error', '')[:200]!r} "
                        f"notes={d['client_notes']}")
            except Exception:  # noqa: BLE001
                pass
    print(f"[{'ok' if rc == 0 else 'FAIL'}] {slug}: " + (summ or " | ".join(lines[-3:])[-400:]), flush=True)
    return slug, rc


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--max-tasks", type=int, default=8)
    ap.add_argument("--parallel", type=int, default=3, help="requests in flight per task")
    ap.add_argument("--deadline-min", type=float, default=290)
    ap.add_argument("--out-dir", default="results")
    a = ap.parse_args()
    tasks = json.loads(os.environ["TASKS"])
    out = Path(a.out_dir)
    out.mkdir(parents=True, exist_ok=True)
    print(f"{len(tasks)} tasks, up to {a.max_tasks} at once x {a.parallel} requests", flush=True)
    with cf.ThreadPoolExecutor(a.max_tasks) as ex:
        res = list(ex.map(lambda t: run(t, out, a.parallel, a.deadline_min), tasks))
    bad = [s for s, rc in res if rc]
    print(f"done: {len(res) - len(bad)} ok, {len(bad)} failed {bad}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
