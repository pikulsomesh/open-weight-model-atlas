"""Extended analyses of the frozen snapshot (paper Appendix "Extended analyses").

Every number here is computed from data already in the repository: the atlas snapshot,
curated/quant_retention_measured.csv and the MEASURED speed rows attached to records. Nothing is run
on new hardware. Called from figures.py (build_figures) after the main figures, so it shares the
Numbers object, the style module and the save() helper. Keys are prefixed "x.".

Evidence rules (paper Sec. 3.2): PUBLISHED and MEASURED scores are used, never PREDICTED; quantized
variants inherit their original's score only where a section says so (upper bound) and the caption
states it. Release date = Hugging Face repository creation date (PUBLISHED hub metadata), which can
post-date the model's announcement.
"""
from __future__ import annotations

import json
import math
from collections import Counter, defaultdict
from datetime import date
from pathlib import Path

import numpy as np

HOST = "cpu_4c_16g"
X64 = "gh_ubuntu_x64_4c"
EDGE_ROLE = "edge"
MIN_FIT_BITS = 3.5
CHANCE = {"hellaswag": 0.25, "arc_challenge": 0.25, "winogrande": 0.5}
# Nominal llama.cpp bits per weight (llama.cpp quantize table), used only when the snapshot has no file size
NOMINAL_BPW = {"BF16": 16, "F16": 16, "Q8_0": 8.5, "Q6_K": 6.56, "Q5_K_M": 5.69, "Q4_K_M": 4.89, "Q4_0": 4.55,
               "IQ4_XS": 4.25, "Q3_K_M": 3.91, "IQ3_M": 3.66, "IQ3_XXS": 3.06, "Q2_K": 3.35, "IQ2_M": 2.7,
               "IQ2_XXS": 2.06, "IQ1_M": 1.75, "IQ1_S": 1.56}
LABEL = {"lmarena_text": "LMArena text", "ifeval": "IFEval", "gpqa_diamond": "GPQA Diamond", "mmmu_val": "MMMU",
         "mathvista": "MathVista", "ocrbench": "OCRBench", "mteb_mean": "MTEB mean",
         "bigcodebench_complete": "BigCodeBench", "librispeech_clean_wer": "LibriSpeech WER",
         "imagenet_top1": "ImageNet top-1", "vbench_total": "VBench", "longbench_v2": "LongBench v2",
         "videomme": "Video-MME", "rerank_ndcg10": "Rerank nDCG@10", "ruler_128k": "RULER 128k",
         "tts_utmos": "UTMOS", "tts_intel_wer": "Intelligibility WER", "speaker_sim": "Speaker similarity",
         "clone_wer": "Clone WER", "ade20k_miou": "ADE20K mIoU", "coco_box_miou": "COCO box-prompt mIoU", "clipscore_parti": "CLIPScore (Parti)"}
UNIT = {"lmarena_text": "Elo", "ocrbench": "pts /1000", "mmmu_val": "pts", "mathvista": "pts", "gpqa_diamond": "pts",
        "ifeval": "pts", "mteb_mean": "pts", "bigcodebench_complete": "pts", "librispeech_clean_wer": "WER pts",
        "imagenet_top1": "pts", "vbench_total": "pts", "videomme": "pts", "longbench_v2": "pts"}
# Values are put on one scale per metric through the record's unit field: fractions x100, percent as is
# (one metric can mix both, e.g. model-card IFEval in percent and leaderboard IFEval as a fraction).
SCALING_METRICS = ["lmarena_text", "mmmu_val", "mathvista", "ocrbench", "gpqa_diamond", "ifeval", "bigcodebench_complete",
                   "mteb_mean", "librispeech_clean_wer", "imagenet_top1", "vbench_total"]
LAG_METRICS = ["lmarena_text", "gpqa_diamond", "bigcodebench_complete", "mmmu_val", "mathvista", "ocrbench",
               "ifeval", "mteb_mean", "vbench_total", "videomme", "longbench_v2"]
LAG_PANELS = ["lmarena_text", "gpqa_diamond", "mmmu_val", "mathvista", "ocrbench", "mteb_mean"]


def esc(s):
    return str(s).replace("_", r"\_").replace("&", r"\&").replace("%", r"\%")


def years(d):
    y, m, dd = (int(x) for x in d[:10].split("-"))
    return (date(y, m, dd) - date(2024, 1, 1)).days / 365.25


def to_date(d):
    y, m, dd = (int(x) for x in d[:10].split("-"))
    return date(y, m, dd)


def ols(X, y):
    """Least squares with classical standard errors. X without intercept; returns (beta, se, r2)."""
    X = np.column_stack([np.ones(len(y)), X])
    beta, *_ = np.linalg.lstsq(X, y, rcond=None)
    res = y - X @ beta
    dof = max(len(y) - X.shape[1], 1)
    s2 = res @ res / dof
    cov = s2 * np.linalg.pinv(X.T @ X)
    r2 = 1 - (res @ res) / max(((y - y.mean()) ** 2).sum(), 1e-12)
    return beta, np.sqrt(np.diag(cov)), r2


def spearman(x, y):
    """Spearman's rho via figures.spearman (no scipy dependency in CI). Returns (rho, None)."""
    from figures import spearman as sp
    return float(sp(list(map(float, x)), list(map(float, y)))), None


def boot_ci(x, stat=np.median, iters=2000, seed=0):
    rng = np.random.default_rng(seed)
    x = np.asarray(x)
    if len(x) < 2:
        return None, None
    v = [stat(rng.choice(x, len(x))) for _ in range(iters)]
    return float(np.percentile(v, 2.5)), float(np.percentile(v, 97.5))


# --------------------------------------------------------------------------- shared tables

def score_rows(atlas):
    """One row per (original model, metric) with a PUBLISHED or MEASURED raw score."""
    rows = []
    for r in atlas["records"]:
        if r.get("quant_method") != "none":
            continue
        for m, s in (r.get("raw_scores") or {}).items():
            if s.get("value") is None or s.get("evidence_level") not in ("MEASURED", "PUBLISHED"):
                continue
            if (s.get("settings") or "").lower().startswith("self-reported"):
                continue  # model-card numbers use other variants of the benchmark (Sec. 6); leaderboard and harness rows only
            rows.append(dict(active=r.get("params_active"), model=r["model_id"], role=r["role"], sub=r["sub_area"], area=r["area"], metric=m,
                             val=float(s["value"]) * (100 if s.get("unit") == "fraction" else 1), hib=s.get("higher_is_better", True),
                             ev=s["evidence_level"], params=r.get("params_total"),
                             rel="" if (s.get("settings") or "").startswith("hand-resolved") else r.get("release_date"),
                             tier=r.get("license_tier"), family=r.get("family")))
    return rows


def per_model(rows, metric):
    """Best value per model for one metric (models with params and release date)."""
    best = {}
    for x in rows:
        if x["metric"] != metric or not x["params"] or not x["rel"]:
            continue
        v = x["val"] if x["hib"] else -x["val"]
        if x["model"] not in best or v > best[x["model"]]["y"]:
            best[x["model"]] = dict(x, y=v)
    return list(best.values())


# --------------------------------------------------------------------------- E1 size vs release date

def quick_equiv(d, size, agg_rows=None):
    """Point estimate of 10^(beta_t/beta_s) for a sensitivity variant, or None."""
    d = [x for x in d if size(x)]
    if len(d) < 12:
        return None
    X = np.column_stack([[math.log10(size(x)) for x in d], [years(x["rel"]) for x in d]])
    b, se, _ = ols(X, np.array([x["y"] for x in d]))
    return 10 ** (b[2] / b[1]) if (b[1] > 4 * se[1] and b[2] > 1.96 * se[2]) else None


def per_model_mean(rows, metric):
    acc = defaultdict(list)
    meta = {}
    for x in rows:
        if x["metric"] != metric or not x["params"] or not x["rel"]:
            continue
        acc[x["model"]].append(x["val"] if x["hib"] else -x["val"])
        meta[x["model"]] = x
    return [dict(meta[m], y=float(np.mean(v))) for m, v in acc.items()]


def scaling(rows, nums):
    out = []
    active = {}
    for x in rows:
        if x.get("active"):
            active[x["model"]] = x["active"]
    for m in SCALING_METRICS:
        d = per_model(rows, m)
        if len(d) < 12:
            continue
        lp = np.array([math.log10(x["params"]) for x in d])
        t = np.array([years(x["rel"]) for x in d])
        y = np.array([x["y"] for x in d])
        b, se, r2 = ols(np.column_stack([lp, t]), y)
        bs, bt, ss, stt = b[1], b[2], se[1], se[2]
        sig_s, sig_t = abs(bs) > 1.96 * ss, abs(bt) > 1.96 * stt
        # one year of release date expressed as a parameter multiple; only where the size slope is well determined
        equiv = 10 ** (bt / bs) if (bs > 0 and bt > 0 and bs > 4 * ss and sig_t) else None
        eq_ci = None
        if equiv:
            # bootstrap over model families (models of one family share data and recipes, so they are not independent)
            rng = np.random.default_rng(0)
            X = np.column_stack([lp, t])
            fam = np.array([(x["family"] or x["model"]).split("/")[0].lower() for x in d])
            groups = [np.where(fam == f)[0] for f in np.unique(fam)]
            bb = []
            for _ in range(1000):
                i = np.concatenate([groups[j] for j in rng.integers(0, len(groups), len(groups))])
                b_, _, _ = ols(X[i], y[i])
                if b_[1] > 0:
                    bb.append(b_[2] / b_[1])
            eq_ci = (10 ** np.percentile(bb, 2.5), 10 ** np.percentile(bb, 97.5))
        sens_active = quick_equiv(d, lambda x: active.get(x["model"]))
        sens_mean = quick_equiv(per_model_mean(rows, m), lambda x: x["params"])
        o = dict(sens_active=sens_active, sens_mean=sens_mean, metric=m, nfam=len({(x["family"] or x["model"]).split("/")[0].lower() for x in d}), n=len(d), bs=bs, ss=ss, bt=bt, st=stt, r2=r2, equiv=equiv, eq_ci=eq_ci, sig_s=sig_s, sig_t=sig_t,
                 span=(min(x["params"] for x in d), max(x["params"] for x in d)),
                 dates=(min(x["rel"] for x in d), max(x["rel"] for x in d)), d=d)
        out.append(o)
        k = f"x.scal.{m.replace('_', '')}"
        nums.set(k + ".n", len(d))
        nums.set(k + ".size", bs, "{:+.1f}")
        nums.set(k + ".year", bt, "{:+.1f}")
        nums.set(k + ".r2", r2, "{:.2f}")
        if sens_active:
            nums.set(k + ".active", sens_active, "{:.0f}" if sens_active >= 10 else "{:.1f}")
        if equiv:
            f = lambda v: "{:.0f}" if v >= 10 else "{:.1f}"
            nums.set(k + ".equiv", equiv, f(equiv))
            nums.set(k + ".equiv.lo", eq_ci[0], f(eq_ci[0]))
            nums.set(k + ".equiv.hi", eq_ci[1], f(eq_ci[1]))
    eq = [o["equiv"] for o in out if o["equiv"]]
    nums.set("x.scal.nmetrics", len(out))
    nums.set("x.scal.nequiv", len(eq))
    if eq:
        nums.set("x.scal.equiv.min", min(eq), "{:.0f}" if min(eq) >= 10 else "{:.1f}")
        nums.set("x.scal.equiv.max", max(eq), "{:.0f}")
    nums.set("x.scal.nsize", sum(o["sig_s"] and o["bs"] > 0 for o in out))
    nums.set("x.scal.nyear", sum(o["sig_t"] and o["bt"] > 0 for o in out))
    nums.set("x.scal.nonly.size", ", ".join(LABEL[o["metric"]] for o in out if o["sig_s"] and o["bs"] > 0 and not (o["sig_t"] and o["bt"] > 0)))
    return out


def scaling_table(out, path):
    L = [r"\begin{tabular}{@{}lrrrrrlrr@{}}", r"\toprule",
         r"Metric (unit) & $n$ & Params & Per decade & Per year & $R^2$ & 1 yr $\approx$ (95\% CI) & Active & Mean \\", r"\midrule"]
    for o in out:
        u = UNIT.get(o["metric"], "pts")
        sign = "" if o["metric"] != "librispeech_clean_wer" else r"$^-$"
        span = f"{o['span'][0] / 1e9:.2g}--{o['span'][1] / 1e9:.0f}B"
        def cell(b, s, sig):
            t = f"{b:+.1f}$\\pm${1.96 * s:.1f}"
            return f"\\textbf{{{t}}}" if sig else t
        fm = lambda v: f"{v:.0f}" if v >= 10 else f"{v:.1f}"
        eq = ("--" if not o["equiv"] else
              f"{fm(o['equiv'])}$\\times$ ({fm(o['eq_ci'][0])}--{fm(o['eq_ci'][1])})" if o["eq_ci"][1] / o["eq_ci"][0] < 1000 else
              f"{fm(o['equiv'])}$\\times$ ($>${fm(o['eq_ci'][0])})")
        sa = f"{fm(o['sens_active'])}$\\times$" if o["sens_active"] else "--"
        sm = f"{fm(o['sens_mean'])}$\\times$" if o["sens_mean"] else "--"
        L.append(f"{LABEL[o['metric']]}{sign} ({u}) & {o['n']} & {span} & {cell(o['bs'], o['ss'], o['sig_s'])} & "
                 f"{cell(o['bt'], o['st'], o['sig_t'])} & {o['r2']:.2f} & {eq} & {sa} & {sm} \\\\")
    L += [r"\bottomrule", r"\end{tabular}"]
    path.write_text("\n".join(L) + "\n")


def draw_scaling(fig, st, out, cmap):
    from matplotlib.colors import Normalize
    pick = [o for o in out if o["metric"] in ("lmarena_text", "mmmu_val", "mathvista", "gpqa_diamond", "mteb_mean", "bigcodebench_complete")]
    axes = fig.subplots(2, 3)
    all_t = [years(x["rel"]) for o in pick for x in o["d"]]
    norm = Normalize(min(all_t), max(all_t))
    for ax, o in zip(axes.flat, pick):
        d = o["d"]
        p = np.array([x["params"] / 1e9 for x in d])
        y = np.array([x["y"] for x in d]) * (1 if o["metric"] != "librispeech_clean_wer" else -1)
        t = np.array([years(x["rel"]) for x in d])
        edge = np.array([x["role"] == EDGE_ROLE for x in d])
        ax.scatter(p[edge], y[edge], c=t[edge], cmap=cmap, norm=norm, s=14, marker="o", edgecolor=st.INK, linewidth=0.3, zorder=3)
        ax.scatter(p[~edge], y[~edge], c=t[~edge], cmap=cmap, norm=norm, s=16, marker="s", edgecolor=st.BLUE, linewidth=0.6, zorder=3)
        ax.set_xscale("log")
        ax.axvline(9.8, color=st.GREY, linewidth=0.8, linestyle=(0, (4, 2)), zorder=1)
        ax.set_ylabel(UNIT.get(o["metric"], "pts"), fontsize=9)
        fm = lambda v: f"{v:.0f}" if v >= 10 else f"{v:.1f}"
        eq = ("release year adds nothing" if not o["equiv"] else
              f"1 yr ~ {fm(o['equiv'])}x params ({fm(o['eq_ci'][0])}-{fm(o['eq_ci'][1])}x)")
        ax.set_title(LABEL[o["metric"]], fontsize=9, loc="center")
        ax.text(0.97, 0.04, eq, transform=ax.transAxes, fontsize=7, ha="right", va="bottom", color=st.INK,
                bbox=dict(facecolor="white", edgecolor="none", pad=0.4, alpha=0.85), zorder=5)
    for ax in axes[-1]:
        ax.set_xlabel("Parameters (B, log scale)")
    sm = __import__("matplotlib.cm", fromlist=["ScalarMappable"]).ScalarMappable(norm=norm, cmap=cmap)
    cb = fig.colorbar(sm, ax=axes, shrink=0.6, pad=0.01)
    ticks = [y for y in range(-2, 4) if norm.vmin <= y <= norm.vmax]
    cb.set_ticks(ticks)
    cb.set_ticklabels([str(2024 + y) for y in ticks])
    cb.set_label("Release (hub creation date)", fontsize=9)
    return list(axes.flat)


# --------------------------------------------------------------------------- E2 edge lag

def kaplan_meier(times, events):
    """Product-limit estimate. times in months; events 1 = matched, 0 = censored. Returns step function [(t, S)]."""
    pts = sorted(zip(times, events), key=lambda z: (z[0], -z[1]))
    n, S, out = len(pts), 1.0, [(0.0, 1.0)]
    i = 0
    while i < len(pts):
        t = pts[i][0]
        d = sum(1 for z in pts if z[0] == t and z[1] == 1)
        c = sum(1 for z in pts if z[0] == t)
        if d:
            S *= 1 - d / n
            out.append((t, S))
        n -= c
        i += c
    return out


def km_median(curve):
    for t, S in curve:
        if S <= 0.5:
            return t
    return None


def km_at(curve, t0):
    """Share matched within t0 months: 1 - S(t0)."""
    S = 1.0
    for t, s_ in curve:
        if t <= t0:
            S = s_
    return 1 - S


def at_risk(steps, t0):
    """Steps still under observation just before t0 (event or censoring time >= t0)."""
    return sum(1 for _, t, _ in steps if t >= t0)


MIN_AT_RISK = 3  # below this a Kaplan-Meier median is reported as not well determined


def lag_steps(d, is_small):
    """Frontier steps set by a non-small model: (step, months to first small match or to the metric's data end, matched?).
    Unmatched steps are censored at the metric's own data end (last release date with a score), not the snapshot date."""
    small = [x for x in d if is_small(x)]
    end = max(to_date(x["rel"]) for x in d)
    best, out, by_small = -1e18, [], 0
    for x in d:
        if x["y"] > best:
            best = x["y"]
            if is_small(x):
                by_small += 1
                continue
            hit = [e for e in small if e["y"] >= x["y"]]
            if hit:
                t = max((to_date(min(hit, key=lambda e: e["rel"])["rel"]) - to_date(x["rel"])).days / 30.44, 0.0)
                out.append((x, t, 1))
            else:
                out.append((x, max((end - to_date(x["rel"])).days / 30.44, 0.0), 0))
    return out, by_small, end


def edge_lag(rows, nums):
    res = {}
    for m in LAG_METRICS:
        d = sorted(per_model(rows, m), key=lambda x: x["rel"])
        if len(d) < 6:
            continue
        edge = [x for x in d if x["role"] == EDGE_ROLE]
        st_, by_edge, end = lag_steps(d, lambda x: x["role"] == EDGE_ROLE)
        km = kaplan_meier([t for _, t, e in st_], [e for _, t, e in st_]) if st_ else [(0, 1.0)]
        s4, _, _ = lag_steps(d, lambda x: x["params"] <= 4e9)
        km4 = kaplan_meier([t for _, t, e in s4], [e for _, t, e in s4]) if s4 else [(0, 1.0)]
        matched = [t for _, t, e in st_ if e]
        unmatched = [x for x, t, e in st_ if not e]
        res[m] = dict(d=d, edge=edge, st=st_, by_edge=by_edge, end=end, km=km, km4=km4, n4=len(s4),
                      u4=sum(1 for _, _, e in s4 if not e), matched=matched, unmatched=unmatched)
        k = f"x.lag.{m.replace('_', '')}"
        nums.set(k + ".steps", len(st_) + by_edge)
        nums.set(k + ".nlarge", len(st_))
        nums.set(k + ".byedge", by_edge)
        nums.set(k + ".matched", len(matched))
        nums.set(k + ".unmatched", len(unmatched))
        nums.set(k + ".end", end.isoformat()[:7])
        if st_:
            med = km_median(km)
            nums.set(k + ".median", med if med is not None else "not reached", "{:.0f}")
            if med is not None:
                nums.set(k + ".atrisk", at_risk(st_, med))
            nums.set(k + ".w6", 100 * km_at(km, 6), "{:.0f}")
            nums.set(k + ".w12", 100 * km_at(km, 12), "{:.0f}")
        if unmatched:
            nums.set(k + ".oldest", min(x["rel"] for x in unmatched)[:7])
    return res


def lag_table(res, path):
    L = [r"\begin{tabular}{@{}llrrrrrrl@{}}", r"\toprule",
         r"Metric & Data end & Steps & By edge & By larger & Matched & KM median (at risk) & $\leq$6 / $\leq$12 mo & $\leq$4B: KM median \\",
         r"\midrule"]
    fmt = lambda v: "n.r." if v is None else f"{v:.0f}"
    for m, r in res.items():
        nl = len(r["st"])
        med = km_median(r["km"]) if nl else None
        w = f"{100 * km_at(r['km'], 6):.0f}\\% / {100 * km_at(r['km'], 12):.0f}\\%" if nl else "--"
        m4 = fmt(km_median(r["km4"])) if r["n4"] else "--"
        if not nl:
            mc = "--"
        elif med is None:
            mc = "n.r."
        else:
            ar = at_risk(r["st"], med)
            mc = f"{med:.0f} ({ar})" + (r"$^\ast$" if ar < MIN_AT_RISK else "")
        L.append(f"{LABEL.get(m, esc(m))} & {r['end'].isoformat()[:7]} & {nl + r['by_edge']} & {r['by_edge']} & {nl} & "
                 f"{len(r['matched'])} & {mc} & {w} & {m4} ({r['u4']} open) \\\\")
    L += [r"\bottomrule", r"\end{tabular}"]
    path.write_text("\n".join(L) + "\n")


def draw_lag(axes, st, res):
    import matplotlib.dates as mdates
    for ax, m in zip(axes, LAG_PANELS):
        r = res.get(m)
        if not r:
            ax.set_visible(False)
            continue
        sign = 1
        for group, color, ls, lab in ((r["d"], st.BLUE, "-", "Best open model, any size"),
                                      (r["edge"], st.RED, "--", "Best edge model (fits 16 GB)")):
            xs, ys, best = [], [], -1e18
            for x in group:
                if x["y"] > best:
                    best = x["y"]
                    xs.append(to_date(x["rel"]))
                    ys.append(best * sign)
            if xs:
                xs.append(r["end"])
                ys.append(ys[-1])
                ax.step(xs, ys, where="post", color=color, linestyle=ls, linewidth=1.4, label=lab)
        e = [x for x in r["d"] if x["role"] == EDGE_ROLE]
        g = [x for x in r["d"] if x["role"] != EDGE_ROLE]
        ax.scatter([to_date(x["rel"]) for x in g], [x["y"] for x in g], s=6, marker="s", facecolor="none",
                   edgecolor=st.BLUE_LIGHT, linewidth=0.5, zorder=1)
        ax.scatter([to_date(x["rel"]) for x in e], [x["y"] for x in e], s=6, marker="o", facecolor="none",
                   edgecolor=st.RED_LIGHT, linewidth=0.5, zorder=1)
        med = km_median(r["km"]) if r["st"] else None
        txt = ("all steps set by edge models" if not r["st"] else
               (f"KM median {med:.0f} mo" if med is not None else "KM median n.r.") +
               f"; {len(r['matched'])}/{len(r['st'])} matched")
        ax.set_xlabel(txt, fontsize=7.5, labelpad=2)
        ax.set_title(LABEL[m], fontsize=9)
        ax.set_ylabel(UNIT.get(m, "pts"), fontsize=9)
        span = (r["end"] - to_date(r["d"][0]["rel"])).days / 365.25
        ax.xaxis.set_major_locator(mdates.YearLocator(2 if span > 3.5 else 1))
        ax.xaxis.set_major_formatter(mdates.DateFormatter("%Y"))
        ax.tick_params(axis="x", labelsize=8)
    return axes


# --------------------------------------------------------------------------- E3 fixed memory budget (MEASURED)

def load_retention(root):
    import csv
    p = root / "curated" / "quant_retention_measured.csv"
    return list(csv.DictReader(p.open())) if p.exists() else []


ORG_LABEL = {"Qwen": "Qwen", "google": "Gemma 3", "meta-llama": "Llama", "microsoft": "Phi-4-mini",
             "mistralai": "Mistral", "HuggingFaceTB": "SmolLM2"}


ROOT_DIR = Path(__file__).resolve().parent.parent


def memory_points(ret, atlas):
    """Chance-adjusted accuracy (mean of 3 tasks, same items for every model) vs. file size."""
    disk = {(r["variant_repo_id"], r.get("variant_file")): r.get("disk_gb") for r in atlas["records"]}
    # exact byte sizes of the same files, recorded by the speed runs (MEASURED on the runner)
    import csv
    import glob
    bench = {}
    for f in glob.glob(str(ROOT_DIR / "bench" / "results" / "*.csv")):
        for r in csv.DictReader(open(f)):
            try:
                if r.get("variant_file") and r.get("file_size_bytes"):
                    bench[(r["variant_repo"], r["variant_file"])] = int(float(r["file_size_bytes"])) / 1e9
            except ValueError:
                pass
    # same model, same llama.cpp quant type, another uploader (hub metadata): a close proxy for the size
    same_q = {}
    for r in atlas["records"]:
        if r.get("disk_gb") and r.get("quant_type"):
            same_q.setdefault((r["model_id"], r["quant_type"].upper()), r["disk_gb"])
    from figures import model_params  # noqa: F401 (also used below)
    par = {}
    for r in atlas["records"]:
        p = model_params(r)
        if p:
            par.setdefault(r["model_id"], p)
    acc = defaultdict(dict)
    meta = {}
    for x in ret:
        if x["task"] == "mean" or not x.get("acc_quant"):
            continue
        pa, c, nt = float(x["acc_quant"]), CHANCE[x["task"]], int(x["n_tasks"])
        a = (pa - c) / (1 - c)
        key = (x["model_id"], x["quant_type"])
        acc[key][x["task"]] = (a, math.sqrt(pa * (1 - pa) / nt) / (1 - c))
        meta[key] = x
    pts = []
    for key, tasks in acc.items():
        if len(tasks) != 3:
            continue
        x = meta[key]
        m, q = key
        g = disk.get((x["variant_repo_id"], x.get("variant_file") or None)) or bench.get((x["variant_repo_id"], x.get("variant_file")))
        p = par.get(m) or model_params({"model_id": m})
        src = "file"
        if not g and not q.upper().startswith("UD-") and same_q.get((m, q.upper())):
            g, src = same_q[(m, q.upper())], "sibling"
        if not g:
            if not p or q not in NOMINAL_BPW:
                continue
            g = p * NOMINAL_BPW[q] / 8 / 1e9
            src = "nominal"
        pts.append(dict(model=m, quant=q, acc=100 * float(np.mean([v[0] for v in tasks.values()])),
                        se=100 * math.sqrt(sum(v[1] ** 2 for v in tasks.values())) / 3, gb=float(g), params=p,
                        bpw=NOMINAL_BPW.get(q), src=src, family=m.split("/")[0]))
    # Pareto front: no other point with smaller-or-equal size and higher accuracy
    pts.sort(key=lambda z: (z["gb"], -z["acc"]))
    best = -1e9
    for z in pts:
        z["pareto"] = z["acc"] > best
        best = max(best, z["acc"])
    return pts


def family_key(m):
    """Qwen/Qwen3-4B -> Qwen/Qwen3; google/gemma-3-1b-it -> google/gemma-3; Llama-3.2-1B and 3B share a generation,
    Llama-3.1-8B does not."""
    import re
    org, name = m.split("/")
    name = re.sub(r"-(\d+(\.\d+)?)[bB](-.*)?$", "", name)
    return org + "/" + name


MIN_PAIR_BITS = 2.5  # below this the larger sibling's file is a 1-2 bit file


def memory_budget(pts, nums):
    if not pts:
        return
    P = [z for z in pts if z["pareto"]]
    nums.set("x.mem.npoints", len(pts))
    nums.set("x.mem.nmodels", len({z["model"] for z in pts}))
    nums.set("x.mem.npareto", len(P))
    nums.set("x.mem.pareto.lowbits", sum(1 for z in P if (z["bpw"] or 16) < 6))
    nums.set("x.mem.pareto.16bit", sum(1 for z in P if (z["bpw"] or 0) >= 16))
    nums.set("x.mem.nominal", sum(1 for z in pts if z["src"] == "nominal"))
    nums.set("x.mem.sibling", sum(1 for z in pts if z["src"] == "sibling"))
    nums.set("x.mem.exact", sum(1 for z in pts if z["src"] == "file"))
    # within-family: at matched memory, larger sibling at low bits vs smaller sibling at 8/16 bits
    wins, ties, losses, pairs = 0, 0, 0, []
    by_model = defaultdict(list)
    for z in pts:
        by_model[z["model"]].append(z)
    fams = defaultdict(list)
    for m in by_model:
        fams[family_key(m)].append(m)
    for fam, ms in fams.items():
        if len(ms) < 2:
            continue
        for small in ms:
            for big in ms:
                if by_model[big][0]["params"] <= by_model[small][0]["params"]:
                    continue
                hi = [z for z in by_model[small] if (z["bpw"] or 16) >= 8]
                for h in hi:
                    # the larger sibling's best file no bigger than the smaller sibling's 8/16-bit file
                    cand = [z for z in by_model[big] if z["gb"] <= h["gb"] * 1.05]
                    if not cand:
                        continue
                    c = max(cand, key=lambda z: z["acc"])
                    diff = c["acc"] - h["acc"]
                    # binomial SE per file (items treated as independent between files: conservative, the items are shared)
                    thr = 1.96 * math.sqrt(c["se"] ** 2 + h["se"] ** 2)
                    pairs.append((fam, small, h["quant"], big, c["quant"], h["gb"], c["gb"], diff, thr, h["src"], c["src"]))
                    if diff > thr:
                        wins += 1
                    elif diff < -thr:
                        losses += 1
                    else:
                        ties += 1
    nums.set("x.mem.pairs", len(pairs))
    nums.set("x.mem.wins", wins)
    nums.set("x.mem.ties", ties)
    nums.set("x.mem.losses", losses)
    if pairs:
        nums.set("x.mem.gain.median", float(np.median([p[7] for p in pairs])), "{:+.1f}")
        nums.set("x.mem.thr.median", float(np.median([p[8] for p in pairs])), "{:.1f}")
        wb = [NOMINAL_BPW.get(p[4], 16) for p in pairs if p[7] > p[8]]
        if wb:
            nums.set("x.mem.win.bits.min", min(wb), "{:.1f}")
            nums.set("x.mem.win.bits.max", max(wb), "{:.1f}")
        nums.set("x.mem.pairs.models", len({p[1] for p in pairs} | {p[3] for p in pairs}))
        nums.set("x.mem.pairs.qwen3", sum(1 for p in pairs if "Qwen3" in p[1]))
        nums.set("x.mem.pairs.nominal", sum(1 for p in pairs if "nominal" in (p[9], p[10])))
        nums.set("x.mem.pairs.sibling", sum(1 for p in pairs if "sibling" in (p[9], p[10]) and "nominal" not in (p[9], p[10])))
        for tag, sel in (("ge", lambda p: NOMINAL_BPW.get(p[4], 16) >= MIN_PAIR_BITS),
                         ("lt", lambda p: NOMINAL_BPW.get(p[4], 16) < MIN_PAIR_BITS)):
            ps = [p for p in pairs if sel(p)]
            nums.set(f"x.mem.{tag}.pairs", len(ps))
            nums.set(f"x.mem.{tag}.wins", sum(1 for p in ps if p[7] > p[8]))
            nums.set(f"x.mem.{tag}.ties", sum(1 for p in ps if abs(p[7]) <= p[8]))
            nums.set(f"x.mem.{tag}.losses", sum(1 for p in ps if p[7] < -p[8]))
            pe = [p for p in ps if p[9] == "file" and p[10] == "file"]
            nums.set(f"x.mem.{tag}.exact.pairs", len(pe))
            nums.set(f"x.mem.{tag}.exact.wins", sum(1 for p in pe if p[7] > p[8]))
        nums.set("x.mem.minbits", MIN_PAIR_BITS, "{:.1f}")
        ex = [p for p in pairs if p[9] == "file" and p[10] == "file"]
        nums.set("x.mem.exact.pairs", len(ex))
        nums.set("x.mem.exact.wins", sum(1 for p in ex if p[7] > p[8]))
        nums.set("x.mem.exact.losses", sum(1 for p in ex if p[7] < -p[8]))
        nums.set("x.mem.exact.ties", sum(1 for p in ex if abs(p[7]) <= p[8]))
    return pairs


def draw_memory(axes, st, pts, pairs):
    fams = sorted({z["family"] for z in pts})
    fam_color = dict(zip(fams, st.palette()))
    fam_marker = dict(zip(fams, ["o", "s", "^", "D", "v", "P", "X"]))
    ax = axes[0]
    by = defaultdict(list)
    for z in pts:
        by[z["model"]].append(z)
    for m, zs in by.items():
        zs.sort(key=lambda z: z["gb"])
        f = zs[0]["family"]
        ax.plot([z["gb"] for z in zs], [z["acc"] for z in zs], color=fam_color[f], linewidth=0.7, alpha=0.7)
        ax.scatter([z["gb"] for z in zs], [z["acc"] for z in zs], color=fam_color[f], marker=fam_marker[f], s=9, zorder=3,
                   linewidth=0)
    P = sorted([z for z in pts if z["pareto"]], key=lambda z: z["gb"])
    ax.step([z["gb"] for z in P], [z["acc"] for z in P], where="post", color=st.INK, linewidth=1.0, linestyle="--",
            label="Pareto front")
    ax.set_xscale("log")
    ax.set_xlabel("File size (GB, log scale)")
    ax.set_ylabel("Chance-adj. accuracy (%)")
    for f in fams:
        ax.scatter([], [], color=fam_color[f], marker=fam_marker[f], s=12, label=ORG_LABEL.get(f, f))
    # B: bits of Pareto files
    ax = axes[1]
    bits = [z["bpw"] or 16 for z in pts]
    pb = [z["bpw"] or 16 for z in P]
    bins = [1.5, 2.5, 3.5, 4.5, 5.5, 7, 9, 17]
    lab = ["<2.5", "<3.5", "<4.5", "<5.5", "<7", "~8", "16"]
    allc = np.histogram(bits, bins)[0]
    parc = np.histogram(pb, bins)[0]
    lab = ["1.5-2.5", "2.5-3.5", "3.5-4.5", "4.5-5.5", "5.5-7", "7-9", "16"]
    xx = np.arange(len(lab))
    ax.barh(xx, allc, color=st.GRAY_LIGHT, label="all files", height=0.7)
    ax.barh(xx, parc, color=st.RED, label="files on the front", height=0.7)
    ax.set_yticks(xx, lab, fontsize=8)
    ax.invert_yaxis()
    ax.set_ylabel("Bits per weight")
    ax.set_xlabel("Files")
    # C: within-family pairs
    ax = axes[2]
    if pairs:
        diffs = sorted(pairs, key=lambda p: p[7])
        ax.barh(range(len(diffs)), [p[7] for p in diffs], xerr=[p[8] for p in diffs], error_kw=dict(elinewidth=0.7, capsize=1.5),
                color=[st.RED if p[7] > p[8] else (st.BLUE if p[7] < -p[8] else st.GRAY) for p in diffs], height=0.7)
        ax.set_yticks(range(len(diffs)), [f"{p[3].split('/')[1].replace('-Instruct', '').replace('-it', '')} {p[4]} vs {p[1].split('/')[1].replace('-Instruct', '').replace('-it', '')} {p[2]}"
                                          for p in diffs], fontsize=8)
        ax.axvline(0, color=st.GREY, linewidth=0.8)
        ax.set_xlabel("Larger sibling minus smaller (pts)")
    return axes


# --------------------------------------------------------------------------- E4 retention predictors

def retention_predictors(ret, nums):
    rows = [x for x in ret if x["task"] == "mean" and x.get("retained_adj_pct") and x.get("kld_mean")
            and x["quant_type"] != x.get("reference_quant")]
    if len(rows) < 10:
        return None
    y = np.array([float(x["retained_adj_pct"]) for x in rows])
    out = {}
    for c in ("kld_mean", "kld_p99", "same_top_p_pct", "ppl_ratio"):
        v = np.array([float(x[c]) for x in rows])
        rho, p = spearman(v, y)
        out[c] = rho
        nums.set(f"x.pred.{c.replace('_', '')}.rho", rho, "{:+.2f}")
    nums.set("x.pred.n", len(rows))
    nums.set("x.pred.nmodels", len({x["model_id"] for x in rows}))
    # noise floor: per-task CI width of retained_adj at >= 6 bits
    tasks = defaultdict(list)
    for x in ret:
        if x["task"] in CHANCE and x.get("ci95_lo") and x.get("ci95_hi") and x["quant_type"] != x.get("reference_quant"):
            tasks[x["task"]].append(float(x["ci95_hi"]) - float(x["ci95_lo"]))
    for t, w in tasks.items():
        nums.set(f"x.pred.ciw.{t.replace('_', '')}", float(np.median(w)), "{:.0f}")
    # files with KLD <= 0.01 that still read below 95%
    lo = [x for x in rows if float(x["kld_mean"]) <= 0.01]
    nums.set("x.pred.lowkld.n", len(lo))
    nums.set("x.pred.lowkld.below95", sum(1 for x in lo if float(x["retained_adj_pct"]) < 95))
    # bits explain how much? log KLD vs bits per weight
    return rows


def draw_predictors(axes, st, rows, ret):
    if not rows:
        return
    y = np.array([float(x["retained_adj_pct"]) for x in rows])
    ref8 = np.array([x.get("reference_quant") == "Q8_0" for x in rows])
    for ax, c, lab, log in ((axes[0], "kld_mean", "Mean KL divergence (log scale)", True),
                            (axes[1], "same_top_p_pct", "Same top token (%)", False)):
        v = np.array([float(x[c]) for x in rows])
        ax.scatter(v[~ref8], y[~ref8], s=10, color=st.RED, marker="o", linewidth=0, label="vs. BF16/F16")
        ax.scatter(v[ref8], y[ref8], s=12, facecolor="none", edgecolor=st.BLUE, marker="s", linewidth=0.7, label="vs. Q8_0")
        if log:
            ax.set_xscale("log")
        ax.axhline(95, color=st.GREY, linewidth=0.8, linestyle=(0, (4, 2)))
        ax.set_xlabel(lab)
        ax.set_ylabel("Accuracy retained (%)")
        ax.set_ylim(-10, 115)
        rho, _ = spearman(v, y)
        ax.text(0.03, 0.45, f"Spearman\nrho = {rho:+.2f}", transform=ax.transAxes, fontsize=8, ha="left")
    axes[0].legend(fontsize=7, frameon=False, loc="lower left", handletextpad=0.2)
    ax = axes[2]
    tasks = [t for t in ("hellaswag", "winogrande", "arc_challenge")]
    data = []
    for t in tasks:
        w = [float(x["ci95_hi"]) - float(x["ci95_lo"]) for x in ret if x["task"] == t and x.get("ci95_lo")
             and x["quant_type"] != x.get("reference_quant")]
        data.append(w)
    bp = ax.boxplot(data, widths=0.5, patch_artist=True, showfliers=False)
    for b in bp["boxes"]:
        b.set_facecolor(st.GRAY_BG)
        b.set_edgecolor(st.INK)
    for med in bp["medians"]:
        med.set_color(st.RED)
    n = {"hellaswag": 1000, "winogrande": 1267, "arc_challenge": 210}
    ax.set_xticks([1, 2, 3], [f"HS\n{n['hellaswag']:,}", f"WG\n{n['winogrande']:,}", f"ARC\n{n['arc_challenge']}"], fontsize=8)
    ax.set_xlabel("Task, items")
    ax.set_ylabel("Retention CI width (pts)")


# --------------------------------------------------------------------------- E5 license

def license_analysis(atlas, rows, nums):
    orig = {}
    for r in atlas["records"]:
        if r.get("quant_method") == "none" and r["model_id"] not in orig:
            orig[r["model_id"]] = r
    by_year = defaultdict(Counter)
    for r in orig.values():
        if r.get("release_date"):
            by_year[int(r["release_date"][:4])][r.get("license_tier") or "E"] += 1
    # variant drift: quantized repackages whose tier differs from the original's
    diff = tot = 0
    for r in atlas["records"]:
        if r.get("quant_method") == "none" or r["variant_repo_id"] == r["model_id"]:
            continue
        o = orig.get(r["model_id"])
        if not o:
            continue
        tot += 1
        diff += (r.get("license_tier") != o.get("license_tier"))
    nums.set("x.lic.variants", tot, "{:,}")
    nums.set("x.lic.drift.n", diff)
    nums.set("x.lic.drift.pct", 100 * diff / max(tot, 1), "{:.1f}")
    ys = sorted(y for y in by_year if y >= 2022)
    for y in ys:
        c = by_year[y]
        n = sum(c.values())
        nums.set(f"x.lic.y{y}.ab", 100 * (c["A"] + c["B"]) / n, "{:.0f}")
        nums.set(f"x.lic.y{y}.n", n, "{:,}")
    # matched-size, matched-date effect of a commercially usable license, per metric (z-scored)
    def effects(contrast):
        out = []
        for m in ["ifeval", "lmarena_text", "bigcodebench_complete", "mmmu_val", "mathvista", "ocrbench", "mteb_mean", "imagenet_top1"]:
            d = per_model(rows, m)
            if contrast == "D":   # commercially usable (A/B) against explicitly non-commercial (D); C and E left out
                d = [x for x in d if x["tier"] in ("A", "B", "D")]
            if len(d) < 30:
                continue
            com = np.array([x["tier"] in ("A", "B") for x in d], dtype=float)
            if com.sum() < 5 or (1 - com).sum() < 5:
                continue
            y = np.array([x["y"] for x in d])
            y = (y - y.mean()) / y.std()
            X = np.column_stack([[math.log10(x["params"]) for x in d], [years(x["rel"]) for x in d], com])
            b, se, _ = ols(X, y)
            out.append(dict(metric=m, n=len(d), ncom=int(com.sum()), b=b[3], lo=b[3] - 1.96 * se[3], hi=b[3] + 1.96 * se[3]))
        return out

    eff, effd = effects("other"), effects("D")
    for key, E in (("x.lic.eff", eff), ("x.lic.effd", effd)):
        nums.set(key + ".n", len(E))
        nums.set(key + ".neg", sum(1 for e in E if e["hi"] < 0))
        nums.set(key + ".pos", sum(1 for e in E if e["lo"] > 0))
        nums.set(key + ".null", sum(1 for e in E if e["lo"] <= 0 <= e["hi"]))
        if E:
            nums.set(key + ".min", min(e["b"] for e in E), "{:+.2f}")
            nums.set(key + ".max", max(e["b"] for e in E), "{:+.2f}")
            # largest penalty still compatible with the data: the most negative lower bound
            nums.set(key + ".bound", -min(e["lo"] for e in E), "{:.2f}")
    return by_year, eff, effd


def draw_license(axes, st, by_year, eff, atlas, effd=()):
    ax = axes[0]
    ys = sorted(y for y in by_year if 2022 <= y <= 2026)
    bottom = np.zeros(len(ys))
    for t in ["A", "B", "C", "D", "E"]:
        v = np.array([by_year[y][t] / max(sum(by_year[y].values()), 1) * 100 for y in ys])
        ax.bar([str(y) for y in ys], v, bottom=bottom, color=st.TIER_COLOR[t], hatch=st.TIER_HATCH[t],
               edgecolor="white", linewidth=0.4, label=st.TIER_LABEL[t])
        bottom += v
    ax.set_ylabel("Share of models (%)")
    ax.set_xlabel("Release year")
    ax.set_xticks(range(len(ys)), [f"'{str(y)[2:]}" for y in ys], fontsize=8)
    # B: tier by size band (edge vs reference)
    ax = axes[1]
    bands = ["<1B", "1-4B", "4-10B", ">10B"]
    cnt = {b: Counter() for b in bands}
    seen = set()
    for r in atlas["records"]:
        if r.get("quant_method") != "none" or r["model_id"] in seen or not r.get("params_total"):
            continue
        seen.add(r["model_id"])
        p = r["params_total"] / 1e9
        b = "<1B" if p < 1 else "1-4B" if p < 4 else "4-10B" if p < 10 else ">10B"
        cnt[b][r.get("license_tier") or "E"] += 1
    left = np.zeros(len(bands))
    for t in ["A", "B", "C", "D", "E"]:
        v = np.array([cnt[b][t] / max(sum(cnt[b].values()), 1) * 100 for b in bands])
        ax.barh(bands, v, left=left, color=st.TIER_COLOR[t], hatch=st.TIER_HATCH[t], edgecolor="white", linewidth=0.4)
        left += v
    ax.invert_yaxis()
    ax.set_xlabel("Share of models (%)")
    ax.set_ylabel("Parameters")
    # C: effect of commercial license
    ax = axes[2]
    e = sorted(eff, key=lambda x: x["b"])
    pos = {x["metric"]: i for i, x in enumerate(e)}
    ax.errorbar([x["b"] for x in e], [i - 0.15 for i in range(len(e))], xerr=[[x["b"] - x["lo"] for x in e], [x["hi"] - x["b"] for x in e]],
                fmt="o", color=st.RED, ecolor=st.RED, elinewidth=0.8, capsize=2, markersize=4, label="vs. all other")
    dd = [x for x in effd if x["metric"] in pos]
    if dd:
        ax.errorbar([x["b"] for x in dd], [pos[x["metric"]] + 0.15 for x in dd],
                    xerr=[[x["b"] - x["lo"] for x in dd], [x["hi"] - x["b"] for x in dd]],
                    fmt="s", mfc="none", color=st.BLUE, ecolor=st.BLUE, elinewidth=0.8, capsize=2, markersize=4,
                    label="vs. non-comm. (D)")
        ax.legend(fontsize=7, frameon=False, loc="lower left", bbox_to_anchor=(0.0, 1.0), ncol=2, handletextpad=0.2,
                  borderaxespad=0.0, columnspacing=0.8)
    ax.set_yticks(range(len(e)), [f"{LABEL.get(x['metric'], x['metric'])} ({x['ncom']}/{x['n']})" for x in e], fontsize=8)
    ax.axvline(0, color=st.GREY, linewidth=0.8, linestyle=(0, (4, 2)))
    ax.set_xlabel("Commercial minus other (s.d.)")
    h, l = axes[0].get_legend_handles_labels()
    return h, l


# --------------------------------------------------------------------------- E6 speed-constrained choice

TEXT_SPEED = (1, 2, 5, 10, 20, 40)


def speed_choice(atlas, rows, nums):
    """Best IFEval / LMArena original score among models with a >=3.5-bit file that runs at >= v tok/s,
    MEASURED on the 4-core x64 runner. The file inherits its original's score (upper bound, as Table 3)."""
    fast = defaultdict(float)
    for r in atlas["records"]:
        if (r.get("bits_per_weight") or 16) < MIN_FIT_BITS:
            continue
        s = (r.get("speed") or {}).get(HOST)
        if s and s.get("evidence_level") == "MEASURED" and s.get("metric") == "gen_tok_s" and s.get("machine_id") == X64:
            fast[r["model_id"]] = max(fast[r["model_id"]], float(s["value"]))
    out = {}
    for m in ("ifeval", "lmarena_text", "bigcodebench_complete"):
        d = [x for x in per_model(rows, m) if x["model"] in fast]
        if not d:
            continue
        best_all = max(x["y"] for x in per_model(rows, m))
        curve = []
        for v in TEXT_SPEED:
            c = [x for x in d if fast[x["model"]] >= v]
            curve.append((v, max((x["y"] for x in c), default=None), len(c)))
        out[m] = dict(d=d, curve=curve, best_all=best_all, fast=fast)
        k = f"x.speed.{m.replace('_', '')}"
        nums.set(k + ".n", len(d))
        for v, b, n in curve:
            if b is not None:
                nums.set(f"{k}.at{v}", b, "{:.0f}")
                nums.set(f"{k}.at{v}.n", n)
    nums.set("x.speed.nfast", len(fast))
    nums.set("x.speed.n10", sum(1 for v in fast.values() if v >= 10))
    return out


def other_speed(atlas, nums):
    """Share of scored edge originals in non-text areas whose MEASURED host-tier throughput meets a usability bar."""
    bars = {"rtfx": ("speech.asr", 1.0, ">="), "texts_s": ("retrieval.embeddings", 10.0, ">="),
            "s_per_image": ("imagegen.t2i", 60.0, "<="), "pairs_s": ("retrieval.reranking", 10.0, ">="),
            "images_s": ("vision.classification_detection", 1.0, ">=")}
    out = {}
    best = defaultdict(dict)
    for r in atlas["records"]:
        s = (r.get("speed") or {}).get(HOST)
        if not s or s.get("evidence_level") != "MEASURED" or s.get("metric") not in bars:
            continue
        sub, bar, op = bars[s["metric"]]
        if r["sub_area"] != sub:
            continue
        v = float(s["value"])
        prev = best[s["metric"]].get(r["model_id"])
        better = (prev is None) or (v > prev if op == ">=" else v < prev)
        if better:
            best[s["metric"]][r["model_id"]] = v
    for met, (sub, bar, op) in bars.items():
        vals = list(best[met].values())
        if not vals:
            continue
        ok = sum(1 for v in vals if (v >= bar if op == ">=" else v <= bar))
        out[met] = (sub, bar, op, len(vals), ok, vals)
        nums.set(f"x.speed.{met.replace('_', '')}.n", len(vals))
        nums.set(f"x.speed.{met.replace('_', '')}.ok", ok)
        nums.set(f"x.speed.{met.replace('_', '')}.pct", 100 * ok / len(vals), "{:.0f}")
    return out


def draw_speed(axes, st, sc, other):
    ax = axes[0]
    for m, color, ls, mk in (("ifeval", st.RED, "-", "o"), ("bigcodebench_complete", st.BLUE, "--", "s")):
        if m not in sc:
            continue
        c = sc[m]["curve"]
        ax.plot([v for v, b, n in c if b is not None], [100 * b / sc[m]["best_all"] for v, b, n in c if b is not None],
                color=color, linestyle=ls, marker=mk, markersize=4, label=LABEL[m])
    ax.set_xscale("log")
    ax.set_xticks(TEXT_SPEED, [str(v) for v in TEXT_SPEED])
    ax.set_xlabel("Min. decode speed (tok/s)")
    ax.set_ylabel("% of open best")
    ax.legend(fontsize=7, frameon=False, loc="lower left")
    ax = axes[1]
    if "ifeval" in sc:
        d = sc["ifeval"]["d"]
        f = sc["ifeval"]["fast"]
        x = np.array([f[z["model"]] for z in d])
        y = np.array([z["y"] for z in d])
        p = np.array([z["params"] / 1e9 for z in d])
        ax.scatter(x, y, s=8 + 4 * p, color=st.RED, alpha=0.55, linewidth=0)
        order = np.argsort(-x)
        bx, by, best = [], [], -1
        for i in order:
            if y[i] > best:
                best = y[i]
                bx.append(x[i])
                by.append(y[i])
        ax.step(bx, by, where="pre", color=st.INK, linestyle="--", linewidth=0.9)
        ax.set_xscale("log")
        ax.set_xlabel("Decode speed (tok/s)")
        ax.set_ylabel("IFEval (pts)")
    ax = axes[2]
    names = {"rtfx": "ASR: real time", "texts_s": "Embed: 10 texts/s", "pairs_s": "Rerank: 10 pairs/s",
             "s_per_image": "T2I: 1 image/min", "images_s": "Classif.: 1 image/s"}
    items = [(names[k], v[4] / v[3] * 100, v[3]) for k, v in other.items()]
    items.sort(key=lambda z: z[1])
    ax.barh(range(len(items)), [z[1] for z in items], color=st.RED, height=0.6)
    ax.set_yticks(range(len(items)), [f"{z[0]} (n={z[2]})" for z in items], fontsize=8)
    ax.set_xlim(0, 100)
    ax.set_xlabel("Models meeting the bar (%)")


# --------------------------------------------------------------------------- E7 ecosystem and coverage

def ecosystem(atlas, nums):
    orig = {}
    nvar = Counter()
    fmts = defaultdict(set)
    for r in atlas["records"]:
        if r.get("quant_method") == "none":
            orig.setdefault(r["model_id"], r)
        else:
            nvar[r["model_id"]] += 1
        fmts[r["model_id"]].add((r.get("format") or "").lower())
    edge = [r for r in orig.values() if r["role"] == EDGE_ROLE]
    by_q = defaultdict(Counter)
    for r in orig.values():
        if r.get("release_date"):
            y = r["release_date"][:4]
            p = (r.get("params_total") or 0) / 1e9
            b = "n/a" if not p else "<1B" if p < 1 else "1-4B" if p < 4 else "4-10B" if p < 10 else ">10B"
            by_q[y][b] += 1
    nums.set("x.eco.edge.gguf.pct", 100 * sum(1 for r in edge if "gguf" in fmts[r["model_id"]]) / max(len(edge), 1), "{:.0f}")
    nums.set("x.eco.edge.onnx.pct", 100 * sum(1 for r in edge if "onnx" in fmts[r["model_id"]]) / max(len(edge), 1), "{:.0f}")
    nums.set("x.eco.edge.anyquant.pct", 100 * sum(1 for r in edge if nvar[r["model_id"]] > 0) / max(len(edge), 1), "{:.0f}")
    nv = [nvar[r["model_id"]] for r in edge if nvar[r["model_id"]] > 0]
    if nv:
        nums.set("x.eco.var.median", float(np.median(nv)), "{:.0f}")
        nums.set("x.eco.var.max", max(nv))
    # scored share by area and by size band (who reports benchmarks)
    sc = defaultdict(lambda: [0, 0])
    for r in edge:
        ns = [v for v in (r.get("norm_score") or {}).values() if v.get("value") is not None and v.get("evidence_level") != "PREDICTED"]
        sc[r["area"]][0] += 1
        sc[r["area"]][1] += bool(ns)
    band = defaultdict(lambda: [0, 0])
    for r in edge:
        p = (r.get("params_total") or 0) / 1e9
        b = "<1B" if p < 1 else "1-4B" if p < 4 else "4-10B"
        ns = [v for v in (r.get("norm_score") or {}).values() if v.get("value") is not None and v.get("evidence_level") != "PREDICTED"]
        band[b][0] += 1
        band[b][1] += bool(ns)
    for b, (n, k) in band.items():
        nums.set(f"x.eco.scored.{b.replace('<', 'lt').replace('-', 'to')}.pct", 100 * k / max(n, 1), "{:.0f}")
    fp = lambda r: r.get("base_model") is None or r["base_model"].split("/")[0] == r["model_id"].split("/")[0]
    scored = lambda r: any(v.get("value") is not None and v.get("evidence_level") != "PREDICTED"
                           for v in (r.get("norm_score") or {}).values())
    s1 = [r for r in edge if scored(r)]
    s0 = [r for r in edge if not scored(r)]
    nums.set("x.eco.scored.firstparty.pct", 100 * sum(map(fp, s1)) / max(len(s1), 1), "{:.0f}")
    nums.set("x.eco.unscored.firstparty.pct", 100 * sum(map(fp, s0)) / max(len(s0), 1), "{:.0f}")
    y26 = sum(by_q["2026"].values())
    nums.set("x.eco.rel2026", y26, "{:,}")
    return by_q, nvar, edge, sc, band, fmts


def draw_ecosystem(axes, st, by_q, nvar, edge, sc, band, fmts):
    ax = axes[0]
    ys = [y for y in sorted(by_q) if "2020" <= y <= "2026"]
    bands = ["<1B", "1-4B", "4-10B", ">10B", "n/a"]
    cols = [st.RED_DARK, st.RED, st.RED_LIGHT, st.BLUE, st.GRAY_LIGHT]
    bottom = np.zeros(len(ys))
    for b, c in zip(bands, cols):
        v = np.array([by_q[y][b] for y in ys], dtype=float)
        ax.bar(ys, v, bottom=bottom, color=c, label=b, edgecolor="white", linewidth=0.4,
               hatch="////" if b == ">10B" else "")
        bottom += v
    ax.set_ylabel("Cataloged models")
    ax.set_xlabel("Release year (hub creation)")
    ax.legend(fontsize=7, frameon=False, title="Params", title_fontsize=7)
    ax.tick_params(axis="x", labelsize=8)
    ax = axes[1]
    data, labs = [], []
    for b in ["<1B", "1-4B", "4-10B"]:
        v = [nvar[r["model_id"]] for r in edge if nvar[r["model_id"]] > 0 and
             ("<1B" if (r.get("params_total") or 0) < 1e9 else "1-4B" if (r.get("params_total") or 0) < 4e9 else "4-10B") == b]
        if v:
            data.append(v)
            labs.append(f"{b}\n{len(v)}")
    bp = ax.boxplot(data, widths=0.5, patch_artist=True, showfliers=True, flierprops=dict(markersize=2, markeredgecolor=st.GRAY))
    for bx in bp["boxes"]:
        bx.set_facecolor(st.GRAY_BG)
    for med in bp["medians"]:
        med.set_color(st.RED)
    ax.set_yscale("log")
    ax.set_xticks(range(1, len(labs) + 1), labs, fontsize=8)
    ax.set_ylabel("Quantized files per model")
    ax = axes[2]
    from figures import AREA_LABEL as AL
    items = sorted(((AL.get(a, a), k / n * 100, n) for a, (n, k) in sc.items() if n >= 10), key=lambda z: z[1])
    ax.barh(range(len(items)), [z[1] for z in items], color=st.RED, height=0.6)
    ax.set_yticks(range(len(items)), [f"{z[0]} ({z[2]})" for z in items], fontsize=8)
    ax.set_xlabel("Edge models scored (%)")


# --------------------------------------------------------------------------- E8 saturation / concentration

def short_id(model_id):
    """Last path part; for timm ids (name.pretraining_tag, tag without '-') drop the tag."""
    n = model_id.split("/")[-1]
    head, _, tail = n.partition(".")
    return head if tail and "-" not in tail and "_" in tail else n


UNDER_REVIEW_METRICS = {"vbench_total"}  # text-to-video frontier match under review (Section 5.1)


def saturation(rows, nums, path):
    L = [r"\begin{tabular}{@{}lrrrl@{}}", r"\toprule",
         r"Metric & $n$ & Within 5\% & Top-10 families & Best fitting model \\", r"\midrule"]
    keep = []
    for m in ["ifeval", "lmarena_text", "gpqa_diamond", "bigcodebench_complete", "mmmu_val", "mathvista", "ocrbench",
              "mteb_mean", "librispeech_clean_wer", "imagenet_top1", "rerank_ndcg10", "vbench_total"]:
        d = per_model(rows, m) if m != "rerank_ndcg10" else None
        if d is None:
            d = {}
            for x in rows:
                if x["metric"] == m and x["params"]:
                    v = x["val"] if x["hib"] else -x["val"]
                    if x["model"] not in d or v > d[x["model"]]["y"]:
                        d[x["model"]] = dict(x, y=v)
            d = list(d.values())
        if len(d) < 10:
            continue
        hib = d[0]["hib"]
        best = max(x["y"] for x in d)
        vals = [abs(x["y"]) for x in d]
        b = abs(best)
        within = sum(1 for v in vals if (v >= 0.95 * b if hib else v <= b / 0.95))
        top = sorted(d, key=lambda x: -x["y"])[:10]
        fam = len({(x["family"] or x["model"]).split("/")[0] for x in top})
        e = [x for x in d if x["role"] == EDGE_ROLE]
        be = max(e, key=lambda x: x["y"]) if e else None
        keep.append((m, len(d), within, fam))
        nm = short_id(be["model"]) if be else None
        flag = r"$^\ast$" if m in UNDER_REVIEW_METRICS else ""
        L.append(f"{LABEL.get(m, esc(m))}{flag} & {len(d)} & {within} & {fam} & "
                 f"{esc(nm) if nm else '--'} \\\\")
    L += [r"\bottomrule", r"\end{tabular}"]
    path.write_text("\n".join(L) + "\n")
    sat = [k for k in keep if k[2] / k[1] >= 0.25]
    nums.set("x.sat.n", len(keep))
    nums.set("x.sat.saturated", len(sat))
    nums.set("x.sat.saturated.names", ", ".join(LABEL.get(k[0], k[0]) for k in sat))
    return keep


# --------------------------------------------------------------------------- E9 toolkit and worked queries

TOOLKIT_SKIP = set()
STREAM_GB = 12.0  # a 16-bit file this large, quantized at load on a 16 GB host, needs layer-by-layer (streamed) loading


def toolkit(atlas, subs, nums, path):
    """For each v1 sub-area: the best-scoring commercially usable edge model with a >=3.5-bit file that fits the host
    tier, and its smallest such file. Score = the original's (upper bound)."""
    from figures import FEASIBLE
    rec_by_model = defaultdict(list)
    for r in atlas["records"]:
        rec_by_model[r["model_id"]].append(r)
    rows = []
    subs = [s for s in subs if s.get("scope") == "v1"]
    for s in subs:
        sid = s["id"]
        best = None
        for m, rs in rec_by_model.items():
            o = next((r for r in rs if r.get("quant_method") == "none"), None)
            if not o or o["role"] != EDGE_ROLE or o.get("license_tier") not in ("A", "B"):
                continue
            ns = (o.get("norm_score") or {}).get(sid)
            if not ns or ns.get("value") is None or ns.get("evidence_level") == "PREDICTED":
                continue
            files = [r for r in rs if (r.get("bits_per_weight") or 16) >= MIN_FIT_BITS
                     and (r.get("compute_fit") or {}).get(HOST) in FEASIBLE and r.get("disk_gb")]
            if not files:
                continue
            # the file a user would pick: closest to ~4.8 bits (Q4_K_M) among files of >=3.5 bits that fit
            f = min(files, key=lambda r: (abs((r.get("bits_per_weight") or 16) - 4.85), r["disk_gb"]))
            sc = ns.get("value_commercial") or ns["value"]
            # ties: prefer an original release over a derivative (fine-tune, merge), then the smaller file
            first_party = o.get("base_model") is None or o["base_model"].split("/")[0] == o["model_id"].split("/")[0]
            key = (round(sc), first_party, -f["disk_gb"])
            if best is None or key > best[0]:
                best = (key, sc, o, f)
        if best:
            rows.append((sid, best))
    rows = [(sid, (b[1], b[1], b[2], b[3])) for sid, b in rows]
    distinct = {b[3]["id"]: b[3] for _, b in rows}          # a model serving two sub-areas is stored once
    tot = sum(f["disk_gb"] for f in distinct.values())
    nums.set("x.kit.nfiles", len(distinct))
    have = {sid for sid, _ in rows}
    nums.set("x.kit.missing", ", ".join(s["name"] if "name" in s else s["id"] for s in subs if s["id"] not in have))
    peak = max((b[3].get("min_mem_gb") or 0) for _, b in rows) if rows else 0
    mem = sorted((b[3].get("min_mem_gb") or 0) for _, b in rows)
    stream = {b[3]["id"]: b[2]["model_id"] for _, b in rows
              if str(b[3].get("quant_type") or b[3].get("format")).upper() == "INT8" and b[3]["disk_gb"] > STREAM_GB}
    nums.set("x.kit.stream.n", len(stream))
    nums.set("x.kit.stream.names", ", ".join(sorted({esc(v.split("/")[-1]) for v in stream.values()})))
    nums.set("x.kit.stream.gb", STREAM_GB, "{:.0f}")
    nums.set("x.kit.n", len(rows))
    nums.set("x.kit.nsub", len(subs))
    nums.set("x.kit.disk", tot, "{:.0f}")
    nums.set("x.kit.peak", peak, "{:.1f}")
    nums.set("x.kit.mem.median", float(np.median(mem)) if mem else None, "{:.1f}")
    nums.set("x.kit.under2", sum(1 for v in mem if v <= 2))
    nums.set("x.kit.top3", sum(mem[-3:]) if mem else None, "{:.1f}")
    L = [r"\begin{tabular}{@{}llrlrrr@{}}", r"\toprule",
         r"Sub-area & Model & Params & File & GB & Mem. & Score \\", r"\midrule"]
    for sid, (sc, so, o, f) in rows:
        fl = f.get("quant_type") or f.get("format")
        pp = o.get("params_total") or 0
        ptxt = f"{pp / 1e9:.2g}B" if pp >= 1e8 else f"{pp / 1e6:.2g}M"
        g = f["disk_gb"]
        L.append(f"\\texttt{{{esc(sid)}}} & {esc(short_id(o['model_id'])[:36])} & "
                 f"{ptxt} & {esc(str(fl))} & {g:.1f} & " if g >= 0.1 else
                 f"\\texttt{{{esc(sid)}}} & {esc(short_id(o['model_id'])[:36])} & {ptxt} & {esc(str(fl))} & {g:.2g} & ")
        flag = r"$^\dagger$" if str(fl).upper() == "INT8" and g > STREAM_GB else ""
        L[-1] += f"{(f.get('min_mem_gb') or 0):.1f}{flag} & {sc:.0f} \\\\"
    L += [r"\midrule", f"Total, {len(distinct)} distinct files & & & & {tot:.1f} & & \\\\", r"\bottomrule", r"\end{tabular}"]
    path.write_text("\n".join(L) + "\n")
    return rows


QUERIES = [  # (label, sub_area, tier, commercial only)
    ("Chat, 8\\,GB Mac (M1), commercial", "text.chat", "apple_8g", True),
    ("Speech recognition, 4\\,GB Pi 5", "speech.asr", "sbc_4g", False),
    ("Document OCR, 8\\,GB phone", "vision.ocr_document", "phone_8g", False),
    ("Embeddings, 16\\,GB CPU, commercial", "retrieval.embeddings", "cpu_4c_16g", True),
    ("Text-to-image, 16\\,GB CPU", "imagegen.t2i", "cpu_4c_16g", False),
    ("Voice cloning, 16\\,GB Mac, commercial", "speech.voice_cloning", "apple_16g", True),
]


DEG = r"$^\circ$"
HARNESS_ONLY = set()   # set by figures.py: sub-areas with no scored model above 9B (scores read 100 by construction)


def tier_specs():
    """usable memory (GB) and cited peak bandwidth (GB/s) per tier, by the pipeline's own rule (classify.usable_mem)."""
    import yaml
    ct = yaml.safe_load(open(ROOT_DIR / "config" / "compute_tiers.yaml"))
    fb = yaml.safe_load(open(ROOT_DIR / "config" / "pipeline.yaml"))["fit_fallback"]["by_class"]
    out = {}
    for t in ct["tiers"]:
        u = (t.get("usable_mem_gb") or {}).get("value")
        if u is None:
            c = fb.get(t["class"], {})
            u = t["memory_gb"] * c["share"] if "share" in c else t["memory_gb"] - c.get("reserve_gb", 0)
        out[t["id"]] = dict(usable=float(u), bw=(t.get("bandwidth_gbps") or {}).get("value"), share=fb.get(t["class"], {}))
    return out


def worked_queries(atlas, nums, path):
    rec = {r["id"]: r for r in atlas["records"]}
    spec = tier_specs()
    # audit of every released cell: the cell's fit label against its named file's own fit, and every PREDICTED
    # LLM speed against the tier's cited peak bandwidth (speed x file bytes per token >= peak is impossible)
    named = [c for c in atlas["cells"] if c.get("best_variant_id") in rec]
    mislab = sum(1 for c in named if c["feasibility"] == "fits"
                 and rec[c["best_variant_id"]]["compute_fit"].get(c["compute_tier"]) == "tight")
    over = tot = 0
    for r in atlas["records"]:
        for tid, sp in (r.get("speed") or {}).items():
            bw = (spec.get(tid) or {}).get("bw")
            if sp and sp.get("metric") == "gen_tok_s" and sp.get("evidence_level") == "PREDICTED" and bw and r.get("disk_gb"):
                tot += 1
                over += sp["value"] * r["disk_gb"] >= bw
    nums.set("x.qaudit.cells", len(named), "{:,}")
    nums.set("x.qaudit.mislab", mislab, "{:,}")
    nums.set("x.qaudit.speeds", tot, "{:,}")
    nums.set("x.qaudit.over", over, "{:,}")
    L = [r"\begin{tabular}{@{}p{2.9cm}p{3.3cm}llrllr@{}}", r"\toprule",
         r"Query & Answer (file) & Fit (need / usable) & Lic. & Score & Speed & Evidence (score / speed) & Newer \\",
         r"\midrule"]
    orig = {r["model_id"]: r for r in atlas["records"] if r.get("quant_method") == "none"}
    effs = []
    for i, (lab, sub, tier, com) in enumerate(QUERIES):
        cells = [c for c in atlas["cells"] if c["sub_area"] == sub and c["compute_tier"] == tier
                 and c.get("feasibility") in ("fits", "tight")]
        key = "norm_score_commercial" if com else "norm_score"
        cells = [c for c in cells if c.get(key) is not None]
        if com:
            cells = [c for c in cells if (rec.get(c["best_variant_id"]) or {}).get("license_tier") in ("A", "B")]
        if not cells:
            L.append(f"{lab} & none scored & & & & & & \\\\")
            continue
        c = max(cells, key=lambda c: c[key])
        r = rec.get(c["best_variant_id"]) or {}
        fit = r.get("compute_fit", {}).get(tier, c["feasibility"])   # the named file's own fit, not the model's best
        u = spec[tier]["usable"]
        fitt = f"{fit}{'' if tier == 'cpu_4c_16g' else ', est.'} ({r.get('min_mem_gb', 0):.2f} / {u:.2f}\\,GB)"
        sp = c.get("speed") or {}
        units = {"gen_tok_s": "tok/s", "s_per_image": "s/image", "rtfx": "x real time", "texts_s": "texts/s",
                 "images_s": "images/s", "pairs_s": "pairs/s", "s_per_video": "s/clip", "rtf": "RTF"}
        eff = None
        if sp.get("metric") == "gen_tok_s" and sp.get("value") and spec[tier]["bw"] and r.get("disk_gb"):
            eff = sp["value"] * r["disk_gb"] / spec[tier]["bw"]
            effs.append(eff)
            nums.set(f"x.q{i}.eff", 100 * eff, "{:.0f}")
        ok = sp.get("value") is not None and (eff is None or eff < 1)   # a speed at or above peak bandwidth is suppressed
        spt = f"{sp['value']:.3g} {units.get(sp.get('metric'), esc(sp.get('metric', '')))}" if ok else "--"
        ev = (sp.get("evidence_level") or "none").lower() if ok else "none"
        rd = (orig.get(c["model_id"]) or {}).get("release_date") or ""
        fitting = {x["model_id"] for x in atlas["cells"] if x["sub_area"] == sub and x["compute_tier"] == tier
                   and x.get("feasibility") in ("fits", "tight")}
        newer = sum(1 for m in fitting if (orig.get(m) or {}).get("role") == "edge"
                    and ((orig.get(m) or {}).get("release_date") or "") > rd
                    and not ((orig.get(m) or {}).get("norm_score") or {}).get(sub, {}).get("value")
                    and (not com or (orig.get(m) or {}).get("license_tier") in ("A", "B")))
        nums.set(f"x.q{i}.newer", newer)
        nums.set(f"x.q{i}.fit", fit)
        nums.set(f"x.q{i}.usable", u, "{:.1f}")
        L.append(f"{lab} & {esc(c['model_id'].split('/')[-1][:28])} ({esc(c.get('quant_label') or '')}) & {fitt} & "
                 f"{r.get('license_tier', '?')} & {c[key]:.0f}{DEG if sub in HARNESS_ONLY else ''} & {spt} & "
                 f"{esc((c.get('evidence_level') or '').lower())} / {ev} & {newer} \\\\")
        nums.set(f"x.q{i}.model", c["model_id"].split("/")[-1])
        nums.set(f"x.q{i}.score", c[key], "{:.0f}")
    if effs:
        nums.set("x.q.eff.max", 100 * max(effs), "{:.0f}")
    L += [r"\bottomrule", r"\end{tabular}"]
    path.write_text("\n".join(L) + "\n")



# --------------------------------------------------------------------------- E10 real vs simulated 4-bit (embeddings)

PIPE_TOL = 2.0  # converted F16 GGUF must score within this many nDCG points of FP32 PyTorch (same model, same test)


def real_vs_sim(root, nums):
    """Real llama.cpp files converted in-job (gguf_conv_embed.py) against simulated Q4_0 (hf_bench W4-RTN).
    Real retention = file / converted F16 file; simulated = W4-RTN / FP32 PyTorch. Same SciFact subset."""
    import csv
    import glob
    real, pt, attempted = defaultdict(dict), defaultdict(dict), set()
    for f in sorted(glob.glob(str(root / "bench" / "results" / "*.csv"))):
        for r in csv.DictReader(open(f)):
            if (r.get("variant_file") or "").startswith("converted:"):
                attempted.add(r["model_id"])
            if r.get("test") != "ndcg10_scifact_subset" or r.get("status") != "ok" or not r.get("value_mean"):
                continue
            v = float(r["value_mean"])
            if (r.get("variant_file") or "").startswith("converted:"):
                real[r["model_id"]][r["quant"]] = v
            elif (r.get("backend") or "").startswith("pytorch"):
                pt[r["model_id"]][r["quant"]] = v
    tried = len(real)
    out = []
    for m, v in real.items():
        p = pt.get(m, {})
        if not all(k in v for k in ("F16", "Q8_0", "Q4_0", "Q4_K_M")) or not all(k in p for k in ("FP32", "W4-RTN")):
            continue
        if abs(v["F16"] - p["FP32"]) > PIPE_TOL:
            continue
        out.append(dict(model=m, q40=100 * v["Q4_0"] / v["F16"], q4km=100 * v["Q4_K_M"] / v["F16"],
                        q80=100 * v["Q8_0"] / v["F16"], sim=100 * p["W4-RTN"] / p["FP32"],
                        int8=100 * p["INT8-DYNAMIC"] / p["FP32"] if "INT8-DYNAMIC" in p else None))
    nums.set("x.rvs.converted", tried)
    nums.set("x.rvs.attempted", len(attempted))
    nums.set("x.rvs.n", len(out))
    nums.set("x.rvs.tol", PIPE_TOL, "{:.0f}")
    if len(out) < 3:
        return out
    med = lambda k: float(np.median([o[k] for o in out]))  # noqa: E731
    for k in ("q40", "q4km", "q80", "sim"):
        nums.set(f"x.rvs.{k}.median", med(k), "{:.1f}")
        nums.set(f"x.rvs.{k}.min", min(o[k] for o in out), "{:.1f}")
    d = [o["q40"] - o["sim"] for o in out]
    nums.set("x.rvs.diff.mad", float(np.median(np.abs(d))), "{:.2f}")
    nums.set("x.rvs.diff.max", float(np.max(np.abs(d))), "{:.1f}")
    nums.set("x.rvs.diff.within1", sum(1 for x in d if abs(x) <= 1.0))
    from figures import spearman
    nums.set("x.rvs.rho", spearman([o["sim"] for o in out], [o["q40"] for o in out]), "{:.2f}")
    nums.set("x.rvs.q80.within", sum(1 for o in out if abs(o["q80"] - 100) <= 0.5))
    nums.set("x.rvs.q4km.ge.q40", sum(1 for o in out if o["q4km"] >= o["q40"]))
    return out


def draw_real_vs_sim(axes, st, out):
    lo = min(min(o[k] for o in out) for k in ("q40", "q4km", "q80", "sim")) - 0.8
    hi = max(max(o[k] for o in out) for k in ("q40", "q4km", "q80", "sim")) + 0.8
    spec = [(axes[0], "q40", "Real Q4_0 file (% of F16 file)", st.RED, "o"),
            (axes[1], "q4km", "Real Q4_K_M file (% of F16 file)", st.RED_DARK, "s"),
            (axes[2], "q80", "Real Q8_0 file (% of F16 file)", st.GRAY_DARK, "^")]
    for ax, k, lab, c, mk in spec:
        ax.plot([lo, hi], [lo, hi], color=st.GREY, linewidth=0.8, linestyle=(0, (4, 2)), zorder=1)
        ax.scatter([o["sim"] for o in out], [o[k] for o in out], s=16, color=c, marker=mk, edgecolor="white",
                   linewidth=0.4, zorder=3)
        ax.set_xlim(lo, hi)
        ax.set_ylim(lo, hi)
        ax.set_xlabel("Simulated Q4_0 (% of FP32)")
        ax.set_ylabel(lab, fontsize=9)
        ax.set_aspect("equal", adjustable="box")
    return axes


# --------------------------------------------------------------------------- E11 sensitivity of the headline

def frontier_points(atlas, subs):
    """Per v1 primary metric: every scored original with the attributes the variants below need."""
    from figures import EDGE_MAX_PARAMS, EDGE_TIERS, FEASIBLE, fitting_models, model_params, originals
    fits = fitting_models(atlas["records"])
    recs = originals(atlas["records"])
    fits_orig = {r["model_id"] for r in recs if any((r.get("compute_fit") or {}).get(t) in FEASIBLE for t in EDGE_TIERS)}
    out = []
    for s in subs:
        if s["scope"] != "v1" or s.get("proxy_of") or s["id"] == "text.small_edge":
            continue
        sid = s["id"]
        pool = [r for r in recs if (((r.get("norm_score") or {}).get(sid) or {}).get("evidence_level") in ("MEASURED", "PUBLISHED"))]
        for m in s.get("primary_metrics") or []:
            pts = []
            for r in pool:
                v = (r.get("raw_scores") or {}).get(m["id"]) or {}
                if v.get("value") is None or v.get("evidence_level") not in ("MEASURED", "PUBLISHED"):
                    continue
                p = model_params(r)
                pts.append(dict(y=v["value"], params=p, fit=r["model_id"] in fits, fit_orig=r["model_id"] in fits_orig,
                                edge=bool(p and p <= EDGE_MAX_PARAMS), ev=v["evidence_level"], model=r["model_id"],
                                rel="" if (v.get("settings") or "").startswith("hand-resolved") else (r.get("release_date") or "")[:10],
                                lic=r.get("license_tier"),
                                asof=(v.get("as_of") or "")[:10]))
            if pts:
                out.append(dict(sub=sid, metric=m["id"], kind=m.get("kind"), hib=m.get("higher_is_better", True), pts=pts))
    return out


def headline_ratio(f, *, edge_ok=None, ref_ok=None, drop_top=0, top_rank=1):
    """Best fitting edge model as % of the reference model on one metric, or None."""
    from figures import per_metric_score
    hib = f["hib"]
    key = (lambda x: x["y"]) if hib else (lambda x: -x["y"])
    pts = sorted(f["pts"], key=key, reverse=True)
    refs = [x for x in pts if (ref_ok or (lambda x: True))(x)]
    big = [x for x in refs if not x["edge"]]
    if drop_top:
        gone = {x["model"] for x in big[:drop_top]}
        refs = [x for x in refs if x["model"] not in gone]
    if len(refs) < top_rank:
        return None
    ref = refs[top_rank - 1]
    edge = [x for x in pts if x["edge"] and x["fit"] and (edge_ok or (lambda x: True))(x)]
    if not edge:
        return None
    be = max(edge, key=key)
    return per_metric_score(be["y"], ref["y"], f["kind"], hib)


def gap_metrics(fr, min_n=20, min_big=5):
    sel = []
    for f in fr:
        pts = f["pts"]
        nbig = sum(1 for x in pts if x["params"] and not x["edge"])
        harness_only = all(x["ev"] == "MEASURED" for x in pts)
        r = headline_ratio(f)
        if nbig and not harness_only and r is not None and r < 99.95 and len(pts) >= min_n and nbig >= min_big:
            sel.append(f)
    return sel


def sensitivity(atlas, subs, nums, path):
    fr = frontier_points(atlas, subs)
    base = gap_metrics(fr)
    allgap = gap_metrics(fr, 1, 1)
    med = lambda v: float(np.median(v)) if v else None  # noqa: E731

    def row(label, fs, **kw):
        v = [headline_ratio(f, **kw) for f in fs]
        v = [x for x in v if x is not None]
        return (label, len(v), med(v), min(v) if v else None, max(v) if v else None)

    R = []
    R.append(("Inclusion thresholds", None))
    for n_, b_ in ((1, 1), (10, 3), (20, 3), (20, 5), (30, 5), (20, 8)):
        lab = "all gap metrics" if n_ == 1 else f"$n\\geq{n_}$, $\\geq{b_}$ above 10B"
        R.append(row(lab + (" (robust set)" if (n_, b_) == (20, 5) else ""), gap_metrics(fr, n_, b_)))
    R.append(("Reference model (robust set)", None))
    R.append(row("best open model (robust set)", base))
    R.append(row("second-best open model", base, top_rank=2))
    R.append(row("best, after dropping the top large model", base, drop_top=1))
    R.append(row("best, after dropping the top 3 large models", base, drop_top=3))
    R.append(row("best commercially usable model", base, ref_ok=lambda x: x["lic"] in ("A", "B")))
    R.append(("Edge model (robust set)", None))
    R.append(row("only the unquantized file fits (lower bound)", base, edge_ok=lambda x: x["fit_orig"]))
    R.append(row("at most 4B parameters", base, edge_ok=lambda x: (x["params"] or 0) <= 4e9))
    R.append(row("at most 2B parameters", base, edge_ok=lambda x: (x["params"] or 0) <= 2e9))
    R.append(row("commercially usable only", base, edge_ok=lambda x: x["lic"] in ("A", "B")))
    R.append(row("commercially usable, against commercial reference", base, edge_ok=lambda x: x["lic"] in ("A", "B"),
                 ref_ok=lambda x: x["lic"] in ("A", "B")))
    R.append(("Evidence (robust set)", None))
    R.append(row("leaderboard (published) scores only", base, edge_ok=lambda x: x["ev"] == "PUBLISHED",
                 ref_ok=lambda x: x["ev"] == "PUBLISHED"))
    R.append(("Date (robust set; models released by the date)", None))
    for d in ("2025-06-30", "2025-12-31", "2026-06-30"):
        ok = lambda x, d=d: bool(x["rel"]) and x["rel"] <= d  # noqa: E731
        R.append(row(f"as of {d[:7]}", base, edge_ok=ok, ref_ok=ok))
    L = [r"\begin{tabular}{@{}lrrl@{}}", r"\toprule", r"Variant & Metrics & Median \% & Range \\", r"\midrule"]
    for r in R:
        if r[1] is None:
            L.append(f"\\multicolumn{{4}}{{@{{}}l}}{{\\emph{{{r[0]}}}}} \\\\")
            continue
        L.append(f"\\quad {r[0]} & {r[1]} & {r[2]:.0f} & {r[3]:.0f}--{r[4]:.0f} \\\\" if r[2] is not None
                 else f"\\quad {r[0]} & 0 & -- & -- \\\\")
    L += [r"\bottomrule", r"\end{tabular}"]
    path.write_text("\n".join(L) + "\n")
    keymap = {"best open model (robust set)": "base", "second-best open model": "second",
              "best, after dropping the top large model": "drop1", "best, after dropping the top 3 large models": "drop3",
              "best commercially usable model": "comref", "only the unquantized file fits (lower bound)": "lower",
              "at most 4B parameters": "le4b", "at most 2B parameters": "le2b", "commercially usable only": "comedge",
              "commercially usable, against commercial reference": "comboth", "all gap metrics": "allgap",
              "leaderboard (published) scores only": "pub"}
    for r in R:
        if r[1] is None:
            continue
        k = keymap.get(r[0]) or ("as" + r[0][6:].replace("-", "") if r[0].startswith("as of") else None)
        if k and r[2] is not None:
            nums.set(f"x.sens.{k}.median", r[2], "{:.0f}")
            nums.set(f"x.sens.{k}.n", r[1])
            if r[3] is not None:
                nums.set(f"x.sens.{k}.min", r[3], "{:.0f}")
    allv = [r for r in R if r[1] is not None and r[2] is not None and not r[0].startswith("all gap")]
    dmin = [r[3] for r in R if r[1] is not None and r[0].startswith("as of") and r[3] is not None]
    if dmin:
        nums.set("x.sens.date.lowmin", min(dmin), "{:.0f}")
        nums.set("x.sens.date.lowmax", max(dmin), "{:.0f}")
    incl, on = [], False
    for r in R:
        if r[1] is None:
            on = r[0] == "Inclusion thresholds"
            continue
        if on and r[2] is not None and not r[0].startswith("all gap"):
            incl.append(r[2])
    if incl:
        nums.set("x.sens.incl.min", min(incl), "{:.0f}")
        nums.set("x.sens.incl.max", max(incl), "{:.0f}")
    nums.set("x.sens.min", min(r[2] for r in allv), "{:.0f}")
    nums.set("x.sens.max", max(r[2] for r in allv), "{:.0f}")
    nums.set("x.sens.allgap.n", len(allgap))
    grp, other = None, []
    for r in R:
        if r[1] is None:
            grp = r[0]
            continue
        if not grp or not grp.startswith("Edge model"):
            if r[2] is not None and not r[0].startswith("all gap"):
                other.append(r[2])
    nums.set("x.sens.choice.min", min(other), "{:.0f}")
    nums.set("x.sens.choice.max", max(other), "{:.0f}")
    return R


SENS_TIERS = ["sbc_4g", "sbc_8g", "phone_8g", "cpu_4c_8g", "apple_8g", "cpu_4c_16g", "apple_16g"]


def tier_fits(atlas, tier):
    from figures import FEASIBLE, bits_of
    from figures import MIN_FIT_BITS as MB
    return {r["model_id"] for r in atlas["records"] if (bits_of(r) or 16) >= MB
            and (r.get("compute_fit") or {}).get(tier) in FEASIBLE}


def sens_curves(atlas, subs, nums):
    fr = frontier_points(atlas, subs)
    base = gap_metrics(fr)
    caps = [0.5e9, 1e9, 2e9, 4e9, 9e9]
    by_cap = {f["metric"]: [headline_ratio(f, edge_ok=lambda x, c=c: (x["params"] or 0) <= c) for c in caps] for f in base}
    by_tier = {}
    for t in SENS_TIERS:
        ok = tier_fits(atlas, t)
        for f in base:
            # within the edge set, a tier only changes which files fit
            by_tier.setdefault(f["metric"], []).append(headline_ratio(f, edge_ok=lambda x, ok=ok: x["model"] in ok))
    dates = [f"{y}-{m:02d}-28" for y in (2024, 2025, 2026) for m in (3, 6, 9, 12)][:-1]
    by_date = {}
    for f in base:
        by_date[f["metric"]] = [headline_ratio(f, edge_ok=lambda x, d=d: bool(x["rel"]) and x["rel"] <= d,
                                               ref_ok=lambda x, d=d: bool(x["rel"]) and x["rel"] <= d) for d in dates]
    def medcol(d, i):
        v = [vals[i] for vals in d.values() if vals[i] is not None]
        return float(np.median(v)) if v else None
    for i, c in enumerate(caps):
        m = medcol(by_cap, i)
        if m is not None:
            nums.set("x.sens.cap" + f"{c / 1e9:g}".replace(".", "p") + ".median", m, "{:.0f}")
    for i, t in enumerate(SENS_TIERS):
        m = medcol(by_tier, i)
        if m is not None:
            nums.set(f"x.sens.tier.{t.replace('_', '')}.median", m, "{:.0f}")
    return dict(caps=caps, by_cap=by_cap, tiers=SENS_TIERS, by_tier=by_tier, dates=dates, by_date=by_date,
                med=medcol)


def draw_sens(axes, st, c):
    import matplotlib.dates as mdates
    from datetime import date as _d
    names = sorted(c["by_cap"])
    sty = dict(zip(names, ["o", "s", "^", "D", "v", "P"]))
    lab = lambda m: LABEL.get(m, m)  # noqa: E731
    for ax, key, xs, xl in ((axes[0], "by_cap", [x / 1e9 for x in c["caps"]], "Parameter cap (B, log scale)"),
                            (axes[1], "by_tier", list(range(len(c["tiers"]))), "Device tier"),
                            (axes[2], "by_date", [_d.fromisoformat(d) for d in c["dates"]], "Models released by")):
        d = c[key]
        for m in names:
            ys = d[m]
            pts = [(x, y) for x, y in zip(xs, ys) if y is not None]
            if pts:
                ax.plot(*zip(*pts), color=st.GRAY_LIGHT, linewidth=0.8, marker=sty[m], markersize=3,
                        markerfacecolor="white", markeredgecolor=st.GRAY, label=lab(m))
        med = [(x, c["med"](d, i)) for i, x in enumerate(xs) if c["med"](d, i) is not None]
        ax.plot(*zip(*med), color=st.RED, linewidth=1.8, marker="o", markersize=4, label="Median", zorder=4)
        ax.set_ylim(0, 102)
        ax.set_xlabel(xl)
        if ax is axes[0]:
            ax.set_ylabel("Best that fits (% of best)", fontsize=9)
    axes[0].set_xscale("log")
    axes[0].set_xticks([0.5, 1, 2, 4, 9])
    axes[0].set_xticklabels(["0.5", "1", "2", "4", "9"])
    from figures import short_tier
    axes[1].set_xticks(range(len(c["tiers"])))
    axes[1].set_xticklabels([short_tier(t) for t in c["tiers"]], rotation=45, ha="right", fontsize=8)
    axes[2].xaxis.set_major_locator(mdates.YearLocator())
    axes[2].xaxis.set_major_formatter(mdates.DateFormatter("%Y"))
    return axes


# --------------------------------------------------------------------------- E12 where quantization fails

def failures(atlas, root, nums, path):
    """Worst MEASURED retention outside text: int8 (fp32 reference, data/measured/quality) and simulated Q4_0
    (bench rows), with the share of models below 95% per area and size band."""
    import csv
    import glob
    from figures import model_params, xmodal_retention
    pts = [p for p in xmodal_retention(atlas) if p["bits"] == 8]
    rows = []
    for p in pts:
        rows.append(dict(area=p["area"], model=p["model"], prec="int8", ret=p["ret"], size=p["size"]))
    pt = defaultdict(dict)
    for f in sorted(glob.glob(str(root / "bench" / "results" / "*.csv"))):
        for r in csv.DictReader(open(f)):
            if r.get("status") == "ok" and r.get("value_mean") and r.get("test") == "ndcg10_scifact_subset" \
                    and (r.get("backend") or "").startswith("pytorch"):
                pt[r["model_id"]][r["quant"]] = float(r["value_mean"])
    for m, v in pt.items():
        if "FP32" in v and "W4-RTN" in v and v["FP32"] > 0:
            rows.append(dict(area="retrieval (embed)", model=m, prec="sim. Q4\\_0", ret=min(105.0, 100 * v["W4-RTN"] / v["FP32"]),
                             size=None))
    by = defaultdict(list)
    for r in rows:
        by[(r["area"], r["prec"])].append(r)
    L = [r"\begin{tabular}{@{}llrrl@{}}", r"\toprule",
         r"Area & Precision & Models & Below 95\% & Worst three (kept \%) \\", r"\midrule"]
    nb = 0
    for (a, pr), rs in sorted(by.items()):
        if len(rs) < 5:
            continue
        rs.sort(key=lambda r: r["ret"])
        below = sum(1 for r in rs if r["ret"] < 95)
        nb += below
        worst = "; ".join(f"{esc(r['model'].split('/')[-1][:24])} ({r['ret']:.0f})" for r in rs[:3])
        L.append(f"{esc(a)} & {pr} & {len(rs)} & {below} & {worst} \\\\")
    L += [r"\bottomrule", r"\end{tabular}"]
    path.write_text("\n".join(L) + "\n")
    i8 = [r for r in rows if r["prec"] == "int8"]
    nums.set("x.fail.int8.n", len(i8))
    nums.set("x.fail.int8.below", sum(1 for r in i8 if r["ret"] < 95))
    small = [r for r in i8 if r["size"] in ("<1B", "sub1b", "<0.5B", "0.5-1B")]
    sz = Counter(r["size"] for r in i8)
    nums.set("x.fail.int8.sizes", ", ".join(f"{k}: {v}" for k, v in sz.most_common()))
    lo = [r for r in i8 if r["ret"] < 95]
    nums.set("x.fail.int8.below.small", sum(1 for r in lo if r["size"] == sorted(sz)[0]) if lo else 0)
    return rows


# --------------------------------------------------------------------------- E13 popularity vs quality

def popularity(atlas, root, nums, path):
    """Do readers already download the best small model? Hub downloads (catalog, last 30 days at harvest) against
    the frontier-relative score of edge models with a fitting file, per sub-area with >= 5 such models."""
    from figures import fitting_models, spearman
    cat = root / "bench" / "catalog.json"
    if not cat.exists():
        return None
    dl = {m["model_id"]: m.get("hf_downloads") for m in json.loads(cat.read_text())["models"]}
    fits = fitting_models(atlas["records"])
    rel = {}
    by = defaultdict(list)
    for r in atlas["records"]:
        if r.get("quant_method") != "none" or r["role"] != EDGE_ROLE or not dl.get(r["model_id"]) or r["model_id"] not in fits:
            continue
        rel[r["model_id"]] = (r.get("release_date") or "")[:7]
        for sid, ns in (r.get("norm_score") or {}).items():
            if ns.get("value") is not None and ns.get("evidence_level") in ("MEASURED", "PUBLISHED"):
                by[sid].append((dl[r["model_id"]], ns["value"], r["model_id"]))
    L = [r"\begin{tabular}{@{}lrrlrlr@{}}", r"\toprule",
         r"Sub-area & $n$ & $\rho$ & Most downloaded & Score & Best scored & Score \\", r"\midrule"]
    rhos, gaps, within, newer = [], [], 0, 0
    for sid in sorted(by):
        v = by[sid]
        if len(v) < 5:
            continue
        top = max(v, key=lambda x: x[0])
        best = max(v, key=lambda x: (x[1], x[0]))
        rho = spearman([x[0] for x in v], [x[1] for x in v])
        rhos.append(rho)
        gaps.append(best[1] - top[1])
        within += best[1] - top[1] <= 5
        newer += rel.get(best[2], "") > rel.get(top[2], "")
        nm = lambda m: esc(short_id(m)[:26])  # noqa: E731
        L.append(f"\\texttt{{{esc(sid)}}} & {len(v)} & {rho:+.2f} & {nm(top[2])} & {top[1]:.0f} & {nm(best[2])} & {best[1]:.0f} \\\\")
    L += [r"\bottomrule", r"\end{tabular}"]
    path.write_text("\n".join(L) + "\n")
    nums.set("x.pop.nsub", len(rhos))
    nums.set("x.pop.rho.median", float(np.median(rhos)), "{:+.2f}")
    nums.set("x.pop.rho.min", min(rhos), "{:+.2f}")
    nums.set("x.pop.rho.max", max(rhos), "{:+.2f}")
    nums.set("x.pop.gap.median", float(np.median(gaps)), "{:.0f}")
    nums.set("x.pop.within5", within)
    nums.set("x.pop.newer", newer)
    return rhos


# --------------------------------------------------------------------------- E14 score freshness

def freshness(atlas, nums, path, snap="2026-12-01"):
    """Age of every leaderboard or harness score at the snapshot, per area (as_of of the score record)."""
    from datetime import date as _d
    s0 = _d.fromisoformat(snap)
    by = defaultdict(list)
    for r in atlas["records"]:
        if r.get("quant_method") != "none":
            continue
        for m, v in (r.get("raw_scores") or {}).items():
            if v.get("evidence_level") not in ("MEASURED", "PUBLISHED") or not v.get("as_of"):
                continue
            if str(v.get("settings", "")).startswith("self"):
                continue
            try:
                age = (s0 - _d.fromisoformat(str(v["as_of"])[:10])).days / 30.44
            except ValueError:
                continue
            by[(r.get("area") or "other", v["evidence_level"])].append(max(age, 0.0))
    L = [r"\begin{tabular}{@{}llrrrr@{}}", r"\toprule",
         r"Area & Evidence & Scores & Median age (mo) & $>$12 mo & $>$24 mo \\", r"\midrule"]
    allp = []
    for (a, ev), ages in sorted(by.items()):
        if len(ages) < 10:
            continue
        if ev == "PUBLISHED":
            allp += ages
        L.append(f"{esc(a)} & {ev.lower()} & {len(ages)} & {np.median(ages):.0f} & "
                 f"{100 * np.mean([x > 12 for x in ages]):.0f}\\% & {100 * np.mean([x > 24 for x in ages]):.0f}\\% \\\\")
    L += [r"\bottomrule", r"\end{tabular}"]
    path.write_text("\n".join(L) + "\n")
    if allp:
        nums.set("x.fresh.pub.n", len(allp))
        nums.set("x.fresh.pub.median", float(np.median(allp)), "{:.0f}")
        nums.set("x.fresh.pub.gt12", 100 * float(np.mean([x > 12 for x in allp])), "{:.0f}")
        nums.set("x.fresh.pub.gt24", 100 * float(np.mean([x > 24 for x in allp])), "{:.0f}")
    return by


# --------------------------------------------------------------------------- E15 recall of leaderboard entries

def name_size_b(name):
    import re
    m = re.findall(r"(\d+(?:\.\d+)?)\s*[Bb]\b", name.replace("x", " x "))
    return max(float(x) for x in m) if m else None


def recall_check(atlas, subs, root, nums, path):
    """Leaderboard entries on the robust gap metrics that the name matcher could not join to a cataloged model
    (docs/reports/unmatched_scored.tsv, written by the pipeline). Recall = matched / (matched + unmatched);
    the headline is recomputed with any unmatched entry that beats the reference as the new reference (frontier
    side, pessimistic) and, separately, with unmatched entries whose name gives <= 9B as edge candidates."""
    import csv
    from figures import per_metric_score
    p = root / "docs" / "reports" / "unmatched_scored.tsv"
    if not p.exists():
        return None
    un = defaultdict(list)
    for r in csv.DictReader(open(p), delimiter="\t"):
        try:
            v = float(r["value"])
        except (TypeError, ValueError):
            continue
        un[r["metric"]].append(dict(y=v, name=r["source_model"], lic=r.get("license_hint", ""), unit=r.get("unit")))
    hp = root / "curated" / "headline_match_overrides.csv"
    resolved = {(r["metric"], r["source_model"]) for r in csv.DictReader(open(hp))} if hp.exists() else set()
    fr = gap_metrics(frontier_points(atlas, subs))
    L = [r"\begin{tabular}{@{}lrrrlrrr@{}}", r"\toprule",
         r"Metric & Matched & Unmatched & Recall & Still unmatched above reference & Ratio & Adj. & Edge adj. \\", r"\midrule"]
    base, adj, eadj = [], [], []
    for f in fr:
        m, hib = f["metric"], f["hib"]
        key = (lambda x: x["y"]) if hib else (lambda x: -x["y"])
        top = max(f["pts"], key=key)
        edge = [x for x in f["pts"] if x["edge"] and x["fit"]]
        be = max(edge, key=key)
        u_all = un.get(m, [])
        u = [x for x in u_all if (m, x["name"]) not in resolved]     # hand-resolved rows are already in the pool
        above = sorted([x for x in u if key(x) > key(top)], key=key, reverse=True)
        ref2 = above[0]["y"] if above else top["y"]
        small = [x for x in u if (name_size_b(x["name"]) or 1e9) <= 9 and key(x) > key(be)]
        be2 = max([be["y"]] + [x["y"] for x in small], key=lambda v: v if hib else -v)
        r0 = per_metric_score(be["y"], top["y"], f["kind"], hib)
        r1 = per_metric_score(be["y"], ref2, f["kind"], hib)
        r2 = per_metric_score(be2, ref2, f["kind"], hib)
        base.append(r0); adj.append(r1); eadj.append(r2)
        n0, n1 = len(f["pts"]) - atlas.get("_hand_resolved_per_metric", {}).get(m, 0), len(u_all)     # the name matcher's own recall
        rec = 100 * n0 / (n0 + n1)
        k = "x.recall." + m.replace("_", "")
        nums.set(k + ".matched", n0); nums.set(k + ".unmatched", n1); nums.set(k + ".recall", rec, "{:.0f}")
        nums.set(k + ".above", len(above)); nums.set(k + ".adj", r1, "{:.0f}"); nums.set(k + ".eadj", r2, "{:.0f}")
        nums.set(k + ".small", len(small))
        ab = ", ".join(esc(x["name"]) for x in above[:3]) or "none"
        L.append(f"{LABEL.get(m, esc(m))} & {n0} & {n1} & {rec:.0f}\\% & {ab} & {r0:.0f} & {r1:.0f} & {r2:.0f} \\\\")
    L += [r"\bottomrule", r"\end{tabular}"]
    path.write_text("\n".join(L) + "\n")
    nums.set("x.recall.base.median", float(np.median(base)), "{:.0f}")
    nums.set("x.recall.adj.median", float(np.median(adj)), "{:.0f}")
    nums.set("x.recall.eadj.median", float(np.median(eadj)), "{:.0f}")
    nums.set("x.recall.unmatched.total", sum(len(un.get(f["metric"], [])) for f in fr))
    nums.set("x.recall.remaining.total", sum(1 for f in fr for x in un.get(f["metric"], []) if (f["metric"], x["name"]) not in resolved))
    nums.set("x.recall.above.total", sum(1 for f in fr for x in un.get(f["metric"], [])
                                         if (x["y"] > max(p_["y"] for p_ in f["pts"]) if f["hib"] else x["y"] < min(p_["y"] for p_ in f["pts"]))))
    return base, adj, eadj

def gpqa_measured(root, nums, k, ref_y, be, ch):
    """Our own GPQA Diamond run on the 4-bit file of the best fitting model (gpqa/ harness, GitHub-hosted runners):
    accuracy with a Wilson interval and the ratio to the published reference. Keys <k>.meas.* for budget forcing
    (thinking closed at the budget), <k>.meas.nt.* with thinking disabled."""
    import csv as _csv
    import glob as _glob
    scale = 100.0 if ref_y > 1.5 else 1.0
    show = 1.0 if scale == 100.0 else 100.0   # print accuracies in percent
    found = {}
    for f in sorted(_glob.glob(str(Path(root) / "docs/reports/gpqa_run*.csv"))):
        for r in _csv.DictReader(open(f)):
            if r.get("n") and int(r["n"]) >= 150 and r["model_id"].split("/")[-1] == be["model"].split("/")[-1]:
                q8 = (r.get("quant") or "").upper().startswith("Q8")   # Q8_0 runs get their own keys (.meas.q8*)
                found[("q8" if q8 else "q4", r.get("mode") or "think")] = r
    for (qk, mode), sfx in [((q, m), (".meas.q8" if q == "q8" else ".meas") + x) for q in ("q4", "q8")
                            for m, x in (("forced", ""), ("nothink", ".nt"), ("think", ".th"))]:
        best = found.get((qk, mode))
        if not best:
            continue
        kk = k + sfx
        acc, lo, hi = (float(best[c]) * scale for c in ("accuracy", "ci95_lo", "ci95_hi"))
        nums.set(kk, acc * show, "{:.1f}")
        nums.set(kk + ".lo", lo * show, "{:.1f}")
        nums.set(kk + ".hi", hi * show, "{:.1f}")
        nums.set(kk + ".n", int(best["n"]))
        nums.set(kk + ".quant", best["quant"])
        nums.set(kk + ".budget", f"{int(best['budget_tokens']):,}")
        nums.set(kk + ".trunc", int(best["truncated"]))
        nums.set(kk + ".tokens", f"{int(float(best['median_tokens'])):,}")
        nums.set(kk + ".ratio", 100 * acc / ref_y, "{:.0f}")
        nums.set(kk + ".ratio.lo", 100 * lo / ref_y, "{:.0f}")
        nums.set(kk + ".ratio.hi", 100 * hi / ref_y, "{:.0f}")
        nums.set(kk + ".chance", max(0.0, 100 * (acc - ch) / (ref_y - ch)), "{:.0f}")
        nums.set(kk + ".run", Path(best["run_url"].split()[0]).name if best.get("run_url") else "")
    if found:
        nums.set(k + ".meas.pub", be["y"] * show, "{:.1f}")
    for mode, x in (("forced", ""), ("nothink", ".nt")):   # same file family and budget: 8-bit minus 4-bit (points)
        a8, a4 = found.get(("q8", mode)), found.get(("q4", mode))
        if a8 and a4:
            nums.set(k + ".meas.q8diff" + x, 100 * (float(a8["accuracy"]) - float(a4["accuracy"])), "{:.1f}")
            nums.set(k + ".meas.budgetdiff" + x, be["y"] * show - 100 * float(a8["accuracy"]),
                     "{:.1f}")
    # paired per-question test, 8-bit vs 4-bit (tools/gpqa_paired.py, from the two runs' shard logs)
    for pf in sorted(root.glob("docs/reports/gpqa_paired_run*.json")):
        pj = json.loads(pf.read_text())
        for mode, x in (("forced", ""), ("nothink", ".nt")):
            v = pj["modes"].get(mode)
            if v:
                nums.set(k + ".pair.n" + x, v["n"])
                nums.set(k + ".pair.diff" + x, v["diff"], "{:.1f}")
                nums.set(k + ".pair.lo" + x, v["diff_lo"], "{:.1f}")
                nums.set(k + ".pair.hi" + x, v["diff_hi"], "{:.1f}")
                nums.set(k + ".pair.q8only" + x, v["q8_only"])
                nums.set(k + ".pair.q4only" + x, v["q4_only"])
                nums.set(k + ".pair.p" + x, v["mcnemar_p"], "{:.3f}" if v["mcnemar_p"] >= 0.001 else "{:.4f}")

def resolved_headline(atlas, subs, root, nums, path):
    """The two headline metrics after hand resolution. figures.apply_hand_resolution() has already joined every
    leaderboard row the name matcher missed (curated/headline_match_overrides.csv) into the snapshot, so these pools
    are the ones every table and figure uses. Upper bound: any >= 3.5-bit file fits; lower: the unquantized file.
    Also checks that no uncataloged edge-sized row (not joined) would beat the best fitting model."""
    import csv
    from figures import per_metric_score
    p = root / "curated" / "headline_match_overrides.csv"
    if not p.exists():
        return None
    from figures import live_overrides
    rows, gone = live_overrides()
    cat = {r["model_id"] for r in atlas["records"]}
    nums.set("x.res.rows", len(rows))
    nums.set("x.res.nowmatched", len(gone))
    nums.set("x.res.nowmatched.names", ", ".join(esc(r["source_model"]) for r in gone) or "none")
    nums.set("x.res.edge", sum(1 for r in rows if r["decision"] == "edge"))
    nums.set("x.res.large", sum(1 for r in rows if r["decision"] == "large"))
    nums.set("x.res.excluded", sum(1 for r in rows if r["decision"] == "excluded"))
    fr = {f["metric"]: f for f in gap_metrics(frontier_points(atlas, subs))}
    L = [r"\begin{tabular}{@{}lrrrlrr@{}}", r"\toprule",
         r"Metric & Matcher & Hand-resolved & of which edge & Best fitting model & Upper & Lower \\", r"\midrule"]
    ups, los, beaten = [], [], 0
    for m in ("lmarena_text", "gpqa_diamond"):
        f = fr.get(m)
        if not f:
            continue
        hib, kind = f["hib"], f["kind"]
        key = (lambda x: x["y"]) if hib else (lambda x: -x["y"])
        top = max(f["pts"], key=key)
        be = max([x for x in f["pts"] if x["edge"] and x["fit"]], key=key)
        lo = [x for x in f["pts"] if x["edge"] and x["fit_orig"]]
        bl = max(lo, key=key) if lo else None
        up = per_metric_score(be["y"], top["y"], kind, hib)
        lw = per_metric_score(bl["y"], top["y"], kind, hib) if bl else None
        ups.append(up); los.append(lw)
        att = {tuple(x) for x in atlas.get("_hand_resolved_attached", [])}
        pre = [x for x in f["pts"] if not x["model"].startswith("leaderboard:") and (m, x["model"]) not in att]
        tp, ep = max(pre, key=key), max([x for x in pre if x["edge"] and x["fit"]], key=key)
        nums.set("x.res.pre." + ("gpqa" if m == "gpqa_diamond" else "arena"),
                 per_metric_score(ep["y"], tp["y"], kind, hib) / (2 if kind == "arena_elo" else 1), "{:.0f}")
        for cap in (2, 4):   # best fitting model of at most cap B parameters (upper bound)
            ec = [x for x in f["pts"] if x["edge"] and x["fit"] and x["params"] and x["params"] <= cap * 1e9]
            if ec:
                bc = max(ec, key=key)
                vc = per_metric_score(bc["y"], top["y"], kind, hib)
                kk = "x.res." + m.replace("_", "") + f".cap{cap}"
                nums.set(kk, vc / 2 if kind == "arena_elo" else vc, "{:.0f}")
                nums.set(kk + ".name", esc(bc["model"].split("/")[-1]))
        mine = [r for r in rows if r["metric"] == m]
        drop = [float(r["value"]) for r in mine if r["decision"] == "edge" and r["hf_id"] not in cat]
        beaten += sum(1 for v in drop if (v > be["y"] if hib else v < be["y"]))
        k = "x.res." + m.replace("_", "")
        nums.set(k + ".up", up, "{:.0f}"); nums.set(k + ".lo", lw, "{:.0f}")
        if kind == "arena_elo":
            nums.set(k + ".win", up / 2, "{:.0f}"); nums.set(k + ".win.lo", lw / 2, "{:.0f}")
        if m == "gpqa_diamond":
            ch = 0.25 * (100.0 if top["y"] > 1.5 else 1.0)       # four-option multiple choice
            nums.set(k + ".chance", 100 * (be["y"] - ch) / (top["y"] - ch), "{:.0f}")
            if bl:
                nums.set(k + ".lo.chance", 100 * (bl["y"] - ch) / (top["y"] - ch), "{:.0f}")
            gpqa_measured(root, nums, k, top["y"], be, ch)
        nm = lambda x: esc(x["model"].replace("leaderboard:", "").split("/")[-1])  # noqa: E731
        nums.set(k + ".ref", nm(top)); nums.set(k + ".best", nm(be)); nums.set(k + ".bestlo", nm(bl) if bl else "--")
        nmatch = len(f["pts"]) - atlas.get("_hand_resolved_per_metric", {}).get(m, 0)
        nums.set(k + ".matched", nmatch); nums.set(k + ".added", len(mine))
        nums.set(k + ".n", len(f["pts"]))                                    # pool after resolution
        nums.set(k + ".nfit", sum(1 for x in f["pts"] if x["edge"] and x["fit"]))   # models that fit, upper rule
        nums.set(k + ".nfitlo", len(lo))                                     # models that fit, lower rule
        L.append(f"{LABEL.get(m, esc(m))} & {nmatch} & {len(mine)} & {sum(1 for r in mine if r['decision'] == 'edge')} & "
                 f"{nm(be)} & {up:.0f} & {lw:.0f} \\\\")
    L += [r"\bottomrule", r"\end{tabular}"]
    path.write_text("\n".join(L) + "\n")
    nums.set("x.res.dropped.beat", beaten)
    nums.set("x.res.up.min", min(ups), "{:.0f}"); nums.set("x.res.up.max", max(ups), "{:.0f}")
    nums.set("x.res.lo.min", min(los), "{:.0f}"); nums.set("x.res.lo.max", max(los), "{:.0f}")
    return ups, los

# --------------------------------------------------------------------------- entry point


# --------------------------------------------------------------------------- E8 Pareto frontiers: quality vs speed vs memory

SPEED_DIR = {"gen_tok_s": 1, "images_s": 1, "texts_s": 1, "rtfx": 1, "pairs_s": 1, "s_per_image": -1, "rtf": -1, "s_per_video": -1}
SPEED_NAME = {"gen_tok_s": "tok/s", "images_s": "images/s", "texts_s": "texts/s", "rtfx": "x real time", "pairs_s": "pairs/s",
              "s_per_image": "s/image", "rtf": "real-time factor", "s_per_video": "s/clip"}
PARETO_MIN = 10
NEAR = 95.0


def measured_files(atlas):
    """Per model: every >=3.5-bit file that fits the 16 GB CPU host with a MEASURED x64 speed and a known size."""
    from figures import FEASIBLE
    files = defaultdict(list)
    for r in atlas["records"]:
        if (r.get("bits_per_weight") or 16) < MIN_FIT_BITS or not r.get("disk_gb"):
            continue
        s = (r.get("speed") or {}).get(HOST)
        if not s or s.get("evidence_level") != "MEASURED" or s.get("machine_id") != X64 or s.get("metric") not in SPEED_DIR:
            continue
        if (r.get("compute_fit") or {}).get(HOST) not in FEASIBLE:
            continue
        files[r["model_id"]].append(dict(sub=r["sub_area"], metric=s["metric"], v=float(s["value"]), gb=float(r["disk_gb"]),
                                         q=r.get("quant_type") or "orig", bits=r.get("bits_per_weight") or 16))
    return files


def _front(pts, ix):
    keep = []
    for x in pts:
        if not any(all(y[i] >= x[i] for i in ix) and any(y[i] > x[i] for i in ix) for y in pts):
            keep.append(x)
    return keep


_HOME = None


def metric_home(m, seen=(), rows=()):
    """Sub-area a metric belongs to: the taxonomy sub-area that lists it as primary (the one with most scored rows
    if several do), else the sub-area most of its scored models are filed under. Models filed elsewhere keep their
    score on the metric, but never relabel it."""
    global _HOME
    if _HOME is None:
        from figures import taxonomy
        _HOME = defaultdict(list)
        for s in taxonomy():
            for pm in s.get("primary_metrics") or []:
                _HOME[pm["id"]].append(s["id"])
    cnt = Counter(x["sub"] for x in rows if x["metric"] == m)
    home = _HOME.get(m) or []
    if home:
        return max(home, key=lambda h: (cnt.get(h, 0), -home.index(h)))
    return cnt.most_common(1)[0][0] if cnt else (sorted(seen)[0] if seen else "")


def pareto(atlas, rows, nums, path):
    """Per primary metric: scored edge models with a measured, fitting file. A file inherits its original's score
    (>=3.5 bits; Sec. 5.3 measures what that costs). A model is on a frontier if any of its files is."""
    from figures import per_metric_score
    files = measured_files(atlas)
    edge_rows = [x for x in rows if x["role"] == EDGE_ROLE]
    subs_of = defaultdict(set)
    for x in edge_rows:
        subs_of[x["metric"]].add(x["sub"])
    out = []
    for m in sorted(subs_of):
        best = {}
        for x in edge_rows:
            if x["metric"] != m:
                continue
            v = x["val"] if x["hib"] else -x["val"]
            if x["model"] not in best or v > best[x["model"]][0]:
                best[x["model"]] = (v, x)
        pts = []
        for mid, (q, x) in best.items():
            for f in files.get(mid, []):
                if f["sub"] != x["sub"]:
                    continue
                pts.append(dict(model=mid, q=q, s=SPEED_DIR[f["metric"]] * f["v"], m=-f["gb"], f=f, x=x))
        models = {p["model"] for p in pts}
        if len(models) < PARETO_MIN:
            continue
        units = {p["f"]["metric"] for p in pts}
        if len(units) > 1:  # one speed unit per comparison
            u = Counter(p["f"]["metric"] for p in pts).most_common(1)[0][0]
            pts = [p for p in pts if p["f"]["metric"] == u]
            models = {p["model"] for p in pts}
        u = pts[0]["f"]["metric"]
        tup = [(p["model"], p["q"], p["s"], p["m"], p) for p in pts]
        fs = {t[0] for t in _front(tup, (1, 2))}
        fm = {t[0] for t in _front(tup, (1, 3))}
        f3 = {t[0] for t in _front(tup, (1, 2, 3))}
        hib = pts[0]["x"]["hib"]
        top = max(pts, key=lambda p: (p["q"], p["s"]))
        kind = "arena_elo" if m == "lmarena_text" else None
        rel = lambda p: per_metric_score(abs(p["q"]) if hib else -p["q"], abs(top["q"]) if hib else -top["q"], kind, hib)
        near = [p for p in pts if (rel(p) or 0) >= NEAR]
        top_fast = max((p for p in pts if p["model"] == top["model"]), key=lambda p: p["s"])
        top_small = max((p for p in pts if p["model"] == top["model"]), key=lambda p: p["m"])
        fast = max(near, key=lambda p: p["s"])
        small = max(near, key=lambda p: p["m"])
        sd = SPEED_DIR[u]
        speedup = (fast["s"] / top_fast["s"]) if sd > 0 else (top_fast["s"] / fast["s"])
        memsave = top_small["m"] / small["m"]
        med_par = np.median([best[p][1]["params"] or np.nan for p in f3]) / 1e9 if f3 else None
        med_all = np.median([best[p][1]["params"] or np.nan for p in models]) / 1e9
        d = dict(metric=m, sub=metric_home(m, subs_of[m], edge_rows), unit=u, n=len(models), nf=len(pts), fs=len(fs), fm=len(fm), f3=len(f3),
                 dom=len(models) - len(f3), speedup=speedup, memsave=memsave, top=top, fast=fast, small=small,
                 pts=pts, front3=f3, fronts=fs, frontm=fm, med_par=med_par, med_all=med_all, hib=hib)
        out.append(d)
        k = f"x.par.{m.replace('_', '')}"
        nums.set(k + ".n", d["n"])
        nums.set(k + ".f3", d["f3"])
        nums.set(k + ".dom", d["dom"])
        nums.set(k + ".dompct", 100 * d["dom"] / d["n"], "{:.0f}")
        nums.set(k + ".speedup", speedup, "{:.1f}")
        nums.set(k + ".memsave", memsave, "{:.1f}")
        nums.set(k + ".top", short_id(top["model"]))
        nums.set(k + ".fast", short_id(fast["model"]))
    if out:
        tot = sum(d["n"] for d in out)
        dom = sum(d["dom"] for d in out)
        nums.set("x.par.metrics", len(out))
        nums.set("x.par.models", tot)
        nums.set("x.par.dom", dom)
        nums.set("x.par.dompct", 100 * dom / tot, "{:.0f}")
        nums.set("x.par.dompct.median", np.median([100 * d["dom"] / d["n"] for d in out]), "{:.0f}")
        nums.set("x.par.speedup.median", np.median([d["speedup"] for d in out]), "{:.1f}")
        nums.set("x.par.speedup.min", min(d["speedup"] for d in out), "{:.1f}")
        nums.set("x.par.speedup.max", max(d["speedup"] for d in out), "{:.1f}")
        nums.set("x.par.memsave.median", np.median([d["memsave"] for d in out]), "{:.1f}")
        nums.set("x.par.memsave.max", max(d["memsave"] for d in out), "{:.1f}")
        nums.set("x.par.near", NEAR, "{:.0f}")
        nums.set("x.par.min", PARETO_MIN)
        lines = [r"\begin{tabular}{@{}lrrrrrrl@{}}", r"\toprule",
                 r"Metric (speed unit) & Models & Speed & Memory & Joint front & Speed-up & Mem.\ saving & Fastest file within 95\% \\",
                 r"\midrule"]
        trunc = lambda t, n=26: t if len(t) <= n else t[:n - 1] + "~"  # noqa: E731
        for d in sorted(out, key=lambda d: -d["n"]):
            lines.append(f"{esc(LABEL.get(d['metric'], d['metric']))} ({esc(SPEED_NAME[d['unit']])}) & {d['n']} & {d['fs']} & {d['fm']} & "
                         f"{d['f3']} ({100 * d['f3'] / d['n']:.0f}\\%) & {d['speedup']:.1f}$\\times$ & {d['memsave']:.1f}$\\times$ & "
                         f"{esc(trunc(short_id(d['fast']['model'])))} {esc(d['fast']['f']['q'])} \\\\".replace("~ ", r"\ldots{} "))
        lines += [r"\bottomrule", r"\end{tabular}"]
        Path(path).write_text("\n".join(lines) + "\n")
    return out


def draw_pareto(axes, st, par):
    by = {d["metric"]: d for d in par}
    for ax, m, ylab in ((axes[0], "ifeval", "IFEval (pts)"), (axes[1], "imagenet_top1", "ImageNet top-1 (%)")):
        d = by.get(m)
        if not d:
            ax.set_visible(False)
            continue
        pts = d["pts"]
        sd = SPEED_DIR[d["unit"]]
        on = d["front3"]
        for p in pts:
            x = abs(p["s"])
            y = p["q"] if d["hib"] else -p["q"]
            ax.scatter(x, y, s=10, color=st.RED if p["model"] in on else st.GRAY_LIGHT,
                       alpha=0.85 if p["model"] in on else 0.6, linewidth=0, zorder=3 if p["model"] in on else 2)
        tup = sorted(((abs(p["s"]), p["q"]) for p in pts), key=lambda t: -t[0] * sd)
        bx, by_, b = [], [], -1e9
        for x, q in tup:
            if q > b:
                b = q
                bx.append(x)
                by_.append(q if d["hib"] else -q)
        ax.step(bx, by_, where="post", color=st.INK, linestyle="--", linewidth=0.9)
        ax.set_xscale("log")
        ax.set_xlabel(f"Speed ({SPEED_NAME[d['unit']]}, log)")
        ax.set_ylabel(ylab)
    ax = axes[2]
    items = sorted(par, key=lambda d: d["f3"] / d["n"])
    y = range(len(items))
    ax.barh(y, [100 * d["dom"] / d["n"] for d in items], color=st.GRAY_LIGHT, height=0.6, label="dominated")
    ax.barh(y, [100 * d["f3"] / d["n"] for d in items], left=[100 * d["dom"] / d["n"] for d in items], color=st.RED, height=0.6,
            label="on the joint frontier")
    ax.set_yticks(list(y), [f"{LABEL.get(d['metric'], d['metric'])} (n={d['n']})" for d in items], fontsize=7.5)
    ax.set_xlim(0, 100)
    ax.set_xlabel("Scored edge models (%)")
    ax.legend(fontsize=7, frameon=False, loc="lower left", bbox_to_anchor=(0, 1.0), ncol=2, handlelength=1.0)



# --------------------------------------------------------------------------- E9 family effects on quantization loss

DECODER_RE = r"qwen|gemma|llama|mistral|phi-|lfm|smollm|nemotron|f2llm|e5-mistral|sfr-embedding|nv-embed|kalm|octen|linq"
ASR_ARCH = [("Whisper", r"whisper|distil-large|crisper"), ("NeMo (Parakeet, Canary)", r"parakeet|canary|fastconformer|stt_"),
            ("Moonshine", r"moonshine"), ("Self-supervised CTC", r"wav2vec|hubert|mms|data2vec|wavlm|xls-r|xlsr|seamless")]
FAM_QUANTS = ("Q6_K", "Q4_K_M", "IQ4_XS", "Q3_K_M")
CLIP_WER = 5.0


def _w4_rows(root):
    """PyTorch FP32 / INT8-dynamic / W4-RTN quality rows per (test, model)."""
    import csv
    import glob
    pt = defaultdict(dict)
    for f in sorted(glob.glob(str(root / "bench" / "results" / "*.csv"))):
        for r in csv.DictReader(open(f)):
            if r.get("status") != "ok" or not r.get("value_mean") or not (r.get("backend") or "").startswith("pytorch"):
                continue
            if r.get("test") not in ("ndcg10_scifact_subset", "wer_librispeech_test_clean_200"):
                continue
            pt[(r["test"], r["model_id"])][r["quant"]] = float(r["value_mean"])
    return pt


def family_effects(ret, atlas, root, nums, path):
    """Does the model family change what quantization costs, at a similar size? Text: KLD to the 16-bit model per family and
    size (BF16/F16 references only; Q8_0-referenced 7-8B rows kept apart). Embeddings: decoder-LLM backbone vs encoder.
    Speech: architecture family. All MEASURED."""
    import re
    from figures import spearman
    params = {r["model_id"]: r.get("params_total") for r in atlas["records"] if r.get("quant_method") == "none"}
    base = {r["model_id"]: (r.get("base_model") or "") for r in atlas["records"] if r.get("quant_method") == "none"}
    text = defaultdict(dict)
    for r in ret:
        if r.get("task") != "mean" or not r.get("kld_mean") or r["quant_type"] not in FAM_QUANTS:
            continue
        org = r["model_id"].split("/")[0]
        text[r["model_id"]][r["quant_type"]] = dict(kld=float(r["kld_mean"]), ret=float(r["retained_adj_pct"]) if r.get("retained_adj_pct") else None,
                                                    ref=r["reference_quant"], fam=ORG_LABEL.get(org, org),
                                                    p=(params.get(r["model_id"]) or 0) / 1e9 or name_size_b(r["model_id"]) or 0)
    out = dict(text=text)
    q = "Q4_K_M"
    bf = {m: v[q] for m, v in text.items() if q in v and v[q]["ref"] in ("BF16", "F16")}
    if bf:
        lo = min(bf.items(), key=lambda kv: kv[1]["kld"])
        hi = max(bf.items(), key=lambda kv: kv[1]["kld"])
        nums.set("x.fam.text.n", len(bf))
        nums.set("x.fam.text.lo", short_id(lo[0]))
        nums.set("x.fam.text.lo.kld", lo[1]["kld"], "{:.3f}")
        nums.set("x.fam.text.hi", short_id(hi[0]))
        nums.set("x.fam.text.hi.kld", hi[1]["kld"], "{:.3f}")
        nums.set("x.fam.text.ratio", hi[1]["kld"] / lo[1]["kld"], "{:.1f}")
        nums.set("x.fam.text.rho", spearman([v["p"] for v in bf.values()], [v["kld"] for v in bf.values()]), "{:+.2f}")
        for m in ("Qwen/Qwen3-0.6B", "Qwen/Qwen3-4B", "google/gemma-3-1b-it", "google/gemma-3-4b-it",
                  "meta-llama/Llama-3.2-1B-Instruct", "meta-llama/Llama-3.2-3B-Instruct", "microsoft/Phi-4-mini-instruct"):
            if m in bf:
                nums.set(f"x.fam.kld.{short_id(m).replace('.', 'p').replace('-', '').lower()}", bf[m]["kld"], "{:.3f}")
    pt = _w4_rows(root)
    emb = []
    for (t, m), v in pt.items():
        if t != "ndcg10_scifact_subset" or "FP32" not in v or v["FP32"] <= 0 or "W4-RTN" not in v:
            continue
        dec = bool(re.search(DECODER_RE, (m + " " + base.get(m, "")).lower()))
        emb.append(dict(model=m, dec=dec, w4=100 * v["W4-RTN"] / v["FP32"],
                        i8=100 * v["INT8-DYNAMIC"] / v["FP32"] if "INT8-DYNAMIC" in v else None, p=(params.get(m) or 0) / 1e9))
    out["emb"] = emb
    ai8 = [x["i8"] for x in emb if x["i8"] is not None]   # all embedders under PyTorch dynamic int8 (activations too)
    if ai8:
        nums.set("x.fam.emb.all.i8.n", len(ai8))
        nums.set("x.fam.emb.all.i8", float(np.median(ai8)), "{:.1f}")
        nums.set("x.fam.emb.all.i8.below95", sum(1 for v in ai8 if v < 95))
    for lab, sel in (("dec", lambda e: e["dec"]), ("enc", lambda e: not e["dec"])):
        e = [x for x in emb if sel(x)]
        if not e:
            continue
        i8 = [x["i8"] for x in e if x["i8"] is not None]
        nums.set(f"x.fam.emb.{lab}.n", len(e))
        nums.set(f"x.fam.emb.{lab}.w4", float(np.median([x["w4"] for x in e])), "{:.1f}")
        nums.set(f"x.fam.emb.{lab}.i8", float(np.median(i8)), "{:.1f}")
        nums.set(f"x.fam.emb.{lab}.i8.n", len(i8))
        nums.set(f"x.fam.emb.{lab}.i8.below95", sum(1 for v in i8 if v < 95))
        nums.set(f"x.fam.emb.{lab}.w4.below95", sum(1 for x in e if x["w4"] < 95))
        sized = [x for x in e if 0.1 <= x["p"] <= 1.0 and x["i8"] is not None]
        if sized:
            nums.set(f"x.fam.emb.{lab}.mid.n", len(sized))
            nums.set(f"x.fam.emb.{lab}.mid.i8", float(np.median([x["i8"] for x in sized])), "{:.1f}")
    asr = []
    for (t, m), v in pt.items():
        if t != "wer_librispeech_test_clean_200" or "FP32" not in v or "W4-RTN" not in v:
            continue
        fam = next((k for k, pat in ASR_ARCH if re.search(pat, m.lower())), "Other")
        asr.append(dict(model=m, fam=fam, w4=v["W4-RTN"] - v["FP32"], i8=(v["INT8-DYNAMIC"] - v["FP32"]) if "INT8-DYNAMIC" in v else None,
                        p=(params.get(m) or 0) / 1e9, fp=v["FP32"]))
    out["asr"] = asr
    # weights-only 4-bit vs dynamic INT8 (weights and activations): which loses more, per model
    e2 = [x for x in emb if x["i8"] is not None]
    a2 = [x for x in asr if x["i8"] is not None]
    nums.set("x.fam.wo.emb.n", len(e2))
    nums.set("x.fam.wo.emb.i8worse", sum(1 for x in e2 if x["i8"] < x["w4"]))
    nums.set("x.fam.wo.asr.n", len(a2))
    nums.set("x.fam.wo.asr.i8worse", sum(1 for x in a2 if x["i8"] > x["w4"]))
    nums.set("x.fam.wo.asr.i8break", sum(1 for x in a2 if x["i8"] > 10))
    nums.set("x.fam.wo.asr.w4break", sum(1 for x in a2 if x["w4"] > 10))
    nonen = [x for x in asr if x["w4"] > 1.0]
    nums.set("x.fam.asr.w4gt1", len(nonen))
    rows = []
    for k, _ in ASR_ARCH + [("Other", None)]:
        a = [x for x in asr if x["fam"] == k]
        if not a:
            continue
        i8 = [x["i8"] for x in a if x["i8"] is not None]
        key = re.sub(r"[^a-z]", "", k.lower())[:8]
        nums.set(f"x.fam.asr.{key}.n", len(a))
        nums.set(f"x.fam.asr.{key}.w4", float(np.median([x["w4"] for x in a])), "{:+.2f}")
        nums.set(f"x.fam.asr.{key}.w4max", float(np.max([x["w4"] for x in a])), "{:+.2f}")
        rows.append((k, len(a), float(np.median([x["w4"] for x in a])), float(np.max([x["w4"] for x in a])),
                     float(np.median(i8)) if i8 else None, float(np.max(i8)) if i8 else None))
    # table: text per family x quant, then embeddings, then speech
    L = [r"\begin{tabular}{@{}llrrrr@{}}", r"\toprule",
         r"\multicolumn{6}{@{}l}{\textit{Text LLMs: KL divergence to the 16-bit model (lower is better), mean over 3 tasks}} \\",
         r"Family & Model (params) & Q6\_K & Q4\_K\_M & IQ4\_XS & Q3\_K\_M \\", r"\midrule"]
    order = sorted(text.items(), key=lambda kv: (list(kv[1].values())[0]["ref"] != "BF16" and list(kv[1].values())[0]["ref"] != "F16",
                                                  list(kv[1].values())[0]["fam"], list(kv[1].values())[0]["p"]))
    for m, v in order:
        any_ = list(v.values())[0]
        star = "" if any_["ref"] in ("BF16", "F16") else r"$^\ddagger$"
        cells = [f"{v[qq]['kld']:.3f}" if qq in v else "--" for qq in FAM_QUANTS]
        L.append(f"{esc(any_['fam'])} & {esc(short_id(m))}{star} ({any_['p']:.1f}B) & " + " & ".join(cells) + r" \\")
    L += [r"\midrule", r"\multicolumn{6}{@{}l}{\textit{Embeddings: \% of FP32 nDCG@10 (median; models below 95\%)}} \\",
          r"Backbone & Models & Simulated Q4\_0 & & INT8 dynamic & \\", r"\midrule"]
    for lab, name in (("dec", "Decoder LLM"), ("enc", "Encoder (BERT-style)")):
        e = [x for x in emb if x["dec"] == (lab == "dec")]
        if not e:
            continue
        i8 = [x["i8"] for x in e if x["i8"] is not None]
        L.append(f"{name} & {len(e)} & {np.median([x['w4'] for x in e]):.1f} ({sum(1 for x in e if x['w4'] < 95)}) & & "
                 f"{np.median(i8):.1f} ({sum(1 for v in i8 if v < 95)}) & \\\\")
    L += [r"\midrule", r"\multicolumn{6}{@{}l}{\textit{Speech recognition: change in LibriSpeech WER, points (median / worst)}} \\",
          r"Architecture & Models & Simulated Q4\_0 & & INT8 dynamic & \\", r"\midrule"]
    for k, n, med, mx, i8m, i8x in rows:
        i8s = f"{i8m:+.2f} / {i8x:+.2f}" if i8m is not None else "--"
        L.append(f"{esc(k)} & {n} & {med:+.2f} / {mx:+.2f} & & {i8s} & \\\\")
    L += [r"\bottomrule", r"\end{tabular}"]
    Path(path).write_text("\n".join(L) + "\n")
    return out


def draw_family(axes, st, fe):
    ax = axes[0]
    cols = {"Qwen": st.RED, "Gemma 3": st.BLUE, "Llama": st.GRAY_DARK, "Phi-4-mini": st.RED_LIGHT, "SmolLM2": st.BLUE_LIGHT,
            "Mistral": st.GRAY}
    marks = {"Qwen": "o", "Gemma 3": "s", "Llama": "^", "Phi-4-mini": "D", "SmolLM2": "v", "Mistral": "P"}
    by = defaultdict(list)
    for m, v in fe["text"].items():
        if "Q4_K_M" in v:
            by[v["Q4_K_M"]["fam"]].append((v["Q4_K_M"]["p"], v["Q4_K_M"]["kld"], v["Q4_K_M"]["ref"] in ("BF16", "F16"), m))
    for fam, pts in by.items():
        pts.sort()
        ser = defaultdict(list)
        for p, k, bfref, m in pts:
            ser["Qwen2.5" if "Qwen2.5" in m else ("Llama-3.1" if "3.1" in m else "main")].append((p, k, bfref))
        for name, pp in ser.items():
            ax.plot([x[0] for x in pp], [x[1] for x in pp], color=cols.get(fam, st.GRAY), marker=marks.get(fam, "o"), markersize=4,
                    linewidth=1.0, label=fam if name == "main" else None, linestyle="-")
            for x in pp:
                if not x[2]:
                    ax.scatter([x[0]], [x[1]], s=28, facecolor="white", edgecolor=cols.get(fam, st.GRAY), zorder=4,
                               marker=marks.get(fam, "o"), linewidth=1.0)
    ax.set_xscale("log")
    ax.set_xticks([0.5, 1, 2, 4, 8], ["0.5", "1", "2", "4", "8"])
    ax.set_xlabel("Parameters (B, log)")
    ax.set_ylabel("KLD at Q4_K_M")
    ax.set_ylim(0, 0.135)
    ax.legend(fontsize=6.5, frameon=False, loc="upper left", ncol=3, handlelength=1.0, labelspacing=0.2, columnspacing=0.6,
              handletextpad=0.3)
    ax = axes[1]
    emb = fe["emb"]
    data, labs = [], []
    for dec, name in ((False, "Enc."), (True, "Dec.")):
        for k, q in (("w4", "4-bit"), ("i8", "INT8")):
            v = [x[k] for x in emb if x["dec"] == dec and x[k] is not None]
            data.append(np.clip(v, 70, 105))
            labs.append(f"{name}\n{q}")
    bp = ax.boxplot(data, vert=True, widths=0.55, showfliers=True, patch_artist=True,
                    flierprops=dict(marker=".", markersize=3, markeredgecolor=st.GRAY), medianprops=dict(color=st.INK))
    for i, b in enumerate(bp["boxes"]):
        b.set_facecolor(st.RED_LIGHT if i % 2 == 0 else st.BLUE_LIGHT)
        b.set_edgecolor(st.GRAY_DARK)
    ax.set_xticks(range(1, len(labs) + 1), labs, fontsize=7)
    ax.axhline(95, color=st.GRAY, linestyle="--", linewidth=0.8)
    ax.set_ylabel("% of FP32 nDCG@10")
    ax = axes[2]
    asr = fe["asr"]
    fams = [k for k, _ in ASR_ARCH if any(x["fam"] == k for x in asr)]
    short = {"Whisper": "Whisper", "NeMo (Parakeet, Canary)": "NeMo", "Moonshine": "Moonshine", "Self-supervised CTC": "SSL CTC"}
    for i, k in enumerate(fams):
        a = [x for x in asr if x["fam"] == k]
        y = [i + (j % 5 - 2) * 0.06 for j in range(len(a))]
        ax.scatter([min(x["w4"], CLIP_WER) for x in a], y, s=10, color=st.RED, alpha=0.7, linewidth=0, label="4-bit" if i == 0 else None)
        b = [x for x in a if x["i8"] is not None]
        ax.scatter([min(x["i8"], CLIP_WER) for x in b], [i + 0.3 for _ in b], s=10, color=st.BLUE, marker="s", alpha=0.6, linewidth=0,
                   label="INT8" if i == 0 else None)
    ax.set_yticks(range(len(fams)), [f"{short[k]} (n={sum(1 for x in asr if x['fam'] == k)})" for k in fams], fontsize=7.5)
    ax.axvline(0, color=st.GRAY, linewidth=0.8)
    ax.set_xlim(-1, CLIP_WER + 0.4)
    ax.set_ylim(-0.5, len(fams) - 0.1)
    ax.set_xlabel(f"WER change (pts, capped at {CLIP_WER:.0f})")
    ax.legend(fontsize=7, frameon=False, loc="lower left", bbox_to_anchor=(0, 1.0), ncol=2, handletextpad=0.2)



# --------------------------------------------------------------------------- E10 derivatives and the sub-1B models

TUNED_RE = r"instruct|chat|-it\b|-it-|sft|dpo|rlhf"


def derivatives(atlas, rows, nums, path):
    """Edge model vs its declared parent (HF base_model) on the same metric, both scored. Two kinds: instruction tuning of a
    pretrained base (IFEval only, where the parent is untuned) and a further fine-tune of an already tuned or task model."""
    import re
    val, role = defaultdict(dict), {}
    for x in rows:
        v = x["val"] if x["hib"] else -x["val"]
        val[x["metric"]][x["model"]] = max(v, val[x["metric"]].get(x["model"], -1e18))
        role[x["model"]] = x["role"]
    base = {}
    for r in atlas["records"]:
        if r.get("quant_method") == "none":
            b = r.get("base_model")
            base[r["model_id"]] = (b[0] if b else None) if isinstance(b, list) else b
    out = []
    for m in SCALING_METRICS + ["rerank_ndcg10"]:
        vs = val.get(m, {})
        tun, ft = [], []
        for mid, v in vs.items():
            b = base.get(mid)
            if not b or b == mid or b not in vs or role.get(mid) != EDGE_ROLE:
                continue
            d = v - vs[b]
            (tun if (m == "ifeval" and not re.search(TUNED_RE, b, re.I)) else ft).append((d, mid, b))
        for kind, l in (("tune", tun), ("ft", ft)):
            if l:
                out.append(dict(metric=m, kind=kind, n=len(l), wins=sum(1 for d in l if d[0] > 0),
                                med=float(np.median([d[0] for d in l])), pairs=l))
    tot = [o for o in out if o["kind"] == "ft"]
    nums.set("x.der.ft.n", sum(o["n"] for o in tot))
    nums.set("x.der.ft.wins", sum(o["wins"] for o in tot))
    for o in out:
        k = f"x.der.{o['kind']}.{o['metric'].replace('_', '')}"
        nums.set(k + ".n", o["n"])
        nums.set(k + ".wins", o["wins"])
        nums.set(k + ".med", -o["med"] if o["metric"] == "librispeech_clean_wer" else o["med"], "{:+.1f}")
    L = [r"\begin{tabular}{@{}llrrr@{}}", r"\toprule",
         r"Metric & Parent & Pairs & Child better & Median change \\", r"\midrule"]
    for o in sorted(out, key=lambda o: (o["kind"], -o["n"])):
        unit = UNIT.get(o["metric"], "pts")
        med = -o["med"] if o["metric"] == "librispeech_clean_wer" else o["med"]  # report WER as a WER change
        med = 0.0 if abs(med) < 0.05 else med
        L.append(f"{esc(LABEL.get(o['metric'], o['metric']))} & {'pretrained base' if o['kind'] == 'tune' else 'tuned model'} & "
                 f"{o['n']} & {o['wins']} & {med:+.1f} {esc(unit)} \\\\")
    L += [r"\bottomrule", r"\end{tabular}"]
    Path(path).write_text("\n".join(L) + "\n")
    return out


def sub1b(fr, nums, path, cap=1e9):
    """Per primary metric with a scored model <=1B: best <=1B model that fits as % of the best fitting edge model."""
    from figures import per_metric_score
    rows = []
    for f in fr:
        e = [x for x in f["pts"] if x["edge"] and x["fit"] and x["params"]]
        small = [x for x in e if x["params"] <= cap]
        if not small or len(e) < 5:
            continue
        key = (lambda x: x["y"]) if f["hib"] else (lambda x: -x["y"])
        be, bs = max(e, key=key), max(small, key=key)
        r = per_metric_score(bs["y"], be["y"], f["kind"], f["hib"])
        if r is None:
            continue
        rows.append(dict(metric=f["metric"], sub=f["sub"], r=r, n=len(small), ne=len(e), best=bs["model"], bp=bs["params"] / 1e9,
                         ep=be["params"] / 1e9))
    if not rows:
        return rows
    rows.sort(key=lambda d: -d["r"])
    nums.set("x.sub1b.metrics", len(rows))
    nums.set("x.sub1b.ge95", sum(1 for d in rows if d["r"] >= 95))
    nums.set("x.sub1b.ge80", sum(1 for d in rows if d["r"] >= 80))
    nums.set("x.sub1b.median", float(np.median([d["r"] for d in rows])), "{:.0f}")
    text = [d for d in rows if d["sub"].startswith("text.")]
    if text:
        nums.set("x.sub1b.text.median", float(np.median([d["r"] for d in text])), "{:.0f}")
        nums.set("x.sub1b.text.n", len(text))
    nt = [d for d in rows if not d["sub"].startswith("text.")]
    if nt:
        nums.set("x.sub1b.nontext.median", float(np.median([d["r"] for d in nt])), "{:.0f}")
        nums.set("x.sub1b.nontext.n", len(nt))
    L = [r"\begin{tabular}{@{}llrrlr@{}}", r"\toprule",
         r"Sub-area & Metric & $\leq$1B scored & \% of best edge & Best $\leq$1B model (B) & Best edge (B) \\", r"\midrule"]
    for d in rows:
        L.append(f"{esc(d['sub'])} & {esc(LABEL.get(d['metric'], d['metric']))} & {d['n']} & {d['r']:.0f} & "
                 f"{esc(short_id(d['best']))} ({d['bp']:.2f}) & {d['ep']:.1f} \\\\".replace("(0.00)", "($<$0.01)"))
    L += [r"\bottomrule", r"\end{tabular}"]
    Path(path).write_text("\n".join(L) + "\n")
    return rows



# --------------------------------------------------------------------------- E11 month-by-month retrospective

RETRO_MIN = 3  # scored edge models that fit, per metric


def month_ends(first="2024-12", last="2026-11"):
    import calendar
    y, m = map(int, first.split("-"))
    out = []
    while f"{y}-{m:02d}" <= last:
        out.append(f"{y}-{m:02d}-{calendar.monthrange(y, m)[1]:02d}")
        m += 1
        if m > 12:
            y, m = y + 1, 1
    out.append("2026-12-01")  # snapshot
    return out


def _best(f, d, edge):
    key = (lambda x: x["y"]) if f["hib"] else (lambda x: -x["y"])
    c = [x for x in f["pts"] if x["rel"] and x["rel"] <= d and (not edge or (x["edge"] and x["fit"]))]
    return max(c, key=key) if c else None


def retrospective(atlas, subs, nums, path):
    """Replays the snapshot by release date: at each month end of the last two years, the best scored model that fits
    16 GB and the best open model released by then, per v1 sub-area (its most-scored primary metric). Scores are the
    snapshot's, attached at release date: a retrospective of what existed, not of what a reader could see then."""
    from figures import per_metric_score
    months = month_ends()
    fr = frontier_points(atlas, subs)
    sel = []
    for f in fr:
        n = sum(1 for x in f["pts"] if x["edge"] and x["fit"])
        if n >= RETRO_MIN:
            sel.append((f["sub"], f["metric"], n, f))
    nums.set("x.retro.min", RETRO_MIN)
    nums.set("x.retro.nsub", len({x[0] for x in sel}))
    rows = []
    for sub, _, n, f in sorted(sel, key=lambda t: (t[0], t[1])):
        ser = []
        for d in months:
            e, o = _best(f, d, True), _best(f, d, False)
            ser.append(dict(d=d, e=e, o=o, r=per_metric_score(e["y"], o["y"], f["kind"], f["hib"]) if e and o else None))
        fin = ser[-1]["e"]
        prog = [per_metric_score(x["e"]["y"], fin["y"], f["kind"], f["hib"]) if x["e"] and fin else None for x in ser]
        changes = [k for k in range(1, len(ser)) if ser[k]["e"] and (ser[k - 1]["e"] is None or ser[k]["e"]["model"] != ser[k - 1]["e"]["model"])]
        fchanges = [k for k in range(1, len(ser)) if ser[k]["o"] and (ser[k - 1]["o"] is None or ser[k]["o"]["model"] != ser[k - 1]["o"]["model"])]
        rows.append(dict(sub=sub, metric=f["metric"], n=n, ser=ser, prog=prog, changes=changes, fchanges=fchanges, f=f,
                         under=f["metric"] in UNDER_REVIEW_METRICS, big=any(not x["edge"] and x["params"] for x in f["pts"])))
    idx = {d: k for k, d in enumerate(months)}
    marks = ["2024-12-31", "2025-06-30", "2025-12-31", "2026-06-30", "2026-12-01"]
    nums.set("x.retro.months", len(months))
    nums.set("x.retro.subs", len(rows))
    gap = [r for r in rows if r["big"] and not r["under"]]
    nums.set("x.retro.gap.n", len(gap))
    for d in marks:
        v = [r["ser"][idx[d]]["r"] for r in gap if r["ser"][idx[d]]["r"] is not None]
        if v:
            nums.set(f"x.retro.gap.{d[:7].replace('-', '')}.median", float(np.median(v)), "{:.0f}")
            nums.set(f"x.retro.gap.{d[:7].replace('-', '')}.n", len(v))
        p = [r["prog"][idx[d]] for r in rows if r["prog"][idx[d]] is not None]
        if p:
            nums.set(f"x.retro.prog.{d[:7].replace('-', '')}.median", float(np.median(p)), "{:.0f}")
            nums.set(f"x.retro.prog.{d[:7].replace('-', '')}.n", len(p))
    yr1 = [r for r in rows if any(months[k] > "2025-12-31" for k in r["changes"])]
    yr0 = [r for r in rows if any("2024-12-31" < months[k] <= "2025-12-31" for k in r["changes"])]
    nums.set("x.retro.improved.2026", len(yr1))
    nums.set("x.retro.improved.2025", len(yr0))
    nums.set("x.retro.changes.total", sum(len(r["changes"]) for r in rows))
    nums.set("x.retro.fchanges.total", sum(len(r["fchanges"]) for r in rows))
    since = [len(months) - 1 - max(r["changes"]) if r["changes"] else None for r in rows]
    nums.set("x.retro.stale12", sum(1 for x in since if x is None or x >= 12))
    for r in rows:
        k = f"x.retro.{r['metric'].replace('_', '')}"
        for d in ("2024-12-31", "2025-06-30", "2025-12-31", "2026-06-30", "2026-12-01"):
            if r["ser"][idx[d]]["r"] is not None:
                nums.set(f"{k}.{d[:7].replace('-', '')}", r["ser"][idx[d]]["r"], "{:.0f}")
        nums.set(k + ".changes", len(r["changes"]))
    # releases per month (edge originals) and how many carry a score
    from figures import originals
    rel, sc = Counter(), Counter()
    for x in originals(atlas["records"]):
        d = (x.get("release_date") or "")[:10]
        if x.get("role") != EDGE_ROLE or not d or not ("2024-12-31" < d <= "2026-12-01"):
            continue
        m = next(k for k, e in enumerate(months) if d <= e)
        rel[m] += 1
        if any(((x.get("norm_score") or {}).get(k) or {}).get("evidence_level") in ("MEASURED", "PUBLISHED") for k in (x.get("norm_score") or {})):
            sc[m] += 1
    nums.set("x.retro.releases", sum(rel.values()))
    nums.set("x.retro.scored", sum(sc.values()))
    nums.set("x.retro.releases.2026", sum(v for m, v in rel.items() if months[m] > "2025-12-31"))
    nums.set("x.retro.scored.2026", sum(v for m, v in sc.items() if months[m] > "2025-12-31"))
    L = [r"\begin{tabular}{@{}llrrrrrrr@{}}", r"\toprule",
         r"& & \multicolumn{5}{c}{\% of the best open model released by then} & \multicolumn{2}{c}{New best that fits} \\",
         r"\cmidrule(lr){3-7}\cmidrule(l){8-9}",
         r"Sub-area & Metric & Dec 24 & Jun 25 & Dec 25 & Jun 26 & Dec 26 & 2025 & 2026 \\", r"\midrule"]
    for r in rows:
        cells = [f"{r['ser'][idx[d]]['r']:.0f}" if r["ser"][idx[d]]["r"] is not None else "--" for d in marks]
        c25 = sum(1 for k in r["changes"] if "2024-12-31" < months[k] <= "2025-12-31")
        c26 = sum(1 for k in r["changes"] if months[k] > "2025-12-31")
        name = esc(LABEL.get(r["metric"], r["metric"])) + (r"$^\ast$" if r["under"] else "") + ("" if r["big"] else r"$^\circ$")
        L.append(f"{esc(r['sub'])} & {name} & " + " & ".join(cells) + f" & {c25} & {c26} \\\\")
    L += [r"\bottomrule", r"\end{tabular}"]
    Path(path).write_text("\n".join(L) + "\n")
    return dict(rows=rows, months=months, rel=rel, sc=sc)


def draw_retro(axes, st, rt):
    months, rows = rt["months"], rt["rows"]
    x = np.arange(len(months))
    ticks = [k for k, d in enumerate(months) if d[5:7] in ("01", "07") or k == len(months) - 1]
    tl = [("Dec 26" if months[k] == "2026-12-01" else ("Jan " if months[k][5:7] == "01" else "Jul ") + months[k][2:4]) for k in ticks]
    ax = axes[0]
    gap = [r for r in rows if r["big"] and not r["under"]]
    for r in gap:
        ax.step(x, [v["r"] if v["r"] is not None else np.nan for v in r["ser"]], where="post", color=st.GRAY_LIGHT, linewidth=0.8)
    med = [np.nanmedian([r["ser"][k]["r"] if r["ser"][k]["r"] is not None else np.nan for r in gap]) for k in x]
    ax.step(x, med, where="post", color=st.RED, linewidth=1.8, label="median over metrics")
    ax.set_ylim(0, 104)
    ax.set_ylabel("% of open best")
    ax.legend(fontsize=7, frameon=False, loc="lower left")
    ax = axes[1]
    ne = np.zeros(len(x))
    no = np.zeros(len(x))
    for r in rows:
        for k in r["changes"]:
            ne[k] += 1
        for k in r["fchanges"]:
            no[k] += 1
    ax.bar(x - 0.2, ne, width=0.4, color=st.RED, label="new best that fits")
    ax.bar(x + 0.2, no, width=0.4, color=st.BLUE, label="new best open")
    ax.set_ylabel("Metrics")
    ax.legend(fontsize=7, frameon=False, loc="upper right")
    ax = axes[2]
    ax.bar(x, [rt["rel"].get(k, 0) for k in x], color=st.GRAY_LIGHT, width=0.8, label="edge releases")
    ax.bar(x, [rt["sc"].get(k, 0) for k in x], color=st.RED, width=0.8, label="with a score")
    ax.set_ylabel("Models")
    ax.legend(fontsize=7, frameon=False, loc="upper left")
    for ax in axes:
        ax.set_xticks(ticks, tl, fontsize=7, rotation=0)


def retro_panels(rt):
    """Metrics worth a panel: the two lines differ at some month, or the best model that fits changed."""
    out = []
    for r in rt["rows"]:
        differ = any(x["e"] and x["o"] and x["e"]["model"] != x["o"]["model"] for x in r["ser"])
        if differ or r["changes"]:
            out.append(r)
    return out


def draw_retro_grid(fig, st, rt):
    """Small multiples on one 0-100 scale: running best that fits (red) and running best open model (blue), each as % of
    the best open model at the snapshot (Eq. 1)."""
    from figures import per_metric_score
    from matplotlib.lines import Line2D
    months = rt["months"]
    rows = retro_panels(rt)
    nc = 4
    nr = int(math.ceil(len(rows) / nc))
    axes = fig.subplots(nr, nc, sharex=True, sharey=True)
    x = np.arange(len(months))
    flat = list(np.array(axes).flat)
    for ax, r in zip(flat, rows):
        f = r["f"]
        ref = r["ser"][-1]["o"]["y"]
        sc = lambda v: per_metric_score(v, ref, f["kind"], f["hib"]) if v is not None else np.nan  # noqa: E731
        e = np.array([sc(v["e"]["y"]) if v["e"] else np.nan for v in r["ser"]], dtype=float)
        o = np.array([sc(v["o"]["y"]) if v["o"] else np.nan for v in r["ser"]], dtype=float)
        ax.fill_between(x, e, o, step="post", color=st.GRAY_BG, linewidth=0)
        ax.step(x, e, where="post", color=st.RED, linewidth=1.6)
        ax.step(x, o, where="post", color=st.BLUE, linewidth=1.0, linestyle=(0, (3, 1.5)))
        sub = r["sub"].split(".")[1].replace("_", " ").replace("classification detection", "classif.")
        ax.set_title(f"{sub}: {LABEL.get(r['metric'], r['metric'])}" + ("*" if r["under"] else ""), fontsize=7.5, pad=2)
        ax.set_ylim(0, 104)
        ax.set_yticks([0, 50, 100])
        ax.tick_params(labelsize=7)
    for ax in flat[len(rows):]:
        ax.set_visible(False)
    ticks = [k for k, d in enumerate(months) if d[5:7] == "01" or k == len(months) - 1]
    for ax in flat[:len(rows)]:
        ax.set_xticks(ticks, [("Dec 26" if months[k] == "2026-12-01" else "Jan " + months[k][2:4]) for k in ticks])
    for k in range(nr):
        flat[k * nc].set_ylabel("% of best (Dec 26)", fontsize=8)
    fig.legend([Line2D([], [], color=st.RED, linewidth=1.6), Line2D([], [], color=st.BLUE, linewidth=1.0, linestyle=(0, (3, 1.5)))],
               ["best model that fits 16 GB", "best open model"], loc="outside lower center", ncol=2, fontsize=8, frameon=False)
    return flat[:len(rows)]


def plain_log(fig):
    """Log axes print 1, 10, 100 instead of mathtext powers, so figures keep the core Type-1 font only."""
    import matplotlib.ticker as mt
    for ax in fig.axes:
        for axis, sc in ((ax.xaxis, ax.get_xscale()), (ax.yaxis, ax.get_yscale())):
            if sc == "log":
                axis.set_major_formatter(mt.FuncFormatter(lambda v, _: f"{v:g}"))
                axis.set_minor_formatter(mt.NullFormatter())


def run(atlas, subs, nums, out, plt, st, save, root):
    _save = save

    def save(fig, name):
        plain_log(fig)
        _save(fig, name)

    import matplotlib as mpl
    mpl.rcParams["axes.unicode_minus"] = False   # core-14 Helvetica has no U+2212
    rows = score_rows(atlas)
    cmap = st.seq_cmap()

    sc = scaling(rows, nums)
    scaling_table(sc, out / "tab_x_scaling.tex")
    fig = plt.figure(figsize=(st.FULL, 4.0), layout="constrained")
    axes = draw_scaling(fig, st, sc, cmap)
    st.panel_labels(axes)
    save(fig, "fig_x_scaling")

    lag = edge_lag(rows, nums)
    lag_table(lag, out / "tab_x_lag.tex")
    fig, axes = plt.subplots(2, 3, figsize=(st.FULL, 4.0), layout="constrained")
    draw_lag(list(axes.flat), st, lag)
    h, l = axes.flat[0].get_legend_handles_labels()
    fig.legend(h[:2], l[:2], loc="outside lower center", ncol=2, fontsize=8, frameon=False)
    st.panel_labels(list(axes.flat))
    save(fig, "fig_x_lag")

    ret = load_retention(root)
    pts = memory_points(ret, atlas)
    pairs = memory_budget(pts, nums)
    if pts:
        fig, axes = plt.subplots(1, 3, figsize=(st.FULL, 3.0), layout="constrained", gridspec_kw={"width_ratios": [1.2, 0.8, 1.1]})
        draw_memory(axes, st, pts, pairs)
        h0, l0 = axes[0].get_legend_handles_labels()
        h1, l1 = axes[1].get_legend_handles_labels()
        fig.legend(h0 + h1, l0 + l1, loc="outside lower center", ncol=8, fontsize=7.5, frameon=False,
                   handletextpad=0.3, columnspacing=0.9)
        st.panel_labels(axes)
        save(fig, "fig_x_memory")

    pr = retention_predictors(ret, nums)
    if pr:
        fig, axes = plt.subplots(1, 3, figsize=(st.FULL, 2.4), layout="constrained")
        draw_predictors(axes, st, pr, ret)
        st.panel_labels(axes)
        save(fig, "fig_x_predictors")

    by_year, eff, effd = license_analysis(atlas, rows, nums)
    fig, axes = plt.subplots(1, 3, figsize=(st.FULL, 2.5), layout="constrained", gridspec_kw={"width_ratios": [1, 0.9, 1.2]})
    h, l = draw_license(axes, st, by_year, eff, atlas, effd)
    fig.legend(h, l, loc="outside lower center", ncol=5, fontsize=8, frameon=False)
    st.panel_labels(axes)
    save(fig, "fig_x_license")

    spd = speed_choice(atlas, rows, nums)
    oth = other_speed(atlas, nums)
    fig, axes = plt.subplots(1, 3, figsize=(st.FULL, 2.4), layout="constrained", gridspec_kw={"width_ratios": [1, 1, 1.15]})
    draw_speed(axes, st, spd, oth)
    st.panel_labels(axes)
    save(fig, "fig_x_speed")

    eco = ecosystem(atlas, nums)
    fig, axes = plt.subplots(1, 3, figsize=(st.FULL, 2.5), layout="constrained", gridspec_kw={"width_ratios": [1.1, 0.9, 1.0]})
    draw_ecosystem(axes, st, *eco)
    st.panel_labels(axes)
    save(fig, "fig_x_ecosystem")

    sensitivity(atlas, subs, nums, out / "tab_x_sens.tex")
    recall_check(atlas, subs, root, nums, out / "tab_x_recall.tex")
    resolved_headline(atlas, subs, root, nums, out / "tab_x_resolved.tex")
    sc_ = sens_curves(atlas, subs, nums)
    fig, axes = plt.subplots(1, 3, figsize=(st.FULL, 2.6), layout="constrained")
    draw_sens(axes, st, sc_)
    h, l = axes[0].get_legend_handles_labels()
    fig.legend(h, l, loc="outside lower center", ncol=len(l), fontsize=8, frameon=False)
    st.panel_labels(axes)
    save(fig, "fig_x_sens")
    failures(atlas, root, nums, out / "tab_x_fail.tex")
    popularity(atlas, root, nums, out / "tab_x_pop.tex")
    freshness(atlas, nums, out / "tab_x_fresh.tex")
    rvs = real_vs_sim(root, nums)
    if len(rvs) >= 3:
        fig, axes = plt.subplots(1, 3, figsize=(st.FULL, 2.5), layout="constrained")
        draw_real_vs_sim(axes, st, rvs)
        st.panel_labels(axes)
        save(fig, "fig_x_realsim")

    par = pareto(atlas, rows, nums, out / "tab_x_pareto.tex")
    if par:
        fig, axes = plt.subplots(1, 3, figsize=(st.FULL, 2.6), layout="constrained", gridspec_kw={"width_ratios": [1, 1, 1.15]})
        draw_pareto(axes, st, par)
        st.panel_labels(axes)
        save(fig, "fig_x_pareto")
    fe = family_effects(ret, atlas, root, nums, out / "tab_x_family.tex")
    if fe["text"]:
        fig, axes = plt.subplots(1, 3, figsize=(st.FULL, 2.6), layout="constrained", gridspec_kw={"width_ratios": [1, 1.1, 1]})
        draw_family(axes, st, fe)
        st.panel_labels(axes)
        save(fig, "fig_x_family")
    derivatives(atlas, rows, nums, out / "tab_x_deriv.tex")
    sub1b(frontier_points(atlas, subs), nums, out / "tab_x_sub1b.tex")
    rt = retrospective(atlas, subs, nums, out / "tab_x_retro.tex")
    if rt["rows"]:
        fig, axes = plt.subplots(1, 3, figsize=(st.FULL, 2.4), layout="constrained")
        draw_retro(axes, st, rt)
        st.panel_labels(axes)
        save(fig, "fig_x_retro")
        nums.set("x.retro.panels", len(retro_panels(rt)))
        fig = plt.figure(figsize=(st.FULL, 1.45 * math.ceil(len(retro_panels(rt)) / 4) + 0.4), layout="constrained")
        draw_retro_grid(fig, st, rt)
        save(fig, "fig_x_retro_grid")
    saturation(rows, nums, out / "tab_x_saturation.tex")
    toolkit(atlas, subs, nums, out / "tab_x_toolkit.tex")
    worked_queries(atlas, nums, out / "tab_x_queries.tex")
