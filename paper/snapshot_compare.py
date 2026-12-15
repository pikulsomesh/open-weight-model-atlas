#!/usr/bin/env python3
"""Snapshot-to-snapshot stability: how much the paper's numbers move between two atlas builds.

Inputs: the previous and the current atlas.json, and the numbers.tex that paper/figures.py wrote for each
(run figures.py once per snapshot with --out). Output: generated/snapshot_numbers.tex (keys "snap.*") and
generated/tab_snapshot.tex (per-metric table), read by main.tex when present.

Per v1 primary metric, over edge originals with a MEASURED or PUBLISHED raw score:
  n            scored edge models in each build, and how many are new
  top-1        whether the best edge model is the same model
  tau          Kendall tau-b of the raw scores of models scored in both builds (identical values -> 1)
  ref          whether the reference (best open model of any size) changed
Headline keys are copied from both numbers files so the paper can state old -> new.

Usage: python paper/snapshot_compare.py --prev-atlas A.json --prev-numbers A.tex --atlas B.json --numbers B.tex
"""
from __future__ import annotations

import argparse
import json
import re
import statistics
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

HEADLINE = ["models.total", "edge.models", "models.reference", "edge.models.scored", "catalog.variants",
            "frontier.large.robust.n", "frontier.large.robust.ratio.median", "frontier.large.robust.lo.median",
            "frontier.large.robust.rn.median", "frontier.large.ratio.median", "cur.ratio.median",
            "fig1.near", "fig1.rows", "x.dg.gain.downloads", "x.dg.ho.downloads", "edge.models.measured"]


def read_numbers(path):
    vals = {}
    for line in Path(path).read_text().splitlines():
        m = re.match(r"\\AtlasSet\{([^}]*)\}\{(.*)\}$", line)
        if m:
            vals[m.group(1)] = m.group(2)
    return vals


def num(s):
    try:
        return float(str(s).replace(",", "").replace("\\%", ""))
    except (TypeError, ValueError):
        return None


def scores(atlas, metric):
    out = {}
    for r in atlas["records"]:
        if r.get("quant_method") != "none" or r.get("role") != "edge":
            continue
        v = (r.get("raw_scores") or {}).get(metric) or {}
        if v.get("value") is None or v.get("evidence_level") not in ("MEASURED", "PUBLISHED"):
            continue
        if (v.get("settings") or "").lower().startswith("self-reported"):
            continue
        out[r["model_id"]] = float(v["value"]) * (100 if v.get("unit") == "fraction" else 1)
    return out


def ref_of(atlas, metric):
    return {(r.get("sub_area"), r.get("metric")): r.get("value") for r in atlas.get("references", [])
            if r.get("metric") == metric}


def main(argv=None):
    from figures import kendall_tau, taxonomy, Numbers
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--prev-atlas", required=True)
    ap.add_argument("--prev-numbers", required=True)
    ap.add_argument("--atlas", required=True)
    ap.add_argument("--numbers", required=True)
    ap.add_argument("--out", default=str(HERE / "generated"))
    a = ap.parse_args(argv)

    A, B = (json.loads(Path(p).read_text()) for p in (a.prev_atlas, a.atlas))
    nA, nB = read_numbers(a.prev_numbers), read_numbers(a.numbers)
    nums = Numbers(False)
    nums.set("snap.prev.date", str(A.get("generated_at", ""))[:10])
    nums.set("snap.cur.date", str(B.get("generated_at", ""))[:10])
    for k in HEADLINE:
        if k in nA:
            nums.vals[f"snap.prev.{k}"] = nA[k]
        if k in nB:
            nums.vals[f"snap.cur.{k}"] = nB[k]
        x, y = num(nA.get(k)), num(nB.get(k))
        if x is not None and y is not None:
            nums.set(f"snap.delta.{k}", y - x, "{:+.0f}" if abs(y - x) >= 1 or y == x else "{:+.1f}")

    rows = []
    for s in taxonomy():
        if s.get("scope") != "v1" or s.get("proxy_of") or s["id"] == "text.small_edge":
            continue
        for pm in s.get("primary_metrics") or []:
            m = pm["id"]
            hib = pm.get("higher_is_better", True)
            sa, sb = scores(A, m), scores(B, m)
            if len(sa) < 2 and len(sb) < 2:
                continue
            common = sorted(set(sa) & set(sb))
            tau = kendall_tau([sa[x] for x in common], [sb[x] for x in common]) if len(common) >= 3 else None
            top = lambda d: (max if hib else min)(d, key=lambda x: (d[x], x)) if d else None
            ra, rb = ref_of(A, m).get((s["id"], m)), ref_of(B, m).get((s["id"], m))
            rows.append({"sub": s["id"], "metric": m, "na": len(sa), "nb": len(sb), "new": len(set(sb) - set(sa)),
                         "gone": len(set(sa) - set(sb)), "common": len(common), "tau": tau,
                         "top_same": top(sa) == top(sb), "top_a": top(sa), "top_b": top(sb),
                         "ref_same": ra == rb})
    taus = [r["tau"] for r in rows if r["tau"] is not None and r["tau"] == r["tau"]]
    nums.set("snap.metrics", len(rows))
    nums.set("snap.tau.n", len(taus))
    if taus:
        nums.set("snap.tau.median", statistics.median(taus), "{:.2f}")
        nums.set("snap.tau.min", min(taus), "{:.2f}")
        nums.set("snap.tau.one", sum(1 for t in taus if t > 0.999))
    nums.set("snap.top.same", sum(r["top_same"] for r in rows))
    nums.set("snap.ref.same", sum(r["ref_same"] for r in rows))
    nums.set("snap.new.models", sum(r["new"] for r in rows))
    nums.set("snap.new.metrics", sum(1 for r in rows if r["new"]))
    nums.set("snap.gone.models", sum(r["gone"] for r in rows))
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    nums.write(out / "snapshot_numbers.tex")
    (out / "snapshot_compare.json").write_text(json.dumps(rows, indent=1) + "\n")

    def esc(x):
        return str(x).replace("_", r"\_").replace("%", r"\%").replace("&", r"\&")

    changed = [r for r in rows if not r["top_same"] or r["new"] or (r["tau"] is not None and r["tau"] < 0.999)]
    body = []
    for r in sorted(changed, key=lambda r: (r["sub"], r["metric"])):
        short = lambda x: esc((x or "--").split("/")[-1])
        tau = f"{r['tau']:.2f}" if r["tau"] is not None else "--"
        best = "same" if r["top_same"] else short(r["top_a"]) + r" $\to$ " + short(r["top_b"])
        body.append(f"{esc(r['sub'])} & {esc(r['metric'])} & {r['na']} & {r['nb']} & {r['new']} & {tau} & {best} \\\\")
    (out / "tab_snapshot.tex").write_text("\n".join([
        r"\begin{tabular}{@{}llrrrrp{5.2cm}@{}}", r"\toprule",
        r"Sub-area & Metric & $n$ before & $n$ after & New & $\tau$ & Best edge model \\", r"\midrule",
        *(body or [r"\multicolumn{7}{c}{No metric changed.} \\"]), r"\bottomrule", r"\end{tabular}"]) + "\n")
    print(f"{len(rows)} metrics, {len(changed)} changed; tau median "
          f"{statistics.median(taus) if taus else None}; top-1 same {sum(r['top_same'] for r in rows)}")


if __name__ == "__main__":
    main()
