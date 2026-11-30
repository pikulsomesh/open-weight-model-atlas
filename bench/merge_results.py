"""Merge per-job CSVs into one results file and print a Markdown summary.
Usage: python bench/merge_results.py <in_dir> <out.csv> [summary.md]
"""
from __future__ import annotations

import csv
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from lib.common import CSV_COLUMNS  # noqa: E402


def main() -> int:
    src, out = Path(sys.argv[1]), Path(sys.argv[2])
    rows = []
    for f in sorted(src.rglob("*.csv")):
        rows += list(csv.DictReader(open(f)))
    rows.sort(key=lambda r: (r["task"], r["machine_id"], r["backend"], r["model_id"], r["quant"], r["test"]))
    out.parent.mkdir(parents=True, exist_ok=True)
    with open(out, "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=CSV_COLUMNS, extrasaction="ignore")
        w.writeheader()
        w.writerows(rows)
    ok = [r for r in rows if r["status"] == "ok"]
    lines = [f"**{len(ok)} measurements OK**, {sum(r['status'] == 'failed' for r in rows)} failed, "
             f"{sum(r['status'] == 'skipped' for r in rows)} skipped.", "",
             "| task | machine | backend | model | quant | test | mean | std | n |",
             "|---|---|---|---|---|---|---|---|---|"]
    for r in ok:
        lines.append(f"| {r['task']} | {r['machine_id']} | {r['backend']} | {r['model_id']} | {r['quant']} | "
                     f"{r['test']} | {r['value_mean']} {r['metric']} | {r['value_std']} | {r['n_repeats']} |")
    bad = [r for r in rows if r["status"] == "failed"]
    if bad:
        lines += ["", "Failures:", ""] + [f"- {r['machine_id']} {r['backend']} {r['model_id']} {r['quant']}: "
                                          f"{r['notes'][:160]}" for r in bad]
    md = "\n".join(lines)
    if len(sys.argv) > 3:
        Path(sys.argv[3]).write_text(md + "\n")
    print(md)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
