"""Case-study figure for the hot-swap router (atlas-figures style, paper/style.py).

    python -m bench.hotswap.figures --results bench/hotswap/results/<run> [--sim sim.json] \
        [--profile measured_profile.json] [--plans plans_mnms.json] --out paper/figures/fig_hotswap

Panels: A swap cost per model (cold vs warm load, resident size); B simulated model loads at 16 GB per
eviction policy, without and with preloading the next model; C context retention (probe
accuracy) per handoff strategy, 95% Wilson CI; D cross-modal task success per handoff strategy
(n per check; black line: range over the packet runs that differ only in residency policy);
E model loads per policy, real runs vs simulation; F planner accuracy on m&m's (held out).
Every number comes from the JSON inputs; panels without input are left out.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "paper"))
import style  # noqa: E402

MEM_ORDER = ["none", "last", "full", "packet"]
MEM_LABEL = {"none": "None", "last": "Last turn", "full": "Full transcript", "packet": "Packet (ours)"}
MEM_SHORT = {"none": "None", "last": "Last", "full": "Full", "packet": "Packet"}
POL_ORDER = ["cold", "lru1", "lru", "group", "cost", "belady"]
POL_LABEL = {"cold": "Unload each step", "lru1": "Keep last", "lru": "LRU", "group": "One per group",
             "cost": "Cost-aware (ours)", "belady": "Oracle"}
POL_MARK = dict(zip(POL_ORDER, ["o", "s", "^", "v", "D", "x"]))
POL_LS = dict(zip(POL_ORDER, [":", "--", "-.", (0, (3, 1, 1, 1)), "-", (0, (1, 1))]))
SHORT = {"qwen3_4b": "Qwen3-4B", "qwen25_coder_7b": "Coder-7B", "internvl3_2b": "InternVL3-2B",
         "qwen3_asr_0p6b": "Qwen3-ASR-0.6B", "kokoro_82m": "Kokoro-82M", "sd_turbo": "SD-Turbo",
         "ltx_te": "LTX text enc.", "ltx_dit": "LTX denoiser", "qwen25_1p5b_planner": "Planner 1.5B"}


def cfg(summary: dict, policy=None, prefetch=None, memory=None, planner="rules"):
    for k, v in summary["configs"].items():
        parts = dict(x.split("=", 1) for x in k.split(" / ")[1:])
        pol, pf = k.split(" / ")[0].split("+")
        if (policy in (None, pol) and prefetch in (None, pf) and memory in (None, parts.get("mem"))
                and planner == parts.get("plan")):
            yield (pol, pf, parts.get("mem")), v


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--results", type=Path, required=True)
    ap.add_argument("--sim", type=Path)
    ap.add_argument("--profile", type=Path)
    ap.add_argument("--plans", type=Path)
    ap.add_argument("--out", type=Path, required=True)
    a = ap.parse_args()
    style.apply()
    import matplotlib.pyplot as plt
    import numpy as np

    summ = json.loads((a.results / "summary.json").read_text())
    prof = json.loads((a.profile or a.results / "measured_profile.json").read_text()) \
        if (a.profile or a.results / "measured_profile.json").exists() else None
    sim = json.loads(a.sim.read_text()) if a.sim and a.sim.exists() else None
    plans = json.loads((a.plans or a.results / "plans_mnms.json").read_text()) \
        if (a.plans or a.results / "plans_mnms.json").exists() else None

    fig, axd = plt.subplot_mosaic("ABC;DEF", figsize=(style.FULL, 6.0), constrained_layout=True,
                                  width_ratios=[1.0, 1.0, 1.25])
    used = []

    # A: swap cost per model
    ax = axd["A"]
    if prof:
        keys = [k for k in SHORT if k in prof and prof[k].get("load_cold_s") is not None]
        y = np.arange(len(keys))
        cold = [prof[k]["load_cold_s"] for k in keys]
        warm = [prof[k].get("load_warm_s") or 0 for k in keys]
        ax.barh(y + 0.2, cold, 0.38, color=style.RED, label="Cold (page cache empty)")
        ax.barh(y - 0.2, warm, 0.38, color=style.GRAY_LIGHT, edgecolor=style.GRAY_DARK, hatch="////",
                linewidth=0.5, label="Warm (files cached)")
        for yi, k in zip(y, keys):
            if prof[k].get("mem_gb"):
                ax.text(max(cold[list(keys).index(k)], warm[list(keys).index(k)]) * 1.05, yi,
                        f"{prof[k]['mem_gb']:.1f} GB", va="center", fontsize=style.TICK - 1, color=style.GRAY_DARK)
        ax.set_yticks(y, [SHORT[k] for k in keys])
        ax.invert_yaxis()
        ax.set_xscale("log")
        import matplotlib.ticker as mt  # plain tick labels: mathtext powers would embed a TrueType font
        ax.xaxis.set_major_formatter(mt.FuncFormatter(lambda v, _: f"{v:g}"))
        ax.xaxis.set_minor_formatter(mt.NullFormatter())
        ax.set_xlabel("Load time (s, log scale)")
        ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.32), ncol=1, frameon=False, fontsize=style.TICK - 1)
        used.append(ax)
    else:
        ax.remove()

    # B: simulated model loads at 16 GB per eviction policy, without and with preloading the next model
    ax = axd["B"]
    if sim:
        s16 = {(r["policy"], r["prefetch"]): r["n_loads"] for r in sim["rows"] if r["budget_gb"] == 16}
        pols = [p for p in ("cold", "lru1", "lru", "cost", "belady") if (p, "none") in s16]
        short = {"cold": "Unload", "lru1": "Keep last", "lru": "LRU", "cost": "Cost-aware", "belady": "Oracle"}
        y = np.arange(len(pols))
        nopre = [s16[(p, "none")] for p in pols]
        pre = [s16.get((p, "preload")) for p in pols]
        ax.barh(y - 0.2, nopre, 0.38, color=style.GRAY_LIGHT, edgecolor=style.GRAY_DARK, linewidth=0.5,
                label="No preload")
        yp = [yi for yi, v in zip(y, pre) if v is not None]
        ax.barh(np.array(yp) + 0.2, [v for v in pre if v is not None], 0.38, color=style.RED, label="Preload next")
        ax.set_yticks(y, [short[p] for p in pols])
        ax.invert_yaxis()
        ax.set_xlabel("Simulated loads at 16 GB")
        ax.set_xticks([0, 150, 300])
        ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.32), ncol=1, frameon=False, fontsize=style.TICK - 1)
        used.append(ax)
    else:
        ax.remove()

    # C: retention per handoff strategy
    ax = axd["C"]
    mem = {m: v for (pol, pf, m), v in cfg(summ, policy="cost", prefetch="warm")}
    if mem:
        ms = [m for m in MEM_ORDER if m in mem and mem[m]["probe_acc"]["mean"] is not None]
        vals = [mem[m]["probe_acc"]["mean"] for m in ms]
        lo = [mem[m]["probe_acc"]["mean"] - mem[m]["probe_acc"]["ci95"][0] for m in ms]
        hi = [mem[m]["probe_acc"]["ci95"][1] - mem[m]["probe_acc"]["mean"] for m in ms]
        cols = [style.RED if m == "packet" else style.GRAY_LIGHT for m in ms]
        ax.barh(range(len(ms)), vals, color=cols, edgecolor=style.GRAY_DARK, linewidth=0.5,
                xerr=[lo, hi], capsize=2, error_kw={"elinewidth": 0.8})
        ax.set_yticks(range(len(ms)), [MEM_SHORT[m] for m in ms])
        ax.invert_yaxis()
        ax.set_xlim(0, 1)
        ax.set_xlabel("Probe accuracy")
        used.append(ax)
    else:
        ax.remove()

    # D: cross-modal generation quality per handoff strategy (steps that act on earlier turns)
    ax = axd["D"]
    dchecks = [("breed_ok", "Breed"), ("style_ok", "Style"), ("code_ok", "Code"), ("video_ok", "Video")]
    if mem:
        dchecks = [(k, lab_) for k, lab_ in dchecks if any(k in mem[m]["checks"] for m in ms)]
        w = 0.8 / len(ms)
        x = np.arange(len(dchecks))[::-1]
        hatches = {"none": "", "last": "....", "full": "////", "packet": ""}
        for i, m in enumerate(ms):
            vals = [(mem[m]["checks"].get(k) or {}).get("mean") or 0.0 for k, _ in dchecks]
            ax.barh(x - (i - (len(ms) - 1) / 2) * w, vals, w,
                   color=style.RED if m == "packet" else style.GRAY_DARK if m == "full" else
                   style.GRAY if m == "last" else style.GRAY_LIGHT,
                   hatch=hatches.get(m, ""), edgecolor="white", linewidth=0.3, label=MEM_LABEL[m])
        # spread of the packet runs that differ only in residency policy (same hand-over and planner)
        pk = [v for (pol, pf, m), v in cfg(summ, memory="packet")]
        ip = ms.index("packet") if "packet" in ms else None
        if ip is not None and len(pk) > 1:
            for xi, (k, _) in zip(x, dchecks):
                r = [v["checks"][k]["mean"] for v in pk if k in v["checks"]]
                if r and max(r) > min(r):
                    yy = xi - (ip - (len(ms) - 1) / 2) * w
                    ax.plot([min(r), max(r)], [yy, yy], color=style.INK, lw=1.0, solid_capstyle="butt")
                    ax.plot([min(r), max(r)], [yy, yy], "|", color=style.INK, ms=5)
        nn = {k: max((mem[m]["checks"].get(k) or {}).get("n", 0) for m in ms) for k, _ in dchecks}
        ax.set_yticks(x, [f"{lab_} (n={nn[k]})" for k, lab_ in dchecks])
        ax.set_xlim(0, 1)
        ax.set_xlabel("Task success rate")
        ax.legend(fontsize=style.TICK - 1, loc="upper center", bbox_to_anchor=(0.4, -0.3), ncol=2, frameon=False,
                  handlelength=1.0, columnspacing=0.6, handletextpad=0.3)
        used.append(ax)
    else:
        ax.remove()

    # E: model loads per policy, real runs (bars) vs trace simulation at 16 GB (markers)
    ax = axd["E"]
    pols = {}
    for (pol, pf, m), v in cfg(summ, memory="packet"):
        pols[(pol, pf)] = v
    if pols:
        names = sorted(pols, key=lambda k: (POL_ORDER.index(k[0]), ["none", "warm", "preload"].index(k[1])))
        real = [pols[n]["latency"]["n_loads"] for n in names]
        y = np.arange(len(names))
        ax.barh(y, real, 0.6, color=[style.RED if n[1] == "preload" else style.GRAY_LIGHT for n in names],
                edgecolor=style.GRAY_DARK, linewidth=0.5, label="Measured")
        if sim:
            simv = {(r["policy"], r["prefetch"]): r["n_loads"] for r in sim["rows"] if r["budget_gb"] == 16}
            sy = [i for i, n in enumerate(names) if n in simv]
            ax.plot([simv[names[i]] for i in sy], sy, "D", color=style.BLUE, markersize=4, linestyle="none",
                    label="Simulated")
        short = {"cold": "Unload", "lru1": "Keep last", "cost": "Cost-aware"}
        lab = [short.get(n[0], n[0]) + (" + preload" if n[1] == "preload" else " + warm" if n[1] == "warm" else "")
               for n in names]
        ax.set_yticks(y, lab)
        ax.invert_yaxis()
        ax.set_xlabel("Measured loads")
        ax.set_xticks([0, 150, 300])
        ax.legend(fontsize=style.TICK - 1, loc="upper center", bbox_to_anchor=(0.4, -0.3), ncol=2, frameon=False,
                  handletextpad=0.3, columnspacing=0.8)
        used.append(ax)
    else:
        ax.remove()

    # F: planners on m&m's
    ax = axd["F"]
    if plans:
        names = [p for p in ("rules", "embed", "llm") if p in plans["planners"]]
        lab = {"rules": "Rules", "embed": "Emb.", "llm": "LLM"}
        x = np.arange(len(names)) * 1.3
        f1 = [plans["planners"][n]["tool_f1"] for n in names]
        ex = [plans["planners"][n]["exact_seq"] for n in names]
        exci = [plans["planners"][n]["exact_seq_ci95"] for n in names]
        ax.bar(x - 0.2, f1, 0.38, color=style.BLUE, label="Tool F1")
        ax.bar(x + 0.2, ex, 0.38, color=style.BLUE_LIGHT, hatch="////", edgecolor=style.GRAY_DARK, linewidth=0.5,
               yerr=[[e - c[0] for e, c in zip(ex, exci)], [c[1] - e for e, c in zip(ex, exci)]], capsize=2,
               label="Exact plan")
        ax.set_xticks(x, [lab[n] for n in names], fontsize=style.TICK - 2)
        ax.set_ylim(0, 1)
        ax.set_ylabel("Score on m&m's")
        ax.set_ylim(0, 1.15)
        ax.legend(fontsize=style.TICK - 1, loc="upper left", ncol=1, frameon=False)
        used.append(ax)
    else:
        ax.remove()

    style.panel_labels(used)
    a.out.parent.mkdir(parents=True, exist_ok=True)
    for ext in ("pdf", "png"):
        fig.savefig(a.out.with_suffix(f".{ext}"))
    print(f"wrote {a.out}.pdf/.png with {len(used)} panels (font {style.FONT_USED})")


if __name__ == "__main__":
    main()
