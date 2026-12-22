"""PLAN_WIDE item 2 (checks 1-9 and 11 of PLAN.md on the wide panels), and one follow-up chosen after seeing the results:
ratios with every model a benchmark has, instead of only models with all benchmarks. Usage: wide_battery.py PANEL_DIR vlm|text OUT.json"""
import json, os, sys, warnings
import numpy as np, pandas as pd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); warnings.filterwarnings("ignore")
import stress as S
from wide import CH, FULL, top
from families import line
S.CHANCE.update(CH); S.cluster_weights.__defaults__ = (2000,); S.NB = 1000
panel = sys.argv[2]; raw = pd.read_csv(f"{sys.argv[1]}/{panel}.csv", parse_dates=["date"]); raw = raw[raw["size"] > 0]
b = [c for c in raw.columns if c not in ("model", "size", "date")]; dd = raw[raw.date.notna()]; n = dd[b].notna().sum(); keep = [c for c in b if n[c] >= .8 * n.max()]
rng = np.random.default_rng(3); full = {c: (1 if panel == "text" else FULL.get(c, 100)) for c in keep}; al = {}
for c in keep:
    q = raw.dropna(subset=[c]); P = 100 * q[[c]].to_numpy(float) / full[c]; big = q["size"].to_numpy() > 10; o = np.argsort(-P, 0, kind="stable"); L = pd.factorize(q.model.map(line))[0]
    r = lambda w, k: 100 * top(P, o, ~big, w, k)[0] / top(P, o, big, w, k)[0]; one = np.ones(len(q)); B = [r(w, 3) for w in S.cluster_weights(L, rng, 4000) if (w[big] > 0).sum() > 2]
    E = []; a, s = np.flatnonzero(big), np.flatnonzero(~big)
    for _ in range(2000): w = np.zeros(len(q)); w[a] = 1; w[rng.choice(s, len(a), False)] = 1; E.append(r(w, 3))
    al[c] = dict(n=len(q), larger=int(big.sum()), top1=round(r(one, 1), 1), top3=round(r(one, 3), 1), top3_ci=np.percentile(B, [2.5, 97.5]).round(1).tolist(), equal_numbers_top3=round(float(np.median(E)), 1),
                 best_small=q.model.iloc[np.flatnonzero(~big)[P[~big, 0].argmax()]], best_large=q.model.iloc[np.flatnonzero(big)[P[big, 0].argmax()]])
print("Every model each benchmark has (follow-up)"); print(pd.DataFrame(al).T.sort_values("top3").to_string())
d = dd.dropna(subset=keep).reset_index(drop=True); d["fam"] = d.model.map(line); d["year"] = d.date.map(lambda t: t.toordinal() / 365.25); d["q"] = d.date.dt.year.astype(str) + d.date.dt.quarter.astype(str)
o = S.battery(d, keep, [full[c] for c in keep], z="year"); json.dump(dict(all_models=al, battery=o), open(sys.argv[3], "w"), indent=1, default=float)
for k, q in o["checks"].items():
    if isinstance(q, dict) and "p_equal" in q:
        v = np.array(list(q["slopes"].values())); print(f"{k:42} n={q.get('n','')}/{q.get('n_large','')} {q['bottom']} {v.min():.2f} -> {q['top']} {v.max():.2f}; ratio={q['max_over_min']} {q['ratio_ci']} diff CI {q['diff_ci']}; rank agreement with main {pd.Series(q['slopes']).corr(pd.Series(o['checks']['5 main, resampling families']['slopes']), method='spearman'):.2f}")
print("luck", o["luck"], "slope-gap", o["slope_gap_rank_agreement"]); print({k: o["checks"][k] for k in o["checks"] if k.startswith("3") or "smallest" in k})
