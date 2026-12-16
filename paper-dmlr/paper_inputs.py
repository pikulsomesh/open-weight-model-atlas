"""Inputs of the data paper that differ from the raw snapshot, applied in one place (build_generated.sh and
release_assets.py use the same functions).

1. Reference eligibility (rule R7): a hand-resolved leaderboard row joins the paper's frontier only if it names a
   Hub repository (hf_id). Rows for models without a known repository, such as most large "decision=large"
   rows, are kept in the curated file for the record but never define a reference.
2. Scores the paper never uses: self-reported model-card values and IFEval runs without the chat template are
   removed from raw_scores before any table or figure is drawn (the snapshot keeps them as raw values).

Usage: python3 paper_inputs.py OVERRIDES_IN OVERRIDES_OUT ATLAS_JSON   (ATLAS_JSON is filtered in place)"""
import csv
import json
import sys


def eligible_override(row):
    return bool((row.get("hf_id") or "").strip())


def filter_overrides(src, dst):
    with open(src, newline="") as f:
        rows = list(csv.DictReader(f))
        fields = list(rows[0].keys()) if rows else []
    keep = [r for r in rows if eligible_override(r)]
    with open(dst, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        w.writerows(keep)
    return len(rows), len(keep)


def unused_score(metric, sc):
    st = (sc.get("settings") or "")
    return st.lower().startswith("self-reported") or (metric == "ifeval" and "chat template off" in st)


def filter_atlas(path):
    d = json.load(open(path))
    n = 0
    for r in d["records"]:
        rs = r.get("raw_scores") or {}
        for m in [m for m, sc in rs.items() if unused_score(m, sc)]:
            del rs[m]
            n += 1
    json.dump(d, open(path, "w"), separators=(",", ":"))
    return n


if __name__ == "__main__":
    a, b = filter_overrides(sys.argv[1], sys.argv[2])
    n = filter_atlas(sys.argv[3])
    print(f"paper_inputs: hand-resolved rows {a} -> {b} with a Hub repository; {n} unused raw scores removed")
