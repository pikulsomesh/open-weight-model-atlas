"""Check that a released atlas snapshot obeys the rules the data paper states.

Usage: python3 tools/check_snapshot_rules.py ATLAS_JSON [--json OUT]
Exit code 1 if any rule has violations. Rules:
  R1 load-time int8: no torch_dynamic record fits/tight on a tier where its original does not
  R2 unknown size: no record with params_total null; no reference defined by such a model
  R3 GPU speeds: no CPU-model (llama_cpp_cpu) speed on a GPU tier, in records or cells
  R4 license lineage: no rule-derived tier A/B record whose name names a restrictively licensed
     family (Llama, Gemma before Gemma 4) while base_model is empty
  R5 low-bit picks: no matrix cell picks a file below MIN_BITS bits per weight (natively low-bit models exempt)
  R6 license inheritance: no rule-derived A/B/C record is more permissive than its declared base model, when
     that base is in the snapshot with a tier other than E
  R7 reference eligibility: every overall or commercial reference has a known weight file (disk_gb) and its
     reference score is neither a self-reported model-card value nor an IFEval run without the chat template
  R8 score dates: no PUBLISHED score is dated with the build date (an unknown evaluation date stays empty)
"""
import argparse
import collections
import json
import re
import sys

MIN_BITS = 3.5
RESTRICTED_FAMILY = re.compile(r"(^|[^a-z])(llama|gemma)|functiongemma", re.I)


def check(d):
    recs = d["records"]
    by_id = {r["id"]: r for r in recs}
    orig = {}
    for r in recs:
        if r["quant_method"] == "none":
            orig.setdefault(r["model_id"], r)
    out = collections.OrderedDict()

    v = []
    for r in recs:
        if r["quant_method"] != "torch_dynamic":
            continue
        o = orig.get(r["model_id"])
        for t, f in (r.get("compute_fit") or {}).items():
            of = (o or {}).get("compute_fit", {}).get(t, "no")
            if f in ("fits", "tight") and of not in ("fits", "tight"):
                v.append(f"{r['id']} @ {t}")
    out["R1_int8_fit_without_original"] = v

    null = sorted({r["model_id"] for r in recs if r.get("params_total") is None})
    nullset = set(null)
    out["R2_null_params_models"] = null
    out["R2_references_by_null_params"] = [f"{x['sub_area']}/{x['metric']}/{x['frontier']}: {x['model_id']}"
                                           for x in d["references"] if x["model_id"] in nullset]

    v = []
    for r in recs:
        for t, e in (r.get("speed") or {}).items():
            if t.startswith("gpu") and isinstance(e, dict) and e.get("backend") == "llama_cpp_cpu":
                v.append(f"record {r['id']} @ {t}")
    for c in d["cells"]:
        s = c.get("speed") or {}
        if c["compute_tier"].startswith("gpu") and s.get("backend") == "llama_cpp_cpu":
            v.append(f"cell {c['sub_area']}/{c['model_id']} @ {c['compute_tier']}")
    out["R3_cpu_speed_on_gpu_tier"] = v

    v = sorted({r["model_id"] for r in recs
                if r.get("license_tier") in ("A", "B") and not r.get("base_model")
                and r.get("license_decision") != "curated"
                and RESTRICTED_FAMILY.search(r["model_id"].split("/")[-1])
                and not re.search(r"gemma-?4", r["model_id"], re.I)})
    out["R4_license_lineage_suspects"] = v

    v = []
    for c in d["cells"]:
        b = by_id.get(c.get("best_variant_id") or "")
        if b and c.get("feasibility") in ("fits", "tight") and not b.get("native_low_bit"):
            bits = b.get("bits_per_weight") or b.get("quant_bits")
            if bits is not None and bits < MIN_BITS:
                v.append(f"{c['sub_area']}/{c['model_id']} @ {c['compute_tier']}: {b['quant_type']}")
    out["R5_low_bit_picks"] = v

    rank = {"A": 0, "B": 1, "C": 2, "D": 3, "E": 4}
    v = []
    for r in orig.values():
        p = orig.get(r.get("base_model") or "")
        if p and r.get("license_decision") == "rule" and r.get("license_tier") in ("A", "B", "C") \
                and p.get("license_tier") not in (None, "E") \
                and rank[p["license_tier"]] > rank[r["license_tier"]]:
            v.append(f"{r['model_id']} ({r['license_tier']}) < base {p['model_id']} ({p['license_tier']})")
    out["R6_more_permissive_than_base"] = sorted(v)

    v = []
    for x in d["references"]:
        if x.get("frontier") not in ("overall", "commercial"):
            continue
        o = orig.get(x["model_id"])
        sc = ((o or {}).get("raw_scores") or {}).get(x["metric"]) or {}
        st = (sc.get("settings") or "")
        if o is None or o.get("disk_gb") is None:
            v.append(f"{x['sub_area']}/{x['metric']}/{x['frontier']}: {x['model_id']} has no known weight file")
        elif st.startswith("self-reported"):
            v.append(f"{x['sub_area']}/{x['metric']}/{x['frontier']}: {x['model_id']} self-reported")
        elif x["metric"] == "ifeval" and "chat template off" in st:
            v.append(f"{x['sub_area']}/{x['metric']}/{x['frontier']}: {x['model_id']} IFEval without chat template")
    out["R7_reference_eligibility"] = v

    built = str(d.get("generated_at") or "")[:10]
    v = []
    for r in recs:
        if r["quant_method"] != "none":
            continue
        for m, sc in (r.get("raw_scores") or {}).items():
            if sc.get("evidence_level") == "PUBLISHED" and str(sc.get("as_of") or "")[:10] == built:
                v.append(f"{r['model_id']} {m}")
    out["R8_published_score_dated_at_build"] = v
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("atlas")
    ap.add_argument("--json")
    a = ap.parse_args()
    d = json.load(open(a.atlas))
    res = check(d)
    bad = 0
    for k, v in res.items():
        print(f"{k}: {len(v)}")
        for x in v[:5]:
            print(f"    {x}")
        bad += len(v)
    if a.json:
        json.dump({k: v for k, v in res.items()}, open(a.json, "w"), indent=1)
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
