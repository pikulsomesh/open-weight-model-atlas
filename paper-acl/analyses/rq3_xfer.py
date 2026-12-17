"""ACL RQ3 appendix: cross-task selection transfer (existing data only, no new runs).

For each ordered pair (selection metric s, target metric t) of the 7 language ratio metrics (LMArena as a target
only), on every device tier and license need: keep the edge models scored on both s and t that fit with the
memory reserve and meet the license need (the same screens as the joint selection); pick with s alone (argmax,
ties to the more downloaded model); judge the pick on t. Comparators get the same screened pool: largest, most
downloaded, newest. The target oracle picks with t itself; it is an upper-bound comparator, not a strategy, and
its gap is 0 by definition.

Gap = best feasible score on t minus the pick's score on t (points of the best open model on t). CIs: cluster
bootstrap over device tiers within a pair, over target metrics when pooled. "Native" = share of picks whose
deployed file is the scored unquantized checkpoint, so the target score was measured or published at the
deployed precision; otherwise the deployed file is a quantized file of the scored model.

Keys: acl.rq3.xfer.* (pair tokens from XTOK).
"""
from __future__ import annotations

from collections import defaultdict

import numpy as np

XTOK = {"ifeval": "ifeval", "gpqa_diamond": "gpqa", "bigcodebench_complete": "bcb", "ruler_128k": "ruler",
        "longbench_v2": "lbv2", "mteb_mean": "mteb", "rerank_ndcg10": "rerank", "lmarena_text": "arena"}
MIN_MODELS = 5
COMPARATORS = ["largest", "downloads", "newest"]


def tok(m):
    return XTOK.get(m, "".join(ch for ch in m if ch.isalnum()))


def run(M, models, metrics, nums, out, min_models=MIN_MODELS):
    D = M.D
    ratio = [f for f in metrics if not f["elo"]]
    targets = ratio + [f for f in metrics if f["elo"]]
    rows, pairs = [], []
    for fs in ratio:
        for ft in targets:
            if ft["metric"] == fs["metric"]:
                continue
            both = [models[m] for m in fs["q"] if m in ft["q"] and m in models]
            pr = {"s": fs["metric"], "t": ft["metric"], "elo": ft["elo"], "models": len(both), "cells": 0}
            prow = []
            for t in M.TIERS:
                for lname, need in M.LICENSES.items():
                    rr = M.rule_for(ft["metric"])      # deployable for the target task (128k fit for long context)
                    feas = [x for x in both if (t, rr) in x["dep"] and M.lic_ok(x, need)]
                    if len(feas) < 2:
                        continue
                    qt = ft["q"]
                    best = max(qt[x["model"]] for x in feas)
                    picks = {"xfer": M._argmax(feas, lambda x: (fs["q"][x["model"]], x["dl"] or 0)),
                             "oracle": M._argmax(feas, lambda x: (qt[x["model"]], x["dl"] or 0))}
                    for c in COMPARATORS:
                        picks[c] = M.naive_pick(c, feas, qt)
                    for k, x in picks.items():
                        if x is None:
                            continue
                        d = x["dep"][(t, rr)]
                        prow.append({"s": fs["metric"], "t": ft["metric"], "pair": (fs["metric"], ft["metric"]),
                                     "tier": t, "lic": lname, "strat": k, "model": x["model"],
                                     "gap": best - qt[x["model"]], "native": (d["ret"] or (0, ""))[1] == "ORIGINAL",
                                     "n_feas": len(feas), "elo": ft["elo"]})
            pr["cells"] = len({(r["tier"], r["lic"]) for r in prow})
            pr["ok"] = pr["models"] >= min_models and pr["cells"] > 0
            for k in ["xfer", "oracle"] + COMPARATORS:
                R = [r for r in prow if r["strat"] == k]
                e, lo, hi, n = D.cluster_boot(R, lambda r: r["gap"], by="tier") if R else (None, None, None, 0)
                pr[k] = (e, lo, hi)
            X = [r for r in prow if r["strat"] == "xfer"]
            pr["native"] = 100.0 * np.mean([r["native"] for r in X]) if X else None
            pr["success"] = 100.0 * np.mean([r["gap"] <= M.SUCCESS for r in X]) if X else None
            pr["distinct"] = len({r["model"] for r in X})
            pr["nx"] = len(X)
            pairs.append(pr)
            rows += prow
            key = f"acl.rq3.xfer.{tok(fs['metric'])}.{tok(ft['metric'])}"
            nums.set(key + ".models", pr["models"])
            nums.set(key + ".cells", pr["cells"])
            for k in ["xfer"] + COMPARATORS:
                e, lo, hi = pr[k]
                kk = key + ("" if k == "xfer" else "." + k) + ".gap"
                nums.set(kk, e, "{:.1f}")
                nums.set(kk + ".lo", lo, "{:.1f}")
                nums.set(kk + ".hi", hi, "{:.1f}")
            nums.set(key + ".native", pr["native"])
            nums.set(key + ".success", pr["success"])

    # ---- pooled summary over pairs with enough overlap (ratio targets; arena reported apart)
    nums.set("acl.rq3.xfer.minmodels", min_models)
    nums.set("acl.rq3.xfer.pairs", len(pairs))
    for tag, sel in (("ratio", lambda p: not p["elo"]), ("arena", lambda p: p["elo"])):
        P = [p for p in pairs if sel(p)]
        ok = [p for p in P if p["ok"]]
        nums.set(f"acl.rq3.xfer.{tag}.pairs", len(P))
        nums.set(f"acl.rq3.xfer.{tag}.ok", len(ok))
        nums.set(f"acl.rq3.xfer.{tag}.thin", len(P) - len(ok))
        nums.set(f"acl.rq3.xfer.{tag}.nocells", sum(p["cells"] == 0 for p in P))
        nums.set(f"acl.rq3.xfer.{tag}.disjoint", sum(p["models"] == 0 for p in P))   # no model scored on both
        nums.set(f"acl.rq3.xfer.{tag}.clusters", len({p["t"] for p in ok}))
        okset = {(p["s"], p["t"]) for p in ok}
        R = [r for r in rows if r["pair"] in okset]
        nums.set(f"acl.rq3.xfer.{tag}.cells", len({(r["pair"], r["tier"], r["lic"]) for r in R}))
        # one value per pair (its mean gap), clustered by target metric, so dense pairs do not dominate
        for k in ["xfer"] + COMPARATORS:
            V = [{"metric": p["t"], "v": p[k][0]} for p in ok if p[k][0] is not None]
            e, lo, hi, n = D.cluster_boot(V, lambda r: r["v"], by="metric")
            base = f"acl.rq3.xfer.{tag}.{k}.gap"
            nums.set(base, e, "{:.1f}")
            nums.set(base + ".lo", lo, "{:.1f}")
            nums.set(base + ".hi", hi, "{:.1f}")
        for c in COMPARATORS:
            dif = [p[c][0] - p["xfer"][0] for p in ok if p[c][0] is not None and p["xfer"][0] is not None]
            V = [{"metric": p["t"], "v": p[c][0] - p["xfer"][0]} for p in ok
                 if p[c][0] is not None and p["xfer"][0] is not None]
            e, lo, hi, n = D.cluster_boot(V, lambda r: r["v"], by="metric")
            base = f"acl.rq3.xfer.{tag}.vs{c}"
            nums.set(base, e, "{:.1f}")
            nums.set(base + ".lo", lo, "{:.1f}")
            nums.set(base + ".hi", hi, "{:.1f}")
            nums.set(base + ".better", sum(d < -M.TIE for d in dif))     # comparator gap lower = comparator better
            nums.set(base + ".xferbetter", sum(d > M.TIE for d in dif))
            nums.set(base + ".tie", sum(abs(d) <= M.TIE for d in dif))
        XS = [p["success"] for p in ok if p["success"] is not None]
        nums.set(f"acl.rq3.xfer.{tag}.success.median", float(np.median(XS)) if XS else None)
        NV = [p["native"] for p in ok if p["native"] is not None]
        nums.set(f"acl.rq3.xfer.{tag}.native.median", float(np.median(NV)) if NV else None)
        nums.set(f"acl.rq3.xfer.{tag}.within2", sum(p["xfer"][0] <= M.SUCCESS for p in ok))
    allm = [p["models"] for p in pairs if not p["elo"]]
    nums.set("acl.rq3.xfer.ratio.models.median", float(np.median(allm)), "{:.0f}")
    nums.set("acl.rq3.xfer.ratio.models.max", max(allm))
    table(M, pairs, out / "tab_acl_rq3_xfer.tex", out / "tab_acl_rq3_xfer_pairs.tex")
    return pairs, rows


def _f(x, fmt="{:.1f}"):
    return "--" if x is None else fmt.format(x)


def table(M, pairs, path, path_pairs):
    """Short table: one row per target metric, pooled over selection metrics with enough overlap.
    Long table: every pair (appendix)."""
    lab = lambda m: M.METRIC_LABEL.get(m, m)
    L = [r"\begin{tabular}{@{}lrrrrrrr@{}}", r"\toprule",
         r"Target metric & Pairs & Cells & Picked by & Largest & Most & Newest & Oracle \\",
         r" & used & & other metric & & downl. & & (bound) \\", r"\midrule"]
    tg = []
    for p in pairs:
        for m in (p["s"], p["t"]):
            if m not in tg:
                tg.append(m)
    tg = [t for t in tg if any(p["t"] == t for p in pairs)]
    for t in tg:
        ok = [p for p in pairs if p["t"] == t and p["ok"]]
        allp = [p for p in pairs if p["t"] == t]
        mean = lambda k: (float(np.mean([p[k][0] for p in ok if p[k][0] is not None]))
                          if any(p[k][0] is not None for p in ok) else None)
        L.append(f"{lab(t)} & {len(ok)}/{len(allp)} & {sum(p['cells'] for p in ok)} & {_f(mean('xfer'))} & "
                 f"{_f(mean('largest'))} & {_f(mean('downloads'))} & {_f(mean('newest'))} & 0.0 \\\\")
    L += [r"\bottomrule", r"\end{tabular}"]
    path.write_text("\n".join(L) + "\n")

    L = [r"\begin{tabular}{@{}llrrcrrrrr@{}}", r"\toprule",
         r"Selection & Target & Models & Pooled & Cells & Picked by selection & Largest & Most downl. & Newest & Native \\",
         r"metric & metric & (both) & & & metric [95\% CI] & & & & (\%) \\", r"\midrule"]
    empty = sum(p["cells"] == 0 for p in pairs)
    for p in pairs:
        if p["cells"] == 0:       # listed only as a count under the table
            continue
        e, lo, hi = p["xfer"]
        d = M.degenerate(e, lo, hi, p["nx"], "{:.1f}")
        ci = d or (_f(e) + ("" if lo is None else f" [{lo:.1f}, {hi:.1f}]"))
        thin = "yes" if p["ok"] else "no"
        L.append(f"{lab(p['s'])} & {lab(p['t'])} & {p['models']} & {thin} & {p['cells']} & {ci} & {_f(p['largest'][0])} & "
                 f"{_f(p['downloads'][0])} & {_f(p['newest'][0])} & {_f(p['native'], '{:.0f}')} \\\\")
    if empty:
        L += [r"\midrule", f"\\multicolumn{{10}}{{@{{}}l}}{{{empty} further ordered pairs have no cell with two feasible models.}} \\\\"]
    L += [r"\bottomrule", r"\end{tabular}"]
    path_pairs.write_text("\n".join(L) + "\n")


def draw(plt, st, M, pairs, min_models=MIN_MODELS):
    """A: gap of the pick made with the selection metric (rows) on the target metric (columns), vs the target
    oracle (= 0). B, C: that pick's advantage over the screened largest and most downloaded picks (comparator
    gap minus transfer gap; positive = transfer better). Grey hatched = fewer than min_models models with both
    scores or no cell with two feasible models; diagonal = the metric itself (gap 0 by definition)."""
    sel = []
    tgt = []
    for p in pairs:
        if p["s"] not in sel:
            sel.append(p["s"])
        if p["t"] not in tgt:
            tgt.append(p["t"])
    tgt = [t for t in sel if t in tgt] + [t for t in tgt if t not in sel]
    # metrics that share no model with any other selection metric (embedders, rerankers vs text) are left out of
    # the grid and named in the caption
    linked = {m for p in pairs if p["models"] > 0 for m in (p["s"], p["t"])}
    sel = [m for m in sel if m in linked]
    tgt = [m for m in tgt if m in linked]
    P = {(p["s"], p["t"]): p for p in pairs}
    lab = lambda m: M.METRIC_LABEL.get(m, m)
    rc = {"axes.unicode_minus": False, "xtick.labelsize": 8, "ytick.labelsize": 8, "axes.labelsize": 9}
    with plt.rc_context(rc):
        fig, axes = plt.subplots(1, 3, figsize=(st.FULL, 2.6), layout="constrained", sharey=True)
        specs = [("Gap on target (pts)", lambda p: p["xfer"][0], st.seq_cmap(), 0, 30),
                 ("Vs. largest", lambda p: None if p["largest"][0] is None else
                  p["largest"][0] - p["xfer"][0], st.div_cmap(), -30, 30),
                 ("Vs. most downloaded", lambda p: None if p["downloads"][0] is None else
                  p["downloads"][0] - p["xfer"][0], st.div_cmap(), -30, 30)]
        ims = []
        for ax, (title, val, cmap, vmin, vmax) in zip(axes, specs):
            Z = np.full((len(sel), len(tgt)), np.nan)
            for i, s in enumerate(sel):
                for j, t in enumerate(tgt):
                    if s == t:
                        ax.add_patch(plt.Rectangle((j - 0.5, i - 0.5), 1, 1, color="white", ec=st.GRAY_LIGHT, lw=0.5))
                        ax.text(j, i, "-", ha="center", va="center", fontsize=8, color=st.GRAY)
                        continue
                    p = P.get((s, t))
                    if p is None or not p["ok"] or val(p) is None:
                        ax.add_patch(plt.Rectangle((j - 0.5, i - 0.5), 1, 1, fc=st.GRAY_BG, ec="white", lw=0.5,
                                                   hatch="////"))
                        if p is not None:
                            ax.text(j, i, f"n={p['models']}", ha="center", va="center", fontsize=6.5, color=st.GRAY_DARK)
                        continue
                    Z[i, j] = val(p)
            im = ax.imshow(Z, cmap=cmap, vmin=vmin, vmax=vmax, aspect="auto")
            ims.append(im)
            for i in range(len(sel)):
                for j in range(len(tgt)):
                    if not np.isnan(Z[i, j]):
                        v = Z[i, j]
                        dark = (v > 18) if vmin == 0 else (abs(v) > 18)
                        ax.text(j, i, f"{v:.0f}", ha="center", va="center", fontsize=7,
                                color="white" if dark else st.INK)
            ax.set_xticks(range(len(tgt)), [lab(t) for t in tgt], rotation=45, ha="right", rotation_mode="anchor")
            ax.set_xlim(-0.5, len(tgt) - 0.5)
            ax.set_ylim(len(sel) - 0.5, -0.5)
            ax.axvline(len(sel) - 0.5, color=st.INK, lw=0.8)       # arena column (target only)
            ax.set_xlabel("Target metric")
            ax.set_title(title, fontsize=9, loc="right")
            ax.tick_params(length=0)
            for sp in ax.spines.values():
                sp.set_visible(False)
        axes[0].set_yticks(range(len(sel)), [lab(s) for s in sel])
        axes[0].set_ylabel("Selection metric")
        fig.colorbar(ims[0], ax=axes[0], shrink=0.85, pad=0.01, aspect=25, label="Gap (pts)")
        fig.colorbar(ims[2], ax=list(axes[1:]), shrink=0.85, pad=0.01, aspect=25,
                     label="Transfer better (pts)")
        st.panel_labels(list(axes))
    return fig
