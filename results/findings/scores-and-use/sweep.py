"""Sweep of existing atlas results. No model is run. Snapshot 2026-12.2.

  python3 sweep.py <atlas checkout> <fp32_excluded.csv> <codes_locked.csv of the hand audit>

Reads the snapshot, bench/catalog.json (Hub downloads; pass a checkout at commit 41e94fec) and
inputs/language_claims_bab48e52.json (languages listed in model cards, read 2026-12-22). Writes out/results.json and CSVs.
"""
import collections as C, json, sys
from pathlib import Path
import numpy as np, pandas as pd
from scipy.stats import spearmanr

REPO, EXCL, AUDIT = map(Path, sys.argv[1:4])
HERE = Path(__file__).parent; OUT = HERE / "out"; rng = np.random.default_rng(0)
recs = json.load(open(REPO / "snapshots/2026-12.2/atlas-2026-12.2.json"))["records"]
dl = {m["model_id"]: m["hf_downloads"] for m in json.load(open(REPO / "bench/catalog.json"))["models"]}
cl = json.load(open(HERE / "inputs/language_claims_bab48e52.json"))
PUBQ = {"gguf", "mlx", "gptq", "awq"}; FIT = {"fits", "tight"}; TIER = "cpu_4c_16g"
excl = set(pd.read_csv(EXCL).model_id)
level = lambda r, ks: any(n and n.get("value") is not None and n.get("evidence_level") in ks for n in (r["norm_score"] or {}).values())
by = C.defaultdict(list)
for r in recs: by[r["model_id"]].append(r)
rows = []
for m, rs in by.items():
    o = [r for r in rs if r["quant_method"] not in PUBQ | {"torch_dynamic"}] or rs
    q = [r for r in rs if r["quant_method"] in PUBQ]
    fit = {r["compute_fit"].get(TIER) for r in o}
    timed = any((s or {}).get("evidence_level") == "MEASURED" for r in rs if not (m in excl and r in o) for s in (r["speed"] or {}).values())
    c = cl.get(m, {}); listed, stated = set(c.get("listed", [])), set(c.get("stated", []))
    rows.append(dict(model=m, role=rs[0]["role"], area=o[0]["area"], task=o[0]["sub_area"], band=o[0]["size_band"], org=m.split("/")[0],
        date=o[0]["release_date"], dl=dl.get(m), outside=any(level(r, ("PUBLISHED",)) for r in rs), any=any(level(r, ("PUBLISHED", "MEASURED")) for r in rs),
        orig="fits" if fit & FIT else "no" if "no" in fit else "unknown", quant_fits=any(r["compute_fit"].get(TIER) in FIT for r in q),
        license_read=o[0]["license_decision"] == "curated", timed=timed,
        lang="none listed" if not listed else "English only" if listed == {"en"} else "English and others" if "en" in listed
             else "other languages only" if "en" not in stated and not c.get("multilingual") else "unclear",
        langs=" ".join(sorted(listed)), card_test=bool(c.get("tests"))))
D = pd.DataFrame(rows); E = D[D.role == "edge"].copy(); N = len(E); R = {"edge": N, "any": int(E["any"].sum()), "outside": int(E.outside.sum())}
def ci(d, v):                     # share in %, 95% interval, organizations resampled
    t = d.assign(v=v.astype(int)).groupby("org").v.agg(["sum", "size"]); w = rng.multinomial(len(t), [1 / len(t)] * len(t), 5000)
    return dict(n=int(v.sum()), of=len(d), pct=round(100 * v.mean(), 1), ci=np.percentile(100 * (w @ t["sum"]) / (w @ t["size"]), [2.5, 97.5]).round(1).tolist())
# 1. the score belongs to a version that does not run on the machine
q = [r for r in recs if r["quant_method"] in PUBQ]
S = E[E.outside]
R["version"] = dict(quantized_files=len(q), with_own_benchmark_score=sum(bool(r["raw_scores"]) for r in q),
    with_measured_retention=sum((r["quality_retained_pct"] or {}).get("evidence_level") == "MEASURED" for r in q),
    all=ci(S, S.orig == "no"), text=ci(S[S.area == "text"], S[S.area == "text"].orig == "no"), outside_text=ci(S[S.area != "text"], S[S.area != "text"].orig == "no"),
    band_4_10b=ci(S[S.band == "4-10b"], S[S.band == "4-10b"].orig == "no"), unknown=int((S.orig == "unknown").sum()),
    of_those_a_quantized_file_fits=int((S.orig.eq("no") & S.quant_fits).sum()))
S[S.orig == "no"][["model", "area", "task", "band", "dl", "quant_fits"]].to_csv(OUT / "scored_original_does_not_fit.csv", index=False)
# 2. languages (tasks where language matters)
L = E[~E.task.isin(["vision.classification_detection", "vision.segmentation"])]
R["language"] = {g: dict(any=ci(d, d["any"]), asr=dict(n=int((d.task == "speech.asr").sum()), scored=int(d[d.task == "speech.asr"]["any"].sum()),
    downloads_m=round(d[d.task == "speech.asr"].dl.sum() / 1e6, 1), own_card_test=int(d[d.task == "speech.asr"].card_test.sum())),
    scored_by_task=d[d["any"]].task.value_counts().to_dict()) for g, d in L.groupby("lang")}
O = L[L.lang == "other languages only"]; A = pd.read_csv(AUDIT); a = A[A.model_id.isin(O.model)]; b = A[~A.model_id.isin(O.model)]
R["language_hand_audit"] = {k: dict(n=len(x), found=int((x.found == "yes").sum()), outside=int(x.who.isin(["outside", "both"]).sum()), atlas_metric=int((x.metric_match == "yes").sum()))
                            for k, x in (("other languages only", a), ("rest of the 200", b))}
O.sort_values("dl", ascending=False)[["model", "task", "langs", "dl", "any", "outside", "card_test"]].to_csv(OUT / "other_language_models.csv", index=False)
# 3. all the facts a choice needs: a score, a license someone read, a timed speed
for k, x in (("any", E["any"]), ("outside", E.outside)):
    R[f"complete_{k}"] = dict(all_three=ci(E, x & E.license_read & E.timed), none=ci(E, ~x & ~E.license_read & ~E.timed))
R["complete_parts"] = dict(license_read=ci(E, E.license_read), timed=ci(E, E.timed))
# 4. popularity as a stand-in for a score, outside text
TEXT = {"ifeval", "gpqa_diamond", "bigcodebench_complete", "lmarena_text", "longbench_v2", "ruler_128k", "livecodebench", "swebench_verified", "aime"}
date = dict(zip(E.model, pd.to_datetime(E.date, errors="coerce"))); M = C.defaultdict(dict); up = {}
for r in recs:
    if r["model_id"] not in date or r["quant_method"] in PUBQ | {"torch_dynamic"}: continue
    for k, s in r["raw_scores"].items():
        if k not in TEXT and not (s.get("settings") or "").lower().startswith("self-reported"): M[k][r["model_id"]] = s["value"]; up[k] = s["higher_is_better"]
P = []
for k, v in M.items():
    d = pd.DataFrame([(m, x if up[k] else -x, dl.get(m), date[m]) for m, x in v.items()], columns=["model", "x", "dl", "date"]).dropna()
    if len(d) < 12: continue
    top = d.loc[d.dl.idxmax()]; z = d[["x", "dl", "date"]].rank(); res = lambda c: z[c] - np.polyval(np.polyfit(z.date, z[c], 1), z.date)
    P.append((k, len(d), spearmanr(d.x, d.dl)[0], np.corrcoef(res("x"), res("dl"))[0, 1], top.model, int((d.x > top.x).sum() + 1)))
P = pd.DataFrame(P, columns=["metric", "models", "rho", "rho_date_fixed", "most_downloaded", "its_rank"]); P.round(2).to_csv(OUT / "popularity.csv", index=False)
bm = lambda v: np.percentile([np.median(rng.choice(v, len(v))) for _ in range(5000)], [2.5, 97.5]).round(2).tolist()
R["popularity"] = dict(metrics=len(P), rho=round(P.rho.median(), 2), rho_ci=bm(P.rho.values), rho_date_fixed=round(P.rho_date_fixed.median(), 2), rho_date_fixed_ci=bm(P.rho_date_fixed.values),
                       most_downloaded_is_best=int((P.its_rank == 1).sum()), below_median=int((P.its_rank > P.models / 2).sum()))
# 5. the most used models of each task
T = []
for t, d in E[E.dl.notna()].groupby("task"):
    d = d.sort_values("dl", ascending=False); T.append((t, len(d), d.model.iloc[0], bool(d.outside.iloc[0]), bool(d["any"].iloc[0]), int(d.head(10).outside.sum()), int(d.head(10)["any"].sum()), min(10, len(d))))
T = pd.DataFrame(T, columns=["task", "models", "most_downloaded", "outside", "any", "top10_outside", "top10_any", "top10_n"]); T.to_csv(OUT / "most_used_per_task.csv", index=False)
R["most_used"] = dict(tasks=len(T), top1_outside=int(T.outside.sum()), top1_any=int(T["any"].sum()), top10_outside=int(T.top10_outside.sum()), top10_any=int(T.top10_any.sum()), top10_n=int(T.top10_n.sum()))
json.dump(R, open(OUT / "results.json", "w"), indent=1); print(json.dumps(R, indent=1)); print(P.round(2).to_string()); print(T.to_string())
