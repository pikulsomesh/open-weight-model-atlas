"""Figures for ACL RQ3 (called from rq3_selection.main). Atlas-figures style via paper/style.py: palette, 9/11 pt,
uppercase bold panel letters top-left (style.panel_labels), ASCII-only text (core Helvetica has no U+2212 etc.).

fig_acl_selection             main, 6.3 x 3.6 in exactly (include at \\textwidth): A constraint audit, B no-score coverage, C success (shared y);
                              D gap per metric, E gains on judges the selection never saw
fig_acl_rq3_app_speed         appendix: the earlier 3-panel figure (outcomes, gap, decode speed)
fig_acl_rq3_app_audit_tier    appendix, 1 x 3 heatmaps (strategy x device tier): reserve, license, either
fig_acl_rq3_app_tolerance     appendix, 1 x 3: success vs tolerance as used, screened, and under three judges
"""
from __future__ import annotations

import numpy as np

AUD_ORDER = ["largest", "recentofficial", "topscore", "newest", "downloads", "atlas"]
OUT_ORDER = ["atlas", "topscore", "recentofficial", "largest", "newest", "downloads"]
JUDGE_ORDER = ["ifevalq8", "ifevalq4", "ndcgfp32", "ndcgw4", "hoarenaifeval", "hoifevalarena"]
JUDGE_LABEL = {"ifevalq8": "IFEval re-run, Q8_0", "ifevalq4": "IFEval re-run, Q4_K_M",
               "ndcgfp32": "SciFact nDCG, FP32", "ndcgw4": "SciFact nDCG, 4-bit",
               "hoarenaifeval": "Arena -> IFEval", "hoifevalarena": "IFEval -> Arena"}


def _style(st):
    col = {"atlas": st.RED, "recentofficial": st.RED_LIGHT, "topscore": st.GRAY_DARK, "largest": st.BLUE,
           "newest": st.GRAY, "downloads": st.BLUE_LIGHT}
    mk = {"atlas": "o", "recentofficial": "P", "topscore": "D", "largest": "s", "newest": "^", "downloads": "v"}
    return col, mk


def _rate(R, f):
    v = [f(r) for r in R]
    v = [x for x in v if x is not None]
    return (100.0 * np.mean(v), len(v)) if v else (None, 0)


def _audit_vals(op_rows, s):
    R = [r for r in op_rows if r["strat"] == s and r.get("model") is not None and not r["elo"]]
    com = [r for r in R if r["lic"] == "commercial"]
    return {"reserve": _rate(R, lambda r: not r["reserve_ok"]),
            "license": _rate(com, lambda r: not r["lic_ok"]),
            "either": _rate(R, lambda r: (not r["reserve_ok"]) or (not r["lic_ok"])),
            "noscore": _rate(R, lambda r: r.get("q") is None), "n": len(R)}


JUDGE_SHORT = {"ifevalq8": "IFEval Q8_0", "ifevalq4": "IFEval Q4_K_M", "ndcgfp32": "SciFact FP32",
               "ndcgw4": "SciFact 4-bit", "hoarenaifeval": "Arena -> IFEval", "hoifevalarena": "IFEval -> Arena"}
MAIN_W, MAIN_H = 6.3, 3.6     # printed at \textwidth (ACL, 6.3 in); no scaling in LaTeX


def _xfer_pooled(M, xpairs):
    """Pooled cross-task transfer (pairs with enough overlap, ratio targets): comparator gap minus transfer gap,
    cluster bootstrap over target metrics. Same values as acl.rq3.xfer.ratio.vs<comparator>."""
    ok = [p for p in xpairs or [] if p["ok"] and not p["elo"]]
    out = {"pairs": len(ok)}
    for c in ("largest", "downloads"):
        V = [{"metric": p["t"], "v": p[c][0] - p["xfer"][0]} for p in ok
             if p[c][0] is not None and p["xfer"][0] is not None]
        e, lo, hi, n = M.D.cluster_boot(V, lambda r: r["v"], by="metric")
        out[c] = (e, lo, hi)
    return out


def draw_main(plt, st, M, rows, op_rows, jt, xpairs=None):
    """6.3 x 3.6 in at print size; labels 9 pt, ticks/annotations 8 pt.
    Stage 1 (top row, no quality judge): A constraint audit, B no-score coverage.
    Stage 2 (bottom row, scored feasible candidates): C success, D gap per metric, E gains on unseen judges (+ the
    pooled cross-task transfer row). The joint selection is drawn as an outlined reference: it is a screen plus an
    argmax, so A = 0 and C = 100 by construction. Strategy markers beside the labels of A and C key D and E."""
    col, mk = _style(st)
    col = dict(col, atlas=st.GRAY_DARK)      # reference, not a result: drawn grey and outlined
    rc = {"axes.unicode_minus": False, "xtick.labelsize": 8, "ytick.labelsize": 8, "axes.labelsize": 9,
          "legend.fontsize": 8, "xtick.major.pad": 2, "ytick.major.pad": 2, "axes.labelpad": 2}
    JOINT = "Screen (by constr.)"
    lab = lambda s: JOINT if s == "atlas" else M.S_SHORT[s]
    with plt.rc_context(rc):
        fig = plt.figure(figsize=(MAIN_W, MAIN_H), layout="constrained")
        fig.get_layout_engine().set(w_pad=0.02, h_pad=0.02, wspace=0.03, hspace=0.02)
        top, bot = fig.subfigures(2, 1, height_ratios=[0.86, 1.14], hspace=0.0)
        for sf, t in ((top, "Stage 1: can the pick be deployed? (no quality judge)"),
                      (bot, "Stage 2: quality among scored feasible models")):
            sf.suptitle(t, fontsize=9, fontweight="bold", color=st.GRAY_DARK, x=0.5, ha="center")
        axA, axB = top.subplots(1, 2, sharey=True, gridspec_kw={"width_ratios": [1.75, 1.0]})
        axC, axD, axE = bot.subplots(1, 3, gridspec_kw={"width_ratios": [0.62, 0.78, 1.0]})
        P = M.pooled(rows)
        order = AUD_ORDER
        nrec = _audit_vals(op_rows, "recentofficial")["n"]
        ylab = [lab(s) + (f" ({nrec} cells)" if s == "recentofficial" else "") for s in order]
        nrec_sc = len({(r["tier"], r["metric"], r["lic"]) for r in P if r["strat"] == "recentofficial"
                       and r.get("q") is not None})
        ylabC = [lab(s) + (f" ({nrec_sc} cells)" if s == "recentofficial" else "") for s in order]

        def key_markers(ax):
            from matplotlib.transforms import offset_copy
            ax.tick_params(axis="y", pad=11, length=0)
            tr = offset_copy(ax.get_yaxis_transform(), fig=ax.figure, x=-6, y=0, units="points")
            for i, s in enumerate(order):
                ax.plot(0, i, transform=tr, marker=mk[s], ms=5, color=col[s], mec=col[s],
                        mfc="white" if s == "atlas" else col[s], mew=0.9 if s == "atlas" else 0.4,
                        clip_on=False, ls="")

        def ref_row(ax, i, x0=0.0):
            ax.axhspan(i - 0.45, i + 0.45, color=st.GRAY_BG, lw=0, zorder=0)

        # A: constraint audit, no quality judge
        bars = [("reserve", st.BLUE, "////", "Reserve"), ("license", st.BLUE_LIGHT, "....", "License (commercial)"),
                ("either", st.GRAY_DARK, "", "Either")]
        h = 0.27
        for i, s in enumerate(order):
            v = _audit_vals(op_rows, s)
            if s == "atlas":
                ref_row(axA, i)
                axA.text(1.0, i, "0 (screened)", va="center", ha="left", fontsize=8,
                         color=st.GRAY_DARK, style="italic")
                continue
            for j, (k, c, hatch, lb) in enumerate(bars):
                x = v[k][0]
                if x is None:
                    continue
                y = i + (j - 1) * h
                axA.barh(y, x, height=h * 0.95, color=c, hatch=hatch, edgecolor="white", lw=0.4,
                         label=lb if i == 0 else None)
                if k == "either":
                    axA.text(x + 1.2, y, f"{x:.0f}", va="center", ha="left", fontsize=8, color=st.INK)
        axA.set_yticks(range(len(order)), ylab)
        key_markers(axA)
        axA.set_ylim(len(order) - 0.5, -0.5)
        axA.set_xlim(0, 64)
        axA.set_xticks([0, 20, 40, 60])
        axA.set_xlabel("Picks breaking a constraint (%)")
        axA.legend(loc="lower right", bbox_to_anchor=(1.0, 0.06), frameon=False, handlelength=1.0,
                   handletextpad=0.4, labelspacing=0.25, borderaxespad=0.1)

        # B: coverage, picks with no score on the cell's metric (not a constraint)
        for i, s in enumerate(order):
            v = _audit_vals(op_rows, s)["noscore"][0]
            if v is None:
                continue
            if s == "atlas":
                ref_row(axB, i)
                axB.text(2, i, "0 (ranks by score)", va="center", ha="left", fontsize=8, color=st.GRAY_DARK,
                         style="italic")
                continue
            axB.hlines(i, 0, v, color=st.GRAY_LIGHT, lw=2.2)
            axB.plot(v, i, marker=mk[s], ms=5, color=col[s], ls="")
            axB.text(v + 5, i, f"{v:.0f}", va="center", ha="left", fontsize=8, color=st.INK)
        axB.set_xlim(0, 105)
        axB.set_xticks([0, 50, 100])
        axB.set_xlabel("Picks with no score (%)")
        axB.tick_params(axis="y", left=False, labelleft=False)

        # C: success on scored cells
        for i, s in enumerate(order):
            R = [r for r in P if r["strat"] == s and r.get("q") is not None]
            if not R:
                continue
            v = 100.0 * np.mean([bool(r["success"]) for r in R])
            if s == "atlas":
                ref_row(axC, i)
                axC.barh(i, v, height=0.62, facecolor="white", edgecolor=col[s], lw=1.0)
                axC.text(v / 2, i, "100 (ref.)", va="center", ha="center", fontsize=8, color=st.GRAY_DARK,
                         bbox=dict(fc="white", ec="none", pad=0.6))
                continue
            axC.barh(i, v, height=0.62, color=col[s], edgecolor="white", lw=0.4,
                     hatch="////" if s == "recentofficial" else "")
            axC.text(v + 3, i, f"{v:.0f}", va="center", ha="left", fontsize=8, color=st.INK)
        axC.set_yticks(range(len(order)), ylabC)
        key_markers(axC)
        axC.set_ylim(len(order) - 0.5, -0.5)
        axC.set_xlim(0, 112)
        axC.set_xticks([0, 50, 100])
        axC.set_xlabel("Success (%)")

        # D: mean gap to the best feasible model per metric
        ms = []
        for sub in M.LANG_SUBS:
            ms += sorted({r["metric"] for r in P if r["sub"] == sub})
        dorder = ["atlas", "topscore", "recentofficial", "largest", "newest", "downloads"]
        for i in range(len(ms)):
            if i % 2 == 0:
                axD.axhspan(i - 0.5, i + 0.5, color=st.GRAY_BG, lw=0, zorder=0)
        for j, s in enumerate(dorder):
            for i, m in enumerate(ms):
                R = [r["gap"] for r in P if r["strat"] == s and r["metric"] == m and r.get("gap") is not None]
                if R:
                    if s == "atlas":
                        axD.scatter(np.mean(R), i + (j - 2.5) * 0.12, marker="o", s=16, facecolor="white",
                                    edgecolor=col[s], lw=0.9, zorder=3)
                    else:
                        axD.scatter(np.mean(R), i + (j - 2.5) * 0.12, marker=mk[s], s=16, color=col[s], lw=0.4,
                                    edgecolor=col[s], zorder=2)
        axD.axvline(0, color=st.GREY, lw=0.8, ls=(0, (4, 2)))
        axD.set_yticks(range(len(ms)), [M.METRIC_LABEL.get(m, m).replace("Rerank nDCG@10", "Rerank")
                                        for m in ms])
        axD.tick_params(axis="y", length=0)
        axD.set_ylim(len(ms) - 0.5, -0.5)
        axD.set_xlim(-10, 70)
        axD.set_xticks([0, 30, 60])
        axD.set_xlabel("Gap to best feasible (pts)")

        # E: joint minus heuristic on judges the selection never saw (whiskers = leave-one-model-out), plus the
        # pooled cross-task transfer row (pick with another metric; whiskers = cluster bootstrap over targets)
        res = dict(jt)
        js = [k for k in JUDGE_ORDER if k in res]
        vs = [("largest", -0.22), ("downloads", 0.0), ("topscore", 0.22)]
        ylE = [JUDGE_SHORT[k] + f" (n={res[k]['models']})" for k in js]
        for i, k in enumerate(js):
            r = res[k]
            if i % 2 == 0:
                axE.axhspan(i - 0.5, i + 0.5, color=st.GRAY_BG, lw=0, zorder=0)
            for s, dy in vs:
                g = r.get(s + ".gain")
                if g is None:
                    continue
                lo, hi = r.get(s + ".gain.lo"), r.get(s + ".gain.hi")
                if lo is not None:
                    axE.hlines(i + dy, lo, hi, color=col[s], lw=1.1, zorder=2)
                axE.plot(g, i + dy, marker=mk[s], ms=4.5, color=col[s], ls="", zorder=3)
        xp = _xfer_pooled(M, xpairs)
        if xp["pairs"]:
            i = len(js)
            axE.axhline(i - 0.5, color=st.GRAY_DARK, lw=0.6)
            for s, dy in vs[:2]:
                e, lo, hi = xp[s]
                if e is None:
                    continue
                if lo is not None:
                    axE.hlines(i + dy, lo, hi, color=col[s], lw=1.1, zorder=2)
                axE.plot(e, i + dy, marker=mk[s], ms=4.5, color=col[s], ls="", zorder=3, mfc="white")
            ylE.append(f"Other-metric pick ({xp['pairs']} pairs)")
        axE.axvline(0, color=st.GREY, lw=0.8, ls=(0, (4, 2)))
        axE.set_yticks(range(len(ylE)), ylE)
        axE.tick_params(axis="y", length=0)
        axE.set_ylim(len(ylE) - 0.5, -0.5)
        axE.set_xlabel("Gain of screen+score (pts)", ha="right", x=1.0)
        st.panel_labels([axA, axB, axC, axD, axE])
    return fig


def draw_audit_tier(plt, st, M, op_rows):
    plt.rcParams["axes.unicode_minus"] = False
    fig, axes = plt.subplots(1, 3, figsize=(st.FULL, 2.6), layout="constrained", sharey=True)
    cmap = st.seq_cmap()
    tiers = M.TIERS
    for ax, (k, title) in zip(axes, (("reserve", "Reserve"),
                                      ("license", "License (commerc.)"),
                                      ("either", "Either"))):
        Z = np.full((len(AUD_ORDER), len(tiers)), np.nan)
        for i, s in enumerate(AUD_ORDER):
            for j, t in enumerate(tiers):
                R = [r for r in op_rows if r["strat"] == s and r["tier"] == t and r.get("model") is not None
                     and not r["elo"]]
                v = _audit_vals(R, s)[k][0]
                Z[i, j] = np.nan if v is None else v
        im = ax.imshow(Z, cmap=cmap, vmin=0, vmax=100, aspect="auto")
        for i in range(Z.shape[0]):
            for j in range(Z.shape[1]):
                if not np.isnan(Z[i, j]):
                    ax.text(j, i, f"{Z[i, j]:.0f}", ha="center", va="center", fontsize=6.5,
                            color="white" if Z[i, j] > 55 else st.INK)
        ax.set_xticks(range(len(tiers)), [M.TIER_LABEL[t].replace(" GB", "G") for t in tiers], fontsize=7,
                      rotation=45, ha="right", rotation_mode="anchor")
        ax.set_title(title, fontsize=8.5, loc="right")
        ax.tick_params(length=0)
        for sp in ax.spines.values():
            sp.set_visible(False)
    axes[0].set_yticks(range(len(AUD_ORDER)), [M.S_SHORT[s] for s in AUD_ORDER], fontsize=8)
    fig.colorbar(im, ax=list(axes), shrink=0.8, label="% of picks", pad=0.01)
    st.panel_labels(list(axes))
    return fig


def draw_tolerance(plt, st, M, rows, scr, ev_rows, noise):
    plt.rcParams["axes.unicode_minus"] = False
    col, mk = _style(st)
    fig, axes = plt.subplots(1, 3, figsize=(st.FULL, 2.9), layout="constrained")
    grid = np.linspace(0, 10, 41)
    order = ["atlas", "topscore", "recentofficial", "largest", "newest", "downloads"]

    def curve(RR, s, screened=False):
        R = [r for r in M.pooled(RR) if r["strat"] == s and r.get("q") is not None]
        if not R:
            return None
        return [100.0 * np.mean([(screened or r["feasible"]) and r["best_feas"] - r["q"] <= g for r in R])
                for g in grid]
    for ax, RR, scrn, title in ((axes[0], rows, False, "As used"), (axes[1], scr, True, "Given reserve + license")):
        for s in order:
            if scrn and s == "atlas":
                continue
            c = curve(RR, s, scrn)
            if c is None:
                continue
            ax.plot(grid, c, color=col[s], lw=1.4, label=M.S_SHORT[s],
                    ls="--" if s == "recentofficial" else "-")
            ax.plot(grid[::8], c[::8], marker=mk[s], ls="", color=col[s], ms=3.5)
        for x in (1, 2, 5):
            ax.axvline(x, color=st.GRAY_LIGHT, lw=0.6, zorder=0)
        ax.axvline(noise, color=st.GREY, lw=0.9, ls=(0, (4, 2)))
        ax.text(noise + 0.15, 55, "IFEval noise", fontsize=6.5, color=st.GRAY_DARK, rotation=90, va="bottom")
        ax.set_xlim(0, 10)
        ax.set_ylim(0, 104)
        ax.set_xlabel("Tolerance (pts)")
        ax.set_title(title, fontsize=9, loc="right")
    axes[0].set_ylabel("Success (% of cells)")
    axes[1].set_yticklabels([])
    h0, l0 = axes[0].get_legend_handles_labels()
    fig.legend(h0, l0, loc="outside lower center", ncol=6, fontsize=7, frameon=False, columnspacing=1.0,
               handlelength=1.6)
    # C: success under three judges of the deployed file
    labs = [("lossless", "Lossless"), ("adj", "Ret.-adj."), ("original", "16-bit")]
    w = 0.13
    for j, s in enumerate(order):
        vals = []
        for lb, _ in labs:
            R = [r for r in M.pooled(ev_rows[lb]) if r["strat"] == s and r.get("q") is not None]
            vals.append(100.0 * np.mean([bool(r["success"]) for r in R]) if R else np.nan)
        axes[2].bar(np.arange(len(labs)) + (j - 2.5) * w, vals, width=w * 0.95, color=col[s], edgecolor="white",
                    lw=0.3, hatch="////" if s == "recentofficial" else "")
    axes[2].set_xticks(range(len(labs)), [b for _, b in labs], fontsize=8)
    axes[2].set_ylim(0, 104)
    axes[2].set_ylabel("Success (% of cells)")
    axes[2].set_title("By quality judge", fontsize=9, loc="right")
    axes[2].set_xlabel("Judge of deployed file")
    st.panel_labels(list(axes))
    return fig


SEL_MAIN_W, SEL_MAIN_H = 6.3, 2.6
MAIN_ORDER = ["largest", "recentofficial", "topscore", "newest", "downloads", "atlas"]
MAIN_LABEL = {"largest": "Largest", "recentofficial": "Recent official", "topscore": "Highest score",
              "newest": "Newest", "downloads": "Most downloaded", "atlas": "Screen+score"}


def _xfer_rows(M, xpairs):
    """Pairs with enough overlap (ratio targets) and the pooled row: (label, n, xfer (e, lo, hi), largest gap)."""
    ok = [p for p in xpairs or [] if p["ok"] and not p["elo"]]
    lab = lambda m: M.METRIC_LABEL.get(m, m).replace("BigCodeBench", "BCB").replace("RULER 128k", "RULER")
    out = [(f"{lab(p['s'])} -> {lab(p['t'])}", f"n={p['models']}", p["xfer"], p["largest"][0]) for p in ok]
    Vx = [{"metric": p["t"], "v": p["xfer"][0]} for p in ok if p["xfer"][0] is not None]
    Vl = [{"metric": p["t"], "v": p["largest"][0]} for p in ok if p["largest"][0] is not None]
    ex, lx, hx, _ = M.D.cluster_boot(Vx, lambda r: r["v"], by="metric")
    el, _, _, _ = M.D.cluster_boot(Vl, lambda r: r["v"], by="metric")
    out.append(("Pooled", f"{len(ok)} pairs", (ex, lx, hx), el))
    return out


def draw_selection_main(plt, st, M, op_rows, S, xpairs, nums=None):
    """Main-text RQ3 figure, 6.3 x 2.6 in at print size (include at \\textwidth, no scaling); 8-9 pt text.
    A deployment feasibility (open pool, no quality judge): reserve and license violations as separate bars,
      'no score' as a marker; denominators printed. B success within the tolerance (scored pool, lossless),
      cluster-bootstrap CI over metrics. C exploratory cross-metric transfer: transferred pick vs screened largest.
    Screen+score is drawn grey/outlined as the by-construction reference."""
    col, mk = _style(st)
    rc = {"axes.unicode_minus": False, "xtick.labelsize": 8, "ytick.labelsize": 8, "axes.labelsize": 9,
          "legend.fontsize": 8, "xtick.major.pad": 2, "ytick.major.pad": 2, "axes.labelpad": 2,
          "axes.titlesize": 9}
    order = MAIN_ORDER
    with plt.rc_context(rc):
        fig = plt.figure(figsize=(SEL_MAIN_W, SEL_MAIN_H), layout="constrained")
        fig.get_layout_engine().set(w_pad=0.02, h_pad=0.02, wspace=0.04)
        gs = fig.add_gridspec(1, 3, width_ratios=[1.35, 0.72, 1.25])
        axA = fig.add_subplot(gs[0])
        axB = fig.add_subplot(gs[1], sharey=axA)
        axC = fig.add_subplot(gs[2])

        # A
        h = 0.36
        ylab = []
        dens = set()
        for i, s in enumerate(order):
            v = _audit_vals(op_rows, s)
            R = [r for r in op_rows if r["strat"] == s and r.get("model") is not None and not r["elo"]]
            ncom = sum(r["lic"] == "commercial" for r in R)
            dens.add((len(R), ncom))
            ylab.append(MAIN_LABEL[s] + (f" ({len(R)}/{ncom})" if s == "recentofficial" else ""))
            if s == "atlas":
                axA.axhspan(i - 0.45, i + 0.45, color=st.GRAY_BG, lw=0, zorder=0)
                axA.text(1.0, i, "0 (screened)", va="center", ha="left", fontsize=8, color=st.GRAY_DARK,
                         style="italic")
                continue
            for j, (k, c, hatch, lb) in enumerate((("reserve", st.BLUE, "////", "Reserve violated"),
                                                   ("license", st.BLUE_LIGHT, "....", "License violated"))):
                x = v[k][0] or 0.0
                y = i + (j - 0.5) * h
                axA.barh(y, x, height=h * 0.92, color=c, hatch=hatch, edgecolor="white", lw=0.4)
                word = (" reserve" if k == "reserve" else " license") if i == 0 else ""
                axA.text(x + 1.0, y, f"{x:.0f}{word}", va="center", ha="left", fontsize=7.5, color=st.INK)
            ns = v["noscore"][0]
            if ns is not None:
                axA.text(77, i, f"{ns:.0f}", va="center", ha="right", fontsize=8, color=st.RED_DARK)
        axA.set_yticks(range(len(order)), ylab)
        axA.tick_params(axis="y", length=0)
        axA.set_ylim(len(order) - 0.5, -0.5)
        axA.set_xlim(0, 80)
        axA.set_xticks([0, 20, 40])
        axA.text(77, -0.6, "no score", va="bottom", ha="right", fontsize=8, color=st.RED_DARK)
        axA.axvline(60, color=st.GRAY_LIGHT, lw=0.6, zorder=0)
        main_den = max(dens)
        axA.set_xlabel("Picks violating (%)")
        axA.text(79, len(order) - 1, f"n={main_den[0]}/{main_den[1]}", va="center", ha="right", fontsize=7.5,
                 color=st.GRAY_DARK)

        # B
        for i, s in enumerate(order):
            e, lo, hi, n = S[s]["success"]
            if e is None:
                continue
            if s == "atlas":
                axB.axhspan(i - 0.45, i + 0.45, color=st.GRAY_BG, lw=0, zorder=0)
                axB.barh(i, e, height=0.6, facecolor="white", edgecolor=st.GRAY_DARK, lw=0.9)
                axB.text(50, i, "100 (ref.)", va="center", ha="center", fontsize=8,
                         color=st.GRAY_DARK, bbox=dict(fc="white", ec="none", pad=0.5))
                continue
            axB.barh(i, e, height=0.6, color=col[s], edgecolor="white", lw=0.4,
                     hatch="////" if s == "recentofficial" else "")
            if lo is not None and hi - lo > 1e-9:
                axB.hlines(i, lo, hi, color=st.INK, lw=0.9, zorder=3)
            axB.text(max(e, hi or e) + 3, i, f"{e:.0f}", va="center", ha="left", fontsize=8, color=st.INK)
        axB.tick_params(axis="y", left=False, labelleft=False)
        axB.set_xlim(0, 112)
        axB.set_xticks([0, 50, 100])
        axB.set_xlabel(f"Success (%)\n{M.SUCCESS:.0f}-pt tolerance", fontsize=8.5)

        # C
        xr = _xfer_rows(M, xpairs)
        for i, (lb, nlab, (e, lo, hi), gl) in enumerate(xr):
            pooled = lb == "Pooled"
            if pooled:
                axC.axhline(i - 0.5, color=st.GRAY_DARK, lw=0.6)
            if lo is not None and hi is not None and hi - lo > 1e-9:
                axC.hlines(i, lo, hi, color=st.RED, lw=1.1, zorder=2)
            axC.plot(e, i, marker="o", ms=5, color=st.RED, ls="", zorder=3,
                     label="Source pick" if i == 0 else None)
            if gl is not None:
                axC.plot(gl, i, marker=mk["largest"], ms=4.5, color=st.BLUE, ls="", zorder=3,
                         mfc="white" if pooled else st.BLUE,
                         label="Largest" if i == 0 else None)
        axC.axvline(0, color=st.GREY, lw=0.8, ls=(0, (4, 2)))
        axC.text(0.6, len(xr) - 0.55, "0 = ideal", fontsize=8, color=st.GRAY_DARK, va="bottom")
        axC.set_yticks(range(len(xr)), [f"{lb} ({nl.replace('n=', '')})" for lb, nl, _, _ in xr])
        axC.tick_params(axis="y", length=0)
        axC.set_ylim(len(xr) - 0.5, -0.8)
        axC.set_xlim(-1, max(30, max((gl or 0) for *_, gl in xr) + 3))
        axC.set_xlabel("Gap on target (pts)")
        axC.set_title(f"exploratory: {len(xr) - 1} pairs", loc="right", fontsize=8.5, color=st.GRAY_DARK)
        axC.legend(loc="upper right", bbox_to_anchor=(1.0, 1.0), frameon=False, handlelength=1.0, handletextpad=0.4, labelspacing=0.25,
                   borderaxespad=0.1)
        st.panel_labels([axA, axB, axC])
    if nums is not None:
        for lb, nlab, (e, lo, hi), gl in xr:
            if lb == "Pooled":
                nums.set("acl.rq3.xfer.ratio.pooledfig.xfer", e, "{:.1f}")
                nums.set("acl.rq3.xfer.ratio.pooledfig.largest", gl, "{:.1f}")
    return fig
