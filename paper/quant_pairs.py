"""Same-uploader Q4_K_M vs Q8_0 comparison (paper Appendix "Quantization alone, same uploader").

A score difference between two downloadable files of one model mixes the effect of quantization with
differences between uploaders (imatrix calibration, conversion script, llama.cpp version used to quantize,
chat template baked into the file). Holding the uploader fixed isolates quantization. Existing data only;
nothing is run again.

  Q1 IFEval (generation)   docs/reports/ifeval_recheck_run*.csv: the same harness (llama.cpp llama-server,
                           541 prompts, greedy, lm-eval checker) on each model's Q8_0 file and on its Q4_K_M
                           file. Pairs are kept only when both files come from the same Hugging Face repository
                           (hence the same uploader). Score = mean of prompt-strict and instruction-strict.
  Q2 Multiple choice       curated/quant_retention_measured.csv: Q4_K_M and Q8_0 accuracy of the same repository
                           on ARC-Challenge, HellaSwag and WinoGrande (same item subsets, same build).

Statistics: per-pair difference Q4_K_M - Q8_0 in points; paired median with a percentile bootstrap 95% CI over
models (10,000 draws, seed 0); exact two-sided Wilcoxon signed-rank test (mid-ranks, zeros dropped); per-pair
noise from the per-file prompt-bootstrap CIs, combined as independent (conservative: the two files answer the
same prompts, so the true difference is less noisy than this).

Called from figures.py like analyses.run (shares Numbers, style and save); keys are prefixed "qp.".
Standalone:  python paper/quant_pairs.py [--out paper/generated]
"""
from __future__ import annotations

import csv
import math
import statistics
from collections import defaultdict
from pathlib import Path

import numpy as np

Q8, Q4 = "Q8_0", "Q4_K_M"
MC_TASKS = ["arc_challenge", "hellaswag", "winogrande"]
MC_LABEL = {"arc_challenge": "ARC", "hellaswag": "HSwag", "winogrande": "Wino"}
BOOT, SEED = 10_000, 0


def f1(x):
    """One decimal, never "-0.0"."""
    v = round(x, 1)
    return f"{0.0 if v == 0 else v:.1f}"


def uploader(repo):
    return repo.split("/")[0]


def boot_median_ci(x, iters=BOOT, seed=SEED):
    x = np.asarray(x, float)
    rng = np.random.default_rng(seed)
    b = np.median(x[rng.integers(0, len(x), (iters, len(x)))], axis=1)
    return float(np.percentile(b, 2.5)), float(np.percentile(b, 97.5))


def wilcoxon_exact(d):
    """Exact two-sided Wilcoxon signed-rank p-value (zeros dropped, mid-ranks for ties), by dynamic
    programming over doubled ranks so ties stay integers."""
    d = [v for v in d if abs(v) > 1e-12]
    n = len(d)
    if n == 0:
        return 1.0, 0
    a = sorted(range(n), key=lambda i: abs(d[i]))
    r2 = [0] * n
    i = 0
    while i < n:
        j = i
        while j + 1 < n and abs(abs(d[a[j + 1]]) - abs(d[a[i]])) < 1e-12:
            j += 1
        for k in range(i, j + 1):
            r2[a[k]] = i + j + 2          # 2 * mid-rank
        i = j + 1
    total = sum(r2)
    w_plus = sum(r for r, v in zip(r2, d) if v > 0)
    dist = np.zeros(total + 1)
    dist[0] = 1.0
    for r in r2:
        nxt = dist.copy()
        nxt[r:] += dist[:-r]
        dist = nxt
    dist /= dist.sum()
    lo = dist[: min(w_plus, total - w_plus) + 1].sum()
    return float(min(1.0, 2 * lo)), n


# The original Q8_0 (b13035) and Q4_K_M (b13119) re-check runs. Later runs (e.g. the same-build pinned re-runs
# below) are read only when asked for, so adding a report never silently changes the numbers built on these two.
LEGACY_RUNS = (47686575302, 48226983155)
# Same-build re-runs: one pinned llama.cpp build (b13258-0f8f3d7b9), pinned HF revisions; the last id is the
# re-run of the one failed Q8_0 shard (Phi-3.5-mini).
SAME_BUILD_RUNS = (49212517222, 49212527123, 49635045884)


def load_ifeval(root, runs=LEGACY_RUNS):
    """{model: {quant: row}} from the IFEval re-check reports of `runs`; a later run replaces an earlier one."""
    by = defaultdict(dict)
    for p in [Path(root) / "docs" / "reports" / f"ifeval_recheck_run{r}.csv" for r in runs]:
        if not p.exists():
            continue
        for r in csv.DictReader(p.open()):
            if r.get("measured") and r.get("quant") in (Q8, Q4):
                by[r["model_id"]][r["quant"]] = r
    return by


def ifeval_pairs(root, runs=LEGACY_RUNS):
    by = load_ifeval(root, runs)
    both = {m: q for m, q in by.items() if Q8 in q and Q4 in q}
    same = []
    for m, q in sorted(both.items()):
        r8, r4 = q[Q8], q[Q4]
        if r8["variant_repo"] != r4["variant_repo"]:
            continue
        s8, s4 = 100 * float(r8["measured"]), 100 * float(r4["measured"])
        h8 = 100 * (float(r8["ci95_hi"]) - float(r8["ci95_lo"])) / 2
        h4 = 100 * (float(r4["ci95_hi"]) - float(r4["ci95_lo"])) / 2
        same.append(dict(model=m, uploader=uploader(r8["variant_repo"]),
                         first_party=uploader(r8["variant_repo"]) == m.split("/")[0],
                         q8=s8, q4=s4, d=s4 - s8, ratio=100 * s4 / s8, half=math.hypot(h8, h4),
                         trunc8=float(r8["truncated_pct"]), trunc4=float(r4["truncated_pct"]),
                         build8=r8["llama_build"], build4=r4["llama_build"],
                         machine8=r8["machine_id"], machine4=r4["machine_id"]))
    return same, len(by), len(both)


def mc_pairs(root):
    p = Path(root) / "curated" / "quant_retention_measured.csv"
    if not p.exists():
        return []
    acc = defaultdict(dict)
    for r in csv.DictReader(p.open()):
        if r["task"] in MC_TASKS and r["quant_type"] in (Q8, Q4) and r.get("acc_quant"):
            acc[(r["model_id"], r["task"])][r["quant_type"]] = r
    out = []
    for (m, t), q in sorted(acc.items()):
        if Q8 in q and Q4 in q and q[Q8]["variant_repo_id"] == q[Q4]["variant_repo_id"]:
            out.append(dict(model=m, task=t, uploader=uploader(q[Q8]["variant_repo_id"]),
                            d=100 * (float(q[Q4]["acc_quant"]) - float(q[Q8]["acc_quant"])),
                            n_items=int(q[Q8]["n_tasks"] or 0)))
    return out


def spearman(x, y):
    rx = np.argsort(np.argsort(x)).astype(float)
    ry = np.argsort(np.argsort(y)).astype(float)
    return float(np.corrcoef(rx, ry)[0, 1])


def params_b(atlas):
    """Total parameters (billions) per model from the atlas's original-weights records."""
    out = {}
    for r in (atlas or {}).get("records", []):
        if r.get("quant_method") == "none" and r.get("params_total"):
            out.setdefault(r["model_id"], r["params_total"] / 1e9)
    return out


def analyse(root, nums, atlas=None):
    pairs, n_models, n_both = ifeval_pairs(root)
    size = params_b(atlas)
    for p in pairs:
        p["size"] = size.get(p["model"]) or _size_b(p["model"])
    res = {"pairs": pairs, "mc": mc_pairs(root)}
    if not pairs:
        return res
    d = [p["d"] for p in pairs]
    ratio = [p["ratio"] for p in pairs]
    lo, hi = boot_median_ci(d)
    rlo, rhi = boot_median_ci(ratio)
    pval, n_nz = wilcoxon_exact(d)
    beyond = [p for p in pairs if abs(p["d"]) > p["half"]]
    dtr = [p["trunc4"] - p["trunc8"] for p in pairs]
    worst = min(pairs, key=lambda p: p["d"])
    best = max(pairs, key=lambda p: p["d"])
    res.update(med=statistics.median(d), lo=lo, hi=hi)
    nums.set("qp.if.nboth", n_both)
    nums.set("qp.if.n", len(pairs))
    nums.set("qp.if.nother", n_both - len(pairs))
    nums.set("qp.if.nuploaders", len({p["uploader"] for p in pairs}))
    nums.set("qp.if.nfirst", sum(p["first_party"] for p in pairs))
    nums.set("qp.if.nthird", sum(not p["first_party"] for p in pairs))
    nums.set("qp.if.median", f1(statistics.median(d)))
    nums.set("qp.if.cilo", f1(lo))
    nums.set("qp.if.cihi", f1(hi))
    nums.set("qp.if.mean", f1(statistics.mean(d)))
    nums.set("qp.if.ratio", f1(statistics.median(ratio)))
    nums.set("qp.if.ratiolo", f1(rlo))
    nums.set("qp.if.ratiohi", f1(rhi))
    nums.set("qp.if.nneg", sum(x < 0 for x in d))
    nums.set("qp.if.npos", sum(x > 0 for x in d))
    nums.set("qp.if.p", pval, "{:.3f}" if pval >= 0.001 else "{:.1e}")
    nums.set("qp.if.nnz", n_nz)
    nums.set("qp.if.nbeyond", len(beyond))
    nums.set("qp.if.nbeyondneg", sum(p["d"] < 0 for p in beyond))
    nums.set("qp.if.halfmed", f1(statistics.median(p["half"] for p in pairs)))
    nums.set("qp.if.worst", f1(worst["d"]))
    nums.set("qp.if.worstname", worst["model"].split("/")[-1])
    nums.set("qp.if.best", best["d"], "{:+.1f}")
    nums.set("qp.if.bestname", best["model"].split("/")[-1])
    nums.set("qp.if.n95", sum(r >= 95 for r in ratio))
    nums.set("qp.if.truncmed", f1(statistics.median(dtr)))
    nums.set("qp.if.truncrho", spearman(dtr, d), "{:.2f}")
    nums.set("qp.if.nbuilds", len({p["build8"] for p in pairs} | {p["build4"] for p in pairs}))
    nums.set("qp.if.samebuild", sum(p["build8"] == p["build4"] for p in pairs))
    nums.set("qp.if.samemachine", sum(p["machine8"] == p["machine4"] for p in pairs))
    small = [p["d"] for p in pairs if p["size"] is not None and p["size"] < 2]
    large = [p["d"] for p in pairs if p["size"] is not None and p["size"] >= 2]
    nums.set("qp.if.nsize", len(small) + len(large))
    nums.set("qp.if.sizerho", spearman([p["size"] for p in pairs if p["size"]], [p["d"] for p in pairs if p["size"]]), "{:.2f}")
    if small and large:
        nums.set("qp.if.small.n", len(small))
        nums.set("qp.if.small.median", f1(statistics.median(small)))
        nums.set("qp.if.large.n", len(large))
        nums.set("qp.if.large.median", f1(statistics.median(large)))

    mc = res["mc"]
    if mc:
        per_model = defaultdict(list)
        for r in mc:
            per_model[r["model"]].append(r["d"])
        md = [statistics.mean(v) for v in per_model.values()]
        mlo, mhi = boot_median_ci(md)
        mp, _ = wilcoxon_exact(md)
        res.update(mc_med=statistics.median(md), mc_lo=mlo, mc_hi=mhi, mc_model=per_model)
        nums.set("qp.mc.nmodels", len(per_model))
        nums.set("qp.mc.npairs", len(mc))
        nums.set("qp.mc.nuploaders", len({r["uploader"] for r in mc}))
        nums.set("qp.mc.median", f1(statistics.median(md)))
        nums.set("qp.mc.cilo", f1(mlo))
        nums.set("qp.mc.cihi", f1(mhi))
        nums.set("qp.mc.p", mp, "{:.2f}")
        nums.set("qp.mc.nneg", sum(x < 0 for x in md))
        for t in MC_TASKS:
            v = [r["d"] for r in mc if r["task"] == t]
            if v:
                nums.set(f"qp.mc.{t.replace('_', '')}.median", f1(statistics.median(v)))
                nums.set(f"qp.mc.{t.replace('_', '')}.items", max(r["n_items"] for r in mc if r["task"] == t))
    return res


def _size_b(model):
    import re
    m = re.search(r"(\d+(?:\.\d+)?)\s*([bm])(?![a-z])", model.split("/")[-1].lower())
    if not m:
        return None
    v = float(m.group(1))
    return v / 1000 if m.group(2) == "m" else v


def short(m):
    s = m.split("/")[-1]
    for a, b in (("-Instruct", ""), ("-instruct", ""), ("-chat", ""), ("Llama-3.1-", "L3.1-"), ("Llama-3.2-", "L3.2-"),
                 ("SauerkrautLM-", "Sauerkraut-"), ("Hermes-3-Llama-3.1-", "Hermes-3-")):
        s = s.replace(a, b)
    return s


def draw(fig_axes, st, res):
    axA, axB, axC = fig_axes
    pairs = res["pairs"]
    # A: Q8_0 vs Q4_K_M score, one point per model; marker = who uploaded the pair
    lim = (15, 85)
    axA.plot(lim, lim, color=st.GREY, lw=0.8, ls=(0, (4, 2)), zorder=1)
    for fp, mk, lab in ((True, "o", "Own publisher"), (False, "s", "Third party")):
        xs = [p["q8"] for p in pairs if p["first_party"] == fp]
        ys = [p["q4"] for p in pairs if p["first_party"] == fp]
        axA.scatter(xs, ys, s=18, marker=mk, color=st.RED if fp else st.BLUE, edgecolor="white", lw=0.4,
                    zorder=3, label=lab)
    axA.set_xlim(*lim)
    axA.set_ylim(*lim)
    axA.set_aspect("equal")
    axA.set_xticks([20, 40, 60, 80])
    axA.set_yticks([20, 40, 60, 80])
    axA.set_xlabel("Q8_0 (IFEval pts)")
    axA.set_ylabel("Q4_K_M (IFEval pts)")
    axA.legend(loc="lower right", fontsize=7.5, frameon=False, handletextpad=0.2, borderaxespad=0.2)

    # B: per-pair difference with its (conservative) noise interval, sorted; median and bootstrap CI
    ps = sorted(pairs, key=lambda p: p["d"])
    y = np.arange(len(ps))
    axB.axvspan(res["lo"], res["hi"], color=st.RED_LIGHT, alpha=0.35, lw=0, zorder=0)
    axB.axvline(res["med"], color=st.RED_DARK, lw=1.2, zorder=2)
    axB.axvline(0, color=st.GREY, lw=0.8, ls=(0, (4, 2)), zorder=1)
    for i, p in enumerate(ps):
        out = abs(p["d"]) > p["half"]
        axB.plot([p["d"] - p["half"], p["d"] + p["half"]], [i, i], color=st.GRAY_LIGHT, lw=1.0, zorder=2)
        axB.scatter(p["d"], i, s=14, marker="o" if p["first_party"] else "s", zorder=3,
                    color=(st.RED if p["first_party"] else st.BLUE) if out else "white",
                    edgecolor=st.RED if p["first_party"] else st.BLUE, lw=0.8)
    axB.set_yticks(y)
    axB.set_yticklabels([short(p["model"]) for p in ps], fontsize=5.5)
    axB.tick_params(axis="y", length=0, pad=1)
    axB.set_ylim(-0.7, len(ps) - 0.3)
    axB.set_xlabel("Q4_K_M minus Q8_0 (IFEval pts)")

    # C: multiple-choice cross-check, same uploader, per task; bar = median
    mc = res.get("mc") or []
    if mc:
        rng = np.random.default_rng(1)
        for j, t in enumerate(MC_TASKS):
            v = [r["d"] for r in mc if r["task"] == t]
            x = j + rng.uniform(-0.18, 0.18, len(v))
            axC.scatter(x, v, s=12, color=st.GRAY_DARK, edgecolor="white", lw=0.3, zorder=3)
            axC.plot([j - 0.3, j + 0.3], [statistics.median(v)] * 2, color=st.RED_DARK, lw=1.6, zorder=4)
        axC.axhline(0, color=st.GREY, lw=0.8, ls=(0, (4, 2)), zorder=1)
        axC.set_xticks(range(len(MC_TASKS)))
        axC.set_xticklabels([MC_LABEL[t] for t in MC_TASKS], fontsize=8)
        axC.set_xlim(-0.6, len(MC_TASKS) - 0.4)
        axC.set_ylabel("Q4_K_M minus Q8_0 (acc. pts)")
    for ax in (axA, axB, axC):
        ax.grid(False)
        for s in ("top", "right"):
            ax.spines[s].set_visible(False)


def run(atlas, subs, nums, out, plt, st, save, root):
    res = analyse(root, nums, atlas)
    if len(res["pairs"]) < 3:
        return res
    fig, axes = plt.subplots(1, 3, figsize=(st.FULL, 2.9), layout="constrained",
                             gridspec_kw={"width_ratios": [1, 1.15, 0.75]})
    draw(axes, st, res)
    st.panel_labels(axes)
    save(fig, "fig_x_qpairs")
    return res


def main(argv=None):
    import argparse
    import sys
    here = Path(__file__).resolve().parent
    sys.path.insert(0, str(here))
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--atlas", default=str(here.parent / "site/data/atlas.json"))
    ap.add_argument("--out", default=str(here / "generated"))
    a = ap.parse_args(argv)
    import json
    atlas = json.loads(Path(a.atlas).read_text()) if Path(a.atlas).exists() else None
    import style as st
    st.apply()
    import matplotlib.pyplot as plt
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)

    class Nums:
        def __init__(self):
            self.vals = {}

        def set(self, k, v, f="{:.0f}"):
            if v is None or (isinstance(v, float) and math.isnan(v)):
                return
            self.vals[k] = (f.format(v) if not isinstance(v, str) else v).replace("%", r"\%").replace("_", r"\_")

    nums = Nums()

    def save(fig, name):
        fig.savefig(out / f"{name}.pdf")
        fig.savefig(out / f"{name}.png", dpi=200)
        plt.close(fig)

    run(atlas, None, nums, out, plt, st, save, here.parent)
    (out / "numbers_qp.tex").write_text("% Generated by paper/quant_pairs.py. Do not edit.\n" +
                                        "\n".join(f"\\AtlasSet{{{k}}}{{{v}}}" for k, v in sorted(nums.vals.items())) + "\n")
    for k, v in sorted(nums.vals.items()):
        print(k, v)


if __name__ == "__main__":
    main()
