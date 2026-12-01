"""Rebuild a run's results CSV from GitHub Actions job logs (for when artifacts cannot be
downloaded). Jobs print their CSV between "=== ATLAS_CSV_BEGIN ===" and "=== ATLAS_CSV_END ===".
Usage: python bench/tools/harvest_logs.py <run_id> <out.csv>   (needs `gh` with repo read access)
"""
from __future__ import annotations

import csv
import io
import json
import re
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from lib.common import CSV_COLUMNS  # noqa: E402

REPO = "pikulsomesh/open-weight-model-atlas"
TS = re.compile(r"^﻿?\d{4}-\d\d-\d\dT[\d:.]+Z ")


def gh(path: str) -> str:
    import time
    for attempt in range(5):  # the Actions API returns occasional 502s on large runs
        r = subprocess.run(["gh", "api", path], capture_output=True, text=True)
        if r.returncode == 0:
            return r.stdout
        time.sleep(5 * (attempt + 1))
    return r.stdout


def blocks(log: str) -> list[str]:
    lines = [TS.sub("", l) for l in log.splitlines()]
    out, cur = [], None
    for l in lines:
        if l.strip() == "=== ATLAS_CSV_BEGIN ===":
            cur = []
        elif l.strip() == "=== ATLAS_CSV_END ===":
            if cur:
                out.append("\n".join(cur))
            cur = None
        elif cur is not None and not l.startswith(("+ ", "##[")):
            cur.append(l)
    return out


RUNNER_MACHINE = {"ubuntu-24.04-arm": "gh_ubuntu_arm64_4c", "ubuntu-24.04": "gh_ubuntu_x64_4c",
                  "linux-arm64": "gh_ubuntu_arm64_4c", "linux-x64": "gh_ubuntu_x64_4c", "macos-arm64": "gh_macos_arm64",
                  "macos-15": "gh_macos_arm64"}
MPATH = re.compile(r"models--([^/]+)--([^/]+)/snapshots/[^/]+/(\S+\.gguf)")
_sizes: dict[str, dict[str, int]] = {}


def hf_size(repo: str, fname: str) -> str:
    if repo not in _sizes:
        try:
            tree = json.loads(subprocess.run(
                ["curl", "-sf", f"https://huggingface.co/api/models/{repo}/tree/main?recursive=1"],
                capture_output=True, text=True, timeout=60).stdout or "[]")
            _sizes[repo] = {t["path"]: t.get("size", 0) for t in tree if t.get("type") == "file"}
        except Exception:  # noqa: BLE001
            _sizes[repo] = {}
    return str(_sizes[repo].get(fname, ""))


def rows_from_rowlines(log: str, job: dict, run_id: str) -> list[dict]:
    """Fallback for runs made before the per-job CSV echo existed: rebuild llama-bench rows from
    the `sysinfo`, `mem_bw_gbps`, `llama-bench -m <path>` and `ROW {...}` lines. values_raw and
    the per-row timestamp are not recoverable; notes say so."""
    runner = job["name"].rsplit("(", 1)[-1].rstrip(")")
    machine = RUNNER_MACHINE.get(runner, "")
    info, bw, repo, fname, out = {}, "", "", "", []
    for l in (TS.sub("", x) for x in log.splitlines()):
        if l.startswith("sysinfo "):
            info = json.loads(l[8:])
        elif l.startswith("mem_bw_gbps "):
            bw = l.split()[1]
        elif "llama-bench -m" in l and (m := MPATH.search(l)):
            repo, fname = f"{m.group(1)}/{m.group(2)}", m.group(3)
        elif l.startswith("ROW "):
            r = json.loads(l[4:])
            if r.get("backend", "").startswith("llama_cpp") and fname and r["quant"].lower() not in fname.lower():
                continue
            row = {"run_id": run_id, "date_utc": job.get("completed_at") or "", "evidence_level": "MEASURED",
                   "measured_by": "project", "machine_id": machine,
                   "tier_id": {"gh_ubuntu_x64_4c": "cpu_4c_16g", "gh_ubuntu_arm64_4c": "cpu_4c_16g"}.get(machine, ""),
                   "mem_bw_gbps": bw, "task": "llm", "threads": "", "n_repeats": "3",
                   "metric": "tok_s", "variant_repo": repo, "variant_file": fname,
                   "file_size_bytes": hf_size(repo, fname) if repo else "",
                   "notes": "harvested from ROW log lines (pre-CSV-echo run); values_raw not recoverable"}
            row.update({k: info.get(k, "") for k in ("os", "arch", "cpu_model", "cores_logical",
                                                     "cores_physical", "ram_gb", "cpu_flags")})
            row.update({k: r.get(k, "") for k in ("model_id", "quant", "backend", "test",
                                                  "value_mean", "value_std", "status")})
            row["n_gpu_layers"] = "99" if "metal" in row["backend"] else "0"
            if "@d" in row["test"]:
                row["context_depth"] = row["test"].split("@d")[1]
            out.append(row)
    return out


def main() -> int:
    run_id, out = sys.argv[1], Path(sys.argv[2])
    jobs = []
    page = 1
    while True:
        js = json.loads(gh(f"repos/{REPO}/actions/runs/{run_id}/jobs?per_page=50&page={page}") or "{}").get("jobs", [])
        jobs += js
        if len(js) < 50:
            break
        page += 1
    rows, seen = [], set()
    collect = [j for j in jobs if j["name"] == "collect" and j["conclusion"] == "success"]
    ran = [j for j in jobs if j["name"] not in ("plan", "collect") and j.get("conclusion") in ("success", "failure")]
    for j in (collect or ran):
        log = gh(f"repos/{REPO}/actions/jobs/{j['id']}/logs")
        bl = blocks(log)
        found = [r for b in bl for r in csv.DictReader(io.StringIO(b))]
        if not found and not collect:
            found = rows_from_rowlines(log, j, run_id)
        for r in found:
            key = tuple(r.get(c, "") for c in ("machine_id", "backend", "model_id", "quant", "test", "date_utc"))
            if key not in seen and r.get("run_id"):
                seen.add(key)
                rows.append(r)
    out.parent.mkdir(parents=True, exist_ok=True)
    with open(out, "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=CSV_COLUMNS, extrasaction="ignore")
        w.writeheader()
        w.writerows(rows)
    print(f"{len(rows)} rows from {len(jobs)} jobs -> {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
