"""Paired 8-bit vs 4-bit GPQA Diamond test from two gpqa.yml runs (paper, reviewers round 16).

Each shard job logs "[j/n] acc=x.xxx" after every question; with n <= 10 questions per shard the running accuracy
gives each question's correctness exactly, and question j of shard k/N is item k + N*(j-1) (gpqa/run.py, options
shuffled with seed 1000+item, so the same question is asked the same way in both runs). Writes per-item results and
an exact McNemar test with a paired bootstrap interval per mode.

Usage: python tools/gpqa_paired.py --q8 48740315601 --q4 48671266704 --out docs/reports/gpqa_paired.json"""
import argparse
import json
import random
import re
import subprocess
from math import comb

REPO = "pikulsomesh/open-weight-model-atlas"


def gh(path):
    return subprocess.run(["gh", "api", path], check=True, capture_output=True, text=True).stdout


def items(run):
    res = {}
    jobs = json.loads(gh(f"repos/{REPO}/actions/runs/{run}/jobs?per_page=100"))["jobs"]
    for j in jobs:
        if not j["name"].startswith("gpqa "):
            continue
        _, _, quant, mode, sh = j["name"].split()
        k, n = map(int, sh.split("/"))
        prev, d = 0, res.setdefault(mode, {})
        for i, _tot, acc in re.findall(r"\[(\d+)/(\d+)\] acc=([0-9.]+)", gh(f"repos/{REPO}/actions/jobs/{j['id']}/logs")):
            c = round(float(acc) * int(i))
            d[k + n * (int(i) - 1)] = c - prev
            prev = c
    return res


def paired(a, b, seed=0, reps=4000):
    ks = sorted(set(a) & set(b))
    b10 = sum(1 for k in ks if a[k] and not b[k])
    b01 = sum(1 for k in ks if b[k] and not a[k])
    m, n = min(b10, b01), b10 + b01
    p = min(1.0, 2 * sum(comb(n, i) for i in range(m + 1)) / 2 ** n) if n else 1.0
    rnd = random.Random(seed)
    diffs = sorted(100 * sum(a[k] - b[k] for k in s) / len(s)
                   for s in ([rnd.choice(ks) for _ in ks] for _ in range(reps)))
    return {"n": len(ks), "acc_q8": 100 * sum(a[k] for k in ks) / len(ks), "acc_q4": 100 * sum(b[k] for k in ks) / len(ks),
            "q8_only": b10, "q4_only": b01, "mcnemar_p": p,
            "diff": 100 * (b10 - b01) / len(ks), "diff_lo": diffs[int(0.025 * reps)], "diff_hi": diffs[int(0.975 * reps) - 1]}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--q8", required=True)
    ap.add_argument("--q4", required=True)
    ap.add_argument("--q4-extra", default="", help="run id of a shard re-run that fills items missing from --q4")
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    i8, i4 = items(a.q8), items(a.q4)
    rerun_check = {}
    if a.q4_extra:
        for mode, d in items(a.q4_extra).items():
            base = i4.setdefault(mode, {})
            same = [k for k in d if k in base]
            rerun_check[mode] = {"overlap": len(same), "identical": sum(base[k] == d[k] for k in same),
                                 "filled": sorted(k for k in d if k not in base)}
            for k, v in d.items():
                base.setdefault(k, v)
    out = {"q8_run": a.q8, "q4_run": a.q4, "q4_extra": a.q4_extra or None, "rerun_check": rerun_check, "modes": {}}
    for mode in sorted(set(i8) & set(i4)):
        out["modes"][mode] = {**paired(i8[mode], i4[mode]), "items_q8": i8[mode], "items_q4": i4[mode]}
    open(a.out, "w").write(json.dumps(out, indent=1) + "\n")
    for mode, v in out["modes"].items():
        print(mode, {k: v[k] for k in v if not k.startswith("items")})


if __name__ == "__main__":
    main()
