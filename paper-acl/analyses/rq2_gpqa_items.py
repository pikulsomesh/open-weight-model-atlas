"""Exact per-item splits for the Qwen3.5-9B GPQA Diamond pair at a 4,096-token budget (ACL RQ2, review r9 item 3).

Q8_0 = run 48740315601; Q4_K_M = run 48671266704, with the four forced-mode items lost to its failed shard taken
from the documented re-run 48699493084 (gpqa_paired_*.json, rerun_check.forced.filled). Per-item files come from
gpqa/merge.py (live or via the gpqa-remerge workflow): {model|quant|budget|mode: {k: [correct, truncated, tokens,
no_letter, ...]}}.

Keys acl.rq2.gpqa.items.<mode>.<q8|q4>.{n,trunc,noans,ans,ansacc,acc,medtok} and, per mode, paired splits
.<mode>.neither.{n,q8,q4,diff} (items truncated in neither file), .<mode>.both (truncated in both),
.<mode>.only8 / .only4 (truncated in one file only). Plus .nothink.how (how thinking was switched off).
"""
from __future__ import annotations

import json
from pathlib import Path

import numpy as np

Q8_RUN, Q4_RUN, Q4_EXTRA = 48740315601, 48671266704, 48699493084
MODEL = "Qwen/Qwen3.5-9B"


def _items(rep, run, quant, mode):
    f = rep / f"gpqa_items_run{run}.json"
    if not f.exists():
        return None
    d = json.loads(f.read_text())
    return {int(k): v for k, v in d.get(f"{MODEL}|{quant}|4096|{mode}", {}).items()} or None


def build(root, S):
    rep = Path(root) / "docs" / "reports"
    S("acl.rq2.gpqa.items.nothink.how",
      "chat_template_kwargs enable_thinking=false passed to llama-server with Jinja chat templating, i.e. the model's own chat "
      "template renders its no-thinking variant; forced mode keeps the default template and, at the budget, appends "
      "the closing think tag and ``Answer:''")
    paired = sorted(rep.glob(f"gpqa_paired_run{Q8_RUN}_vs_{Q4_RUN}*.json"))
    filled = set()
    if paired:
        d = json.loads(paired[-1].read_text())
        filled = set((d.get("rerun_check", {}).get("forced", {}) or {}).get("filled", []))
    out = {}
    for mode in ("forced", "nothink"):
        a8 = _items(rep, Q8_RUN, "Q8_0", mode)
        a4 = _items(rep, Q4_RUN, "Q4_K_M", mode)
        if a4 is not None and mode == "forced":
            ex = _items(rep, Q4_EXTRA, "Q4_K_M", mode) or {}
            # the failed shard's items: the four the original merge lost (filled) plus any the per-item re-merge
            # cannot recover from that shard's artifact; both come from the documented re-run of the shard
            for k, v in ex.items():
                if k in filled or k not in a4:
                    a4[k] = v
        for q, a in (("q8", a8), ("q4", a4)):
            if not a:
                continue
            v = list(a.values())
            k = f"acl.rq2.gpqa.items.{mode}.{q}"
            tr = [bool(x[1]) for x in v]
            na = [bool(x[3]) if len(x) > 3 and x[3] is not None else None for x in v]
            ans = [x for x, n_ in zip(v, na) if n_ is False]
            S(k + ".n", len(v)); S(k + ".trunc", sum(tr)); S(k + ".truncpct", 100 * np.mean(tr), "{:.0f}")
            S(k + ".acc", 100 * np.mean([x[0] for x in v]), "{:.1f}")
            S(k + ".medtok", int(np.median([x[2] for x in v])), "{:,}")
            S(k + ".meantok", int(np.mean([x[2] for x in v])), "{:,}")
            fin = [x[2] for x in v if not x[1]]
            if fin:
                S(k + ".medtok.fin", int(np.median(fin)), "{:,}")   # median length of traces that finished
            lp = [x[4] for x in v if len(x) > 4 and x[4] is not None]
            S(k + ".loop", f"{100 * np.mean(lp):.0f}" if lp else "not recorded")   # loop flag logged from 7b77156 on
            if None not in na:
                S(k + ".noans", sum(na)); S(k + ".ans", len(ans))
                if ans:
                    S(k + ".ansacc", 100 * np.mean([x[0] for x in ans]), "{:.1f}")
            out[(mode, q)] = a
        if a8 and a4:
            common = sorted(set(a8) & set(a4))
            t8 = {i: bool(a8[i][1]) for i in common}; t4 = {i: bool(a4[i][1]) for i in common}
            nei = [i for i in common if not t8[i] and not t4[i]]
            k = f"acl.rq2.gpqa.items.{mode}"
            S(k + ".paired", len(common))
            S(k + ".both", sum(t8[i] and t4[i] for i in common))
            S(k + ".only8", sum(t8[i] and not t4[i] for i in common))
            S(k + ".only4", sum(t4[i] and not t8[i] for i in common))
            S(k + ".neither.n", len(nei))
            if nei:
                c8 = 100 * np.mean([a8[i][0] for i in nei]); c4 = 100 * np.mean([a4[i][0] for i in nei])
                S(k + ".neither.q8", c8, "{:.1f}"); S(k + ".neither.q4", c4, "{:.1f}")
                S(k + ".neither.diff", c4 - c8, "{:+.1f}")
                S(k + ".neither.disc8", sum(a8[i][0] and not a4[i][0] for i in nei))
                S(k + ".neither.disc4", sum(a4[i][0] and not a8[i][0] for i in nei))
    return out
