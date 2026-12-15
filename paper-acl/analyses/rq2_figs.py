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


# ------------------------------------------------------------------------------------------------ main
def draw_main(res, st, plt, eq):
    plt.rcParams["axes.unicode_minus"] = False
    # six panels at 6.3 in: labels one step down from the atlas default (9 pt labels, 8 pt ticks) so that every
    # panel keeps its plot area; panel letters stay at the style's size
    plt.rcParams.update({"axes.labelsize": 9, "xtick.labelsize": 8, "ytick.labelsize": 8, "legend.fontsize": 8})
    # exactly 6.3 x 3.9 in (saved without tight bbox): the paper includes it at \textwidth, so 9/8 pt print true
    fig = plt.figure(figsize=(6.3, 3.9), layout="constrained")
    fig.get_layout_engine().set(w_pad=0.04, h_pad=0.02, wspace=0.02, hspace=0.04, rect=(0, 0, 0.985, 1))
    gs = fig.add_gridspec(2, 3, width_ratios=[1, 1, 1])
    axA, axB, axC = (fig.add_subplot(gs[0, i]) for i in range(3))
    axD, axE, axF = (fig.add_subplot(gs[1, i]) for i in range(3))
    small = 8

    # A: MC retention against actual bits per weight -----------------------------------------------
    pts = [p for p in res["mc"] if p["ret"] is not None]
    by_m = defaultdict(list)
    for p in pts:
        by_m[p["model"]].append(p)
    for m, ps in by_m.items():
        ps.sort(key=lambda p: -p["bpw"])
        bf = ps[0]["stratum"] == "bf16"
        col = st.RED_LIGHT if bf else st.BLUE_LIGHT
        xs, ys = [p["bpw"] for p in ps], [max(-5, p["ret"]) for p in ps]
        axA.plot(xs, ys, lw=0.5, alpha=0.6, color=col, ls="-" if bf else (0, (2, 1.5)), zorder=1)
        axA.scatter(xs, ys, s=4, color=col, zorder=2, lw=0, marker="o" if bf else "s")
    for stratum, col, mk, lab in (("bf16", st.RED, "o", "<=4B vs BF16"), ("q8", st.BLUE, "s", "7-8B vs Q8_0")):
        xs, ys = [], []
        for c in (8, 6, 5, 4, 3, 2, 1):
            L = res["ladder"].get((stratum, c))
            if L and L["ret"] is not None:
                xs.append(L["bpw"]); ys.append(L["ret"])
                if not math.isnan(L["rlo"]):
                    axA.plot([L["bpw"]] * 2, [L["rlo"], L["rhi"]], color=col, lw=1.1, zorder=3)
        axA.plot(xs, ys, color=col, lw=1.6, marker=mk, ms=4, zorder=4, label=lab, mec="white", mew=0.5)
    axA.axhline(95, color=st.GREY, lw=0.7, ls=(0, (4, 2)), zorder=0)
    axA.text(9.2, 89, "95%", fontsize=small, color=st.GRAY_DARK, ha="left", va="top")
    axA.set_xlim(9.4, 2.0); axA.set_ylim(-8, 120)
    axA.set_xticks([8, 6, 4, 3, 2])
    axA.set_xlabel("Actual bits per weight")
    axA.set_ylabel("MC retained (%)")
    axA.legend(loc="lower left", fontsize=small, handlelength=1.2, borderaxespad=0.1, labelspacing=0.2,
               handletextpad=0.3, frameon=False)

    # B: Q4_K_M - Q8_0 by task -------------------------------------------------------------------
    tt = res["tasktype"]
    rng = np.random.default_rng(1)
    for j, x in enumerate(tt):
        v = np.asarray(x["v"])
        gen = x["kind"].startswith("generation")
        col = st.RED if gen else (st.BLUE if x["kind"] == "embedding" else st.GRAY_DARK)
        if len(v) == 1:
            axB.errorbar(j, v[0], yerr=[[v[0] - x["lo"]], [x["hi"] - v[0]]], fmt="D", ms=3.8, color=col, mec="white",
                         mew=0.5, elinewidth=1.1, capsize=1.8, zorder=4)
        else:
            axB.scatter(j + rng.uniform(-0.22, 0.22, len(v)), v, s=6, color=col, alpha=0.6, edgecolor="none", zorder=3)
            if "lo" in x and not math.isnan(x["lo"]):
                axB.add_patch(plt.Rectangle((j - 0.32, x["lo"]), 0.64, x["hi"] - x["lo"], color=st.GRAY_LIGHT,
                                            alpha=0.5, lw=0, zorder=2))
            axB.plot([j - 0.32, j + 0.32], [x["med"]] * 2, color=st.RED_DARK if gen else st.INK, lw=1.6, zorder=5)
    axB.axhline(0, color=st.GREY, lw=0.7, ls=(0, (4, 2)), zorder=1)
    for j, x in enumerate(tt):      # number of models per column (GPQA: one model, 198 paired items)
        axB.text(j, 1.0, str(len(x["v"])) if len(x["v"]) > 1 else "1", transform=axB.get_xaxis_transform(),
                 fontsize=small, ha="center", va="bottom", color=st.GRAY_DARK)
    lab = {"ARC-C": "ARC-C", "HellaSwag": "HSwag", "WinoGrande": "Wino", "IFEval": "IFEval",
           "SciFact nDCG": "SciFact", "GPQA no think": "GPQA off", "GPQA think": "GPQA on"}
    axB.set_xticks(range(len(tt)))
    axB.set_xticklabels([lab.get(x["task"], x["task"]) for x in tt], fontsize=small, rotation=40, ha="right",
                        rotation_mode="anchor")
    axB.set_xlim(-0.6, len(tt) - 0.4)
    axB.set_ylabel("Q4 - Q8 (points)")
    lo = min(min(x["v"]) for x in tt) - 1
    axB.set_ylim(max(lo, -22), max(4, max(max(x["v"]) for x in tt) + 1))

    # C: embedding retention curves --------------------------------------------------------------
    emb = res["emb"]
    curves = [("int8", st.BLUE, "-", "int8"), ("w8", st.GRAY_DARK, (0, (1, 1)), "W8"),
              ("w4", st.RED, "--", "W4"), ("gguf", st.RED_DARK, "-", "GGUF")]
    xs = np.linspace(50, 105, 400)
    for key, col, ls, name in curves:
        if key == "gguf":
            r = [100 * x["Q4_K_M"] / x["ref"] for x in emb["gguf"] if "Q4_K_M" in x]
        else:
            r = [x["ret"] for x in emb.get(key, [])]
        if not r:
            continue
        r = np.asarray(r)
        axC.plot(xs, [100 * np.mean(r >= v) for v in xs], color=col, ls=ls, lw=1.5,
                 label=f"{name} ({len(r)})", zorder=3)
    axC.axvline(95, color=st.GREY, lw=0.7, ls=(0, (4, 2)), zorder=1)
    axC.set_xlim(50, 105); axC.set_ylim(0, 102)
    axC.set_xticks([50, 70, 90])
    axC.set_xlabel("x: nDCG kept (%)")
    axC.set_ylabel("Models >= x (%)")
    axC.legend(loc="lower left", fontsize=small, handlelength=1.5, borderaxespad=0.1, labelspacing=0.15,
               handletextpad=0.3, frameon=False)

    # D: ranking agreement -----------------------------------------------------------------------
    rk = res["ranks"]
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
    jm = judge_per_model()
    if jm:
        rows, pooled = jm
        rr = sorted(rows.items(), key=lambda kv: kv[1][0])
        xe = np.arange(len(rr))
        if pooled:
            axE.axhspan(pooled[1], pooled[2], color=st.BLUE_LIGHT, alpha=0.35, lw=0, zorder=0)
            axE.axhline(pooled[0], color=st.BLUE, lw=1.0, zorder=1)
            axE.text(len(rr) - 0.5, 27.5, f"pooled {pooled[0]:.0f}%\n[{pooled[1]:.0f}, {pooled[2]:.0f}]",
                     color=st.BLUE, fontsize=small, ha="right", va="bottom")
        for xi, (m, (w, lo_, hi_, n)) in zip(xe, rr):
            sig = hi_ < 50
            axE.plot([xi, xi], [lo_, hi_], color=st.RED if sig else st.GRAY_LIGHT, lw=1.1, zorder=2)
            axE.plot(xi, w, "o", ms=3.2, color=st.RED if sig else st.GRAY_DARK, mfc=st.RED if sig else "white",
                     mew=0.8, zorder=3)
        axE.axhline(50, color=st.GREY, lw=0.7, ls=(0, (4, 2)), zorder=1)
        axE.text(-0.4, 50.8, "tie", fontsize=small, color=st.GRAY_DARK, ha="left", va="bottom")
        axE.set_xticks([])
        axE.set_xlim(-0.8, len(rr) - 0.2)
        axE.set_xlabel(f"{len(rr)} IFEval models, sorted")
        axE.set_ylabel("Judge: Q4 wins (%)")

    # F: equivalence -----------------------------------------------------------------------------
    sel = [("acl.rq2.eq.mc.bf16.b8", "MC 8-bit"), ("acl.rq2.eq.mc.bf16.b4", "MC 4-bit"),
           ("acl.rq2.eq.tt.arcc", "ARC-C Q4"), ("acl.rq2.eq.tt.hellaswag", "HSwag Q4"),
           ("acl.rq2.eq.tt.winogrande", "Wino Q4"), ("acl.rq2.eq.tt.ifeval", "IFEval Q4"),
           ("acl.rq2.eq.emb.ggufqfour", "Emb. GGUF Q4"), ("acl.rq2.eq.emb.w4", "Emb. W4"),
           ("acl.rq2.eq.rr", "Rerank int8"), ("acl.rq2.eq.gpqa.nothink", "GPQA off Q4")]
    sel = [(k, l) for k, l in sel if k in eq]
    yf = np.arange(len(sel))[::-1]
    axF.axvspan(-2, 2, color=st.GRAY_BG, lw=0, zorder=0)
    axF.axvspan(-1, 1, color=st.GRAY_LIGHT, alpha=0.6, lw=0, zorder=0)
    axF.axvline(0, color=st.GREY, lw=0.7, ls=(0, (4, 2)), zorder=1)
    for yi, (k, l) in zip(yf, sel):
        est, lo_, hi_, n = eq[k]
        inside1, inside2 = lo_ > -1 and hi_ < 1, lo_ > -2 and hi_ < 2
        col = st.BLUE if inside1 else (st.BLUE_LIGHT if inside2 else st.RED)
        axF.plot([max(lo_, -8), min(hi_, 4)], [yi, yi], color=col, lw=1.6, zorder=2, solid_capstyle="butt")
        axF.plot(est, yi, "o", ms=3.2, color=st.INK, zorder=3)
    axF.set_yticks(yf)
    axF.set_yticklabels([l for _, l in sel], fontsize=small)
    axF.tick_params(axis="y", length=0)
    axF.set_xlim(-8, 4)
    axF.set_xticks([-8, -4, -2, 0, 2])
    axF.set_xlabel("Change (points)")
    for ax in (axA, axB, axC, axD, axE, axF):
        ax.grid(False)
    st.panel_labels([axA, axB, axC, axD, axE, axF])
    return fig


# ------------------------------------------------------------------------------------------------ appendix
def draw_app_ifeval(res, st, plt):
    plt.rcParams["axes.unicode_minus"] = False
    plt.rcParams.update({"axes.labelsize": 9, "xtick.labelsize": 8, "ytick.labelsize": 8, "legend.fontsize": 7})
    pairs = sorted(res["if"], key=lambda p: -p["d"])     # largest loss at the top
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
        beyond = abs(d) > h
        col = st.RED if d < 0 else st.BLUE
        axB.plot([d - h, d + h], [yi, yi], color=col if beyond else st.GRAY_LIGHT, lw=1.1, zorder=2)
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
    axC.set_xlabel("Judge: Q4 wins (%)")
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
