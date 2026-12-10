"""Pick a size-stratified sample of text GGUF files from the atlas snapshot for the peak-memory check.

    python3 bench/memcheck/sample.py --atlas site/data/atlas.json --n 40 --out bench/queue/memcheck.csv

One file per model, spread over file size (0.1-11 GB, equal-width bins on log size), fixed seed.
Columns: id, model_id, repo, file, quant, disk_gb, predicted_gb (atlas min_mem_gb at 4,096 tokens).
"""
import argparse
import csv
import json
import math
import random


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--atlas", default="site/data/atlas.json")
    ap.add_argument("--n", type=int, default=40)
    ap.add_argument("--max-gb", type=float, default=11.0)
    ap.add_argument("--seed", type=int, default=20261210)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    recs = json.load(open(a.atlas))["records"]
    pool = [r for r in recs if r.get("format") == "gguf" and r.get("area") == "text" and r.get("role") == "edge"
            and r.get("min_mem_gb") and r.get("disk_gb") and r.get("variant_file") and r.get("variant_repo_id")
            and 0.1 <= r["disk_gb"] <= a.max_gb and r["variant_file"].endswith(".gguf")
            and "-of-0" not in r["variant_file"]]
    rng = random.Random(a.seed)
    lo, hi = math.log(0.1), math.log(a.max_gb)
    nb = 10
    bins = [[] for _ in range(nb)]
    for r in pool:
        bins[min(nb - 1, int((math.log(r["disk_gb"]) - lo) / (hi - lo) * nb))].append(r)
    picked, seen = [], set()
    per = math.ceil(a.n / nb)
    for b in bins:
        rng.shuffle(b)
        k = 0
        for r in b:
            if r["model_id"] in seen:
                continue
            picked.append(r)
            seen.add(r["model_id"])
            k += 1
            if k == per:
                break
    picked = sorted(picked, key=lambda r: r["disk_gb"])[: a.n]
    with open(a.out, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["id", "model_id", "repo", "file", "quant", "disk_gb", "predicted_gb"])
        for r in picked:
            w.writerow([r["id"], r["model_id"], r["variant_repo_id"], r["variant_file"], r.get("quant_type", ""),
                        r["disk_gb"], r["min_mem_gb"]])
    print(f"{len(picked)} files from {len(pool)} candidates -> {a.out}")


if __name__ == "__main__":
    main()
