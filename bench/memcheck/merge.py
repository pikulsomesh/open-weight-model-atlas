"""Merge memcheck JSON lines into one CSV and print the summary between MEMCHECK_CSV_BEGIN/END."""
import csv
import json
import sys
from pathlib import Path

COLS = ["id", "model_id", "repo", "file", "quant", "disk_gb", "file_bytes", "predicted_gb", "peak_rss_gb",
        "n_ctx", "tg_tok_s", "exit", "error", "seconds", "cpu", "run_url"]
rows = [json.loads(l) for f in sorted(Path(sys.argv[1]).rglob("*.jsonl")) for l in open(f) if l.strip()]
with open(sys.argv[2], "w", newline="") as fh:
    w = csv.DictWriter(fh, COLS, extrasaction="ignore")
    w.writeheader()
    for r in sorted(rows, key=lambda r: float(r.get("disk_gb") or 0)):
        w.writerow(r)
print("MEMCHECK_CSV_BEGIN")
print(open(sys.argv[2]).read())
print("MEMCHECK_CSV_END")
ok = [r for r in rows if r.get("peak_rss_gb")]
print(f"{len(ok)} of {len(rows)} measured")
