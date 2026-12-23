#!/usr/bin/env python3
"""Second computation of the main numbers straight from the atlas file, sharing no code with gap.py. Usage: python3 check.py <atlas.json> results/<label>/gap.json"""
import json, sys
import pandas as pd

A, o = json.load(open(sys.argv[1])), json.load(open(sys.argv[2]))
snap, rows = pd.Timestamp(A["generated_at"][:10]), []
for r in A["records"]:
    if r["role"] != "edge" or r["quant_method"] != "none":
        continue
    rel, los, his = pd.Timestamp(r["release_date"]), [], []
    for n in r["norm_score"].values():
        for k in (n["components"] if n and n["value"] is not None else {}):
            v = r["raw_scores"][k]
            if v["evidence_level"] != "PUBLISHED":
                continue
            d = pd.Timestamp(v["as_of"]) if v["as_of"] else None
            if k in ("ifeval", "vbench_total", "vbench_i2v") and d is not None:
                lo = hi = max(d, rel)
            else:
                lo, hi = rel, max(rel, pd.Timestamp("2025-04-30") if k == "bigcodebench_complete" else d if d is not None else snap)
            los.append((lo - rel).days), his.append((hi - rel).days)
    rows.append((r["area"], rel, min(his, default=1e9), min(los, default=1e9)))
df = pd.DataFrame(rows, columns=["area", "rel", "certain", "possible"])
df = df[(snap - df.rel).dt.days >= 6 * 30.4375]
W = dict(early=df[(df.rel >= "2024-01-01") & (df.rel < "2025-01-01")], late=df[df.rel >= "2025-07-01"])
for w, x in W.items():
    for ar, y, ref in [("all", x, o["overall"]["m6"][w])] + [(k, x[x.area == k], v[w]) for k, v in o["areas"].items()]:
        got = (len(y), int((y.certain <= 6 * 30.4375).sum()), int((y.possible <= 6 * 30.4375).sum()))
        assert got == (ref["n"], ref["low_n"], ref["high_n"]), (w, ar, got, ref)
print("independent recount agrees on", 2 * (1 + len(o["areas"])), "shares")
