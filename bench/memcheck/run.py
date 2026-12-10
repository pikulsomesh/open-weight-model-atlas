"""Measure peak resident memory of llama.cpp at the context the fit rule assumes (4,096 tokens).

For each queue row: download the GGUF, run
    /usr/bin/time -v llama-bench -m FILE -t N -r 1 -lm none -p 0 -n 16 -d 4096
(weights read into memory with --load-mode none, no mmap, so resident memory counts them; fp16 KV cache, the default),
and record "Maximum resident set size". Writes one JSON line per file.
"""
import argparse
import csv
import json
import os
import re
import subprocess
import sys
import time
from pathlib import Path


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--queue", required=True)
    ap.add_argument("--shard", required=True, help="k/n")
    ap.add_argument("--llama-bench", required=True)
    ap.add_argument("--depth", type=int, default=4096)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    from huggingface_hub import hf_hub_download

    k, n = map(int, a.shard.split("/"))
    rows = list(csv.DictReader(open(a.queue)))[k::n]
    out = Path(a.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    threads = os.cpu_count() or 4
    with out.open("w") as fh:
        for r in rows:
            rec = dict(r)
            t0 = time.time()
            try:
                path = hf_hub_download(r["repo"], r["file"], token=os.environ.get("HF_TOKEN") or None)
                rec["file_bytes"] = os.path.getsize(path)
                cmd = ["/usr/bin/time", "-v", a.llama_bench, "-m", path, "-t", str(threads), "-r", "1",
                       "-lm", "none", "-p", "0", "-n", "16", "-d", str(a.depth), "-o", "json"]
                p = subprocess.run(cmd, capture_output=True, text=True, timeout=3600)
                m = re.search(r"Maximum resident set size \(kbytes\): (\d+)", p.stderr)
                rec["exit"] = p.returncode
                rec["peak_rss_gb"] = round(int(m.group(1)) * 1024 / 1e9, 3) if m else None
                if p.returncode == 0:
                    res = json.loads(p.stdout)
                    rec["tg_tok_s"] = round(res[0]["avg_ts"], 2) if res else None
                    rec["n_ctx"] = a.depth + 16
                else:
                    rec["error"] = p.stderr[:600]
                os.remove(path) if os.path.exists(path) else None
            except Exception as e:  # noqa: BLE001
                rec["error"] = str(e)[:400]
            rec["seconds"] = round(time.time() - t0, 1)
            rec["cpu"] = next((l.split(":", 1)[1].strip() for l in open("/proc/cpuinfo") if l.startswith("model name")), "")
            rec["run_url"] = os.environ.get("RUN_URL", "")
            print(json.dumps(rec), flush=True)
            fh.write(json.dumps(rec) + "\n")


if __name__ == "__main__":
    sys.exit(main())
