#!/usr/bin/env python3
"""Build the rebuttal kit: tables, figures and filled-in answers for the anticipated reviewer asks.

Every number comes from data already in the repository (no new runs) and from the paper's own
generated numbers (paper/generated/numbers.tex), so the kit can never disagree with the paper.
Where the kit recomputes a paper number from raw data, it checks the two agree and stops if not.

Run from a checkout that contains the paper code (paper/figures.py, paper/analyses.py from the
paper PRs), after `make figures`:

    python paper/figures.py
    python rebuttal/build_kit.py                     # writes rebuttal/figures, rebuttal/tables, rebuttal/ANSWERS.md

or point it at another checkout:  python rebuttal/build_kit.py --root ../paper-checkout
"""
import argparse
import csv
import json
import math
import re
import statistics
import subprocess
import sys
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent

ROBUST_N, ROBUST_BIG = 20, 5          # the paper's robust-set rule (n >= 20 scored, >= 5 above 9B)


# --------------------------------------------------------------------------- inputs

def read_numbers(path):
    """paper/generated/numbers.tex -> {key: value as printed in the paper}."""
    vals = {}
    for line in Path(path).read_text().splitlines():
        m = re.match(r"\\AtlasSet\{([^}]*)\}\{(.*)\}$", line)
        if m:
            v = m.group(2).replace(r"\%", "%").replace(r"\_", "_")
            vals[m.group(1)] = v
    return vals


def fnum(s):
    return float(str(s).replace(",", "").replace("+", ""))


def wilson(k, n, z=1.959964):
    if n == 0:
        return (float("nan"),) * 2
    p = k / n
    c = (p + z * z / (2 * n)) / (1 + z * z / n)
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / (1 + z * z / n)
    return 100 * (c - h), 100 * (c + h)


# --------------------------------------------------------------------------- per-metric frontier rows

def frontier_rows(F, atlas, subs):
    """Same per-metric comparison as figures.frontier_table, returned as dicts instead of LaTeX."""
    fits = F.fitting_models(atlas["records"])
    recs = F.originals(atlas["records"])
    fits_orig = {r["model_id"] for r in recs
                 if any((r.get("compute_fit") or {}).get(t) in F.FEASIBLE for t in F.EDGE_TIERS)}
    rows = []
    for s in subs:
        if s["scope"] != "v1" or s.get("proxy_of") or s["id"] == "text.small_edge":
            continue
        sid = s["id"]
        pool = [r for r in recs if (((r.get("norm_score") or {}).get(sid) or {}).get("evidence_level")
                                    in ("MEASURED", "PUBLISHED"))]
        for m in s.get("primary_metrics") or []:
            hib = m.get("higher_is_better", True)
            pts = []
            for r in pool:
                v = (r.get("raw_scores") or {}).get(m["id"]) or {}
                if v.get("value") is None or v.get("evidence_level") not in ("MEASURED", "PUBLISHED"):
                    continue
                pts.append(dict(v=v["value"], p=F.model_params(r), fit=r["model_id"] in fits,
                                name=r["model_id"], ev=v["evidence_level"], orig=r["model_id"] in fits_orig))
            if not pts:
                continue
            key = (lambda x: x["v"]) if hib else (lambda x: -x["v"])
            top = max(pts, key=lambda x: (key(x), -(x["p"] or 1e15)))
            edge = [x for x in pts if x["p"] and x["p"] <= F.EDGE_MAX_PARAMS and x["fit"]]
            nbig = sum(1 for x in pts if x["p"] and x["p"] > F.EDGE_MAX_PARAMS)
            edge_lo = [x for x in edge if x["orig"]]
            ratio_lo = (F.per_metric_score(max(edge_lo, key=key)["v"], top["v"], m.get("kind"), hib)
                        if edge_lo else None)
            if not edge:
                cls, ratio, rn, be = "no-edge", None, None, None
            else:
                be = max(edge, key=key)
                ratio = F.per_metric_score(be["v"], top["v"], m.get("kind"), hib)
                lo = min(x["v"] for x in pts) if hib else max(x["v"] for x in pts)
                rn = 100.0 if top["v"] == lo else max(0.0, 100 * (be["v"] - lo) / (top["v"] - lo))
                harness_only = all(x["ev"] == "MEASURED" for x in pts)
                cls = ("gap" if ratio < 99.95 else "edge-wins") if nbig and not harness_only else "by-design"
            rows.append(dict(sub=sid, metric=m["id"], name=F.METRIC_SHORT.get(m["id"], m["name"].split(" (")[0])
                             .replace("$^\\ast$", "*").replace("$^\\dagger$", ""),
                             n=len(pts), nbig=nbig, top=top["name"], top_p=top["p"],
                             edge=be["name"] if be else None, edge_p=be["p"] if be else None,
                             ratio=ratio, lo=ratio_lo, rn=rn, cls=cls,
                             robust=(cls == "gap" and len(pts) >= ROBUST_N and nbig >= ROBUST_BIG)))
    return rows


# --------------------------------------------------------------------------- figures

def save(fig, st, name):
    out = HERE / "figures"
    out.mkdir(exist_ok=True)
    for ext in ("pdf", "png"):
        fig.savefig(out / f"{name}.{ext}")
    return f"figures/{name}.png"


def fig_headline(plt, st, rows, N):
    """R1: is the gap headline driven by small benchmarks?"""
    gap = [r for r in rows if r["cls"] == "gap"]
    fig, axes = plt.subplots(1, 3, figsize=(6.75, 2.35), constrained_layout=True,
                             gridspec_kw=dict(width_ratios=[1.25, 1, 1]))
    ax = axes[0]
    for r in gap:
        rb = r["robust"]
        ax.scatter(r["n"], r["ratio"], s=30 if rb else 22, marker="o",
                   facecolor=st.RED if rb else "white", edgecolor=st.RED if rb else st.GRAY_DARK,
                   linewidth=0.9, zorder=3)
        if rb:
            dy = {"MMMU": 5, "IFEval": -9, "GPQA Diamond": 4}.get(r["name"], -3)
            ax.annotate(r["name"], (r["n"], r["ratio"]), xytext=(-4 if rb else 4, dy), textcoords="offset points",
                        ha="right" if rb else "left", fontsize=6.5, color=st.INK if rb else st.GRAY_DARK)
    ax.set_xscale("log")
    st.cutoff(ax, ROBUST_N, f"n = {ROBUST_N}")
    ax.set_xlabel("Scored models (log)")
    ax.set_ylabel("Best fitting (%)")
    ax.set_ylim(50, 101)
    ax.set_xlim(2, 400)
    ax.scatter([], [], s=30, facecolor=st.RED, edgecolor=st.RED, label=f"robust (n >= {ROBUST_N}, >= {ROBUST_BIG} above 9B)")
    ax.scatter([], [], s=22, facecolor="white", edgecolor=st.GRAY_DARK, label="other gap metrics")
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.32), fontsize=7, handletextpad=0.2)
    import matplotlib.ticker as mt
    ax.xaxis.set_major_formatter(mt.FuncFormatter(lambda x, _: f"{x:g}"))
    ax.xaxis.set_minor_formatter(mt.NullFormatter())

    ax = axes[1]
    rob = [r for r in gap if r["robust"]]
    sets = [("All gap\nmetrics", gap), ("Robust\nset", rob)]
    labels = [("Upper (any file >= 3.5 bits)", "ratio", st.RED, ""), ("Lower (unquantized fits)", "lo", st.BLUE, ""),
              ("Range-normalized", "rn", st.GRAY, "////")]
    w = 0.26
    for j, (lab, k, c, h) in enumerate(labels):
        for i, (_, rs) in enumerate(sets):
            xs = [r[k] for r in rs if r[k] is not None]
            if not xs:
                continue
            v = statistics.median(xs)
            ax.bar(i + (j - 1) * w, v, w * 0.92, color=c, hatch=h, edgecolor="white", linewidth=0.4,
                   label=lab if i == 0 else None)
            ax.text(i + (j - 1) * w, v + 1.2, f"{v:.0f}", ha="center", va="bottom", fontsize=7)
    ax.set_xticks(range(len(sets)), [s for s, _ in sets])
    ax.set_ylabel("Median (%)")
    ax.set_ylim(0, 112)
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.32), ncol=1, fontsize=7, handlelength=1.2)

    ax = axes[2]
    base = statistics.median(r["ratio"] for r in rob)
    loo = []
    for r in rob:
        rest = [x["ratio"] for x in rob if x is not r]
        loo.append((r["name"], statistics.median(rest)))
    ys = range(len(loo))
    ax.hlines(ys, base, [v for _, v in loo], color=st.GRAY_LIGHT, linewidth=2)
    ax.scatter([v for _, v in loo], ys, color=st.RED, s=22, zorder=3)
    ax.axvline(base, color=st.GREY, linestyle=(0, (4, 2)), linewidth=0.9)
    ax.set_yticks(list(ys), [f"drop {n}" for n, _ in loo], fontsize=7.5)
    ax.set_xlabel("Robust median (%)")
    vals = [v for _, v in loo] + [base]
    ax.set_xlim(min(vals) - 3, max(vals) + 3)
    for y, (_, v) in zip(ys, loo):
        ax.text(v, y - 0.28, f"{v:.0f}", ha="center", fontsize=6.5)
    ax.invert_yaxis()
    st.panel_labels(axes)
    return save(fig, st, "R1_headline_robustness"), dict(
        loo_min=min(v for _, v in loo), loo_max=max(v for _, v in loo), base=base)


def fig_audits(plt, st, root):
    """R2: entity-match precision and license second coding."""
    mp = list(csv.DictReader(open(root / "curated/audit/match_precision.csv")))
    lc = list(csv.DictReader(open(root / "curated/audit/license_second_coding.csv")))
    fig, axes = plt.subplots(1, 3, figsize=(6.75, 2.5), constrained_layout=True,
                             gridspec_kw=dict(width_ratios=[1.5, 1, 1]))
    ax = axes[0]
    by = defaultdict(list)
    for r in mp:
        by[r["source"]].append(r["SAME_MODEL? (y/n/unsure)"].strip().lower() == "y")
    short = {"OpenCompass OpenVLM Leaderboard": "OpenVLM", "Open LLM Leaderboard v2 (archived)": "Open LLM LB v2",
             "timm ImageNet-1k validation results": "timm ImageNet", "MTEB results": "MTEB",
             "LMArena leaderboard dataset": "LMArena", "Epoch AI Benchmarking Hub": "Epoch AI",
             "Model-card evaluation results (model-index)": "Model cards",
             "LiveCodeBench (code generation)": "LiveCodeBench"}
    items = sorted(by.items(), key=lambda kv: (-len(kv[1]), kv[0]))
    allk = sum(sum(v) for _, v in items)
    alln = sum(len(v) for _, v in items)
    items = [("All sources", [True] * allk + [False] * (alln - allk))] + items
    for i, (s, v) in enumerate(items):
        k, n = sum(v), len(v)
        lo, hi = wilson(k, n)
        c = st.RED if i == 0 else st.GRAY_DARK
        ax.plot([lo, hi], [i, i], color=c, linewidth=1.6 if i == 0 else 1.0)
        ax.scatter(100 * k / n, i, color=c, s=24 if i == 0 else 16, zorder=3,
                   marker="o" if k == n else "D")
        ax.text(101.5, i, f"{k}/{n}", va="center", fontsize=7, color=c)
    ax.set_yticks(range(len(items)), [short.get(s, s) for s, _ in items], fontsize=7.5)
    ax.invert_yaxis()
    ax.set_xlim(20, 108)
    ax.set_xlabel("Joined to the right checkpoint (%)")

    ax = axes[1]
    tiers = ["A", "B", "C", "D", "E"]
    M = [[sum(1 for r in lc if r["pipeline_tier"] == a and r["second_tier"] == b) for b in tiers] for a in tiers]
    import numpy as np
    arr = np.array(M, dtype=float)
    ax.imshow(np.where(arr > 0, np.log1p(arr), np.nan), cmap=st.seq_cmap(), vmin=0, vmax=np.log1p(arr.max()))
    for i in range(5):
        for j in range(5):
            if M[i][j]:
                ax.text(j, i, M[i][j], ha="center", va="center", fontsize=8,
                        color="white" if M[i][j] > 5 else st.INK)
    ax.set_xticks(range(5), tiers)
    ax.set_yticks(range(5), tiers)
    ax.set_xlabel("Second coder tier")
    ax.set_ylabel("Pipeline tier")
    for s in ax.spines.values():
        s.set_visible(False)

    ax = axes[2]
    ar = defaultdict(lambda: [0, 0])
    for r in lc:
        ar[r["area"]][0] += r["pipeline_tier"] == r["second_tier"]
        ar[r["area"]][1] += 1
    names = sorted(ar)
    lab = {"image_generation": "Image gen.", "retrieval": "Retrieval", "speech": "Speech", "text": "Text",
           "vision": "Vision"}
    agree = [ar[a][0] for a in names]
    dis = [ar[a][1] - ar[a][0] for a in names]
    ax.barh(range(len(names)), agree, color=st.BLUE, label="agree")
    ax.barh(range(len(names)), dis, left=agree, color=st.RED, hatch="////", edgecolor="white", label="differ")
    ax.set_yticks(range(len(names)), [lab.get(a, a) for a in names])
    ax.invert_yaxis()
    ax.set_xlabel("License families coded")
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.3), ncol=2, fontsize=7)
    st.panel_labels(axes)
    return save(fig, st, "R2_audits"), dict(match_by_source={short.get(s, s): (sum(v), len(v)) for s, v in by.items()},
                                            license_confusion=M,
                                            license_diff=[r for r in lc if r["pipeline_tier"] != r["second_tier"]])


def fig_ifeval(plt, st, root):
    """R3: do published IFEval scores reproduce?"""
    rows = [r for r in csv.DictReader(open(root / "docs/reports/ifeval_recheck_run47686575302.csv")) if r.get("measured")]
    lb = [r for r in rows if r["source"] == "leaderboard"]
    mc = [r for r in rows if r["source"] == "model_card"]
    fig, axes = plt.subplots(1, 3, figsize=(6.75, 2.35), constrained_layout=True,
                             gridspec_kw=dict(width_ratios=[1.1, 1, 0.8]))
    ax = axes[0]
    pub = [100 * float(r["published"]) for r in lb]
    mea = [100 * float(r["measured"]) for r in lb]
    lo = [100 * float(r["ci95_lo"]) for r in lb]
    hi = [100 * float(r["ci95_hi"]) for r in lb]
    inside = [l <= p <= h for p, l, h in zip(pub, lo, hi)]
    ax.plot([0, 100], [0, 100], color=st.GREY, linestyle=(0, (4, 2)), linewidth=0.9, zorder=1)
    for p, m, l, h, ins in zip(pub, mea, lo, hi, inside):
        ax.plot([p, p], [l, h], color=st.GRAY_LIGHT if ins else st.RED_LIGHT, linewidth=1.0, zorder=2)
        ax.scatter(p, m, s=16, color=st.BLUE if ins else st.RED, marker="o" if ins else "D", zorder=3)
    lim = (min(pub + lo) - 4, max(pub + hi) + 4)
    ax.set_xlim(lim)
    ax.set_ylim(lim)
    ax.set_aspect("equal", adjustable="box")
    ax.set_xlabel("Published IFEval (%)")
    ax.set_ylabel("Our re-run (%), 95% CI")

    ax = axes[1]
    d = [m - p for p, m in zip(pub, mea)]
    import numpy as np
    bins = np.arange(math.floor(min(d)) - 0.5, math.ceil(max(d)) + 1.0, 1.0)
    ax.hist(d, bins=bins, color=st.BLUE, edgecolor="white", linewidth=0.5)
    ax.axvline(0, color=st.GREY, linestyle=(0, (4, 2)), linewidth=0.9)
    ax.axvline(statistics.median(d), color=st.RED, linewidth=1.2)
    ax.text(statistics.median(d), ax.get_ylim()[1] * 0.95, f" median {statistics.median(d):+.1f}", color=st.RED,
            fontsize=7, va="top")
    ax.set_xlabel("Re-run minus published (points)")
    ax.set_ylabel("Models")

    ax = axes[2]
    mc = sorted(mc, key=lambda r: r["model_id"])
    for i, r in enumerate(mc):
        c, m = 100 * float(r["published"]), 100 * float(r["measured"])
        ax.bar(i - 0.18, c, 0.34, color=st.GRAY, label="card claim" if i == 0 else None)
        ax.bar(i + 0.18, m, 0.34, color=st.RED, label="our re-run" if i == 0 else None)
        ax.errorbar(i + 0.18, m, yerr=[[m - 100 * float(r["ci95_lo"])], [100 * float(r["ci95_hi"]) - m]],
                    color=st.INK, linewidth=0.8, capsize=2)
    ax.set_xticks(range(len(mc)), [r["model_id"].split("/")[-1][:16] for r in mc], fontsize=6.5, rotation=15)
    ax.set_ylabel("IFEval (%)")
    ax.set_ylim(0, 100)
    ax.legend(loc="upper right", fontsize=7)
    st.panel_labels(axes)
    return save(fig, st, "R3_ifeval_reproducibility"), dict(
        n=len(lb), inside=sum(inside), outside=[(r["model_id"], round(x, 1)) for r, x, ins in zip(lb, d, inside) if not ins])


def w4_points(root):
    """Same pairing as figures.w4_retention: per-model median over hosts, W4 and INT8 vs FP32."""
    tests = {"ndcg10_scifact_subset": "embed", "wer_librispeech_test_clean_200": "asr"}
    val = defaultdict(list)
    for f in sorted((root / "bench/results").glob("*.csv")):
        try:
            rd = list(csv.DictReader(open(f)))
        except Exception:
            continue
        for r in rd:
            if r.get("status") != "ok" or r.get("test") not in tests:
                continue
            q = (r.get("quant") or "").upper()
            q = {"FLOAT32": "FP32", "INT8": "INT8-DYNAMIC"}.get(q, q)
            if q not in ("FP32", "INT8-DYNAMIC", "W4-RTN"):
                continue
            try:
                val[(tests[r["test"]], r["model_id"], q)].append(float(r["value_mean"]))
            except (TypeError, ValueError):
                continue
    med = {k: statistics.median(v) for k, v in val.items()}
    out = {"embed": {"W4-RTN": [], "INT8-DYNAMIC": []}, "asr": {"W4-RTN": [], "INT8-DYNAMIC": []}}
    for (a, m, q), v in med.items():
        if q != "FP32" or med.get((a, m, "W4-RTN")) is None:
            continue
        for qq in ("W4-RTN", "INT8-DYNAMIC"):
            x = med.get((a, m, qq))
            if x is None:
                continue
            if a == "embed":
                if v > 0:
                    out[a][qq].append(100 * x / v)
            else:
                out[a][qq].append(x - v)
    return out


def fig_lowbit(plt, st, root, A, N):
    """R4: does 4-bit hold outside text, and does simulation predict real files?"""
    class _N:
        def set(self, *a, **k):
            pass
    rvs = A.real_vs_sim(root, _N())
    w4 = w4_points(root)
    fig, axes = plt.subplots(1, 3, figsize=(6.75, 2.35), constrained_layout=True)
    ax = axes[0]
    lo = min(min(o["q40"], o["sim"]) for o in rvs) - 0.8
    hi = max(max(o["q40"], o["sim"]) for o in rvs) + 0.8
    ax.plot([lo, hi], [lo, hi], color=st.GREY, linewidth=0.9, linestyle=(0, (4, 2)), zorder=1)
    ax.scatter([o["sim"] for o in rvs], [o["q40"] for o in rvs], s=18, color=st.RED, marker="o",
               edgecolor="white", linewidth=0.4, zorder=3, label="Q4_0 file")
    ax.scatter([o["sim"] for o in rvs], [o["q4km"] for o in rvs], s=16, facecolor="none", edgecolor=st.BLUE,
               marker="s", linewidth=0.8, zorder=2, label="Q4_K_M file")
    ax.set_xlim(lo, hi)
    ax.set_ylim(lo, hi)
    ax.set_aspect("equal", adjustable="box")
    ax.set_xlabel("Simulated Q4_0 (%)")
    ax.set_ylabel("Real file (%)")
    ax.legend(loc="lower right", fontsize=7, handletextpad=0.1)

    import numpy as np
    ax = axes[1]
    e4, e8 = sorted(w4["embed"]["W4-RTN"]), sorted(w4["embed"]["INT8-DYNAMIC"])
    for xs, c, ls, lab in ((e4, st.RED, "-", f"4-bit, simulated (n={len(e4)})"),
                           (e8, st.GRAY_DARK, "--", f"INT8 dynamic (n={len(e8)})")):
        ax.plot(xs, np.arange(1, len(xs) + 1) / len(xs), color=c, linestyle=ls, label=lab)
    ax.axvline(95, color=st.GREY, linestyle=(0, (4, 2)), linewidth=0.9)
    ax.set_xlim(80, 102)
    ax.set_xlabel("nDCG@10 kept (% of FP32)")
    ax.set_ylabel("Share of models")
    ax.text(0.98, 1.0, "Embedders", transform=ax.transAxes, fontsize=8, color=st.GRAY_DARK, va="bottom", ha="right")
    ax.legend(loc="upper left", fontsize=7)

    ax = axes[2]
    a4, a8 = sorted(w4["asr"]["W4-RTN"]), sorted(w4["asr"]["INT8-DYNAMIC"])
    for xs, c, ls, lab in ((a4, st.RED, "-", f"4-bit, simulated (n={len(a4)})"),
                           (a8, st.GRAY_DARK, "--", f"INT8 dynamic (n={len(a8)})")):
        ax.plot(xs, np.arange(1, len(xs) + 1) / len(xs), color=c, linestyle=ls, label=lab)
    ax.axvline(0, color=st.GREY, linestyle=(0, (4, 2)), linewidth=0.9)
    ax.set_xlim(-1, 3)
    ax.set_xlabel("WER points added")
    ax.set_ylabel("Share of models")
    ax.text(0.98, 1.0, "Speech recognition", transform=ax.transAxes, fontsize=8, color=st.GRAY_DARK, va="bottom", ha="right")
    ax.legend(loc="center right", fontsize=7, bbox_to_anchor=(1.0, 0.5))
    st.panel_labels(axes)
    # consistency with the paper
    chk = [("w4.embed.n", len(e4)), ("w4.asr.n", len(a4)), ("x.rvs.n", len(rvs))]
    for k, v in chk:
        if k in N and int(fnum(N[k])) != v:
            sys.exit(f"kit disagrees with paper: {k} paper={N[k]} kit={v}")
    worst = sorted(rvs, key=lambda o: -abs(o["q40"] - o["sim"]))[:3]
    return save(fig, st, "R4_lowbit_outside_text"), dict(rvs=rvs, worst=worst)


def fig_speed(plt, st, root, N):
    """R5: how good are speed predictions, and where do they fail?"""
    rows = list(csv.DictReader(open(root / "bench/results/calibration.csv")))
    fig, axes = plt.subplots(1, 3, figsize=(6.75, 2.35), constrained_layout=True,
                             gridspec_kw=dict(width_ratios=[1.15, 1, 1]))
    host = {"gh_ubuntu_x64_4c": ("x64, 4 vCPU", st.RED, "o"), "gh_ubuntu_arm64_4c": ("Arm64, 4 vCPU", st.BLUE, "s"),
            "gh_macos_arm64": ("macOS Arm64 (M-series)", st.GRAY_DARK, "^")}
    ax = axes[0]
    n_by = Counter()
    for r in rows:
        try:
            m, e = float(r["measured"]), float(r["estimated"])
        except (TypeError, ValueError):
            continue
        lab, c, mk = host.get(r["machine_id"], (r["machine_id"], st.GRAY, "x"))
        ax.scatter(e, m, s=7, color=c, marker=mk, alpha=0.55, linewidth=0, label=lab if not n_by[lab] else None)
        n_by[lab] += 1
    ax.set_xscale("log")
    ax.set_yscale("log")
    ax.plot([0.1, 1000], [0.1, 1000], color=st.GREY, linestyle=(0, (4, 2)), linewidth=0.9)
    ax.set_xlabel("Predicted tok/s (log)")
    ax.set_ylabel("Measured tok/s (log)")
    ax.legend(loc="upper left", fontsize=6.5, markerscale=1.8, handletextpad=0.1)
    import matplotlib.ticker as mt
    for a in (ax.xaxis, ax.yaxis):
        a.set_major_formatter(mt.FuncFormatter(lambda x, _: f"{x:g}"))
        a.set_minor_formatter(mt.NullFormatter())

    keys = [("ubuntux644c", "x64"), ("ubuntuarm644c", "Arm64"), ("macosarm64", "macOS")]
    ax = axes[1]
    eta = [fnum(N.get(f"speed.eta.{k}.kquant", "nan")) for k, _ in keys]
    ax.bar(range(3), eta, color=[st.RED, st.BLUE, st.GRAY_DARK])
    for i, v in enumerate(eta):
        ax.text(i, v + 0.02, f"{v:.2f}", ha="center", fontsize=7)
    ax.set_xticks(range(3), [l for _, l in keys])
    ax.set_ylabel("Efficiency eta")
    ax.set_ylim(0, 1)

    ax = axes[2]
    mape = [fnum(N.get(f"speed.loho.{k}.mape", "nan")) for k, _ in keys]
    ax.bar(range(3), mape, color=[st.RED, st.BLUE, st.GRAY_DARK], hatch="////", edgecolor="white")
    for i, v in enumerate(mape):
        ax.text(i, v + 6, f"{v:.0f}%", ha="center", fontsize=7)
    ax.axhline(fnum(N["speed.mape.all"]), color=st.GREY, linestyle=(0, (4, 2)), linewidth=0.9)
    ax.plot([], [], color=st.GREY, linestyle=(0, (4, 2)), label=f"fit on same host ({N['speed.mape.all']}%)")
    ax.legend(loc="upper left", fontsize=7)
    ax.set_xticks(range(3), [l for _, l in keys])
    ax.set_ylabel("Held-out error (%)")
    ax.set_ylim(0, max(mape) * 1.38)
    st.panel_labels(axes)
    return save(fig, st, "R5_speed_prediction"), dict(n_by=dict(n_by))


def fig_stability(plt, st, F, root, subs, builds):
    """R6: does the headline move between pipeline builds of the same month?"""
    res = []
    for sha, date in builds:
        try:
            raw = subprocess.run(["git", "-C", str(root), "show", f"{sha}:site/data/atlas.json"], check=True,
                                 capture_output=True).stdout
        except subprocess.CalledProcessError:
            continue
        atlas = json.loads(raw)
        rows = frontier_rows(F, atlas, subs)
        res.append(dict(sha=sha, date=date, rows=rows, nrec=len(atlas["records"]),
                        nmodels=len({r["model_id"] for r in atlas["records"]})))
    if len(res) < 2:
        return None, None
    last = res[-1]
    robust_names = [r["metric"] for r in last["rows"] if r["robust"]]
    fig, axes = plt.subplots(1, 3, figsize=(6.75, 2.35), constrained_layout=True,
                             gridspec_kw=dict(width_ratios=[1.3, 1, 1]))
    ax = axes[0]
    marks = ["o", "s", "^", "D", "v", "P"]
    for i, mid in enumerate(robust_names):
        xs, ys = [], []
        for j, b in enumerate(res):
            r = next((r for r in b["rows"] if r["metric"] == mid), None)
            if r and r["ratio"] is not None:
                xs.append(j)
                ys.append(r["ratio"])
        nm = next(r["name"] for r in last["rows"] if r["metric"] == mid)
        ax.plot(xs, ys, marker=marks[i % len(marks)], color=st.CATEGORICAL[i % 8], markersize=4, label=nm)
    ax.set_xticks(range(len(res)), [b["date"][5:] for b in res], rotation=45, fontsize=7)
    ax.set_xlabel("Daily pipeline build")
    ax.set_ylabel("Best fitting (%)")
    ax.legend(fontsize=6.5, loc="lower left", ncol=2, handlelength=1.2, columnspacing=0.6)
    ax.set_ylim(0, 105)

    ax = axes[1]
    # metrics in the robust set that every compared build already scored: build-to-build drift only
    common = [mid for mid in robust_names
              if all(any(r["metric"] == mid and r["ratio"] is not None for r in b["rows"]) for b in res)]
    meds, meds_c = [], []
    for b in res:
        rb = {r["metric"]: r["ratio"] for r in b["rows"] if r["metric"] in robust_names and r["ratio"] is not None}
        meds.append(statistics.median(rb.values()) if rb else float("nan"))
        meds_c.append(statistics.median(rb[m] for m in common) if common else float("nan"))
    x = range(len(res))
    ax.plot(x, meds_c, color=st.BLUE, marker="s", markersize=4, label=f"{len(common)} metrics in every build")
    ax.plot(x, meds, color=st.RED, marker="o", markersize=4, linestyle="--", label="paper's robust set, as present")
    for j, (v, vc) in enumerate(zip(meds, meds_c)):
        ax.text(j, v + 1.5, f"{v:.0f}", ha="center", fontsize=6.5, color=st.RED)
        ax.text(j, vc - 4.5, f"{vc:.0f}", ha="center", fontsize=6.5, color=st.BLUE)
    ax.set_xticks(list(x), [b["date"][5:] for b in res], rotation=45, fontsize=7)
    ax.set_ylabel("Median (%)")
    ax.set_ylim(60, 100)
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.32), fontsize=7)

    ax = axes[2]
    same = []
    for b in res:
        k = 0
        for mid in common:
            r0 = next((r for r in b["rows"] if r["metric"] == mid), None)
            r1 = next((r for r in last["rows"] if r["metric"] == mid), None)
            k += bool(r0 and r1 and r0["edge"] == r1["edge"] and r0["top"] == r1["top"])
        same.append(k)
    ax.bar(list(x), same, color=st.BLUE)
    ax.set_xticks(list(x), [b["date"][5:] for b in res], rotation=45, fontsize=7)
    ax.set_ylabel(f"Same best and best\nfitting model (of {len(common)})", fontsize=9)
    ax.set_ylim(0, len(common) + 0.5)
    st.panel_labels(axes)
    return save(fig, st, "R6_build_stability"), dict(res=res, robust=robust_names, common=common, meds=meds, meds_common=meds_c, same=same)


# --------------------------------------------------------------------------- tables

def md_table(header, rows):
    out = ["| " + " | ".join(header) + " |", "|" + "|".join("---" for _ in header) + "|"]
    out += ["| " + " | ".join(str(c) for c in r) + " |" for r in rows]
    return "\n".join(out) + "\n"


def write_table(name, header, rows, note=""):
    d = HERE / "tables"
    d.mkdir(exist_ok=True)
    with open(d / f"{name}.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(header)
        w.writerows(rows)
    (d / f"{name}.md").write_text((note + "\n\n" if note else "") + md_table(header, rows))
    return f"tables/{name}.md"


def size(p):
    return "?" if not p else (f"{p / 1e9:.0f}B" if p >= 9.5e9 else f"{p / 1e9:.1f}B")


def tab_frontier(rows):
    gap = sorted([r for r in rows if r["cls"] == "gap"], key=lambda r: (not r["robust"], -r["n"]))
    body = [[r["sub"], r["name"], r["n"], r["nbig"], "yes" if r["robust"] else ("small n" if r["n"] < ROBUST_N else "few >9B"),
             r["top"].split("/")[-1], size(r["top_p"]), (r["edge"] or "").split("/")[-1], size(r["edge_p"]),
             "--" if r["lo"] is None else f"{r['lo']:.0f}", f"{r['ratio']:.0f}", f"{r['rn']:.0f}"] for r in gap]
    return write_table("T1_gap_metrics", ["Sub-area", "Metric", "n scored", ">9B scored", "Robust", "Best model",
                                          "Size", "Best fitting", "Size", "Lower %", "Upper %", "Range-norm. %"], body,
                       "Gap metrics (the best model has no file that fits the 16 GB host). Robust = n >= 20 and >= 5 "
                       "models above 9B. Lower = only the unquantized file fits; Upper = any published file of >= 3.5 bits fits.")


def tab_recall(rows):
    rob = [r for r in rows if r["robust"]]
    body = [[r["sub"], r["name"], r["n"], r["nbig"], r["top"], size(r["top_p"])] for r in rob]
    return write_table("T2_recall_checklist", ["Sub-area", "Metric", "n scored", ">9B scored", "Best open model in snapshot",
                                               "Size"], body,
                       "Recall checklist: for each robust metric, the open model the snapshot treats as best. A recall "
                       "check compares this against the source leaderboard's current top open-weight entries.")


def tab_vbench(F, atlas):
    recs = F.originals(atlas["records"])
    out = []
    for r in recs:
        v = (r.get("raw_scores") or {}).get("vbench_total") or {}
        if v.get("value") is None:
            continue
        out.append([r["model_id"], size(F.model_params(r)), f"{v['value']:.2f}", v.get("evidence_level", ""),
                    (v.get("source") or v.get("source_url") or "")[:60]])
    out.sort(key=lambda x: -float(x[2]))
    return write_table("T3_vbench_t2v", ["Model", "Params", "VBench total", "Evidence", "Source"], out,
                       "All text-to-video models with a VBench total in the paper snapshot, best first."), out


def tab_retention_q8(root):
    """7-9B text models referenced to their Q8_0 file: mean retention over ARC-Challenge, HellaSwag and
    WinoGrande (with 95% CI) and mean KL divergence to the Q8_0 file, per published quant type."""
    rows = [r for r in csv.DictReader(open(root / "curated/quant_retention_measured.csv"))
            if (r.get("reference_quant") or "").upper().startswith("Q8") and r["task"] == "mean"]
    if not rows:
        return None, []
    order = ["Q6_K", "Q5_K_M", "Q4_K_M", "IQ4_XS", "Q3_K_M", "IQ2_M", "Q2_K"]
    body = []
    for m in sorted({r["model_id"] for r in rows}):
        for q in order:
            r = next((r for r in rows if r["model_id"] == m and r["quant_type"] == q), None)
            if not r or not r.get("retained_adj_pct"):
                continue
            body.append([m.split("/")[-1], q, r.get("bits_per_weight") or r.get("quant_bits") or "",
                         f"{float(r['retained_adj_pct']):.1f}", f"[{float(r['ci95_lo']):.1f}, {float(r['ci95_hi']):.1f}]",
                         "" if not r.get("kld_mean") else f"{float(r['kld_mean']):.3f}"])
    return write_table("T4_retention_7to9B_q8ref", ["Model", "File", "Bits", "Retained % of Q8_0 (chance-adjusted, mean of 3 tasks)",
                                                    "95% CI", "Mean KLD vs Q8_0"], body,
                       "7-9B text models measured against their Q8_0 file (a BF16 run does not fit the 16 GB runner). "
                       "Kept separate from BF16-referenced rows; retention is on ARC-Challenge, HellaSwag and "
                       "WinoGrande, not on IFEval."), body


def tab_router(N):
    sys_rows = [("Generalist 7B, always loaded", "generalist7balwaysloaded"),
                ("Oracle-routed 7B specialists", "oracleroutedspecialists7beach"),
                ("Keyword router, 7B specialists", "keywordflatblindroutedspecialists7beach"),
                ("Trained embedding router, 7B", "embedtrainedflatblindroutedspecialists7beach"),
                ("Julia-1 router (flat, blind), 7B", "juliaflatblindroutedspecialists7beach"),
                ("Oracle-routed 1.5B specialists", "oracleroutedspecialists15beach"),
                ("Generalist 1.5B (same size)", "generalist15bsamesize"),
                ("Omni 7B any-to-any, always loaded", "anytoanygeneralistomni7balwaysloaded")]
    body = []
    for lab, k in sys_rows:
        if f"router.{k}.acc" in N:
            body.append([lab, N[f"router.{k}.acc"], N[f"router.{k}.delta"], N[f"router.{k}.deltaci"]])
    return write_table("T5_router", ["System", "Accuracy %", "Delta vs 7B generalist", "95% CI"], body,
                       f"Router case study (n = {N.get('router.n', '?')} prompts), from the paper's router numbers.")


def tab_sensitivity(gen):
    t = (gen / "tab_sensitivity.tex").read_text()
    body = []
    for line in t.splitlines():
        if "&" in line and "texttt" in line:
            cells = [re.sub(r"\\texttt\{(.*)\}", r"\1", c.strip()).replace("\\_", "_").replace("\\\\", "").strip()
                     for c in line.split("&")]
            body.append(cells)
    return write_table("T6_sensitivity", ["Sub-area", "Alternative", "n", "Kendall tau", "median |delta|",
                                          "max |delta|", "top-5 kept"], body,
                       "Rank stability of normalized scores under alternative normalizations (S1-S5), from the paper's "
                       "sensitivity table. S2 = chance floors subtracted."), body


def worked_example(atlas):
    """A 16 GB laptop that must do speech recognition plus chat, commercially usable files only."""
    rec = {r["id"]: r for r in atlas["records"]}
    out = []
    for tier, tlab in (("cpu_4c_16g", "16 GB laptop, 4-core CPU"), ("apple_16g", "16 GB Apple M-series")):
        for sub, slab in (("speech.asr", "Speech recognition"), ("text.chat", "Chat")):
            cells = [c for c in atlas["cells"] if c["sub_area"] == sub and c["compute_tier"] == tier
                     and c.get("feasibility") in ("fits", "tight") and c.get("norm_score_commercial") is not None
                     and (rec.get(c["best_variant_id"]) or {}).get("license_tier") in ("A", "B")]
            if not cells:
                out.append([tlab, slab, "none", "", "", "", "", ""])
                continue
            c = max(cells, key=lambda c: c["norm_score_commercial"])
            r = rec.get(c["best_variant_id"]) or {}
            sp = c.get("speed") or {}
            out.append([tlab, slab, c["model_id"].split("/")[-1], c.get("quant_label") or "",
                        f"{c['norm_score_commercial']:.0f}", f"{r.get('license_tier', '?')} ({r.get('license_id', '')})",
                        "" if r.get("min_mem_gb") is None else f"{r['min_mem_gb']:.1f}",
                        "--" if sp.get("value") is None else f"{sp['value']:.3g} {sp.get('metric', '')} ({(sp.get('evidence_level') or '').lower()})"])
    return write_table("T7_worked_example", ["Device", "Task", "Model", "File", "Score (% of best commercial)",
                                             "License tier", "Min. memory GB", "Speed (evidence)"], out,
                       "Worked decision: commercially usable (license tier A or B) picks for speech recognition plus "
                       "chat on 16 GB devices, read directly from the atlas cells."), out


# --------------------------------------------------------------------------- croissant

def croissant_check(root, py):
    """Validate the Croissant record with mlcroissant (pass --croissant-python for a venv that has it)."""
    p = root / "paper/metadata/croissant.json"
    if not p.exists():
        return "missing", ""
    if subprocess.run([py, "-c", "import mlcroissant"], capture_output=True).returncode:
        return "not run (mlcroissant not installed)", ""
    try:
        r = subprocess.run([py, "-c",
                            "import mlcroissant as mlc,sys; ds=mlc.Dataset(jsonld=sys.argv[1]); print('ok', ds.metadata.name)",
                            str(p)], capture_output=True, text=True, timeout=300)
        msg = (r.stdout + r.stderr).strip().splitlines()
        tail = "\n".join(msg[-15:])
        return ("passes" if r.returncode == 0 else "fails"), tail
    except Exception as e:  # noqa: BLE001
        return "error", str(e)


# --------------------------------------------------------------------------- main

def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--root", default=str(HERE.parent), help="checkout with the paper code and data")
    ap.add_argument("--since", default="2026-12-01", help="first pipeline build date for build stability "
                    "(2026-12-01 = the 16 GB edge scope, PR 19)")
    ap.add_argument("--croissant-python", default=sys.executable, help="python with mlcroissant installed")
    a = ap.parse_args(argv)
    root = Path(a.root).resolve()
    sys.path.insert(0, str(root / "paper"))
    import figures as F
    import analyses as A
    import style as st
    gen = root / "paper/generated"
    if not (gen / "numbers.tex").exists():
        sys.exit("run `python paper/figures.py` in the root checkout first")
    N = read_numbers(gen / "numbers.tex")
    prov = json.loads((gen / "provenance.json").read_text())
    atlas = json.loads(Path(prov["inputs"]["atlas"]["path"]).read_text())
    subs = F.taxonomy()

    st.apply()
    import matplotlib.pyplot as plt
    rows = frontier_rows(F, atlas, subs)
    gap = [r for r in rows if r["cls"] == "gap"]
    rob = [r for r in gap if r["robust"]]
    # the kit must reproduce the paper's headline exactly
    for k, v in (("frontier.large.n", len(gap)), ("frontier.large.robust.n", len(rob)),
                 ("frontier.large.ratio.median", statistics.median(r["ratio"] for r in gap)),
                 ("frontier.large.robust.ratio.median", statistics.median(r["ratio"] for r in rob)),
                 ("frontier.large.robust.rn.median", statistics.median(r["rn"] for r in rob))):
        if round(fnum(N[k])) != round(v):
            sys.exit(f"kit disagrees with paper: {k} paper={N[k]} kit={v}")

    K = {"rows": rows}
    K["R1"], K["r1"] = fig_headline(plt, st, rows, N)
    K["R2"], K["r2"] = fig_audits(plt, st, root)
    K["R3"], K["r3"] = fig_ifeval(plt, st, root)
    K["R4"], K["r4"] = fig_lowbit(plt, st, root, A, N)
    K["R5"], K["r5"] = fig_speed(plt, st, root, N)
    log = subprocess.run(["git", "-C", str(root), "log", "--format=%h %ad", "--date=short", "--",
                          "site/data/atlas.json"], capture_output=True, text=True).stdout.split("\n")
    builds = [tuple(l.split()) for l in log if l.strip()]
    # one build per day (the last of each day), most recent a.builds days, oldest first
    seen, daily = set(), []
    for sha, d in builds:
        if d not in seen:
            seen.add(d)
            daily.append((sha, d))
    daily = [b for b in reversed(daily) if b[1] >= a.since]
    K["R6"], K["r6"] = fig_stability(plt, st, F, root, subs, daily)
    K["T1"] = tab_frontier(rows)
    K["T2"] = tab_recall(rows)
    K["T3"], K["vbench"] = tab_vbench(F, atlas)
    K["T4"], K["q8"] = tab_retention_q8(root)
    K["T5"] = tab_router(N)
    K["T6"], K["sens"] = tab_sensitivity(gen)
    K["T7"], K["worked"] = worked_example(atlas)
    K["croissant"] = croissant_check(root, a.croissant_python)
    plt.close("all")

    sha = subprocess.run(["git", "-C", str(root), "rev-parse", "--short", "HEAD"], capture_output=True,
                         text=True).stdout.strip()
    (HERE / "kit_values.json").write_text(json.dumps({
        "generated_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "paper_commit": sha, "atlas_sha256": prov["inputs"]["atlas"]["sha256"],
        "atlas_generated_at": atlas.get("generated_at"),
        "headline": {"gap_n": len(gap), "robust_n": len(rob), "loo": K["r1"]},
        "match_by_source": K["r2"]["match_by_source"], "license_confusion": K["r2"]["license_confusion"],
        "license_diff": K["r2"]["license_diff"], "ifeval": K["r3"],
        "realsim_worst": K["r4"]["worst"],
        "speed_points": K["r5"]["n_by"],
        "build_stability": None if not K["r6"] else {
            "builds": [(b["date"], b["sha"], b["nmodels"]) for b in K["r6"]["res"]],
            "robust": K["r6"]["robust"], "medians": K["r6"]["meds"], "medians_common": K["r6"]["meds_common"], "common": K["r6"]["common"], "same_best": K["r6"]["same"]},
        "vbench": K["vbench"], "worked": K["worked"], "croissant": K["croissant"],
    }, indent=1, default=str) + "\n")
    render(N, K, sha)
    print(json.dumps({k: v for k, v in K.items() if isinstance(v, str)}, indent=1))


def render(N, K, sha):
    """Fill answers_template.md -> ANSWERS.md. Unknown keys are an error, so no answer ships with a hole."""
    r6 = K["r6"]
    q8 = K["q8"]
    q4 = [float(r[3]) for r in q8 if r[1] == "Q4_K_M"]
    ge39 = [float(r[3]) for r in q8 if r[2] and float(r[2]) >= 3.9 and r[1] != "Q8_0"]
    lt3 = [float(r[3]) for r in q8 if r[2] and float(r[2]) < 3.0]
    vb = {row[0]: row for row in K["vbench"]}
    w = {(row[0], row[1]): row for row in K["worked"]}
    asr, chat = w[("16 GB laptop, 4-core CPU", "Speech recognition")], w[("16 GB laptop, 4-core CPU", "Chat")]
    rob_names = [r["name"] for r in K["rows"] if r["robust"]]
    cro, cro_log = K["croissant"]
    warn = re.findall(r"different keys are: \{(.*?)\}", cro_log)
    sp = K["r5"]["n_by"]
    outside = K["r3"]["outside"]
    ext = {
        "paper_commit": sha,
        "loo_min": f"{K['r1']['loo_min']:.0f}", "loo_max": f"{K['r1']['loo_max']:.0f}",
        "n_x64": sp.get("x64, 4 vCPU", 0), "n_arm": sp.get("Arm64, 4 vCPU", 0), "n_mac": sp.get("macOS Arm64 (M-series)", 0),
        "nbuilds": len(r6["res"]), "build_first": r6["res"][0]["date"], "build_last": r6["res"][-1]["date"],
        "ncommon": len(r6["common"]), "med_common": f"{r6['meds_common'][-1]:.0f}",
        "q8_q4km_min": f"{min(q4):.1f}", "q8_q4km_max": f"{max(q4):.1f}", "q8_ge39_min": f"{min(ge39):.1f}",
        "q8_lt3_min": f"{min(lt3):.1f}", "q8_lt3_med": f"{statistics.median(lt3):.1f}",
        "ifeval_outside": ", ".join(f"{m.split('/')[-1]} ({d:+.1f})" for m, d in outside[:-1])
                          + f" and {outside[-1][0].split('/')[-1]} ({outside[-1][1]:+.1f})",
        "vb_small": vb["Wan-AI/Wan2.1-T2V-1.3B"][2], "vb_large": vb["Wan-AI/Wan2.1-T2V-14B"][2], "vb_n": len(K["vbench"]),
        "robust_names": ", ".join(rob_names[:-1]) + " and " + rob_names[-1],
        "w_chat_speed": chat[7].replace("gen_tok_s", "tokens/s"), "kit_missing": N["x.kit.missing"].lower(), "w_asr": asr[2], "w_asr_score": asr[4], "w_chat": chat[2], "w_chat_file": chat[3], "w_chat_score": chat[4],
        "croissant": {"passes": "it loads without errors, with one warning"}.get(cro, cro),
        "croissant_warn": ", ".join(sorted(w.strip() for w in warn[0].split(","))) if warn else "none reported",
    }
    t = (HERE / "answers_template.md").read_text()

    def sub(m):
        key = m.group(1)
        if key.startswith("k."):
            v = ext.get(key[2:])
        else:
            v = N.get(key)
        if v is None:
            sys.exit(f"answers_template.md: no value for {{{{{key}}}}}")
        return str(v)
    out = re.sub(r"\{\{([^}]+)\}\}", sub, t)
    out = out.replace("<!-- Generated from rebuttal/answers_template.md by rebuttal/build_kit.py. Edit the template, not ANSWERS.md. -->",
                      "<!-- Generated by rebuttal/build_kit.py from answers_template.md. Do not edit by hand. -->")
    (HERE / "ANSWERS.md").write_text(out)


if __name__ == "__main__":
    main()
