"""New results from existing Atlas data. Writes results.json (every number) and CSV tables next to this file.

Inputs (public repo, read only): snapshot 2026-12.2, data/measured/quality (per-item outputs), bench/results
(speed runs), bench/catalog.json (Hub downloads). No model is run. Evidence: per-item scores and speeds are MEASURED;
external scores are PUBLISHED; the runner-hour estimate in `cost` is PREDICTED.

  ATLAS_REPO=~/atlas python3 findings.py
"""
import json, itertools, collections, glob, re, warnings
from pathlib import Path
import numpy as np, pandas as pd, jellyfish
from scipy.stats import kendalltau, binomtest
from scipy.optimize import milp, LinearConstraint, Bounds
import statsmodels.formula.api as smf
from whisper_normalizer.english import EnglishTextNormalizer
import items as I, bench
warnings.filterwarnings("ignore")
OUT = Path(__file__).parent
SNAP = I.REPO / "snapshots/2026-12.2/atlas-2026-12.2.json"
R = {}
rng = np.random.default_rng(0)
ci = lambda v: [float(np.nanpercentile(v, 2.5)), float(np.nanpercentile(v, 97.5))]

recs = json.load(open(SNAP))["records"]
for r in recs:                                   # self-reported rows and IFEval runs without the chat template are left out
    for m in [m for m, s in (r["raw_scores"] or {}).items() if (s.get("settings") or "").lower().startswith("self-reported")
              or (m == "ifeval" and "chat template off" in (s.get("settings") or ""))]:
        del r["raw_scores"][m]
PAR = {}
for r in recs: PAR.setdefault(r["model_id"], r["params_total"])

# ------------------------------------------------------------------ 1. shared errors at the top (speech recognition)
norm = EnglishTextNormalizer()
err, words, hyp = I.asr(False)
err = err.astype(int); W = words.iloc[0].astype(int); H = hyp.map(norm)
full = [r for r in err.index if r.split("::")[1] in I.FULL]
M = [r for r in full if not ("faster" in r or "-ct2" in r or r.startswith("unsloth"))]   # one copy per set of weights
fam = {r: I.asr_family(r) for r in M}
U = np.array(err.columns); spk = np.array([u.split("-")[0] for u in U])
E = err.loc[M]; wer = E.sum(axis=1) / W.sum() * 100; order = list(wer.sort_values().index)

def consensus(target, k):
    """Bool vector: target errs, and models of >= k OTHER families wrote the identical transcript."""
    out = []
    for u in U:
        if E.at[target, u] == 0: out.append(False); continue
        same = {fam[r] for r in M if r != target and H.at[r, u] == H.at[target, u]} - {fam[target]}
        out.append(len(same) >= k)
    return np.array(out)
S = {}
for k in (1, 2, 3):
    con = {r: consensus(r, k) for r in M}
    share = {r: (E.loc[r].values * con[r]).sum() / E.loc[r].sum() for r in M}
    S[f"other_families_{k}"] = dict(best=share[order[0]], top10_median=float(np.median([share[r] for r in order[:10]])),
                                    top10_min=min(share[r] for r in order[:10]), top10_max=max(share[r] for r in order[:10]),
                                    all_median=float(np.median(list(share.values()))), bottom10_median=float(np.median([share[r] for r in order[-10:]])))
    if k == 2:
        C2, share2 = con, share
sp = np.unique(spk); idx = {s: np.where(spk == s)[0] for s in sp}
def share_top10(ix): return np.median([(E.loc[r].values[ix] * C2[r][ix]).sum() / E.loc[r].values[ix].sum() for r in order[:10]])
B = [share_top10(np.concatenate([idx[s] for s in rng.choice(sp, len(sp))])) for _ in range(1000)]
adj = pd.Series({r: (E.loc[r].values * ~C2[r]).sum() / W.sum() * 100 for r in M})
S["top10_median_ci_speakers"] = ci(B)
S["wer_best"], S["wer_best_own"] = float(wer[order[0]]), float(adj[order[0]])
S["tau_all"], S["tau_top10"] = float(kendalltau(wer, adj)[0]), float(kendalltau(wer[order[:10]], adj[order[:10]])[0])
S["n_models"], S["families"] = len(M), dict(collections.Counter(fam.values()))
S["all_wrong_utts"] = int((E > 0).all(axis=0).sum()); S["ge90_wrong_utts"] = int(((E > 0).mean() >= .9).sum())
S["speakers"] = len(sp)
# what the shared "errors" are: only utterances where some model matched the reference, so that the reference is known
kinds = collections.Counter(); rows = []
allH = H.loc[err.index]
import difflib
for u in U:
    z = allH.loc[err.index[err[u] == 0], u]
    g = collections.defaultdict(list)
    for r in M:
        if E.at[r, u] > 0: g[H.at[r, u]].append(r)
    for t, rs in g.items():
        if len({fam[r] for r in rs}) < 3: continue
        if not len(z): kinds["reference unknown (no model matches it)"] += 1; rows.append((u, len(rs), "", t, "reference unknown")); continue
        a, b = z.iloc[0].split(), t.split()
        d = [(" ".join(a[i:j]), " ".join(b[k:l])) for op, i, j, k, l in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes() if op != "equal"]
        def kind(p, q):
            if p.replace(" ", "") == q.replace(" ", ""): return "word spacing"
            if jellyfish.metaphone(p.replace(" ", "")) == jellyfish.metaphone(q.replace(" ", "")): return "same sound"
            return "other"
        ks = {kind(p, q) for p, q in d}; kk = "other" if "other" in ks else ("same sound" if "same sound" in ks else "word spacing")
        kinds[kk] += 1; rows.append((u, len(rs), "; ".join(p for p, _ in d), "; ".join(q for _, q in d), kk))
pd.DataFrame(rows, columns=["utterance", "n_models", "reference_words", "consensus_words", "kind"]).to_csv(OUT / "asr_consensus_errors.csv", index=False)
S["kinds"] = dict(kinds)
pd.DataFrame(dict(params=[PAR.get(r.split("::")[0]) for r in order], family=[fam[r] for r in order], wer=wer[order], wer_own=adj[order],
                  share_shared=[share2[r] for r in order]), index=order).to_csv(OUT / "asr_models.csv")
R["asr_shared"] = S
# int8 effect once shared errors are set aside (pairs of the same model; int8 transcript judged against the same consensus)
o = []
for r in M:
    q = r.split("::")[0] + "::torch-int8-dynamic"
    if q not in err.index: continue
    def own(row): 
        n = 0
        for j, u in enumerate(U):
            if err.at[row, u] == 0: continue
            same = {fam[x] for x in M if x != r and H.at[x, u] == H.at[row, u]} - {fam[r]}
            n += 0 if len(same) >= 2 else err.at[row, u]
        return n
    o.append((r, err.loc[r].sum(), err.loc[q].sum(), own(r), own(q)))
o = pd.DataFrame(o, columns="id e0 e1 o0 o1".split()); R["asr_int8_own_errors"] = dict(n=len(o), median_rel_all=float((o.e1 / o.e0 - 1).median()),
    median_rel_own=float((o.o1 / o.o0 - 1).median()), worse_all=int((o.e1 > o.e0).sum()), worse_own=int((o.o1 > o.o0).sum()))

# ------------------------------------------------------------------ 2. ties: how small is a model that ties the best?
rr = I.matrix("rerank", "rerank_ndcg10", "ndcg10"); ds = np.array([c[0] for c in rr.columns])
box = I.matrix("seg", "coco_box_miou", "iou"); box = box[box.astype(float).mean(axis=1) > .5]
box = box.drop(index=[i for i in box.index if i.startswith("nielsr/")])        # copies of the SlimSAM weights
ade = I.matrix("seg", "ade20k_miou", "agg_iou"); ade = ade[ade.astype(float).mean(axis=1) > .5]
Ev, Wv, rv = E.values.astype(float), W.values.astype(float), rr.values.astype(float)
strata = {x: np.where(ds == x)[0] for x in np.unique(ds)}
mean = lambda X: (lambda i: X[:, i].mean(1))
TASKS = {"Speech recognition": (E.index, Ev, lambda i: -Ev[:, i].sum(1) / Wv[i].sum() * 100, None),
         "Reranking": (rr.index, rv, lambda i: np.nanmean([rv[:, i[np.isin(i, s)]].mean(1) for s in strata.values()], 0), strata),
         "Promptable segmentation": (box.index, box.values.astype(float), mean(box.values.astype(float)), None),
         "Scene segmentation": (ade.index, ade.values.astype(float), mean(ade.values.astype(float)), None)}
T, tied_rows, few = {}, [], []
for name, (ids, X, g, st) in TASKS.items():
    n = X.shape[1]; pt = g(np.arange(n)); b = int(pt.argmax()); p = np.array([PAR.get(i.split("::")[0]) or np.nan for i in ids], float)
    draw = (lambda: np.concatenate([rng.choice(s, len(s)) for s in st.values()])) if st else (lambda: rng.integers(0, n, n))
    bs = np.array([g(draw()) for _ in range(4000)]); d = bs[:, [b]] - bs
    lo = np.percentile(d, 2.5, 0); hi = np.percentile(d, 97.5, 0); tied = (lo <= 0) | (np.arange(len(ids)) == b)
    sm = int(np.where(tied, p, np.inf).argmin())
    T[name] = dict(models=len(ids), items=n, tied=int(tied.sum()), best=ids[b], best_params=p[b], smallest_tied=ids[sm], smallest_params=p[sm],
                   ratio=p[b] / p[sm], deficit=float(pt[b] - pt[sm]), deficit_ci=[float(lo[sm]), float(hi[sm])])
    tied_rows += [(name, ids[k], p[k], pt[k], lo[k], hi[k], bool(tied[k])) for k in np.argsort(-pt)]
    # 3. how many items? choose on m random items, judge on the disjoint half
    for m in (10, 25, 50, 100, 250):
        reg, rnd, tau = [], [], []
        for _ in range(1000):
            q = rng.permutation(n); a, c = g(q[:m]), g(q[-(n // 2):]); reg.append(c.max() - c[int(np.nanargmax(a))]); rnd.append(c.max() - np.median(c)); tau.append(kendalltau(a, c)[0])
        few.append((name, m, np.mean(reg), np.percentile(reg, 90), np.mean(rnd), np.nanmedian(tau)))
R["ties"] = T
pd.DataFrame(tied_rows, columns="task id params score deficit_lo deficit_hi tied".split()).to_csv(OUT / "ties.csv", index=False)
few = pd.DataFrame(few, columns="task items regret regret_p90 regret_typical_model tau".split()); few["closed"] = 1 - few.regret / few.regret_typical_model
few.to_csv(OUT / "few_items.csv", index=False); R["few_items"] = few[few["items"] == 50].set_index("task").to_dict("index")

# ------------------------------------------------------------------ 4. agreement of two models as an error flag
Hv = H.loc[M].values; f = np.array([fam[r] for r in M]); w_ = wer[M].values; o = []
for i, j in itertools.combinations(range(len(M)), 2):
    a = Hv[i] == Hv[j]; o.append((i, j, f[i] == f[j], a.mean(), Ev[[i, j]][:, a].sum() / 2 / Wv[a].sum() * 100, Ev[[i, j]][:, ~a].sum() / 2 / Wv[~a].sum() * 100, (w_[i] + w_[j]) / 2))
P = pd.DataFrame(o, columns="i j same agree wer_agree wer_dis mean_wer".split()); P.to_csv(OUT / "agreement_pairs.csv", index=False)
def eff(d): return smf.ols("np.log(wer_agree)~same+mean_wer+agree", d).fit().params["same[T.True]"]
nb = []
for _ in range(500):                              # resample models, not pairs
    c = np.bincount(rng.integers(0, len(M), len(M)), minlength=len(M)); wt = c[P.i] * c[P.j]
    nb.append(smf.wls("np.log(wer_agree)~same+mean_wer+agree", P[wt > 0], weights=wt[wt > 0]).fit().params["same[T.True]"])
R["agreement"] = {"cross": P[~P.same][["agree", "wer_agree", "wer_dis"]].median().to_dict(), "same": P[P.same][["agree", "wer_agree", "wer_dis"]].median().to_dict(),
                  "same_vs_cross_ratio": float(np.exp(eff(P))), "ratio_ci_models": [float(np.exp(x)) for x in ci(nb)], "pairs": len(P)}

# ------------------------------------------------------------------ 5. coverage by use
dl = {m["model_id"]: m.get("hf_downloads") for m in json.load(open(I.REPO / "bench/catalog.json"))["models"]}
ok = lambda s: any((v or {}).get("evidence_level") in ("MEASURED", "PUBLISHED") and (v or {}).get("value") is not None for v in (s or {}).values())
edge = {r["model_id"]: r["area"] for r in recs if r["role"] == "edge"}
sc = {r["model_id"] for r in recs if r["model_id"] in edge and ok(r["norm_score"])}
ext = {r["model_id"] for r in recs if r["model_id"] in sc and any(v["evidence_level"] == "PUBLISHED" for v in r["raw_scores"].values())}
c = pd.DataFrame(dict(area=edge)); c["dl"] = pd.Series(dl).reindex(c.index); c["sc"] = c.index.isin(sc); c["ext"] = c.index.isin(ext)
z = c.dropna(subset=["dl"]).copy(); z["dl"] = z.dl.astype(float)
wsh = lambda g, k="sc": (g.dl * g[k]).sum() / g.dl.sum()
bs = [wsh(z.sample(len(z), replace=True, random_state=i)) for i in range(1000)]
top = lambda k, col="sc": float(z.nlargest(k, "dl")[col].mean())
cap = z.assign(dl=z.dl.clip(upper=z.dl.quantile(.99)))
R["coverage"] = dict(edge=len(c), scored=int(c.sc.sum()), external=int(c.ext.sum()), with_downloads=len(z), by_model=float(z.sc.mean()), by_downloads=wsh(z),
                     by_downloads_ci=ci(bs), by_downloads_external=wsh(z, "ext"), by_downloads_capped99=wsh(cap), top100=top(100), top100_ext=top(100, "ext"), top1000=top(1000),
                     by_area={a: dict(n=len(g), model=float(g.sc.mean()), downloads=wsh(g), downloads_ext=wsh(g, "ext"), biggest_share=float(g.dl.max() / g.dl.sum())) for a, g in z.groupby("area")})
z.sort_values("dl", ascending=False)[~z.sort_values("dl", ascending=False).sc].head(100).to_csv(OUT / "most_downloaded_unscored.csv")

# ------------------------------------------------------------------ 6. what int8 buys in speed, 7. size as a speed label
b = bench.load(); b = b[b.machine_id.astype(str).str.contains("ubuntu_x64")]
# The speed harness calls from_pretrained without a dtype, and transformers 5 then keeps the checkpoint's stored precision.
# Rows labelled FP32 are therefore 32-bit runs only for checkpoints stored at 32 bits; the rest ran at 16 bits. Stored
# precision is read from the original record's bits per weight; models without it are left out of 6 and 7.
bpw = {r["model_id"]: r["bits_per_weight"] for r in recs if r["quant_method"] == "none"}
b["stored"] = [("full" if 28 < v < 36 else "half" if v < 20 else "?") if (v := bpw.get(m)) else "?" for m in b.model_id]
b["amx"] = b.cpu_flags.astype(str).str.contains("amx")
NAMES = {"asr": "Speech recognition", "embed": "Embeddings", "rerank": "Reranking", "tts": "Text to speech", "vision": "Vision"}
sign = {"texts_s": 1, "rtfx": 1, "images_s": 1, "pairs_s": 1, "rtf": -1}
x = b[b.metric.isin(sign) & b.backend.str.startswith("pytorch") & b.task.isin(NAMES)]
pv = x.pivot_table(index=["src", "run_id", "model_id", "cpu_model", "task", "metric", "test", "params_b", "stored", "amx"], columns="quant", values="value_mean", aggfunc="median").reset_index()
pv["r"] = (pv["INT8-DYNAMIC"] / pv["FP32"]) ** pv.metric.map(sign)
sp_ = pv.dropna(subset=["r"]).groupby(["task", "model_id", "cpu_model", "stored", "amx"]).agg(r=("r", "median"), p=("params_b", "median")).reset_index()
sp_.to_csv(OUT / "int8_speed.csv", index=False)
V = {}
R["mislabelled_fp32"] = {NAMES[t]: int(n) for t, n in x[(x.quant == "FP32") & (x.stored == "half")].groupby("task").model_id.nunique().items()}
R["mislabelled_fp32_rows"] = int(((b.quant == "FP32") & (b.stored == "half") & b.task.isin(NAMES)).sum())
R["half_vs_int8"] = {("AMX" if a else "no AMX"): dict(models=int(g.model_id.nunique()), median_int8_speedup=float(g.groupby("model_id").r.median().median()), slower=float((g.groupby("model_id").r.median() < 1).mean()))
                     for a, g in sp_[sp_.stored == "half"].groupby("amx")}
for t, g in sp_[sp_.stored == "full"].groupby("task"):
    mm = g.groupby("model_id").r.median(); bb = [mm.sample(len(mm), replace=True, random_state=i).median() for i in range(1000)]
    V[NAMES[t]] = dict(models=len(mm), median=float(mm.median()), ci=ci(bb), slower=float((mm < 1).mean()), q10=float(mm.quantile(.1)), q90=float(mm.quantile(.9)))
R["int8_speed"] = V
Z = {}
DEF = [("Language models", "llm", "tok_s", "tg128", "Q4_K_M", "llama"), ("Image classification", "vision", "images_s", "model_224x224_b1", "FP32", "pytorch"), ("Reranking", "rerank", "pairs_s", None, "FP32", "pytorch"),
       ("Embeddings", "embed", "texts_s", "b32_128tok", "FP32", "pytorch"), ("Speech recognition", "asr", "rtfx", "rtfx_600s_en", "FP32", "pytorch")]
pts = []
for name, t, mt, ts, q, be in DEF:
    x = b[(b.task == t) & (b.metric == mt) & (b.quant == q) & b.backend.str.startswith(be) & (b.params_b > 0)]
    if ts: x = x[x.test == ts]
    if t != "llm": x = x[x.stored == "full"]
    x = x.assign(ly=np.log10(x.value_mean), lx=np.log10(x.params_b)).groupby(["model_id", "cpu_model"])[["ly", "lx"]].median().reset_index()
    fit = smf.ols("ly~lx+C(cpu_model)", x).fit(); base = smf.ols("ly~C(cpu_model)", x).fit()
    x["res"] = fit.resid; x["task"] = name; pts.append(x)
    spread = lambda v: 10 ** (np.percentile(v, 90) - np.percentile(v, 10))
    ms = x.model_id.unique(); gb = {m: g for m, g in x.groupby("model_id")}; sb, s2 = [], []
    for i in range(200):
        y = pd.concat([gb[m] for m in rng.choice(ms, len(ms))]); ft = smf.ols("ly~lx+C(cpu_model)", y).fit(); sb.append(ft.params.lx); s2.append(spread(ft.resid))
    big = x.groupby("cpu_model").size().idxmax(); one = x[x.cpu_model == big]; f1 = smf.ols("ly~lx", one).fit()
    lo_, hi_ = x.lx.quantile([.1, .9]); 
    Z[name] = dict(models=len(ms), slope=float(fit.params.lx), slope_ci=ci(sb), partial_r2=float(1 - fit.ssr / base.ssr), spread80=float(spread(fit.resid)), spread80_ci=ci(s2),
                   one_host_spread80=float(spread(f1.resid)), one_host_n=len(one))
pd.concat(pts).to_csv(OUT / "size_speed.csv", index=False); R["size_speed"] = Z
a = pts[-1].copy(); a["ar"] = np.where(a.model_id.str.contains("whisper", case=False), "whisper", np.where(a.model_id.str.contains("wav2vec|hubert|w2v|mms|xlsr|xls-r|ctc|data2vec", case=False), "ctc", "other"))
a = a[a.ar != "other"]; ft = smf.ols("ly~lx+C(cpu_model)+C(ar,Treatment('whisper'))", a).fit(cov_type="cluster", cov_kwds={"groups": a.model_id.astype("category").cat.codes})
k = [n for n in ft.params.index if "ctc" in n][0]; R["ctc_vs_whisper_speed"] = dict(ratio=float(10 ** ft.params[k]), ci=[float(10 ** v) for v in ft.conf_int().loc[k]], models=a.groupby("ar").model_id.nunique().to_dict())

# ------------------------------------------------------------------ 8. what the missing evidence would cost (PREDICTED)
MT = {"asr": ("speech.asr", "librispeech_clean_wer"), "rerank": ("retrieval.reranking", "rerank_ndcg10")}
Q = {}
sub = {r["model_id"]: r["sub_area"] for r in recs}
for t, (sa, met) in MT.items():
    o = {}
    for fn in glob.glob(str(I.REPO / f"data/measured/quality/{t}_*.csv")):
        for _, r in pd.read_csv(fn).iterrows():
            e_ = json.loads(r.extra)
            if e_.get("precision") in ("fp32", "bf16", "fp16"): o.setdefault(e_["record_id"].split("::")[0], e_["eval_wall_s"])
    o = pd.DataFrame(dict(wall=pd.Series(o))); o["p"] = [PAR.get(m) for m in o.index]; o = o.dropna(); o = o[o.p > 0]
    o["ly"], o["lx"] = np.log(o.wall), np.log(o.p); fit = smf.ols("ly~lx", o).fit()
    un = [m for m in edge if sub[m] == sa and m not in sc and PAR.get(m)]; lx = np.log([PAR[m] for m in un]); tot = []
    for i in range(1000):
        y = o.sample(len(o), replace=True, random_state=i); g = smf.ols("ly~lx", y).fit(); tot.append(np.exp(g.params.Intercept + g.params.lx * lx + rng.choice(g.resid, len(lx))).sum() / 3600)
    Q[sa] = dict(unscored=len(un), timed=len(o), hours=float(np.median(tot)), hours_ci=ci(tot))
R["cost_predicted"] = Q

# ------------------------------------------------------------------ 9. memory to cover every task at once (set cover)
best = {}; mem = {}
for r in recs:
    if r["role"] != "edge": continue
    for t, v in r["norm_score"].items():
        if not v.get("proxy_of") and v["value"] and v["evidence_level"] in ("MEASURED", "PUBLISHED"): best[t, r["model_id"]] = max(best.get((t, r["model_id"]), 0), v["value"])
    if r["compute_fit"]["cpu_4c_16g"] in ("fits", "tight") and r["min_mem_gb"] and r["quant_method"] == "none": mem[r["model_id"]] = min(mem.get(r["model_id"], 99), r["min_mem_gb"])
K = {}
for tau in (1, .95, .9, .8):
    opt = {(t, m): s for (t, m), s in best.items() if m in mem}; ts = sorted({t for t, _ in opt}); top_ = {t: max(s for (a_, _), s in opt.items() if a_ == t) for t in ts}
    ms = sorted({m for _, m in opt}); A = np.array([[opt.get((t, m), 0) >= tau * top_[t] for m in ms] for t in ts], float); cst = np.array([mem[m] for m in ms])
    s = milp(cst, constraints=LinearConstraint(A, 1), integrality=np.ones(len(ms)), bounds=Bounds(0, 1)); pick = [ms[i] for i in np.where(s.x > .5)[0]]
    K[str(tau)] = dict(tasks=len(ts), models=len(pick), resident_gb=float(s.fun), largest_gb=max(mem[m] for m in pick))
R["toolbox"] = K
json.dump(R, open(OUT / "results.json", "w"), indent=1, default=float); print(json.dumps(R, indent=1, default=float))
