"""Figure for the Q4 vs Q8 Claude-judge study: paper-acl/generated/fig_acl_qjudge.{pdf,png}.

  python paper-acl/analyses/qjudge/fig_qj.py   (reads paper-acl/generated/qjudge/, uses paper/style.py)
A: per-model Q4 win rate with 95% bootstrap CIs; B: judge checks; C: judge win rate vs IFEval change.
"""
from __future__ import annotations

import gzip
import json
import sys
from collections import defaultdict
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "paper"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from analyze import VAL, q4_score  # noqa: E402

D = ROOT / "paper-acl/generated/qjudge"
OUT = ROOT / "paper-acl/generated"


def main() -> int:
    import style as st
    st.apply()
    import matplotlib.pyplot as plt
    pairs = [json.loads(l) for l in gzip.open(D / "pairs.jsonl.gz", "rt")]
    J = [json.loads(l) for l in gzip.open(D / "judgments.jsonl.gz", "rt")]
    K = json.loads((D / "summary.json").read_text())
    per = json.loads((D / "per_model.json").read_text())
    g = defaultdict(list)
    for j in J:
        if j.get("verdict") in VAL and j["rep"] == 0:
            g[j["i"]].append(0.5 + 0.5 * np.sign(q4_score(j["order"], j["verdict"])))
    bym = defaultdict(list)
    for i, p in enumerate(pairs):
        if p["kind"] == "differ" and g.get(i):
            bym[p["model_id"]].append(np.mean(g[i]))
    rng = np.random.default_rng(20261214)
    rows = []
    for m, v in bym.items():
        v = np.array(v)
        bs = [rng.choice(v, len(v)).mean() for _ in range(2000)]
        rows.append((m, 100 * v.mean(), 100 * np.percentile(bs, 2.5), 100 * np.percentile(bs, 97.5)))
    rows.sort(key=lambda r: r[1])

    fig = plt.figure(figsize=(6.3, 3.8), constrained_layout=True)
    gs = fig.add_gridspec(2, 2, width_ratios=[1.25, 1])
    axA, axB, axC = fig.add_subplot(gs[:, 0]), fig.add_subplot(gs[0, 1]), fig.add_subplot(gs[1, 1])

    y = np.arange(len(rows))
    sig = [r[3] < 50 for r in rows]
    for yi, r, s in zip(y, rows, sig):
        axA.plot([r[2], r[3]], [yi, yi], color=st.RED if s else st.GRAY_LIGHT, lw=1.2)
        axA.plot(r[1], yi, "o", color=st.RED if s else st.GRAY_DARK, ms=3.5, mfc=st.RED if s else "white")
    axA.axvline(50, color=st.GREY, lw=0.9, ls=(0, (4, 2)))
    pw, lo, hi = float(K["acl.qj.wr.differ"]), float(K["acl.qj.wr.differ.lo"]), float(K["acl.qj.wr.differ.hi"])
    axA.axvspan(lo, hi, color=st.BLUE_LIGHT, alpha=0.35, lw=0)
    axA.axvline(pw, color=st.BLUE, lw=1.0)
    axA.text(pw + 0.6, -1.15, f"pooled {pw:.1f} [{lo:.1f}, {hi:.1f}]", color=st.BLUE, fontsize=st.TICK - 1, ha="left", va="center")
    axA.set_yticks(y, [r[0].split("/")[1].replace("-Instruct", "").replace("-instruct", "")[:24] for r in rows], fontsize=6.5)
    axA.set_ylim(-1.8, len(rows) - 0.3)
    axA.set_xlabel("Q4_K_M win rate vs Q8_0 (%)")

    checks = [("Placebo tie", "acl.qj.placebo.tie", 100),
              ("Agrees w/ checker", "acl.qj.valid.agree", 100),
              ("Repeat agrees", "acl.qj.self.exact", 100),
              ("Swap consistent", "acl.qj.swap.consistent", 100),
              ("First shown wins", "acl.qj.pos.first.win", 50)]
    yb = np.arange(len(checks))[::-1]
    vals = [float(K[c[1]]) for c in checks]
    axB.barh(yb, vals, color=[st.GRAY_DARK] * 4 + [st.BLUE], height=0.6)
    for yi, v in zip(yb, vals):
        axB.text(v + 1.5, yi, f"{v:.0f}", va="center", fontsize=st.TICK - 1)
    axB.axvline(50, color=st.GREY, lw=0.9, ls=(0, (4, 2)))
    axB.set_yticks(yb, [c[0] for c in checks], fontsize=7)
    axB.set_xlim(0, 112)
    axB.set_xlabel("Judge check (%)")

    d = {r["model_id"]: r["ifeval_delta_pts"] for r in per}
    xs = np.array([d[r[0]] for r in rows]); ys = np.array([r[1] for r in rows])
    axC.axhline(50, color=st.GREY, lw=0.9, ls=(0, (4, 2)))
    axC.axvline(0, color=st.GREY, lw=0.9, ls=(0, (4, 2)))
    axC.scatter(xs, ys, s=14, color=st.RED, edgecolor="white", linewidth=0.4, zorder=3)
    axC.set_xlabel("IFEval change, Q4 \u2212 Q8 (pts)")
    axC.set_ylabel("Win rate (%)")
    axC.text(0.98, 0.04, f"Spearman {K['acl.qj.rho.ifeval']}", transform=axC.transAxes, fontsize=st.TICK - 1, va="bottom", ha="right")
    st.panel_labels([axA, axB, axC])
    for ext in ("pdf", "png"):
        fig.savefig(OUT / f"fig_acl_qjudge.{ext}")
    print("wrote", OUT / "fig_acl_qjudge.pdf")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
