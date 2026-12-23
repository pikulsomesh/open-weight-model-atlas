"""Checks chosen AFTER seeing the planned results (A-F), plus planned check 10 on the printed table (W).
Usage: python3 -I posthoc.py atlas-2026-12.2.json base_llm_benchmark_eval.csv size_effect_run50934278099.tsv"""
import importlib.util, itertools, os, sys
from datetime import date
import numpy as np, pandas as pd
from scipy import stats
sp = importlib.util.spec_from_file_location("stress", os.path.join(os.path.dirname(os.path.abspath(__file__)), "stress.py"))
S = importlib.util.module_from_spec(sp); sp.loader.exec_module(S)
q = lambda v: np.nanpercentile(v, [2.5, 97.5]).round(2).tolist()
r2 = lambda v: np.round(v, 2).tolist()

VN = ["OCRBench", "MathVista", "MMMU"]; RN = ["MMLU", "ARC-C", "HellaSwag", "Winograd", "XWinograd", "GSM8K"]
v = S.snapshot_panel(sys.argv[1], dict(zip(VN, ["ocrbench", "mathvista", "mmmu_val"])))
if v.OCRBench.max() > 100: v["OCRBench"] /= 10
r = pd.read_csv(sys.argv[2]).rename(columns={"Model Family": "fam", "Model Size (B)": "size", "Pretraining Data Size (T)": "data"})
r = r[~r.fam.isin(S.CODE)].dropna(subset=RN + ["size"]).reset_index(drop=True); r[RN] *= 100
f = lambda s: pd.factorize(s)[0]; lx = lambda d: np.log10(d["size"].to_numpy(float))

print("A. Vision-language: is the slope different for models since 2025? (family bootstrap)")
cut = date(2025, 1, 1).toordinal() / 365.25; new = (v.year >= cut).to_numpy(); x, Y, z = lx(v), v[VN].to_numpy(), v.year.to_numpy()
Zs = Y / Y.std(0)   # one common yardstick for both periods
def two(w):
    return np.array([S.slopes(x[m], Zs[m], w[m], z[m], raw=True) for m in (~new, new)])
W = S.cluster_weights(f(v.fam), np.random.default_rng(1), 3000)
with np.errstate(all="ignore"): B = np.array([two(w) for w in W]); e = two(np.ones(len(v)))
for j, n in enumerate(VN): print(f"   {n:10} before {e[0,j]:.2f} {q(B[:,0,j])}  since {e[1,j]:.2f} {q(B[:,1,j])}  change {e[1,j]-e[0,j]:.2f} {q(B[:,1,j]-B[:,0,j])}")
print("   MMMU minus OCRBench: before", round(e[0,2]-e[0,0],2), q(B[:,0,2]-B[:,0,0]), "since", round(e[1,2]-e[1,0],2), q(B[:,1,2]-B[:,1,0]))
print("   sizes since 2025: ", v[new]["size"].describe().round(1).to_dict())

print("B. Families resampled by organization instead (vision-language)")
W2 = S.cluster_weights(f(v.org), np.random.default_rng(2), 3000); b = np.array([S.slopes(x, Y, w, z) for w in W2])
print("   ratio MMMU/OCRBench", q(b[:,2]/np.where(b[:,0]>0,b[:,0],np.nan)), "difference", q(b[:,2]-b[:,0]), "orgs", v.org.nunique())

print("C. Text: models still near guessing on MMLU or GSM8K (within 10 points)")
near = (r.MMLU < 35) | (r.GSM8K < 10)
for nm, d in (("near guessing", r[near]), ("clear of guessing", r[~near])):
    print(f"   {nm}: n={len(d)}, above 10B={(d['size']>10).sum()}, families={d.fam.nunique()}, multi-size families={(d.groupby('fam')['size'].nunique()>1).sum()}")
    for lab, g in (("within family", f(d.fam)), ("no family term", None)):
        X, YY = lx(d), d[RN].to_numpy(); s = S.slopes(X, YY, g=g); s2 = S.slopes(X, YY, g=g, raw=True)
        with np.errstate(all="ignore"): bb = np.array([S.slopes(X, YY, w, g=g) for w in S.cluster_weights(f(d.fam), np.random.default_rng(3), 1500)])
        bb = bb[np.isfinite(bb).all(1)]
        print(f"      {lab}: SD", dict(zip(RN, r2(s))), "ratio", round(s.max()/s.min(), 2), "points", dict(zip(RN, np.round(s2, 1).tolist())), "CI", {n: q(bb[:, j]) for j, n in enumerate(RN)})

print("C2. The same, sorting models in ways that do not use MMLU or GSM8K, and with other cutoffs")
gR = 100 - np.array([85.8, 95.8, 93.7, 96.0, 98.3, 87.4])
for nm, keep in (("MMLU>=30, GSM8K>=5", (r.MMLU >= 30) & (r.GSM8K >= 5)), ("MMLU>=35, GSM8K>=10", ~near), ("MMLU>=40, GSM8K>=15", (r.MMLU >= 40) & (r.GSM8K >= 15)),
                 ("ARC-C upper half", r["ARC-C"] >= r["ARC-C"].median()), ("HellaSwag upper half", r.HellaSwag >= r.HellaSwag.median()),
                 ("trained on >=2T tokens", r.data >= 2)):
    d = r[keep]; X, YY, g = lx(d), d[RN].to_numpy(), f(d.fam); s = S.slopes(X, YY, g=g); pt = S.slopes(X, YY, g=g, raw=True)
    with np.errstate(all="ignore"): bb = np.array([S.slopes(X, YY, w, g=g) for w in S.cluster_weights(g, np.random.default_rng(3), 1500)])
    bb = bb[np.isfinite(bb).all(1)]; o = S.summary(s, bb, RN)
    print(f"   {nm}: n={len(d)}/{(d['size']>10).sum()} SD {dict(zip(RN, r2(s)))} max/min {o['max_over_min']} {o['ratio_ci']} p equal {o['p_equal']:.2g}; points {dict(zip(RN, np.round(pt,1).tolist()))}; agreement with gap: SD {stats.spearmanr(s,gR)[0]:.2f}, points {stats.spearmanr(pt,gR)[0]:.2f}")

print("D. Share of score variance that size explains, and that family (generation, recipe) explains beyond size")
for nm, d, N in (("V", v, VN), ("R", r, RN)):
    X = lx(d); g = f(d.fam); out = {}
    for n in N:
        y = d[n].to_numpy(float); one = np.ones(len(d)); D = np.eye(g.max()+1)[g]
        R2 = lambda A: 1 - np.sum((y - A @ np.linalg.lstsq(A, y, rcond=None)[0])**2) / np.sum((y-y.mean())**2)
        a = R2(np.c_[one, X]); c = R2(np.c_[D, X]); out[n] = (round(float(a), 2), round(float(c - a), 2))
    print("  ", nm, out)

print("E. Best score by size band, and gap differences")
bands = [0, 1, 3, 10, 30, 1e4]
for nm, d, N in (("V", v, VN), ("R", r, RN)):
    c = pd.cut(d["size"], bands, labels=["<=1B", "1-3B", "3-10B", "10-30B", ">30B"])
    print(d.groupby(c, observed=True)[N].max().round(1).assign(n=c.value_counts()).to_string())
    big = d["size"].to_numpy() > 10; Yv = d[N].to_numpy(float); WW = S.cluster_weights(f(d.fam), np.random.default_rng(4), 3000)
    def g3(w, t):
        o = []
        for j in range(len(N)):
            a, b_ = (np.sort(np.unique(Yv[m & (w > 0), j]))[-t:].mean() for m in (~big, big)); o.append(100*a/b_)
        return np.array(o)
    WW = [w for w in WW if (w[big] > 0).sum() > 2 and (w[~big] > 0).sum() > 2]
    for t in (1, 3):
        e0 = g3(np.ones(len(d)), t); bt = np.array([g3(w, t) for w in WW]); lo, hi = e0.argmin(), e0.argmax()
        print(f"   {nm} top-{t} small as % of large", dict(zip(N, e0.round(1).tolist())), f"{N[hi]} minus {N[lo]} = {e0[hi]-e0[lo]:.1f} points {q(bt[:,hi]-bt[:,lo])}")
        for a, b_ in itertools.combinations(range(len(N)), 2):
            u = q(bt[:, a] - bt[:, b_])
            if (u[0] > 0 or u[1] < 0): print(f"      clear: {N[a]} vs {N[b_]} {e0[a]-e0[b_]:.1f} {u}")

print("F. Text with training-data amount held fixed as well"); d = r.dropna(subset=["data"]); g = f(d.fam)
print("   n", len(d), dict(zip(RN, r2(S.slopes(lx(d), d[RN].to_numpy(), z=np.log10(d.data.to_numpy(float)))))), "(no family term)")

print("W. Printed table (planned checks 9 and 10)")
P, cur = {}, None
for l in open(sys.argv[3]):
    if l.startswith("## "): cur = l[3:].split(":")[0]; P[cur] = []
    elif "\t" in l and not l.startswith("benchmark"): t = l.strip().split("\t"); P[cur].append([t[0], t[1]] + [float(k) for k in t[2:]])
for k, w in P.items():
    w = pd.DataFrame(w, columns=["b", "g", "s", "lo", "hi", "pct"]); s = np.sort(w.s.to_numpy()); se = (w.hi - w.lo) / 3.92
    tau = np.sqrt(max(0, w.s.var() - (se**2).mean())); p = 100 - w.pct
    print(f"  {k}: n={len(w)} max/min={s[-1]/s[0]:.2f} without lowest two={s[-1]/s[2]:.2f} without lowest two and highest two={s[-3]/s[2]:.2f} mid-half {np.percentile(s,[25,75]).round(2)} spread beyond noise SD={tau:.2f} mean={s.mean():.2f}; slope-gap agreement {stats.spearmanr(w.s,p)[0]:.2f}")
    P[k] = w.set_index("b")
V = P["vlm"].s
sets = {"MMBench (4 versions)": [b for b in V.index if b.startswith("MMBench")], "ScienceQA (2)": ["ScienceQA_TEST", "ScienceQA_VAL"], "SEEDBench (2)": ["SEEDBench_IMG", "SEEDBench2_Plus"], "MMBench EN only": ["MMBench_TEST_EN", "MMBench_TEST_EN_V11"],
        "read text or scene": ["OCRBench", "RealWorldQA", "POPE"], "visual mathematics and exam": ["MathVista", "MMMU_VAL"], "hallucination": ["POPE", "HallusionBench"], "open-ended chat": ["MMVet", "LLaVABench"], "exam or science questions": ["ScienceQA_TEST", "AI2D", "MMMU_VAL"]}
for k, b in sets.items(): print(f"   {k}: {V[b].to_dict()} range {V[b].max()-V[b].min():.2f}")
al = V.to_numpy(); print("   median distance between any two benchmarks", round(float(np.median([abs(a-b) for a, b in itertools.combinations(al, 2)])), 2))
E = P["embeddings"].s; ty = {"STS": ["BIOSSES","STS12","STS13","STS14","STS15","STS17","STSBenchmark","SICK-R"], "classification": [b for b in E.index if "Classification" in b],
  "retrieval": ["TRECCOVID","SCIDOCS","CQADupstackGamingRetrieval","ArguAna","CQADupstackUnixRetrieval","FiQA2018"], "pairs": ["SprintDuplicateQuestions","TwitterURLCorpus","TwitterSemEval2015"], "rerank": ["MindSmallReranking","AskUbuntuDupQuestions"]}
assert sorted(sum(ty.values(), [])) == sorted(E.index)
g = [E[b].to_numpy() for b in ty.values()]; print("   embeddings by MTEB task type", {k: (round(E[b].mean(), 2), r2([E[b].min(), E[b].max()])) for k, b in ty.items()})
H = stats.kruskal(*g); gm = E.mean(); eta = sum(len(a)*(a.mean()-gm)**2 for a in g)/((E-gm)**2).sum(); print("   type explains", round(eta, 2), "of variance; Kruskal p", round(H.pvalue, 4))
rng = np.random.default_rng(5); lab = np.concatenate([[i]*len(a) for i, a in enumerate(g)]); al = np.concatenate(g)
pe = [sum((lab==i).sum()*(al[pp==i].mean()-gm)**2 for i in range(5)) for pp in (rng.permutation(lab) for _ in range(5000))]
print("   permutation p", (1+sum(np.array(pe) >= eta*((E-gm)**2).sum()-1e-12))/5001)

print("G. Points per tenfold parameters: largest against smallest, family bootstrap")
for nm, d, N, lo, hi, kw in (("V all", v, VN, 0, 2, "z"), ("V since 2025", v[new], VN, 0, 2, "z"), ("R all", r, RN, 4, 5, "g"), ("R clear of guessing", r[~near], RN, 4, 5, "g"), ("R upper half by HellaSwag", r[r.HellaSwag >= r.HellaSwag.median()], RN, 4, 5, "g")):
    g = f(d.fam); k = dict(z=d.year.to_numpy()) if kw == "z" else dict(g=g); X, YY = lx(d), d[N].to_numpy(float); s = S.slopes(X, YY, raw=True, **k)
    with np.errstate(all="ignore"): bb = np.array([S.slopes(X, YY, w, raw=True, **k) for w in S.cluster_weights(g, np.random.default_rng(6), 3000) if w.sum() > 3])
    bb = bb[np.isfinite(bb).all(1)]; print(f"   {nm}: {N[hi]} {s[hi]:.1f} {q(bb[:,hi])} against {N[lo]} {s[lo]:.1f} {q(bb[:,lo])}: ratio {s[hi]/s[lo]:.2f}, difference {s[hi]-s[lo]:.1f} {q(bb[:,hi]-bb[:,lo])}, ratio interval {q(np.where(bb[:,lo]>0, bb[:,hi]/bb[:,lo], np.inf))}")
