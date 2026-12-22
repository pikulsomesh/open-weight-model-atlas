"""Pre-specified test: do knowledge-heavy benchmarks reward size most? See PREDICTION.md.
Usage: python3 -I knowledge_size_test.py base_llm_benchmark_eval.csv out.json"""
import json, sys
import numpy as np, pandas as pd
KNOW = ["MMLU", "ARC-C"]; OTHER = ["HellaSwag", "Winograd", "XWinograd", "GSM8K"]
CODE = ["Codegen", "CodeLlama", "DeepSeek-Coder", "DeepSeek-Coder-V2", "StarCoder", "StarCoder2"]
CHANCE = {"MMLU": .25, "ARC-C": .25, "HellaSwag": .25, "Winograd": .5, "XWinograd": .5, "GSM8K": 0, "HumanEval": 0}
SIZE, FAM = "Model Size (B)", "Model Family"

def slopes(x, Y, fam, fe=True):
    """SDs of score per tenfold parameters, for each column of Y."""
    Z = (Y - Y.mean(0)) / Y.std(0)
    if fe:
        n = np.bincount(fam)
        dm = lambda v: v - np.bincount(fam, v)[fam] / n[fam]
    else:
        dm = lambda v: v - v.mean()
    xd = dm(x)
    return np.array([xd @ dm(z) for z in Z.T]) / (xd @ xd)

def run(d, know, other, fe=True, boot=2000):
    b = know + other; d = d.dropna(subset=b)
    x = np.log10(d[SIZE].to_numpy(float)); Y = d[b].to_numpy(float)
    fam = pd.factorize(d[FAM])[0]; k = len(know)
    con = lambda s: s[:k].mean() - s[k:].mean()
    s = slopes(x, Y, fam, fe)
    groups = [np.flatnonzero(fam == i) for i in range(fam.max() + 1)]
    rng = np.random.default_rng(0); S = []
    for _ in range(boot):
        pick = rng.integers(len(groups), size=len(groups))
        idx = np.concatenate([groups[g] for g in pick])
        new = np.concatenate([np.full(len(groups[g]), j) for j, g in enumerate(pick)])
        S.append(slopes(x[idx], Y[idx], new, fe))
    S = np.array(S); ci = lambda v: [round(float(q), 3) for q in np.percentile(v, [2.5, 97.5])]
    small = d[SIZE] <= 10; out = {}
    for i, c in enumerate(b):
        lo, hi = d.loc[small, c].max(), d.loc[~small, c].max()
        ch = CHANCE[c] * SCALE
        out[c] = dict(label="knowledge" if c in know else "other", slope=round(float(s[i]), 3), ci=ci(S[:, i]),
                      best_small=float(lo), best_large=float(hi), pct=round(100 * lo / hi, 1),
                      pct_above_chance=round(100 * (lo - ch) / (hi - ch), 1))
    return dict(n=len(d), n_large=int((~small).sum()), families=len(groups),
                contrast=round(float(con(s)), 3), contrast_ci=ci([con(r) for r in S]), benchmarks=out)

d = pd.read_csv(sys.argv[1]); d = d[~d[FAM].isin(CODE)]
SCALE = 100 if d["MMLU"].max() > 1.5 else 1
main = d.dropna(subset=KNOW + OTHER)
r = {"main": run(main, KNOW, OTHER)}
r["1B and larger"] = run(main[main[SIZE] >= 1], KNOW, OTHER)
r["no family effects"] = run(main, KNOW, OTHER, fe=False)
r["HumanEval added"] = run(main, KNOW, OTHER + ["HumanEval"])
for c in KNOW + OTHER:
    r["without " + c] = run(main, [k for k in KNOW if k != c], [o for o in OTHER if o != c])
b = r["main"]["benchmarks"]
r["P1"] = r["main"]["contrast_ci"][0] > 0
r["P2"] = max(b[k]["pct"] for k in KNOW) < min(b[o]["pct"] for o in OTHER)
r["P2_above_chance"] = max(b[k]["pct_above_chance"] for k in KNOW) < min(b[o]["pct_above_chance"] for o in OTHER)
json.dump(r, open(sys.argv[2], "w"), indent=1, default=bool)
for k, v in r.items():
    if isinstance(v, dict): print(f"{k:22} n={v['n']} large={v['n_large']} fam={v['families']} contrast={v['contrast']} {v['contrast_ci']}")
    else: print(k, v)
for name in ("main", "1B and larger"):
    print(name)
    for c, v in r[name]["benchmarks"].items(): print(f"  {c:10}", v)
