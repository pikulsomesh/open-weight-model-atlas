"""RQ2 figures in the atlas-figures style (paper/style.py). Called by rq2_quant.py; existing data only.

  fig_acl_quant              main figure, 2 x 3, full ACL width (6.3 in):
                             A MC retention vs actual bits per weight; B Q4_K_M - Q8_0 by task; C embedding
                             retention curves (share of models keeping >= x%); D ranking agreement (Kendall tau-b);
                             E blind Claude-judge Q4 win rate per model; F equivalence (90% CI vs +-1 / +-2 points).
  fig_acl_rq2_app_ifeval     appendix: per-model IFEval Q8_0 vs Q4_K_M dumbbells, paired change, judge win rate.
  fig_acl_rq2_app_ladder     appendix: MC ladder per model (retention on top, KL divergence below).

ASCII labels only (the PDF core fonts have no U+2212 minus or arrow glyphs).
"""
from __future__ import annotations

import gzip
import json
import math
import statistics
import sys
from collections import defaultdict
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
QJ = ROOT / "paper-acl/generated/qjudge"


# ------------------------------------------------------------------------------------------------ data
def judge_per_model():
    """Per-model Q4_K_M win rate of the blind pairwise judge (rep 0, both orders, differing outputs only), with
    the same bootstrap (seed 20261214, 2,000 draws) as paper-acl/analyses/qjudge/fig_qj.py. None if absent."""
    if not (QJ / "judgments.jsonl.gz").exists():
        return None
    sys.path.insert(0, str(ROOT / "paper-acl/analyses/qjudge"))
    from analyze import VAL, q4_score  # noqa: E402

    pairs = [json.loads(l) for l in gzip.open(QJ / "pairs.jsonl.gz", "rt")]
    g = defaultdict(list)
    for l in gzip.open(QJ / "judgments.jsonl.gz", "rt"):
        j = json.loads(l)
        if j.get("verdict") in VAL and j["rep"] == 0:
            g[j["i"]].append(0.5 + 0.5 * np.sign(q4_score(j["order"], j["verdict"])))
    bym = defaultdict(list)
    for i, p in enumerate(pairs):
        if p["kind"] == "differ" and g.get(i):
            bym[p["model_id"]].append(np.mean(g[i]))
    rng = np.random.default_rng(20261214)
    rows = {}
    for m, v in bym.items():
        v = np.array(v)
        bs = [rng.choice(v, len(v)).mean() for _ in range(2000)]
        rows[m] = (100 * v.mean(), 100 * np.percentile(bs, 2.5), 100 * np.percentile(bs, 97.5), len(v))
    summ = json.loads((QJ / "summary.json").read_text()) if (QJ / "summary.json").exists() else {}
    pooled = tuple(float(summ[k]) for k in ("acl.qj.wr.differ", "acl.qj.wr.differ.lo", "acl.qj.wr.differ.hi")) \
        if all(k in summ for k in ("acl.qj.wr.differ", "acl.qj.wr.differ.lo", "acl.qj.wr.differ.hi")) else None
    return rows, pooled


def short_name(mid):
    n = mid.split("/")[-1]
    for s in ("-Instruct", "-instruct", "-it", "-Chat", "-chat"):
        n = n.replace(s, "")
    return n[:22]


def plain_log(ax, axis="y"):
    from matplotlib.ticker import FuncFormatter, NullFormatter
    f = FuncFormatter(lambda v, _: f"{v:g}")
    (ax.yaxis if axis == "y" else ax.xaxis).set_major_formatter(f)
    (ax.yaxis if axis == "y" else ax.xaxis).set_minor_formatter(NullFormatter())


def PREC_COL(bits, st):
    """One precision colour across panels: 8 bit blue, 4-6 bit red, below 4 bit dark gray."""
    return st.BLUE if bits >= 8 else (st.RED if bits >= 4 else st.GRAY_DARK)


# ------------------------------------------------------------------------------------------------ main
def draw_main(res, st, plt, eq, which="main"):
    """main: A ladder, B per-task change, C embeddings, D judge (1 x 4). app: rank agreement and IFEval vs size."""
    plt.rcParams["axes.unicode_minus"] = False
    # six panels at 6.3 in: labels one step down from the atlas default (9 pt labels, 8 pt ticks) so that every
    # panel keeps its plot area; panel letters stay at the style's size
    plt.rcParams.update({"axes.labelsize": 9, "xtick.labelsize": 8, "ytick.labelsize": 8, "legend.fontsize": 8})
    # exact design size (saved without tight bbox): the paper includes it at \textwidth, so 9/8 pt print true
    axA = axB = axC = axD = axE = axF = None
    if which == "main":
        fig = plt.figure(figsize=(6.3, 2.45), layout="constrained")
        fig.get_layout_engine().set(w_pad=0.03, h_pad=0.02, wspace=0.03, rect=(0, 0, 0.99, 1))
        # 3 panels: the judge panel (outputs of the first, two-build runs) lives in the IFEval appendix figure
        gs = fig.add_gridspec(1, 3, width_ratios=[1.0, 1.35, 1.1])
        axA, axB, axC = (fig.add_subplot(gs[0, i]) for i in range(3))
    else:
        fig = plt.figure(figsize=(6.3, 2.45), layout="constrained")
        fig.get_layout_engine().set(w_pad=0.03, h_pad=0.02, wspace=0.05, rect=(0, 0, 0.99, 1))
        gs = fig.add_gridspec(1, 2, width_ratios=[1.1, 1])
        axD, axF = (fig.add_subplot(gs[0, i]) for i in range(2))
    small = 8

    # A: MC retention against actual bits per weight -----------------------------------------------
    if axA is not None:
        pts = [p for p in res["mc"] if p["ret"] is not None]
        by_m = defaultdict(list)
        for p in pts:
            by_m[p["model"]].append(p)
        for m, ps in by_m.items():
            ps.sort(key=lambda p: -p["bpw"])
            bf = ps[0]["stratum"] == "bf16"
            col = st.GRAY_LIGHT
            xs, ys = [p["bpw"] for p in ps], [max(-5, p["ret"]) for p in ps]
            axA.plot(xs, ys, lw=0.5, alpha=0.6, color=col, ls="-" if bf else (0, (2, 1.5)), zorder=1)
            axA.scatter(xs, ys, s=4, color=col, zorder=2, lw=0, marker="o" if bf else "s")
        for stratum, ls, mk, lab in (("bf16", "-", "o", "<=4B"), ("q8", (0, (3, 1.5)), "s", "7-8B")):
            xs, ys = [], []
            for c in (8, 6, 5, 4, 3, 2, 1):
                L = res["ladder"].get((stratum, c))
                if L and L["ret"] is not None:
                    xs.append(L["bpw"]); ys.append(L["ret"])
                    if not math.isnan(L["rlo"]):
                        axA.plot([L["bpw"]] * 2, [L["rlo"], L["rhi"]], color=PREC_COL(c, st), lw=1.1, zorder=3)
            axA.plot(xs, ys, color=st.INK, lw=1.3, ls=ls, zorder=4)
            axA.scatter(xs, ys, s=22, marker=mk, c=[PREC_COL(c, st) for c in (8, 6, 5, 4, 3, 2, 1)
                                                    if res["ladder"].get((stratum, c)) and res["ladder"][(stratum, c)]["ret"] is not None],
                        edgecolor="white", lw=0.5, zorder=5)
            axA.plot([], [], color=st.INK, ls=ls, marker=mk, ms=4, mfc=st.GRAY_DARK, mec="white", label=lab)
        axA.axhline(95, color=st.GREY, lw=0.7, ls=(0, (4, 2)), zorder=0)
        axA.text(9.2, 89, "95%", fontsize=small, color=st.GRAY_DARK, ha="left", va="top")
        axA.set_xlim(9.4, 2.0); axA.set_ylim(-8, 120)
        axA.set_xticks([8, 6, 4, 3, 2])
        axA.set_xlabel("Actual bits per weight")
        axA.set_ylabel("MC retained (%)")
        axA.legend(loc="lower left", fontsize=small, handlelength=1.2, borderaxespad=0.1, labelspacing=0.2,
                   handletextpad=0.3, frameon=False)

    # B: Q4_K_M - Q8_0 by task (horizontal): model-level paired changes, median + bootstrap 95% CI, n per task -------
    if axB is not None:
        tt = [x for x in res["tasktype"] if x.get("fig", True)]
        worst_B = None
        rng = np.random.default_rng(1)
        yB = np.arange(len(tt))[::-1]
        for yi, x in zip(yB, tt):
            v = np.asarray(x["v"])
            gen = x["kind"].startswith("generation")
            col = st.GRAY_DARK
            if len(v) == 1:       # GPQA: one model, paired over items
                axB.errorbar(v[0], yi, xerr=[[v[0] - x["lo"]], [x["hi"] - v[0]]], fmt="D", ms=3.8, color=col, mec="white",
                             mew=0.5, elinewidth=1.1, capsize=1.8, zorder=4)
                axB.text(x["hi"] + 0.4 if x["hi"] < 0 else x["lo"] - 0.4, yi, "1 model", fontsize=small,
                         color=st.GRAY_DARK, ha="left" if x["hi"] < 0 else "right", va="center")
                continue
            axB.scatter(v, yi + 0.1 + rng.uniform(-0.15, 0.15, len(v)), s=6, color=col, alpha=0.6, edgecolor="none",
                        zorder=3)
            if "lo" in x and not math.isnan(x["lo"]):
                axB.plot([x["lo"], x["hi"]], [yi - 0.28] * 2, color=st.INK, lw=1.3, zorder=5, solid_capstyle="butt")
            axB.plot([x["med"]] * 2, [yi - 0.4, yi - 0.16], color=st.INK, lw=1.6, zorder=6)
            if x["task"] == "IFEval":    # the worst IFEval pair
                k = int(np.argmin(v))
                nm = short_name(res["if_same"][k]["model"]) if res.get("if_same") and len(res["if_same"]) == len(v) else ""
                worst_B = (f"{nm}\n{v[k]:.1f}" if nm else f"{v[k]:.1f}", yi + 0.5)
                axB.scatter([v[k]], [yi + 0.1], s=14, color=st.RED_DARK, edgecolor="white", lw=0.4, zorder=7)
        axB.axvline(0, color=st.GRAY_DARK, lw=0.8, zorder=1)
        axB.set_title("measured, within-model", loc="right", fontsize=small, color=st.GRAY_DARK, pad=3)
        lab = {"ARC-C": "ARC-C", "HellaSwag": "HSwag", "WinoGrande": "Wino", "IFEval": "IFEval",
               "SciFact nDCG": "SciFact", "GPQA no think": "GPQA off", "GPQA think": "GPQA on"}
        axB.set_yticks(yB)
        axB.set_yticklabels([f"{lab.get(x['task'], x['task'])} n={len(x['v'])}" if len(x["v"]) > 1
                             else f"{lab.get(x['task'], x['task'])} n=1" for x in tt], fontsize=small)
        axB.tick_params(axis="y", length=0)
        axB.set_ylim(-0.7, len(tt) - 0.4)
        axB.set_xlabel("Q4 - Q8 (points)")
        lo = min(min(x["v"]) for x in tt) - 1
        axB.set_xlim(max(lo - 2.5, -22), max(4, max(max(x["v"]) for x in tt) + 1))
        if worst_B:   # the worst IFEval pair, labelled inside the axes at the left edge (row of its point)
            axB.text(axB.get_xlim()[0] + 0.3, worst_B[1], worst_B[0], fontsize=small, color=st.RED_DARK,
                     ha="left", va="center", linespacing=0.95)

    # C: embedding retention curves --------------------------------------------------------------
    if axC is not None:
        emb = res["emb"]
        # 8-bit blue, 4-bit red; dashed = run-time activation quantization, solid = weight-only
        curves = [("int8", st.BLUE, (0, (3, 1.5)), "int8 dyn.\n(act.)"), ("w8", st.BLUE_LIGHT, "-", "W8"),
                  ("w4", st.RED_LIGHT, "-", "W4"), ("gguf", st.RED_DARK, "-", "GGUF Q4")]
        xs = np.linspace(15, 112, 600)
        for key, col, ls, name in curves:
            if key == "gguf":
                r = [100 * x["Q4_K_M"] / x["ref"] for x in emb["gguf"] if "Q4_K_M" in x]
            else:
                r = [x["ret"] for x in emb.get(key, [])]
            if not r:
                continue
            r = np.asarray(r)
            axC.plot(xs, [100 * np.mean(r >= v) for v in xs], color=col, ls=ls, lw=1.5, zorder=3)
            lab_y = {"int8": 66, "w8": 38, "w4": 26, "gguf": 14}[key]     # direct labels, no legend box
            axC.text(18, lab_y, f"{name} {len(r)}", color=col if key != "w8" else st.BLUE, fontsize=small,
                     ha="left", va="center", linespacing=0.95)
        axC.axvline(95, color=st.GREY, lw=0.7, ls=(0, (4, 2)), zorder=1)
        axC.set_xlim(15, 112); axC.set_ylim(0, 102)
        axC.set_xticks([20, 60, 100])
        axC.set_xlabel("x: nDCG kept (%)")
        axC.set_ylabel("Models >= x (%)")
        axC.text(18, 50, "weight-only:", color=st.GRAY_DARK, fontsize=small, ha="left", va="center")

    # D: ranking agreement -----------------------------------------------------------------------
    if axD is not None:
        rk = [r for r in res["ranks"] if r.get("fig", True)]
        y = np.arange(len(rk))[::-1]
        for yi, r in zip(y, rk):
            e = r["name"].startswith(("Emb", "Rer"))
            col = st.BLUE if e else st.RED
            axD.plot([r["lo"], r["hi"]], [yi, yi], color=col, lw=1.2, zorder=2)
            axD.scatter(r["tau"], yi, s=16, color=col, marker="s" if e else "o", edgecolor="white", lw=0.5, zorder=3)
            axD.text(1.01, yi, f"{r['n']}", fontsize=small, va="center", ha="left", color=st.GRAY_DARK,
                     transform=axD.get_yaxis_transform())
        names = {"IFEval Q8_0 to Q4_K_M": "IFEval Q8->Q4", "MC BF16 to Q4_K_M": "MC BF16->Q4",
                 "MC BF16 to Q2_K": "MC BF16->Q2", "MC Q8_0 to Q4_K_M": "MC Q8->Q4", "MC Q8_0 to Q2_K": "MC Q8->Q2"}
        axD.set_yticks(y)
        def dname(nm):
            if nm in names:
                return names[nm]
            if nm.startswith("Emb"):
                return "Emb. " + ("GGUF Q4" if "GGUF" in nm else "W4 sim." if "W4" in nm else "W8 sim." if "W8" in nm
                                  else "int8 dyn.")
            if nm.startswith("Rer"):
                return "Rerank int8 dyn."
            return nm.replace(" to ", "->")
        axD.set_yticklabels([dname(r["name"]) for r in rk], fontsize=small)
        axD.tick_params(axis="y", length=0)
        axD.axvline(1, color=st.GREY, lw=0.7, ls=(0, (4, 2)))
        axD.set_xlim(min(0.0, min(r["lo"] for r in rk) - 0.05), 1.0)
        axD.set_xlabel("Kendall tau-b (n at right)")

    # E: judge win rate per model ----------------------------------------------------------------
    if axE is not None:
        jm = judge_per_model()
        if jm:
            rows, pooled = jm
            rr = sorted(rows.items(), key=lambda kv: kv[1][0])
            xe = np.arange(len(rr))
            if pooled:
                axE.axhspan(pooled[1], pooled[2], color=st.GRAY_LIGHT, alpha=0.5, lw=0, zorder=0)
                axE.axhline(pooled[0], color=st.GRAY_DARK, lw=1.0, zorder=1)
                axE.text(len(rr) - 0.5, 27.0, f"pooled {pooled[0]:.0f}%\n[{pooled[1]:.0f}, {pooled[2]:.0f}]",
                         color=st.GRAY_DARK, fontsize=small, ha="right", va="bottom")
            for xi, (m, (w, lo_, hi_, n)) in zip(xe, rr):
                sig = hi_ < 50
                axE.plot([xi, xi], [lo_, hi_], color=st.RED if sig else st.GRAY_LIGHT, lw=1.1, zorder=2)
                axE.plot(xi, w, "o", ms=3.2, color=st.RED if sig else st.GRAY_DARK, mfc=st.RED if sig else "white",
                         mew=0.8, zorder=3)
            axE.axhline(50, color=st.GREY, lw=0.7, ls=(0, (4, 2)), zorder=1)
            axE.text(-0.4, 50.8, "50%", fontsize=small, color=st.GRAY_DARK, ha="left", va="bottom")
            axE.set_xticks([])
            axE.set_xlim(-0.8, len(rr) - 0.2)
            axE.set_xlabel(f"{len(rr)} IFEval models;\n2-build first runs")
            axE.set_ylabel("Judge: Q4 wins (%)")

    # F: IFEval paired change against model size ------------------------------------------------------------
    if axF is not None:
        pr = [q for q in (res.get("if_same") or res["if"]) if q.get("size")]
        xs_ = np.array([q["size"] for q in pr]); ys_ = np.array([q["d"] for q in pr])
        for q in pr:
            axF.plot([q["size"]] * 2, [q.get("lo", q["d"] - q["half"]), q.get("hi", q["d"] + q["half"])], color=st.GRAY_LIGHT, lw=0.9, zorder=1)
        axF.scatter(xs_, ys_, s=14, color=st.RED, edgecolor="white", lw=0.4, zorder=3)
        axF.axhline(0, color=st.GREY, lw=0.7, ls=(0, (4, 2)), zorder=0)
        for lo_b, hi_b in ((0, 2), (2, 4), (4, 99)):     # size-band medians (keys acl.rq2.if.size.*)
            g = ys_[(xs_ >= lo_b) & (xs_ < hi_b)]
            if len(g):
                xl = (max(lo_b, xs_.min() * 0.9), min(hi_b, xs_.max() * 1.1))
                axF.plot(xl, [np.median(g)] * 2, color=st.RED_DARK, lw=1.6, zorder=4)
        rho = eq.get("_ifsizerho")
        axF.set_xscale("log")
        plain_log(axF, "x")
        axF.set_xticks([0.5, 1, 2, 4, 8])
        axF.set_xlabel("Parameters (B, log)")
        axF.set_ylabel("IFEval Q4 - Q8 (pts)")
        axF.set_ylim(-11, 10)
        if rho is not None:
            axF.text(0.03, 0.98, f"rho = {rho:+.2f}, n = {len(pr)}", transform=axF.transAxes,
                     fontsize=small, color=st.GRAY_DARK, ha="left", va="top")

    used = [ax for ax in (axA, axB, axC, axE, axD, axF) if ax is not None]
    for ax in used:
        ax.grid(False)
    st.panel_labels(used)
    return fig


# ------------------------------------------------------------------------------------------------ appendix
def draw_app_ifeval(res, st, plt):
    plt.rcParams["axes.unicode_minus"] = False
    plt.rcParams.update({"axes.labelsize": 9, "xtick.labelsize": 8, "ytick.labelsize": 8, "legend.fontsize": 7})
    pairs = sorted(res.get("if_same") or res["if"], key=lambda p: -p["d"])     # largest loss at the top
    jm = judge_per_model()
    jrows = jm[0] if jm else {}
    fig = plt.figure(figsize=(6.3, 4.6), layout="constrained")
    gs = fig.add_gridspec(1, 3, width_ratios=[1.6, 1, 1])
    axA = fig.add_subplot(gs[0])
    axB = fig.add_subplot(gs[1], sharey=axA)
    axC = fig.add_subplot(gs[2], sharey=axA)
    y = np.arange(len(pairs))
    for yi, p in zip(y, pairs):
        sc = 100 if p["q8"] <= 1.5 else 1                 # fractions or points
        q8, q4 = sc * p["q8"], sc * p["q4"]
        axA.plot([q8, q4], [yi, yi], color=st.GRAY_LIGHT, lw=1.6, zorder=1)
        axA.plot(q8, yi, "o", ms=4, color=st.BLUE, zorder=3, mec="white", mew=0.4)
        axA.plot(q4, yi, "o", ms=4, color=st.RED, zorder=3, mec="white", mew=0.4)
    axA.plot([], [], "o", color=st.BLUE, ms=4, label="Q8_0")
    axA.plot([], [], "o", color=st.RED, ms=4, label="Q4_K_M")
    axA.legend(loc="lower left", bbox_to_anchor=(0, 1.0), ncol=2, fontsize=7, handletextpad=0.2, borderaxespad=0.1)
    axA.set_yticks(y)
    axA.set_yticklabels([short_name(p["model"]) for p in pairs], fontsize=6.5)
    axA.tick_params(axis="y", length=0)
    axA.set_xlabel("IFEval score (%)")
    for yi, p in zip(y, pairs):
        d, h = p["d"], p["half"]
        lo_, hi_ = p.get("lo", d - h), p.get("hi", d + h)
        beyond = lo_ > 0 or hi_ < 0
        col = st.RED if d < 0 else st.BLUE
        axB.plot([lo_, hi_], [yi, yi], color=col if beyond else st.GRAY_LIGHT, lw=1.1, zorder=2)
        axB.plot(d, yi, "o", ms=3.4, color=col, mfc=col if beyond else "white", mew=0.8, zorder=3)
    axB.axvline(0, color=st.GREY, lw=0.7, ls=(0, (4, 2)))
    med = statistics.median(p["d"] for p in pairs)
    tif = next((x for x in res["tasktype"] if x["task"] == "IFEval"), {})
    if tif.get("lo") is not None and not math.isnan(tif["lo"]):
        axB.axvspan(tif["lo"], tif["hi"], color=st.RED_LIGHT, alpha=0.35, lw=0, zorder=0)
    axB.axvline(med, color=st.RED_DARK, lw=1.0)
    ci = f" [{tif['lo']:+.1f}, {tif['hi']:+.1f}]" if tif.get("lo") is not None else ""
    axB.set_xlabel(f"Q4 - Q8 (points)\nmedian {med:+.1f}{ci}, n = {len(pairs)}")
    axB.tick_params(axis="y", labelleft=False, length=0)
    for yi, p in zip(y, pairs):
        r = jrows.get(p["model"])
        if not r:
            continue
        w, lo_, hi_, n = r
        sig = hi_ < 50
        axC.plot([lo_, hi_], [yi, yi], color=st.RED if sig else st.GRAY_LIGHT, lw=1.1, zorder=2)
        axC.plot(w, yi, "o", ms=3.4, color=st.RED if sig else st.GRAY_DARK, mfc=st.RED if sig else "white", mew=0.8,
                 zorder=3)
    axC.axvline(50, color=st.GREY, lw=0.7, ls=(0, (4, 2)))
    axC.set_xlabel("Judge: Q4 wins (%)\n2-build first runs")
    axC.tick_params(axis="y", labelleft=False, length=0)
    axA.set_ylim(-0.6, len(pairs) - 0.4)
    for ax in (axA, axB, axC):
        ax.grid(False)
    st.panel_labels([axA, axB, axC])
    return fig


def draw_app_ladder(res, st, plt):
    plt.rcParams["axes.unicode_minus"] = False
    plt.rcParams.update({"axes.labelsize": 8, "xtick.labelsize": 7, "ytick.labelsize": 7})
    pts = res["mc"]
    by_m = defaultdict(list)
    for p in pts:
        by_m[p["model"]].append(p)
    order = sorted(by_m, key=lambda m: (by_m[m][0]["stratum"] != "bf16", by_m[m][0]["size"] or 99, m))
    n = len(order)
    ncol = 6
    nblk = math.ceil(n / ncol)
    fig = plt.figure(figsize=(6.3, 2.05 * nblk + 0.2), layout="constrained")
    gs = fig.add_gridspec(2 * nblk, ncol, height_ratios=[1.25, 1] * nblk)
    tops = []
    kmin = min((p["kld"] for p in pts if p["kld"]), default=1e-4)
    kmax = max((p["kld"] for p in pts if p["kld"]), default=10)
    for i, m in enumerate(order):
        b, c = divmod(i, ncol)
        axT = fig.add_subplot(gs[2 * b, c])
        axK = fig.add_subplot(gs[2 * b + 1, c], sharex=axT)
        ps = sorted(by_m[m], key=lambda p: -p["bpw"])
        bf = ps[0]["stratum"] == "bf16"
        col = st.RED if bf else st.BLUE
        mk = "o" if bf else "s"
        r = [(p["bpw"], p["ret"]) for p in ps if p["ret"] is not None]
        if r:
            axT.plot(*zip(*r), color=col, lw=1.0, marker=mk, ms=2.6, mec="white", mew=0.3)
        axT.axhline(95, color=st.GREY, lw=0.6, ls=(0, (4, 2)))
        axT.set_ylim(-10, 115)
        axT.set_title(short_name(m)[:16], fontsize=6.5, pad=2, color=st.INK if bf else st.BLUE)
        axT.tick_params(labelbottom=False, labelsize=6.5)
        k = [(p["bpw"], p["kld"]) for p in ps if p["kld"]]
        if k:
            axK.plot(*zip(*k), color=st.GRAY_DARK, lw=1.0, marker=mk, ms=2.6, mec="white", mew=0.3)
        axK.set_yscale("log")
        axK.set_ylim(kmin / 2, kmax * 2)
        plain_log(axK)
        axK.set_xlim(9.4, 2.0)
        axK.set_xticks([8, 6, 4, 2])
        axK.tick_params(labelsize=6.5)
        if c == 0:
            axT.set_ylabel("Retained (%)", fontsize=7)
            axK.set_ylabel("KLD (nats)", fontsize=7)
        else:
            axT.tick_params(labelleft=False)
            axK.tick_params(labelleft=False)
        if b == nblk - 1 or i + ncol >= n:
            axK.set_xlabel("Actual bpw", fontsize=7)
        for ax in (axT, axK):
            ax.grid(False)
        tops.append(axT)
    st.panel_labels(tops)
    return fig
