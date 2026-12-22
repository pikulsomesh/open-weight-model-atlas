#!/usr/bin/env python3
"""Check 4 (PLAN_4.md). Usage: dates.py   (reads ../size-panels-saved and ../size-claim-stress/families.py)"""
import json, sys
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "size-claim-stress"))
import families as F

fam = next(getattr(F, n) for n in ("family", "fam", "line") if hasattr(F, n))
NINE = ["MMMU_VAL", "MMBench_TEST_CN_V11", "MMBench_TEST_EN_V11", "AI2D", "MathVista", "MMStar", "MMVet", "OCRBench", "HallusionBench"]
SIX = ["IFEval", "BBH", "MATH", "GPQA", "MUSR", "MMLU-Pro"]


def load(n, cols):
    d = pd.read_csv(HERE.parent / f"size-panels-saved/{n}.csv", parse_dates=["date"]).dropna(subset=["size"])
    return d.dropna(subset=cols).reset_index(drop=True)


def ratio(d, c, k=1):
    s, l = d.loc[d["size"] <= 10, c].nlargest(k), d.loc[d["size"] > 10, c].nlargest(k)
    return 100 * s.mean() / l.mean() if len(s) >= k and len(l) >= k else np.nan


def not_newer(d, c):
    b = d[d["size"] > 10].nlargest(1, c).iloc[0]
    return 100 * d.loc[(d["size"] <= 10) & (d.date <= b.date), c].max() / b[c]


def contrast(d, a, b, n=2000, seed=20261222):
    """a minus b, ratio of top-three means, resampling families."""
    f, ix = np.unique([fam(m) for m in d.model], return_inverse=True)
    small = (d["size"] <= 10).to_numpy()
    X = d[[a, b]].to_numpy(float)
    order = {(g, j): [i for i in np.argsort(-X[:, j], kind="stable") if small[i] == g] for g in (True, False) for j in (0, 1)}

    def one(w):
        r = []
        for j in (0, 1):
            t = []
            for g in (True, False):
                o = order[g, j]
                v = np.repeat(X[o, j], w[o])[:3]
                if len(v) < 3:
                    return np.nan
                t.append(v.mean())
            r.append(100 * t[0] / t[1])
        return r[0] - r[1]
    r = np.random.default_rng(seed)
    q = [one(r.multinomial(len(f), np.full(len(f), 1 / len(f)))[ix]) for _ in range(n)]
    return [float(one(np.ones(len(d), int))), *map(float, np.nanpercentile(q, [2.5, 97.5])), float(np.mean(np.isnan(q)))]


out = {}
for n, cols, (a, b) in (("vlm", NINE, ("OCRBench", "MMMU_VAL")), ("text", SIX, ("BBH", "MMLU-Pro"))):
    d = load(n, cols)
    think = d.model.str.contains(r"think|cot|\bR-4B\b", case=False)
    V = {"all": d, "2024": d[d.date.dt.year == 2024], "2025": d[d.date.dt.year == 2025], "no thinking models": d[~think]}
    print(n, len(d), "| thinking models:", list(d.model[think]))
    for k, q in V.items():
        q = q.reset_index(drop=True)
        ns, nl = int((q["size"] <= 10).sum()), int((q["size"] > 10).sum())
        e = dict(small=ns, larger=nl, best={c: round(ratio(q, c), 1) for c in cols}, top3={c: round(ratio(q, c, 3), 1) for c in cols})
        if min(ns, nl) >= 10:
            e["contrast"] = [round(x, 2) for x in contrast(q, a, b)]
        out[f"{n} {k}"] = e
        print(k, json.dumps(e))
    w = {}
    for c in cols:
        s, l = d[d["size"] <= 10].nlargest(1, c).iloc[0], d[d["size"] > 10].nlargest(1, c).iloc[0]
        w[c] = [s.model, str(s.date.date()), l.model, str(l.date.date()), round((s.date - l.date).days / 30.44, 1), round(ratio(d, c), 1), round(not_newer(d, c), 1)]
        print(c, *w[c], sep=" | ")
    out[n + " winners"] = w
(HERE / "out").mkdir(exist_ok=True)
json.dump(out, (HERE / "out/dates.json").open("w"), indent=1)
