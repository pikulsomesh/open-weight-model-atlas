"""Planned checks on the model size claim (PLAN.md). Published scores only.
Usage: python3 -I stress.py atlas-2026-12.2.json base_llm_benchmark_eval.csv OUT.json"""
import json, sys
from datetime import date
import numpy as np, pandas as pd
from scipy import stats

NB = 4000
CHANCE = {"OCRBench": 0, "MathVista": 17.9, "MMMU": 22.1,          # random-guess rows of the MathVista and MMMU papers
          "MMLU": 25, "ARC-C": 25, "HellaSwag": 25, "Winograd": 50, "XWinograd": 50, "GSM8K": 0,
          "IFEval": 0, "BigCodeBench": 0}
CODE = ["Codegen", "CodeLlama", "DeepSeek-Coder", "DeepSeek-Coder-V2", "StarCoder", "StarCoder2"]


def snapshot_panel(path, metrics, need_published=True):
    seen = {}
    for r in json.load(open(path))["records"]:
        orig = r["variant_repo_id"] == r["model_id"] and r["quant_method"] == "none"
        if r["model_id"] not in seen or (orig and not seen[r["model_id"]][1]):
            seen[r["model_id"]] = (r, orig)
    rows = []
    for r, _ in seen.values():
        s = [(r["raw_scores"] or {}).get(m) for m in metrics.values()]
        if (r["evidence"].get("params_total") != "PUBLISHED" or not r["params_total"] or not r["release_date"]
                or any(v is None or "self-reported" in (v["settings"] or "") for v in s)):
            continue
        rows.append(dict(model=r["model_id"], size=r["params_total"] / 1e9, fam=r["family"], org=r["model_id"].split("/")[0],
                         year=date.fromisoformat(r["release_date"][:10]).toordinal() / 365.25,
                         q=r["release_date"][:4] + str((int(r["release_date"][5:7]) - 1) // 3),
                         **{b: v["value"] for b, v in zip(metrics, s)}))
    return pd.DataFrame(rows)


def dm(v, g, w):
    n = np.bincount(g, w); n[n == 0] = 1
    return v - (np.array([np.bincount(g, w * c) for c in v.T]).T / n[:, None])[g] if v.ndim == 2 else v - (np.bincount(g, w * v) / n)[g]


def slopes(x, Y, w=None, z=None, g=None, raw=False):
    """Change in each column of Y per tenfold parameters, in SDs of Y unless raw; z covariate, g groups held fixed."""
    w = np.ones(len(x)) if w is None else w
    m = w @ Y / w.sum(); sd = np.sqrt(w @ (Y - m) ** 2 / w.sum())
    g0 = np.zeros(len(x), int) if g is None else g
    xd, Yd = dm(x, g0, w), dm(Y, g0, w)
    if z is not None:
        zd = dm(z, g0, w); q = (w * zd) @ zd
        xd, Yd = xd - zd * ((w * zd) @ xd / q), Yd - np.outer(zd, (w * zd) @ Yd / q)
    b = (w * xd) @ Yd / ((w * xd) @ xd)
    return b if raw else b / sd


def normal_scores(Y):
    return stats.norm.ppf((stats.rankdata(Y, axis=0) - .5) / len(Y))


def cluster_weights(cl, rng, n=NB):
    k = cl.max() + 1
    return np.array([np.bincount(rng.integers(0, k, k), minlength=k)[cl] for _ in range(n)], float)


def ci(v):
    return [round(float(q), 3) for q in np.nanpercentile(v, [2.5, 97.5])]


def summary(est, boot, names):
    hi, lo = int(np.argmax(est)), int(np.argmin(est))
    d = boot[:, 1:] - boot[:, :1]; e = est[1:] - est[0]
    wald = float(e @ np.linalg.pinv(np.cov(d.T).reshape(len(e), len(e))) @ e)
    ratio = boot[:, hi] / np.where(boot[:, lo] > 0, boot[:, lo], np.nan)
    rci = [round(float(q), 2) for q in np.percentile(np.where(np.isnan(ratio), 1e9, ratio), [2.5, 97.5])]
    rci = [None if q > 1e6 else q for q in rci]   # None = no upper limit (smallest slope may be zero)
    return dict(slopes={n: round(float(v), 3) for n, v in zip(names, est)},
                ci={n: ci(boot[:, j]) for j, n in enumerate(names)}, top=names[hi], bottom=names[lo],
                max_over_min=round(float(est[hi] / est[lo]), 2) if est[lo] > 0 else None, ratio_ci=rci,
                max_minus_min=round(float(est[hi] - est[lo]), 3), diff_ci=ci(boot[:, hi] - boot[:, lo]),
                p_equal=float(stats.chi2.sf(wald, len(e))))


def gaps(Y, big, w, chance, top=1):
    """Best (or mean of top) small and large; returns pct shortfall, raw shortfall, shortfall above chance."""
    out = []
    for j in range(Y.shape[1]):
        a, b = (np.sort(np.unique(Y[m & (w > 0), j]))[-top:].mean() for m in (~big, big))
        out.append((100 * (1 - a / b), b - a, 100 * (1 - (a - chance[j]) / (b - chance[j]))))
    return np.array(out).T


def battery(d, names, full, z=None, g=None, cluster="fam", label=""):
    """full = maximum possible score per benchmark (for log-odds)."""
    rng = np.random.default_rng(0)
    x, Y = np.log10(d["size"].to_numpy(float)), d[names].to_numpy(float)
    P = 100 * Y / np.array(full, float); ch = np.array([CHANCE[n] for n in names], float)
    zz = d[z].to_numpy(float) if z else None
    gg = pd.factorize(d[g])[0] if g else None
    fam = pd.factorize(d[cluster])[0]
    Wf, Wm = cluster_weights(fam, rng), cluster_weights(np.arange(len(d)), rng)
    big = d["size"].to_numpy() > 10
    out = dict(n=len(d), n_large=int(big.sum()), n_clusters=int(fam.max() + 1),
               spread_sd_points=dict(zip(names, P.std(0).round(1).tolist())), max=dict(zip(names, P.max(0).round(1).tolist())),
               share_within_5_points_of_max=dict(zip(names, (P > P.max(0) - 5).mean(0).round(2).tolist())),
               share_within_10_points_of_chance=dict(zip(names, (P < ch + 10).mean(0).round(2).tolist())))

    def run(Yv, sel=None, W=Wf, z=zz, g=gg, raw=False, w0=None):
        s = np.ones(len(x), bool) if sel is None else sel
        base = np.ones(s.sum()) if w0 is None else w0[s]
        gs = None if g is None else pd.factorize(g[s])[0]
        zs = None if z is None else z[s]
        est = slopes(x[s], Yv[s], base, zs, gs, raw)
        with np.errstate(all="ignore"):
            bt = np.array([slopes(x[s], Yv[s], base * w[s], zs, gs, raw) for w in W if w[s].sum() > 3])
        bt = bt[np.isfinite(bt).all(1)]
        return dict(n=int(s.sum()), n_large=int((s & big).sum()), **summary(est, bt, names))

    frac = (P - ch) / (100 - ch)
    logit = np.log(np.clip(frac, .01, .99) / (1 - np.clip(frac, .01, .99)))
    NS = normal_scores(Y); rngY = (P - P.min(0)) / (P.max(0) - P.min(0))
    c = out["checks"] = {}
    c["0 main, resampling models"] = run(Y, W=Wm)
    c["5 main, resampling families"] = run(Y)
    c["1 above chance, share of possible range"] = run(100 * frac, raw=True)
    c["1 log-odds above chance"] = run(logit, raw=True)
    c["1 log-odds above chance, SD units"] = run(logit)
    ok = (rngY <= .9).all(1); c["1 without top tenth of any range"] = run(Y, ok)
    c["2 rank-based"] = run(NS)
    c["2 raw points"] = run(P, raw=True)
    c["2 share of observed range"] = run(rngY, raw=True)
    # one model per family: average over random picks
    picks = np.array([slopes(x[i], Y[i], z=None if zz is None else zz[i]) for i in
                      (np.array([rng.choice(np.flatnonzero(fam == f)) for f in range(fam.max() + 1)]) for _ in range(NB))])
    c["5 one model per family"] = dict(slopes=dict(zip(names, picks.mean(0).round(3).tolist())), spread_over_picks={n: ci(picks[:, j]) for j, n in enumerate(names)})
    c["5 within family"] = run(Y, g=fam)
    c["5 no family or date term"] = run(Y, z=None, g=None)
    loo = np.array([slopes(x[fam != f], Y[fam != f], None, None if zz is None else zz[fam != f], None if gg is None else pd.factorize(gg[fam != f])[0]) for f in range(fam.max() + 1)])
    c["5 leave one family out, range"] = {n: [round(float(loo[:, j].min()), 3), round(float(loo[:, j].max()), 3)] for j, n in enumerate(names)}
    c["5 leave one family out, smallest max/min"] = round(float((loo.max(1) / loo.min(1)).min()), 2)
    # influence: per-benchmark leave-one-model-out change, drop the 5% largest in total
    lom = np.array([slopes(x[np.arange(len(x)) != i], Y[np.arange(len(x)) != i], None, None if zz is None else np.delete(zz, i), None if gg is None else pd.factorize(np.delete(gg, i))[0]) for i in range(len(x))])
    infl = np.abs(lom - slopes(x, Y, None, zz, gg)).max(1)
    c["6 without 5% most influential"] = run(Y, infl <= np.quantile(infl, .95))
    iu = np.triu_indices(len(x), 1); dx = x[iu[1]] - x[iu[0]]; far = np.abs(dx) > .1
    if gg is not None: far &= gg[iu[0]] == gg[iu[1]]
    ts = np.array([np.median(((Y[iu[1], j] - Y[iu[0], j])[far]) / dx[far]) for j in range(len(names))]) / Y.std(0)
    c["6 Theil-Sen, SD units" + (" within family" if gg is not None else ", no date term")] = dict(zip(names, ts.round(3).tolist()))
    if "q" in d:
        c["7 within quarter"] = run(Y, z=None, g=pd.factorize(d["q"])[0])
        c["7 without date"] = run(Y, z=None)
        c["7 since 2025"] = run(Y, d["year"].to_numpy() >= date(2025, 1, 1).toordinal() / 365.25)
        c["7 before 2025"] = run(Y, d["year"].to_numpy() < date(2025, 1, 1).toordinal() / 365.25)
    sz = d["size"].to_numpy()
    for nm, s in (("8 1B and up", sz >= 1), ("8 up to 10B", sz <= 10), ("8 above 10B", sz > 10)):
        if s.sum() >= 15: c[nm] = run(Y, s)
    band = np.digitize(sz, [1, 3, 10, 30]); w0 = 1 / np.bincount(band, minlength=5)[band]
    c["8 equal weight per size band"] = run(Y, w0=w0 / w0.mean())
    # noise and one-factor checks, on residuals of the covariates
    def resid(v, w):
        r = dm(v, gg if gg is not None else np.zeros(len(x), int), w)
        if zz is not None:
            zd = dm(zz, np.zeros(len(x), int), w); r = r - np.outer(zd, (w * zd) @ r / ((w * zd) @ zd))
        return r
    def corr(w):
        r = resid(Y, w); C = (r * w[:, None]).T @ r; s = np.sqrt(np.diag(C)); return C / np.outer(s, s)
    R = corr(np.ones(len(x))); off = R - np.eye(len(R)); mx = off.max(0)
    s0 = slopes(x, Y, None, zz, gg)
    raw_corr = np.corrcoef(Y.T) - np.eye(len(names))
    out["correlations"] = pd.DataFrame(np.corrcoef(Y.T), names, names).round(2).to_dict()
    cap = raw_corr.max(0)
    c["3 noise-corrected upper limit of slope"] = {n: round(float(s0[j] / cap[j]), 3) for j, n in enumerate(names)}
    c["3 reliability needed for slope to equal the top one"] = {n: round(float((s0[j] / s0.max()) ** 2), 3) for j, n in enumerate(names)}
    c["3 lower bound on reliability"] = {n: round(float(cap[j] ** 2), 3) for j, n in enumerate(names)}
    if len(names) >= 3:
        def load(C):  # one-factor loadings by iterated principal axis
            h = np.clip(np.max(np.abs(C - np.eye(len(C))), 0) ** 2, .05, .995)
            for _ in range(200):
                A = C.copy(); np.fill_diagonal(A, h); v, U = np.linalg.eigh(A); l = U[:, -1] * np.sqrt(v[-1]); l = l * np.sign(l.sum()); h = np.clip(l ** 2, .05, .995)
            return l
        full_corr = lambda w: np.corrcoef(np.repeat(Y, w.astype(int), 0).T)
        l0 = load(full_corr(np.ones(len(x)))); e = s0 / l0
        bt = np.array([slopes(x, Y, w, zz, gg) / load(full_corr(w)) for w in Wf[:1000]]); bt = bt[np.isfinite(bt).all(1)]
        c["4 slope divided by general-ability loading"] = dict(loadings=dict(zip(names, l0.round(2).tolist())), **summary(e, bt, names))
    # slope against gap
    G = gaps(Y, big, np.ones(len(x)), ch * np.array(full) / 100)
    order = lambda a, b: stats.spearmanr(a, b)[0]
    boots = []
    for w in Wf:
        if (w[big] > 0).sum() < 3 or (w[~big] > 0).sum() < 3: continue
        with np.errstate(all="ignore"):
            boots.append(np.vstack([gaps(Y, big, w, ch * np.array(full) / 100), gaps(Y, big, w, ch * np.array(full) / 100, 3)[:1], slopes(x, Y, w, zz, gg)[None]]))
    B = np.array(boots); G3 = gaps(Y, big, np.ones(len(x)), ch * np.array(full) / 100, 3)
    nl = big.sum(); eq = []
    for _ in range(2000):
        w = np.zeros(len(x)); w[big] = 1; w[rng.choice(np.flatnonzero(~big), min(nl, (~big).sum()), False)] = 1; eq.append(gaps(Y, big, w, ch * np.array(full) / 100)[0])
    out["gap"] = {n: dict(best_small=round(float(P[~big, j].max()), 1), best_large=round(float(P[big, j].max()), 1),
                          pct_of_large=round(float(100 - G[0, j]), 1), pct_ci=[round(100 - q, 1) for q in ci(B[:, 0, j])[::-1]],
                          pct_above_chance=round(float(100 - G[2, j]), 1), points=round(float(G[1, j] * 100 / full[j]), 1),
                          top3_pct=round(float(100 - G3[0, j]), 1), top3_ci=[round(100 - q, 1) for q in ci(B[:, 3, j])[::-1]],
                          equal_numbers_pct=round(float(100 - np.mean(eq, 0)[j]), 1)) for j, n in enumerate(names)}
    out["slope_gap_rank_agreement"] = dict(pct=round(float(order(s0, G[0])), 2), points=round(float(order(s0, G[1])), 2),
                                           above_chance=round(float(order(s0, G[2])), 2), top3=round(float(order(s0, G3[0])), 2),
                                           pct_ci=ci([order(b[4], b[0]) for b in B]))
    # luck of the extremes: equal slopes, observed residual covariance
    sd = Y.std(0); res = resid(Y, np.ones(len(x))) / sd; xr = resid(x[:, None], np.ones(len(x)))[:, 0]
    res = res - np.outer(xr, xr @ res / (xr @ xr)); m = s0.mean(); sims = []
    for w in Wf:   # wild bootstrap by family under equal slopes
        sign = rng.choice([-1., 1.], fam.max() + 1)[fam]
        sims.append(m + (xr @ (res * sign[:, None])) / (xr @ xr))
    sims = np.array(sims); lo = np.where(sims.min(1) > 0, sims.min(1), np.nan)
    rr = np.where(np.isnan(lo), np.inf, sims.max(1) / lo)
    out["luck"] = dict(observed_ratio=round(float(s0.max() / s0.min()), 2), median_ratio_if_equal=round(float(np.median(rr)), 2),
                       p95_ratio_if_equal=round(float(np.percentile(rr, 95)), 2), p=float((1 + (rr >= s0.max() / s0.min()).sum()) / (1 + len(rr))))
    return out


if __name__ == "__main__":
    res = {}
    v = snapshot_panel(sys.argv[1], {"OCRBench": "ocrbench", "MathVista": "mathvista", "MMMU": "mmmu_val"})
    full = [1000 if v["OCRBench"].max() > 100 else 100, 100, 100]
    res["V"] = battery(v, ["OCRBench", "MathVista", "MMMU"], full, z="year")
    res["V_org"] = {"n_orgs": int(v.org.nunique()), "n_fam": int(v.fam.nunique()), "largest_families": v.fam.value_counts().head(8).to_dict()}
    t = snapshot_panel(sys.argv[1], {"IFEval": "ifeval", "BigCodeBench": "bigcodebench_complete"})
    f = [100 if t[b].max() > 1.5 else 1 for b in ["IFEval", "BigCodeBench"]]
    res["T"] = battery(t, ["IFEval", "BigCodeBench"], f, z="year")
    r = pd.read_csv(sys.argv[2]).rename(columns={"Model Family": "fam", "Model Size (B)": "size"})
    r = r[~r.fam.isin(CODE)]; b = ["MMLU", "ARC-C", "HellaSwag", "Winograd", "XWinograd", "GSM8K"]
    s = r.dropna(subset=b + ["size"]).reset_index(drop=True); s[b] *= 100
    res["R"] = battery(s, b, [100] * 6, g="fam")
    a = {}
    for c in b:   # check 8: every model each benchmark has
        q = r.dropna(subset=[c, "size"]); a[c] = [len(q), round(float(slopes(np.log10(q["size"].to_numpy(float)), q[[c]].to_numpy(float), g=pd.factorize(q.fam)[0])[0]), 3)]
    res["R"]["checks"]["8 every model per benchmark (n, slope)"] = a
    json.dump(res, open(sys.argv[3], "w"), indent=1)
    for p in ("V", "T", "R"):
        o = res[p]; print("\n#####", p, {k: o[k] for k in o if k not in ("checks", "gap")})
        for k, q in o["checks"].items():
            if isinstance(q, dict) and "p_equal" in q:
                print(f"{k:42} n={q.get('n','')}/{q.get('n_large','')} {q['slopes']} ratio={q['max_over_min']} {q['ratio_ci']} diff={q['max_minus_min']} {q['diff_ci']} p={q['p_equal']:.1g} top={q['top']} bot={q['bottom']}", q.get("loadings", ""))
            else: print(f"{k:42} {q}")
        for k, q in o["gap"].items(): print("  gap", k, q)
    print(res["V_org"])
