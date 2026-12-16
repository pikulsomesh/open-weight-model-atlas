"""Pool GPQA shards per (model, quant, budget): accuracy, Wilson 95% interval, truncation rate.

  python gpqa/merge.py all-results docs/reports/gpqa_q4_run<id>.csv
Prints the CSV between GPQA_CSV_BEGIN/END so it survives a failed commit.
"""
from __future__ import annotations

import csv
import io
import json
import math
import sys
from collections import defaultdict
from pathlib import Path


def wilson(k: int, n: int, z: float = 1.96) -> tuple[float, float]:
    if n == 0:
        return float("nan"), float("nan")
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return c - h, c + h


def main() -> int:
    src, dst = Path(sys.argv[1]), Path(sys.argv[2])
    g = defaultdict(list)
    meta = {}
    for p in sorted(src.rglob("*.json")):
        d = json.loads(p.read_text())
        if "rows" not in d:
            continue
        key = (d["model_id"], d["quant"], d["budget_tokens"], d.get("mode", "think"))
        g[key] += d["rows"]
        meta[key] = d
    buf = io.StringIO()
    w = csv.writer(buf)
    w.writerow(["model_id", "repo", "file", "quant", "budget_tokens", "mode", "n", "correct", "accuracy", "ci95_lo", "ci95_hi",
                "truncated", "median_tokens", "source", "protocol", "llama_build", "machine_id", "run_url", "revision"])
    items = {}
    for key, rows in sorted(g.items()):
        rows = {r["k"]: r for r in rows}.values()
        n, k = len(rows), sum(r["correct"] for r in rows)
        lo, hi = wilson(k, n)
        toks = sorted(r["tokens"] for r in rows)
        d = meta[key]
        w.writerow([key[0], d["repo"], d["file"], key[1], key[2], key[3], n, k, round(k / n, 4) if n else "", round(lo, 4),
                    round(hi, 4), sum(1 for r in rows if r["finish"] == "length"), toks[len(toks) // 2] if toks else "",
                    d["source"], d["protocol"], d["llama_build"], d["machine_id"], d["run_url"], d.get("revision", "")])
        items["|".join(map(str, key))] = {r["k"]: [int(r["correct"]), r["finish"] == "length", r["tokens"],
                                                   r.get("pred") is None, r.get("loop"), r.get("zr")] for r in rows}
    if items:   # per-item results for paired tests:
        # {model|quant|budget|mode: {k: [correct, truncated, tokens, no_letter, loop, zlib_ratio]}} (loop/zr None before 2026-12-15)
        dst.with_name(dst.stem.replace("gpqa_run", "gpqa_items_run") + ".json").write_text(json.dumps(items))
    dst.parent.mkdir(parents=True, exist_ok=True)
    dst.write_text(buf.getvalue())
    print("GPQA_CSV_BEGIN")
    print(buf.getvalue())
    print("GPQA_CSV_END")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
