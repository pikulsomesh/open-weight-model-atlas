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
    return subprocess.run(["gh", "api", path], capture_output=True, text=True).stdout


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


def main() -> int:
    run_id, out = sys.argv[1], Path(sys.argv[2])
    jobs = []
    page = 1
    while True:
        js = json.loads(gh(f"repos/{REPO}/actions/runs/{run_id}/jobs?per_page=100&page={page}"))["jobs"]
        jobs += js
        if len(js) < 100:
            break
        page += 1
    rows, seen = [], set()
    collect = [j for j in jobs if j["name"] == "collect" and j["conclusion"] == "success"]
    for j in (collect or [j for j in jobs if j["name"] not in ("plan", "collect")]):
        for b in blocks(gh(f"repos/{REPO}/actions/jobs/{j['id']}/logs")):
            for r in csv.DictReader(io.StringIO(b)):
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
