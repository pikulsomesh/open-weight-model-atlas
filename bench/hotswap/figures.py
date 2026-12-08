"""Case-study figure for the hot-swap router (atlas-figures style, paper/style.py).

    python -m bench.hotswap.figures --results bench/hotswap/results/<run> [--sim sim.json] \
        [--profile measured_profile.json] [--plans plans_mnms.json] --out paper/figures/fig_hotswap

Panels: A swap cost per model (cold vs warm load, resident size); B session time vs RAM budget per
policy (simulation from measured swap costs; real runs as points); C context retention (probe
accuracy) per handoff strategy, 95% Wilson CI; D retention vs model swaps since the fact;
E where a turn's time goes (load vs run) per policy, real runs; F planner accuracy on m&m's (held out).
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

    fig, axd = plt.subplot_mosaic("ABC;DEF", figsize=(style.FULL, 5.4), constrained_layout=True)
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
        ax.set_xlabel("Load time (s, log scale)")
        ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.32), ncol=1, frameon=False, fontsize=style.TICK - 1)
        used.append(ax)
    else:
        ax.remove()

    # B: session time vs budget (simulation) + real points
    ax = axd["B"]
    if sim:
        rows = sim["rows"]
        for pol in POL_ORDER:
            pts = sorted((r["budget_gb"], r["session_mean_s"]) for r in rows
                         if r["policy"] == pol and r["prefetch"] == ("warm" if pol == "cost" else "none") and not r.get("failed_steps"))
            if pts:
                xs, ys = zip(*pts)
                ax.plot(xs, ys, linestyle=POL_LS[pol], marker=POL_MARK[pol], color=style.RED if pol == "cost" else
                        style.BLUE if pol == "belady" else style.GRAY_DARK, label=POL_LABEL[pol], markersize=4,
                        fillstyle="none")
        ax.set_xlabel("RAM budget (GB)")
        ax.set_ylabel("Mean session time (s)")
        ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.30), ncol=2, frameon=False, fontsize=style.TICK - 2,
                  handlelength=2.6, columnspacing=0.8)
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
        ax.bar(range(len(ms)), vals, color=cols, edgecolor=style.GRAY_DARK, linewidth=0.5,
               yerr=[lo, hi], capsize=2, error_kw={"elinewidth": 0.8})
        ax.set_xticks(range(len(ms)), [MEM_LABEL[m] for m in ms], rotation=25, ha="right")
        ax.set_ylim(0, 1)
        ax.set_ylabel("Probe accuracy")
        used.append(ax)
    else:
        ax.remove()

    # D: retention vs swaps since the fact
    ax = axd["D"]
    if mem:
        for m in ms:
            c = mem[m].get("probe_by_swaps") or {}
            pts = sorted((int(k), v["mean"], v["n"]) for k, v in c.items() if v["n"] >= 3)
            if pts:
                xs, ys, _ = zip(*pts)
                ax.plot(xs, ys, "-" if m == "packet" else "--", marker="o" if m == "packet" else "s",
                        color=style.RED if m == "packet" else style.GRAY_DARK if m == "full" else style.GRAY,
                        label=MEM_LABEL[m], fillstyle="full" if m == "packet" else "none", markersize=4)
        ax.set_xlabel("Model loads between fact and probe")
        ax.set_ylabel("Probe accuracy")
        ax.set_ylim(0, 1.05)
        ax.legend(fontsize=style.TICK - 2)
        used.append(ax)
    else:
        ax.remove()

    # E: load vs run time per turn, real runs per policy
    ax = axd["E"]
    pols = {}
    for (pol, pf, m), v in cfg(summ, memory="packet"):
        pols[f"{pol}+{pf}"] = v
    if pols:
        names = sorted(pols, key=lambda k: (POL_ORDER.index(k.split("+")[0]), k))
        load = [pols[n]["latency"]["load_sum_s"] / pols[n]["n_turns"] for n in names]
        tot = [pols[n]["latency"]["turn_total_sum_s"] / pols[n]["n_turns"] for n in names]
        run = [t - lo_ for t, lo_ in zip(tot, load)]
        x = np.arange(len(names))
        ax.bar(x, run, color=style.GRAY_LIGHT, edgecolor=style.GRAY_DARK, linewidth=0.5, label="Model running")
        ax.bar(x, load, bottom=run, color=style.RED, label="Loading (swap)")
        lab = [POL_LABEL[n.split("+")[0]] + ("\n+ preload" if n.endswith("preload") else "\n+ warm" if n.endswith("warm") else "")
               for n in names]
        ax.set_xticks(x, lab, rotation=30, ha="right", fontsize=style.TICK - 1)
        ax.set_ylabel("Mean time per turn (s)")
        ax.set_ylim(0, max(tot) * 1.35)
        ax.legend(fontsize=style.TICK - 2, loc="upper left", frameon=False)
        used.append(ax)
    else:
        ax.remove()

    # F: planners on m&m's
    ax = axd["F"]
    if plans:
        names = [p for p in ("rules", "embed", "llm") if p in plans["planners"]]
        lab = {"rules": "Rules", "embed": "Rules +\nMiniLM", "llm": "LLM\n1.5B"}
        x = np.arange(len(names))
        f1 = [plans["planners"][n]["tool_f1"] for n in names]
        ex = [plans["planners"][n]["exact_seq"] for n in names]
        exci = [plans["planners"][n]["exact_seq_ci95"] for n in names]
        ax.bar(x - 0.2, f1, 0.38, color=style.BLUE, label="Tool F1")
        ax.bar(x + 0.2, ex, 0.38, color=style.BLUE_LIGHT, hatch="////", edgecolor=style.GRAY_DARK, linewidth=0.5,
               yerr=[[e - c[0] for e, c in zip(ex, exci)], [c[1] - e for e, c in zip(ex, exci)]], capsize=2,
               label="Exact plan")
        ax.set_xticks(x, [lab[n] for n in names], fontsize=style.TICK - 1)
        ax.set_ylim(0, 1)
        ax.set_ylabel(f"m&m's (n={plans['n']})")
        ax.legend(fontsize=style.TICK - 2)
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
