"""Second round of checks on the wide panels (PLAN_WIDE.md, PLAN_SECOND.md). Usage: python3 wide.py PANEL_DIR vlm|text OUT.json [COVERAGE]"""
import json, os, sys, warnings
import numpy as np, pandas as pd
from scipy import stats
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import stress as S
from families import series, line
warnings.filterwarnings("ignore")
NB = 4000
# Guess rates: exact option counts or the benchmark papers' random rows; (~) = my approximation
CH = dict(POPE=50, OCRBench=0, ScienceQA_TEST=39.8, ScienceQA_VAL=39.8, CCBench=.4, SEEDBench_IMG=25, MathVista=17.9, SEEDBench2_Plus=25,
          MMBench_TEST_EN_V11=.4, MMBench_TEST_EN=.4, MME=37.5, MMStar=24.6, HallusionBench=26.7, AI2D=25, MMBench_TEST_CN=.4,
          MMBench_TEST_CN_V11=.4, MMVet=0, RealWorldQA=37.7, LLaVABench=0, MMMU_VAL=22.1,
          IFEval=0, MATH=0, MUSR=33, GPQA=25, BBH=22, **{"MMLU-Pro": 10})
FULL = {"MME": 2800, "OCRBench": 1000, "LLaVABench": 110}
REPEAT = {"MMBench": ["MMBench_TEST_EN_V11", "MMBench_TEST_EN", "MMBench_TEST_CN", "MMBench_TEST_CN_V11"],
          "ScienceQA": ["ScienceQA_TEST", "ScienceQA_VAL"], "SEEDBench": ["SEEDBench_IMG", "SEEDBench2_Plus"]}
# Active parameters per token, billions. Sources in README_ITEM9.md
ACTIVE = {"Kimi-VL-A3B": 3, "DeepSeek-VL2-Tiny": 1.0, "DeepSeek-VL2-Small": 2.8, "DeepSeek-VL2": 4.5, "Aria": 3.9, "MolmoE-1B": 1.5, "VITA": 13}
ACTIVE_T = {"8x7b": 13, "8x22b": 39, "zephyr-orpo-141b": 39, "Smaug-Mixtral": 13, "Qwen1.5-MoE": 2.7, "Qwen2-57B": 14, "OLMoE": 1.3,
            "a400m": .4, "a800m": .8, "deepseek-moe-16b": 2.9, "dbrx": 36, "Jamba": 12, "Phi-3.5-MoE": 6.6, "rhymes-ai/Aria": 3.5, "Beyonder-4x7B": 13}


def active(name, size, text):
    if text: return next((v for k, v in ACTIVE_T.items() if k.lower() in name.lower()), size)
    if name.startswith("Kimi-VL-A3B"): return 3
    return ACTIVE.get(name, size)


def top(P, order, m, w, k):
    """Mean of the k best models with weight > 0 inside mask m, per benchmark."""
    out = np.empty(P.shape[1]); on = m & (w > 0)
    for j in range(P.shape[1]):
        o = order[:, j]; out[j] = P[o[on[o]][:k], j].mean()
    return out


def ci(v): return [round(float(x), 2) for x in np.nanpercentile(v, [2.5, 97.5])]


def joint(x, Y, z, cl, W, seed=11):
    """Equal slopes: family-covariance Wald (F reference) and wild family bootstrap of the SD of slopes."""
    est = S.slopes(x, Y, z=z); bt = np.array([S.slopes(x, Y, w, z) for w in W]); q = len(est) - 1; G = cl.max() + 1
    d = bt[:, 1:] - bt[:, :1]; e = est[1:] - est[0]; wald = float(e @ np.linalg.solve(np.cov(d.T).reshape(q, q), e))
    f = wald * (G - q) / (q * (G - 1)); pF = float(stats.f.sf(f, q, G - q))
    one = np.ones(len(x)); g0 = np.zeros(len(x), int); zd = z - z.mean(); rz = lambda v: v - v.mean(0) - np.multiply.outer(zd, zd @ (v - v.mean(0)) / (zd @ zd))
    xr, Yr = rz(x), rz(Y) / Y.std(0); e0 = Yr - np.outer(xr, xr @ Yr / (xr @ xr)); rng = np.random.default_rng(seed); m = est.mean()
    sg = rng.choice([-1., 1.], (NB, G))[:, cl]; b0 = m + (sg * xr) @ e0 / (xr @ xr)
    sd0 = b0.std(1, ddof=1); sd = est.std(ddof=1)
    return dict(k=len(est), families=int(G), mean=round(float(m), 2), sd_slopes=round(float(sd), 3), sd_if_equal=[round(float(v), 3) for v in np.percentile(sd0, [50, 97.5])],
                sd_beyond_noise=round(float(np.sqrt(max(0, sd ** 2 - np.mean(sd0 ** 2)))), 3), sd_ci=ci(bt.std(1, ddof=1)), F=round(f, 1), p_wald=pF, p_wild=float((1 + (sd0 >= sd).sum()) / (1 + NB)))


def main(folder, panel, out, cover=.8):
    """cover=1 keeps only benchmarks that every listed model has (follow-up)."""
    text = panel == "text"
    raw = pd.read_csv(f"{folder}/{panel}.csv", parse_dates=["date"]); d = raw[(raw["size"] > 0) & raw.date.notna()].copy()
    b = [c for c in d.columns if c not in ("model", "size", "date")]; n = d[b].notna().sum(); keep = [c for c in b if n[c] >= float(cover) * n.max()]
    alld = d; d = d.dropna(subset=keep).reset_index(drop=True)
    full = np.array([1 if text else FULL.get(c, 100) for c in keep], float); P = 100 * d[keep].to_numpy(float) / full
    ch = np.array([CH[c] for c in keep], float); x = np.log10(d["size"].to_numpy(float)); z = (d.date - d.date.min()).dt.days.to_numpy() / 365.25; z = z - z.mean()
    ser, lin = pd.factorize(d.model.map(series))[0], pd.factorize(d.model.map(line))[0]
    act = np.array([active(m, s, text) for m, s in zip(d.model, d["size"])]); big, bigA = d["size"].to_numpy() > 10, act > 10
    rng = np.random.default_rng(0); W = S.cluster_weights(lin, rng, NB); one = np.ones(len(d)); order = np.argsort(-P, 0, kind="stable")
    R = dict(n=len(d), n_large=int(big.sum()), series=int(ser.max() + 1), lines=int(lin.max() + 1), n_moe=int((act < d["size"] * .99).sum()), n_large_active=int(bigA.sum()))
    ratio = lambda m, w, k: 100 * top(P, order, ~m, w, k) / top(P, order, m, w, k)
    s0 = S.slopes(x, P, z=z); B = np.array([S.slopes(x, P, w, z) for w in W])
    r1, r3 = ratio(big, one, 1), ratio(big, one, 3)
    ok = [w for w in W if (w[big] > 0).sum() >= 3 and (w[~big] > 0).sum() >= 3]; B1 = np.array([ratio(big, w, 1) for w in ok]); B3 = np.array([ratio(big, w, 3) for w in ok])
    # equal numbers
    def equal(pool, k, n=NB):
        o = []
        for _ in range(n):
            p = pool() if callable(pool) else pool; a, c = np.flatnonzero(p & big), np.flatnonzero(p & ~big); m = min(len(a), len(c)); w = np.zeros(len(d))
            w[rng.choice(a, m, False)] = 1; w[rng.choice(c, m, False)] = 1; o.append(ratio(big, w, k))
        return np.array(o)
    E1, E3 = equal(np.ones(len(d), bool), 1), equal(np.ones(len(d), bool), 3)
    groups = [np.flatnonzero((ser == s) & (big == h)) for s in range(ser.max() + 1) for h in (0, 1)]; groups = [g for g in groups if len(g)]
    def onefam():
        p = np.zeros(len(d), bool); p[[rng.choice(g) for g in groups]] = True; return p
    F3 = equal(onefam, 3)
    # active parameters
    rA1, rA3 = ratio(bigA, one, 1), ratio(bigA, one, 3); xA = np.log10(act); sA = S.slopes(xA, P, z=z)
    nomoe = act >= d["size"].to_numpy() * .99; rN3 = ratio(big, nomoe * 1., 3); rN1 = ratio(big, nomoe * 1., 1)
    # within families
    sW = S.slopes(x, P, g=ser); BW = np.array([S.slopes(x, P, w, g=ser) for w in W]); sWz = S.slopes(x, P, z=z, g=ser)
    sp = [s for s in range(ser.max() + 1) if (big & (ser == s)).any() and (~big & (ser == s)).any()]
    pair = np.array([100 * P[(ser == s) & ~big].max(0) / P[(ser == s) & big].max(0) for s in sp]); size_ratio = [d["size"][(ser == s) & big].max() / d["size"][(ser == s) & ~big].max() for s in sp]
    lp = lin[[np.flatnonzero(ser == s)[0] for s in sp]]; ul = np.unique(lp); PB = []
    for _ in range(NB):
        i = np.concatenate([np.flatnonzero(lp == u) for u in rng.choice(ul, len(ul))]); PB.append(np.median(pair[i], 0))
    PB = np.array(PB); R["families_spanning_10B"] = len(sp); R["median_size_ratio_of_pairs"] = round(float(np.median(size_ratio)), 1)
    # ceiling, floor
    near_top = (P > P.max(0) - 5).mean(0); near_ch = (P < ch + 10).mean(0)
    t3 = np.array([(P[~big, j].max() > P[:, j].max() - 5) and all((np.sort(P[m, j])[-3:] > P[:, j].max() - 5).all() for m in (big, ~big)) for j in range(len(keep))])
    susp = (near_top >= .2) | t3; frac = np.clip((P - ch) / (100 - ch), .01, .99); L = np.log(frac / (1 - frac)); sL = S.slopes(x, L, z=z, raw=True)
    pts = S.slopes(x, P, z=z, raw=True); ptB = np.array([S.slopes(x, P, w, z, raw=True) for w in W])
    clear = []
    for j in range(len(keep)):
        m = P[:, j] >= ch[j] + 10; clear.append((int(m.sum()), float(S.slopes(x[m], P[m][:, [j]], z=z[m])[0]), float(S.slopes(x[m], P[m][:, [j]], z=z[m], raw=True)[0])))
    rows = [dict(benchmark=c, slope=s0[j], slope_ci=ci(B[:, j]), points=pts[j], points_ci=ci(ptB[:, j]), best_small=P[~big, j].max(), best_large=P[big, j].max(),
                 best_small_model=d.model[np.flatnonzero(~big)[P[~big, j].argmax()]], best_large_model=d.model[np.flatnonzero(big)[P[big, j].argmax()]],
                 ratio=r1[j], ratio_ci=ci(B1[:, j]), top3=r3[j], top3_ci=ci(B3[:, j]), equal_n=np.median(E1[:, j]), equal_n_range=ci(E1[:, j]), equal_n_top3=np.median(E3[:, j]), equal_n_top3_range=ci(E3[:, j]),
                 one_per_family_top3=np.median(F3[:, j]), one_per_family_range=ci(F3[:, j]), ratio_active=rA1[j], top3_active=rA3[j], slope_active=sA[j], ratio_no_moe=rN1[j], top3_no_moe=rN3[j],
                 within_slope=sW[j], within_ci=ci(BW[:, j]), within_slope_dated=sWz[j], sibling_ratio=np.median(pair[:, j]), sibling_ci=ci(PB[:, j]), sibling_large_wins=float((pair[:, j] < 100).mean()),
                 near_top=near_top[j], top3_both_near=bool(t3[j]), near_guess=near_ch[j], suspect=bool(susp[j]), logodds=sL[j], clear_n=clear[j][0], clear_slope=clear[j][1], clear_points=clear[j][2]) for j, c in enumerate(keep)]
    T = pd.DataFrame(rows).round(3).sort_values("top3"); R["benchmarks"] = T.to_dict("records")
    # joint tests
    def merged(Y):
        Z = (Y - Y.mean(0)) / Y.std(0); names, cols, used = [], [], set()
        for k, v in REPEAT.items():
            i = [keep.index(c) for c in v if c in keep]
            if i: cols.append(Z[:, i].mean(1)); names.append((k, any(susp[a] for a in i))); used |= set(i)
        for j, c in enumerate(keep):
            if j not in used: cols.append(Z[:, j]); names.append((c, susp[j]))
        return np.array(cols).T, names
    J = R["joint_equal_slopes"] = {}
    for nm, Y in (("SD units", P), ("ranks", S.normal_scores(P)), ("log-odds, SD units", L)):
        M, names = merged(Y); ns = np.array([not s for _, s in names])
        J[nm] = {"all": joint(x, Y, z, lin, W), "distinct": joint(x, M, z, lin, W), "distinct, not ceiling-suspect": joint(x, M[:, ns], z, lin, W)}
        if nm == "SD units": R["distinct"] = [a for a, _ in names]; R["distinct_kept"] = [a for a, s in names if not s]; J[nm]["active parameters, distinct"] = joint(xA, M, z, lin, W)
    mi = [j for j, c in enumerate(keep) if not any(c in v[1:] for v in REPEAT.values())]; q = len(mi) - 1; G = lin.max() + 1
    def wald(e, bt): dd = bt[:, 1:] - bt[:, :1]; e = e[1:] - e[0]; f = float(e @ np.linalg.solve(np.cov(dd.T).reshape(len(e), len(e)), e)) * (G - len(e)) / (len(e) * (G - 1)); return dict(k=len(e) + 1, F=round(f, 1), p=float(stats.f.sf(f, len(e), G - len(e))))
    R["joint_equal_ratios_top3"] = {"distinct (first version of repeats)": wald(r3[mi], B3[:, mi]), "not ceiling-suspect": wald(r3[[j for j in mi if not susp[j]]], B3[:, [j for j in mi if not susp[j]]])}
    lo, hi = int(r3.argmin()), int(r3.argmax()); R["ratio_spread"] = dict(low=keep[lo], high=keep[hi], diff=round(float(r3[hi] - r3[lo]), 1), ci=ci(B3[:, hi] - B3[:, lo]))
    # agreement of the two measures, and prediction 5
    sh = 100 - r3; sr = lambda a, c: float(stats.spearmanr(a, c)[0]); cl_all = (P[:, ch > 1] >= ch[ch > 1] + 10).all(1); xs, Ps, zs = x[cl_all], P[cl_all], z[cl_all]; gs = 100 - 100 * np.array([np.sort(Ps[~big[cl_all], j])[-3:].mean() / np.sort(Ps[big[cl_all], j])[-3:].mean() for j in range(len(keep))])
    R["agreement_with_gap"] = dict(sd_slope=sr(s0, sh), sd_slope_ci=ci([sr(a, 100 - c) for a, c in zip(np.array([S.slopes(x, P, w, z) for w in ok]), B3)]), points_slope=sr(pts, sh), within_slope=sr(sW, sh), sibling_gap=sr(100 - np.median(pair, 0), sh),
                                   clear_of_guessing=dict(n=int(cl_all.sum()), n_large=int((cl_all & big).sum()), sd=sr(S.slopes(xs, Ps, z=zs), gs), points=sr(S.slopes(xs, Ps, z=zs, raw=True), gs)))
    # left out for coverage
    R["left_out"] = {}
    for c in [c for c in b if c not in keep and n[c] >= 30]:
        q_ = alld.dropna(subset=[c]); y = q_[[c]].to_numpy(float); zz = (q_.date - q_.date.min()).dt.days.to_numpy() / 365.25; h = q_["size"].to_numpy() > 10; xx = np.log10(q_["size"].to_numpy(float))
        bb = np.array([S.slopes(xx, y, w, zz)[0] for w in S.cluster_weights(pd.factorize(q_.model.map(line))[0], rng, 1000)])
        R["left_out"][c] = dict(n=len(q_), n_large=int(h.sum()), slope=round(float(S.slopes(xx, y, z=zz)[0]), 2), ci=ci(bb), top3=round(float(100 * np.sort(y[~h, 0])[-3:].mean() / np.sort(y[h, 0])[-3:].mean()), 1) if h.sum() >= 3 else None)
    R["battery"] = None; json.dump(R, open(out, "w"), indent=1, default=float)
    pd.set_option("display.width", 260, "display.max_columns", 60, "display.max_rows", 60)
    print({k: v for k, v in R.items() if k not in ("benchmarks", "joint_equal_slopes", "left_out", "battery")})
    for cs in (["benchmark", "ratio", "ratio_ci", "top3", "top3_ci", "equal_n", "equal_n_range", "equal_n_top3", "one_per_family_top3", "one_per_family_range"],
               ["benchmark", "best_small", "best_small_model", "best_large", "best_large_model", "ratio", "ratio_active", "ratio_no_moe", "top3", "top3_active", "top3_no_moe", "slope", "slope_active"],
               ["benchmark", "slope", "slope_ci", "within_slope", "within_ci", "within_slope_dated", "sibling_ratio", "sibling_ci", "sibling_large_wins"],
               ["benchmark", "near_top", "top3_both_near", "near_guess", "suspect", "slope", "logodds", "points", "points_ci", "clear_n", "clear_slope", "clear_points"]): print(T[cs].to_string(index=False), "\n")
    for a, v in J.items():
        for c, u in v.items(): print(a, "|", c, u)
    for k, v in R["left_out"].items(): print("left out", k, v)


if __name__ == "__main__": main(*sys.argv[1:5])
