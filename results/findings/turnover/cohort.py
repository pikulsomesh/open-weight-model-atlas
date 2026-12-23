#!/usr/bin/env python3
"""How long a new release waits for its first score, by year of release -> <out>/cohort.json.

Edge models only. Each score has an interval for the day it first existed:
  exact        Open LLM Leaderboard (submission date), VBench (evaluation date), our own runs (run date)
  no later than OpenVLM (one file dated 2025-09-17), Epoch AI (date of the latest run), BigCodeBench (last refresh,
               April 2025; its date column is the model's own date)
  unknown      sources without dates: some time between release and the snapshot
A model's first score lies between the smallest lower end and the smallest upper end over its scores. For a horizon of
k months only models released at least k months before the snapshot are counted. "low" counts a model if its first score
certainly came within k months, "high" if it may have. Model-card scores and IFEval runs without the chat template are
left out, as in the published figures ("all_ifeval" puts the latter back).

Usage: python3 cohort.py --repo <public repo clone> --atlas <atlas.json>"""
import argparse, gzip, json
from datetime import date
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
EXACT = {"ifeval", "vbench_total", "vbench_i2v"}
LATEST = {"bigcodebench_complete": "2025-04-30"}
RECALL = ("f44ef89", "cd2fa04")     # PR 82 added models BECAUSE a leaderboard had scored them
HORIZONS = (3, 6, 12)
MON = 30.4375


def d(s):
    return date.fromisoformat(s[:10]).toordinal()


def interval(metric, asof, ev, rel, snap):
    if ev == "MEASURED" or metric in EXACT:
        t = max(d(asof), rel) if asof else None
        return (t, t) if t else (rel, snap)
    hi = d(LATEST[metric]) if metric in LATEST else d(asof) if asof else snap
    return rel, max(hi, rel)


def share(ms, snap, k, w=None):
    """(n, low %, high %) at horizon k months; w = weights by model id."""
    q = [m for m in ms if snap - m["t"] >= k * MON]
    if not q:
        return None
    ww = np.array([(w or {}).get(m["id"], 0.0) if w is not None else 1.0 for m in q], float)
    if ww.sum() == 0:
        return None
    lo = np.array([m["first"] is not None and m["first"][1] - m["t"] <= k * MON for m in q])
    hi = np.array([m["first"] is not None and m["first"][0] - m["t"] <= k * MON for m in q])
    return dict(n=len(q), low=float(100 * (ww * lo).sum() / ww.sum()), high=float(100 * (ww * hi).sum() / ww.sum()), low_n=int(lo.sum()), high_n=int(hi.sum()))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo", required=True)
    ap.add_argument("--atlas", required=True)
    ap.add_argument("--out", default="results/latest")
    a = ap.parse_args()
    P = json.loads((HERE / a.out / "points.json").read_text())
    snap = d(P["generated"])
    dl = {m["model_id"]: float(m.get("hf_downloads") or 0) for m in json.loads((Path(a.repo) / "bench/catalog.json").read_text())["models"]}
    st = {}
    for sha in RECALL:
        p = next((HERE / "cache").glob(sha + "*.json.gz"))
        st[sha] = set(json.loads(gzip.open(p, "rt").read())["models"])
    recall = st[RECALL[1]] - st[RECALL[0]]
    off = {}                                         # IFEval without the chat template, from the unfiltered atlas
    for r in json.loads(Path(a.atlas).read_text())["records"]:
        v = (r.get("raw_scores") or {}).get("ifeval")
        if r.get("quant_method") == "none" and v and v.get("value") is not None and not str(v.get("settings")).startswith("self-reported"):
            off[r["model_id"]] = v.get("as_of")

    def models(keep=lambda m, ev: True, add_off=False, drop=frozenset(), area=None):
        out = []
        for e in P["edge"]:
            if not e["rel"] or e["id"] in drop or (area and (e["area"] == "text") != (area == "text")):
                continue
            rel = d(e["rel"])
            iv = [interval(m, x[0], x[1], rel, snap) for m, x in e["scores"].items() if keep(m, x[1])]
            if add_off and e["id"] in off:
                iv.append(interval("ifeval", off[e["id"]], "PUBLISHED", rel, snap))
            out.append(dict(id=e["id"], t=rel, year=e["rel"][:4], first=(min(x[0] for x in iv), min(x[1] for x in iv)) if iv else None))
        return out

    ext = lambda m, ev: ev == "PUBLISHED"
    cap = {k: min(v, np.percentile(list(dl.values()), 99)) for k, v in dl.items()}
    every = models()
    top = {m["id"] for y in sorted({e["rel"][:4] for e in P["edge"] if e["rel"]}) for m in sorted((m for m in every if m["year"] == y), key=lambda m: -dl.get(m["id"], 0))[:200]}
    variants = dict(external=(models(ext), None), with_own_runs=(models(), None), external_all_ifeval=(models(ext, True), None),
                    external_no_recall=(models(ext, drop=recall), None), external_by_downloads=(models(ext), cap),
                    external_top200=([m for m in models(ext) if m["id"] in top], None), external_text=(models(ext, area="text"), None), external_other=(models(ext, area="other"), None))
    out = dict(atlas=P["atlas"], generated=P["generated"], recall_added=len(recall), variants={})
    for name, (ms, w) in variants.items():
        out["variants"][name] = {y: dict(total=sum(m["year"] == y for m in ms), ever=sum(m["year"] == y and m["first"] is not None for m in ms),
                                         **{f"m{k}": share([m for m in ms if m["year"] == y], snap, k, w) for k in HORIZONS})
                                 for y in sorted({m["year"] for m in ms})}
    (HERE / a.out / "cohort.json").write_text(json.dumps(out, indent=1))
    for name, v in out["variants"].items():
        print(name)
        for y, r in v.items():
            print("  ", y, r["total"], r["ever"], {k: r[k] and (r[k]["n"], round(r[k]["low"], 1), round(r[k]["high"], 1)) for k in ("m3", "m6", "m12")})


if __name__ == "__main__":
    main()
