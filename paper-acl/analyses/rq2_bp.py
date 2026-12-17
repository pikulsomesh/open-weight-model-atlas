"""GPQA Diamond budget x precision interaction (ACL RQ2), following the pre-registered analysis
paper-acl/prereg/gpqa_budget_precision.md (committed before any result; change log at its end).

Inputs: docs/reports/gpqa_run<id>.csv (one row per model|quant|budget|mode, with llama_build) and
docs/reports/gpqa_items_run<id>.json ({model|quant|budget|mode: {item k: [correct, truncated, tokens,
no_letter, loop, zlib_ratio, loop_tail]}}; the last three fields are missing or None in older runs).

Only forced-answer cells on the pinned build are used, so budget is never confounded with the runtime.
Cells of one model are paired by item: I_m uses the items present in all four cells.

Keys (acl.rq2.bp.*):
  <m>.<short|long>.<q8|q4>.acc, <m>.int (+ .lo/.hi item bootstrap), <m>.n, <m>.long
  pooled.int{,.lo,.hi}, pooled.npos, pooled.nmodels, pooled.supported
  long.gap{,.lo,.hi} (90% CI), long.equiv (TOST +-3), short.gap{,.lo,.hi}
  budgeteightk.<q8|q4>.{acc,n,trunc,noans}, budgeteightk.gap{,.lo,.hi}, .paired (Qwen3.5-9B at 8,192 tokens)
  placebo.diff (mean |Q8 - Q8'| over models), placebo.max, placebo.flips, placebo.items
  trunc.<short|long>.<q8|q4>, noans.*, loop.*, medtok.*, split.<both_fin|both_trunc|disc>.<short|long>
"""
from __future__ import annotations

import csv
import json
import math
from collections import defaultdict
from pathlib import Path

import numpy as np

BUILD = "b13258-0f8f3d7b9"
PLACEBO_RUNS = {49646575222}          # Q8_0 rerun at 4k forced, four small models (repeat of 49646511169)
SHORT = 4096
LONG = {"Qwen/Qwen3.5-9B": 32768}    # long budget per model; default 16384
SLUG = {"Qwen/Qwen3-1.7B": "qwenonesev", "Qwen/Qwen3-4B": "qwenfour",
        "deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B": "distill", "microsoft/Phi-4-mini-reasoning": "phi",
        "Qwen/Qwen3.5-9B": "qwennine"}
NAME = {"Qwen/Qwen3-1.7B": "Qwen3-1.7B", "Qwen/Qwen3-4B": "Qwen3-4B",
        "deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B": "R1-Distill-1.5B",
        "microsoft/Phi-4-mini-reasoning": "Phi-4-mini-reasoning", "Qwen/Qwen3.5-9B": "Qwen3.5-9B"}
PREC = {"Q8_0": "q8", "Q4_K_M": "q4"}
BOOT, SEED, MARGIN = 10_000, 0, 3.0


def run_id(p):
    return int(p.stem.rsplit("run", 1)[1])


def load(root):
    """{(model, quant, budget): {k: item}} for the main cells and the placebo cells, pinned build, forced mode."""
    rep = Path(root) / "docs" / "reports"
    main, placebo = defaultdict(dict), defaultdict(dict)
    for c in sorted(rep.glob("gpqa_run*.csv")):
        rid = run_id(c)
        ip = rep / f"gpqa_items_run{rid}.json"
        if not ip.exists():
            continue
        ok = {(r["model_id"], r["quant"], r["budget_tokens"], r.get("mode", "think"))
              for r in csv.DictReader(c.open()) if r.get("llama_build") == BUILD}
        for key, its in json.loads(ip.read_text()).items():
            m, q, b, mode = key.split("|")
            if (m, q, b, mode) not in ok or mode != "forced" or m not in SLUG or q not in PREC:
                continue
            dst = placebo if rid in PLACEBO_RUNS else main
            for k, v in its.items():
                dst[(m, q, int(b))].setdefault(int(k), v)
    return main, placebo


def field(v, i):
    return v[i] if len(v) > i else None


def build(root, out, S):
    main, placebo = load(root)
    rng = np.random.default_rng(SEED)
    models, per = [], {}
    cells_seen = defaultdict(dict)
    for m in SLUG:
        lb = LONG.get(m, 16384)
        cells = {(q, b): main.get((m, q, b), {}) for q in PREC for b in (SHORT, lb)}
        for (q, b), c in cells.items():
            if c:
                cells_seen[m][(q, "short" if b == SHORT else "long")] = c
                S(f"acl.rq2.bp.{SLUG[m]}.{'short' if b == SHORT else 'long'}.{PREC[q]}.acc",
                  100 * np.mean([v[0] for v in c.values()]), "{:.1f}")
                S(f"acl.rq2.bp.{SLUG[m]}.{'short' if b == SHORT else 'long'}.{PREC[q]}.n", len(c))
        if not all(cells.values()):
            continue
        common = sorted(set.intersection(*(set(c) for c in cells.values())))
        if len(common) < 10:
            continue
        A = {key: np.array([cells[key][k][0] for k in common], float) for key in cells}
        dshort = A[("Q4_K_M", SHORT)] - A[("Q8_0", SHORT)]
        dlong = A[("Q4_K_M", lb)] - A[("Q8_0", lb)]
        per[m] = (dshort, dlong)
        models.append(m)
        im = 100 * (dshort.mean() - dlong.mean())
        idx = rng.integers(0, len(common), (2000, len(common)))
        bi = 100 * (dshort[idx].mean(1) - dlong[idx].mean(1))
        k = f"acl.rq2.bp.{SLUG[m]}"
        S(k + ".int", im, "{:+.1f}")
        S(k + ".int.lo", np.percentile(bi, 2.5), "{:+.1f}"); S(k + ".int.hi", np.percentile(bi, 97.5), "{:+.1f}")
        S(k + ".n", len(common)); S(k + ".long", f"{lb // 1024}k")
        S(k + ".short.gap", 100 * dshort.mean(), "{:+.1f}"); S(k + ".long.gap", 100 * dlong.mean(), "{:+.1f}")
        S(k + ".name", NAME[m])

    S("acl.rq2.bp.pooled.nmodels", len(models))
    S("acl.rq2.bp.boot", f"{BOOT:,}")
    res = {"models": models, "per": {m: [list(map(float, a)) for a in per[m]] for m in models}}
    if models:
        ims = [100 * (per[m][0].mean() - per[m][1].mean()) for m in models]
        pooled = float(np.mean(ims))
        # two-stage bootstrap: models, then items within each drawn model (pre-registered: 10,000 draws, seed 0)
        rng = np.random.default_rng(SEED)
        bint, blong, bshort = np.empty(BOOT), np.empty(BOOT), np.empty(BOOT)
        for t in range(BOOT):
            mi = rng.integers(0, len(models), len(models))
            vi, vl, vs = [], [], []
            for j in mi:
                ds, dl = per[models[j]]
                ii = rng.integers(0, len(ds), len(ds))
                s_, l_ = ds[ii].mean(), dl[ii].mean()
                vi.append(s_ - l_); vl.append(l_); vs.append(s_)
            bint[t], blong[t], bshort[t] = 100 * np.mean(vi), 100 * np.mean(vl), 100 * np.mean(vs)
        lo, hi = np.percentile(bint, [2.5, 97.5])
        npos = sum(x > 0 for x in ims)
        S("acl.rq2.bp.pooled.int", pooled, "{:+.1f}")
        S("acl.rq2.bp.pooled.int.lo", lo, "{:+.1f}"); S("acl.rq2.bp.pooled.int.hi", hi, "{:+.1f}")
        S("acl.rq2.bp.pooled.npos", npos)
        S("acl.rq2.bp.pooled.supported", "yes" if (lo > 0 or hi < 0) and npos >= 3 else "no")
        gl = 100 * np.mean([per[m][1].mean() for m in models])
        l90 = np.percentile(blong, [5, 95])
        S("acl.rq2.bp.long.gap", gl, "{:+.1f}")
        S("acl.rq2.bp.long.gap.lo", l90[0], "{:+.1f}"); S("acl.rq2.bp.long.gap.hi", l90[1], "{:+.1f}")
        S("acl.rq2.bp.long.equiv", "yes" if (l90[0] > -MARGIN and l90[1] < MARGIN) else "no")
        S("acl.rq2.bp.long.margin", MARGIN, "{:.0f}")
        gs = 100 * np.mean([per[m][0].mean() for m in models])
        s95 = np.percentile(bshort, [2.5, 97.5])
        S("acl.rq2.bp.short.gap", gs, "{:+.1f}")
        S("acl.rq2.bp.short.gap.lo", s95[0], "{:+.1f}"); S("acl.rq2.bp.short.gap.hi", s95[1], "{:+.1f}")
        res.update(pooled=pooled, lo=float(lo), hi=float(hi))

    # extra budget point for Qwen3.5-9B: 8,192 tokens, same 60-item subset (descriptive, outside the pre-registered
    # interaction test; added after an outside review, before any 8k result)
    m9 = "Qwen/Qwen3.5-9B"
    c8, c4 = main.get((m9, "Q8_0", 8192), {}), main.get((m9, "Q4_K_M", 8192), {})
    for q, c in (("q8", c8), ("q4", c4)):
        if c:
            S(f"acl.rq2.bp.budgeteightk.{q}.acc", 100 * np.mean([v[0] for v in c.values()]), "{:.1f}")
            S(f"acl.rq2.bp.budgeteightk.{q}.n", len(c))
            S(f"acl.rq2.bp.budgeteightk.{q}.trunc", 100 * np.mean([bool(v[1]) for v in c.values()]), "{:.0f}")
            S(f"acl.rq2.bp.budgeteightk.{q}.noans", 100 * np.mean([bool(field(v, 3)) for v in c.values()]), "{:.0f}")
    common = sorted(set(c8) & set(c4))
    if len(common) >= 10:
        d = np.array([c4[k][0] - c8[k][0] for k in common], float)
        bi = 100 * d[np.random.default_rng(SEED).integers(0, len(d), (BOOT, len(d)))].mean(1)
        S("acl.rq2.bp.budgeteightk.gap", 100 * d.mean(), "{:+.1f}")
        S("acl.rq2.bp.budgeteightk.gap.lo", np.percentile(bi, 2.5), "{:+.1f}")
        S("acl.rq2.bp.budgeteightk.gap.hi", np.percentile(bi, 97.5), "{:+.1f}")
        S("acl.rq2.bp.budgeteightk.paired", len(common))
        res["budget8k"] = {"gap": float(100 * d.mean()), "n": len(common)}

    # placebo: Q8_0 vs Q8_0 rerun at 4k on the same build
    diffs, flips, nitems = [], 0, 0
    for m in SLUG:
        a, b = main.get((m, "Q8_0", SHORT), {}), placebo.get((m, "Q8_0", SHORT), {})
        common = sorted(set(a) & set(b))
        if len(common) < 10:
            continue
        x = np.array([a[k][0] for k in common]); y = np.array([b[k][0] for k in common])
        diffs.append(100 * abs(y.mean() - x.mean()))
        flips += int((x != y).sum()); nitems += len(common)
        S(f"acl.rq2.bp.{SLUG[m]}.placebo", 100 * (y.mean() - x.mean()), "{:+.1f}")
    if diffs:
        S("acl.rq2.bp.placebo.diff", float(np.mean(diffs)), "{:.1f}")
        S("acl.rq2.bp.placebo.max", max(diffs), "{:.1f}")
        S("acl.rq2.bp.placebo.flips", flips); S("acl.rq2.bp.placebo.items", nitems)
        S("acl.rq2.bp.placebo.nmodels", len(diffs))

    # secondary, descriptive: truncation, no answer, loops, trace length, item splits (all models with the cell)
    for bud in ("short", "long"):
        for q, p in PREC.items():
            its = [v for m in cells_seen for (qq, bb), c in cells_seen[m].items() if qq == q and bb == bud
                   for v in c.values()]
            if not its:
                continue
            k = f"{bud}.{p}"
            S(f"acl.rq2.bp.trunc.{k}", 100 * np.mean([bool(v[1]) for v in its]), "{:.0f}")
            S(f"acl.rq2.bp.noans.{k}", 100 * np.mean([bool(field(v, 3)) for v in its]), "{:.0f}")
            S(f"acl.rq2.bp.medtok.{k}", int(np.median([v[2] for v in its])), "{:,}")
            lp = [field(v, 4) if field(v, 4) is not None else field(v, 6) for v in its]
            lp = [x for x in lp if x is not None]
            if lp:
                S(f"acl.rq2.bp.loop.{k}", 100 * np.mean(lp), "{:.0f}"); S(f"acl.rq2.bp.loop.{k}.n", len(lp))
        sp = defaultdict(int)
        for m in cells_seen:
            c8, c4 = cells_seen[m].get(("Q8_0", bud), {}), cells_seen[m].get(("Q4_K_M", bud), {})
            for kk in set(c8) & set(c4):
                t8, t4 = bool(c8[kk][1]), bool(c4[kk][1])
                sp["bothfin" if not (t8 or t4) else "bothtrunc" if (t8 and t4) else "disc"] += 1
        for s_, v in sp.items():
            S(f"acl.rq2.bp.split.{s_}.{bud}", v)
    (Path(out) / "acl_rq2_bp.json").write_text(json.dumps(res, indent=1))
    return res
