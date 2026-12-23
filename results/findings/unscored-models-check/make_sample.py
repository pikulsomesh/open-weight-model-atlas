"""Stratified random sample of unscored edge models (snapshot 2026-12.2) for the hand audit.

Scored = an edge model with a MEASURED or PUBLISHED, non-null norm_score on any sub-area (as in
the coverage count of snapshot 2026-12.2). Unscored = the other edge models (3,981 - 617 = 3,364).
Strata = area x downloads stratum (terciles of Hub downloads among unscored models with a count in
bench/catalog.json; 'unknown' when no count). Area allocation: 12 per area floor, the rest proportional;
within an area, proportional over downloads strata (largest remainder). Seed fixed.
"""
import csv, json, random, sys
from collections import Counter, defaultdict
from pathlib import Path

REPO = Path(sys.argv[1] if len(sys.argv) > 1 else "/home/claude/open-weight-model-atlas")
OUT = Path(__file__).resolve().parent
SEED, N, FLOOR = 20261222, 200, 12

atlas = json.load(open(REPO / "snapshots/2026-12.2/atlas-2026-12.2.json"))
tax = __import__("yaml").safe_load(open(REPO / "config/taxonomy.yaml"))
metrics = {s["id"]: [m["id"] for m in s.get("primary_metrics") or []] for a in tax["areas"] for s in a["sub_areas"]}
proxy = {s["id"]: s.get("proxy_of") for a in tax["areas"] for s in a["sub_areas"]}
recs = atlas["records"]
ok = lambda v: (v or {}).get("evidence_level") in ("MEASURED", "PUBLISHED") and (v or {}).get("value") is not None
edge = {r["model_id"] for r in recs if r.get("role") == "edge"}
scored = {r["model_id"] for r in recs if r["model_id"] in edge and any(ok(v) for v in (r.get("norm_score") or {}).values())}
unscored = sorted(edge - scored)
assert (len(edge), len(scored)) == (3981, 617), (len(edge), len(scored))

info = {}
for r in recs:
    m = r["model_id"]
    if m not in edge or m in scored:
        continue
    d = info.setdefault(m, dict(model_id=m, area=r["area"], sub_area=r["sub_area"], subs=set(), raw=set(), methods=set(),
                                size_band=r["size_band"], params_total=r.get("params_total"),
                                release_date=r.get("release_date"), base_model=r.get("base_model")))
    d["subs"].update([r["sub_area"]] + list(r.get("secondary_sub_areas") or []))
    d["raw"].update(k for k, v in (r.get("raw_scores") or {}).items() if ok(v))
    d["methods"].update((v or {}).get("method") or "" for v in (r.get("norm_score") or {}).values())

dl = {m["model_id"]: m.get("hf_downloads") for m in json.load(open(REPO / "bench/catalog.json"))["models"]}
known = sorted(dl[m] for m in unscored if dl.get(m) is not None)
t1, t2 = known[len(known) // 3], known[2 * len(known) // 3]
def dstr(m):
    x = dl.get(m)
    return "unknown" if x is None else ("T1_low" if x < t1 else "T2_mid" if x < t2 else "T3_high")

def lr(total, sizes):  # largest-remainder proportional allocation
    s = sum(sizes.values())
    q = {k: total * v / s for k, v in sizes.items()}
    a = {k: int(q[k]) for k in q}
    for k in sorted(q, key=lambda k: -(q[k] - a[k]))[: total - sum(a.values())]:
        a[k] += 1
    return a

pop = Counter(info[m]["area"] for m in unscored)
alloc = {a: FLOOR for a, n in pop.items() if n * N / len(unscored) < FLOOR}
alloc.update(lr(N - sum(alloc.values()), {a: n for a, n in pop.items() if a not in alloc}))
cells = defaultdict(list)
for m in unscored:
    cells[(info[m]["area"], dstr(m))].append(m)
rng = random.Random(SEED)
rows, strata = [], []
for a in sorted(pop):
    sub = lr(alloc[a], {d: len(cells[(a, d)]) for d in ("T1_low", "T2_mid", "T3_high", "unknown") if cells[(a, d)]})
    for d, k in sub.items():
        pick = rng.sample(sorted(cells[(a, d)]), k)
        strata.append(dict(area=a, dl_stratum=d, N_h=len(cells[(a, d)]), n_h=k))
        for m in pick:
            i = info[m]
            ms = sorted({x for s in i["subs"] for x in metrics.get(proxy.get(s) or s, [])})
            rows.append(dict(model_id=m, area=a, dl_stratum=d, N_h=len(cells[(a, d)]), n_h=k,
                             weight=round(len(cells[(a, d)]) / k, 4), downloads=dl.get(m), sub_area=i["sub_area"],
                             sub_areas="|".join(sorted(i["subs"])), atlas_metrics="|".join(ms),
                             size_band=i["size_band"], params_total=i["params_total"], release_date=i["release_date"],
                             base_model=i["base_model"] or "", norm_method="|".join(sorted(x for x in i["methods"] if x)),
                             atlas_raw_scores="|".join(sorted(i["raw"])),
                             url=f"https://huggingface.co/{m}"))
with open(OUT / "sample.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0]))
    w.writeheader(); w.writerows(rows)
with open(OUT / "strata.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(strata[0]))
    w.writeheader(); w.writerows(strata)
json.dump(dict(seed=SEED, n=len(rows), edge=len(edge), scored=len(scored), unscored=len(unscored),
               downloads_known=len(known), tercile_cuts=[t1, t2], area_pop=dict(pop), area_alloc=alloc),
          open(OUT / "sample_meta.json", "w"), indent=1)
print(len(rows), alloc, t1, t2)
