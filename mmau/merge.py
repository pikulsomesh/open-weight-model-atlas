"""Pool MMAU test-mini shards per (model, file): accuracy overall and per task, 95% bootstrap CI.

  python mmau/merge.py all-results docs/reports/mmau_check_run<id>.csv
"""
from __future__ import annotations

import csv
import json
import random
import sys
from collections import defaultdict
from pathlib import Path


def main(src: str, dst: str) -> int:
    groups: dict[tuple, list] = defaultdict(list)
    meta = {}
    for f in sorted(Path(src).rglob("*.json")):
        d = json.loads(f.read_text())
        key = (d["model_id"], d["file"])
        groups[key] += [r for r in d["rows"] if "correct" in r]
        meta[key] = d
    out = []
    for (mid, fil), rows in groups.items():
        acc = lambda rs: sum(r["correct"] for r in rs) / max(1, len(rs))
        rng = random.Random(0)
        boots = sorted(acc([rng.choice(rows) for _ in rows]) for _ in range(2000))
        row = {"model_id": mid, "file": fil, "repo": meta[(mid, fil)]["repo"], "mmproj": meta[(mid, fil)]["mmproj"],
               "n": len(rows), "accuracy": round(acc(rows), 4), "ci_lo": round(boots[50], 4), "ci_hi": round(boots[1949], 4),
               "errors": sum(1 for r in rows if r.get("error")),
               "llama_build": meta[(mid, fil)]["llama_build"], "run_url": meta[(mid, fil)]["run_url"]}
        for t in ("sound", "music", "speech"):
            rs = [r for r in rows if r.get("task") == t]
            row[f"acc_{t}"] = round(acc(rs), 4) if rs else ""
        out.append(row)
        print(json.dumps(row), flush=True)
    Path(dst).parent.mkdir(parents=True, exist_ok=True)
    with open(dst, "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(out[0]) if out else ["model_id"])
        w.writeheader()
        w.writerows(out)
    return 0


if __name__ == "__main__":
    sys.exit(main(*sys.argv[1:3]))
