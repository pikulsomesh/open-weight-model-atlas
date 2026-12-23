"""Weighted rates for the main pass. Areas are weighted by their number of unscored edge models; within an area,
download strata by N_h (strata without a sampled model are left out). Intervals: Jeffreys per area on the weighted
rate; overall Wilson with the effective sample size implied by the area-stratified variance."""
import csv, json, pathlib
import numpy as np
from collections import defaultdict
H = pathlib.Path(__file__).resolve().parent
C = list(csv.DictReader(open(H / "codes_locked.csv")))
meta = json.load(open(H.parent / "sample_meta.json")); AP = meta["area_pop"]; N = meta["unscored"]
Nh = {(r["area"], r["dl_stratum"]): int(r["N_h"]) for r in csv.DictReader(open(H.parent / "strata.csv"))}
rng = np.random.default_rng(20261222)
def wilson(p, n, z=1.959964):
    c = (p + z*z/2/n) / (1 + z*z/n); h = z / (1 + z*z/n) * (p*(1-p)/n + z*z/4/n/n) ** .5
    return c - h, c + h
D = {
 "found": lambda r: r["found"] == "yes",
 "found_upper_all_unresolved_yes": lambda r: r["found"] in ("yes", "unresolved"),
 "found_or_mirror": lambda r: r["found"] == "yes" or r["other"] == "mirror",
 "outside": lambda r: r["who"] in ("outside", "both"),
 "self_only": lambda r: r["who"] == "self",
 "on_atlas_metric": lambda r: r["metric_match"] == "yes",
 "unresolved": lambda r: r["found"] == "unresolved",
 "found_on_card": lambda r: r["found"] == "yes" and r["step"] == "card",
}
def run(f):
    out, var = {}, 0.
    for a in sorted(AP):
        cells = defaultdict(list)
        for r in C:
            if r["area"] == a: cells[r["dl_stratum"]].append(f(r))
        W = sum(Nh[a, s] for s in cells); n = sum(map(len, cells.values()))
        p = sum(Nh[a, s] / W * np.mean(v) for s, v in cells.items())
        d = rng.beta(p * n + .5, (1 - p) * n + .5, 200000); var += (AP[a] / N) ** 2 * p * (1 - p) / n
        lo, hi = np.quantile(d, [.025, .975])
        out[a] = dict(n=n, yes=int(sum(map(sum, cells.values()))), rate=round(float(p), 4), lo=round(0. if p == 0 else float(lo), 4), hi=round(1. if p == 1 else float(hi), 4))
    p = sum(AP[a] / N * out[a]["rate"] for a in AP); lo, hi = wilson(p, p * (1 - p) / var)
    return dict(overall=dict(n=len(C), yes=sum(f(r) for r in C), rate=round(p, 4), lo=round(float(lo), 4), hi=round(float(hi), 4)), by_area=out)
S = {k: run(f) for k, f in D.items()}
E, sc = meta["edge"], meta["scored"]
S["implied_share_of_edge_models_with_a_published_or_measured_score"] = {k: round((sc + S["found"]["overall"][k] * N) / E, 4) for k in ("rate", "lo", "hi")}
S["implied_share_with_outside_or_atlas_score"] = {k: round((sc + S["outside"]["overall"][k] * N) / E, 4) for k in ("rate", "lo", "hi")}
json.dump(S, open(H / "summary.json", "w"), indent=1)
if __name__ == "__main__":
    for k in D: print(k, S[k]["overall"], {a: (v["yes"], v["n"], v["rate"], v["lo"], v["hi"]) for a, v in S[k]["by_area"].items()} if k in ("found", "outside") else "")
    print({k: v for k, v in S.items() if k.startswith("implied")})
