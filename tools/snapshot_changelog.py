"""Before/after changelog between two atlas snapshots (Markdown).

Usage: python3 tools/snapshot_changelog.py OLD.json NEW.json > CHANGELOG.md"""
import collections
import json
import sys


def summary(d):
    recs = d["records"]
    models = {}
    for r in recs:
        models.setdefault(r["model_id"], r)
    return {
        "models": len(models),
        "edge models": sum(1 for r in models.values() if r["role"] == "edge"),
        "reference models": sum(1 for r in models.values() if r["role"] == "reference"),
        "records (all files)": len(recs),
        "records, load-time int8 (torch_dynamic)": sum(1 for r in recs if r["quant_method"] == "torch_dynamic"),
        "records, files on the Hub": sum(1 for r in recs if r["quant_method"] != "torch_dynamic"),
        "matrix cells": len(d["cells"]),
        "cells that fit or are tight": sum(1 for c in d["cells"] if c["feasibility"] in ("fits", "tight")),
        "speed entries (records)": sum(len(r.get("speed") or {}) for r in recs),
        "references": len(d["references"]),
    }


def main():
    old, new = (json.load(open(p)) for p in sys.argv[1:3])
    so, sn = summary(old), summary(new)
    print(f"# Changelog: {old.get('atlas_version')} -> {new.get('atlas_version')}\n")
    print("| Count | Before | After | Change |\n|---|---:|---:|---:|")
    for k in so:
        print(f"| {k} | {so[k]:,} | {sn[k]:,} | {sn[k] - so[k]:+,} |")

    om = {r["model_id"]: r for r in old["records"] if r["quant_method"] != "torch_dynamic"}
    nm = {r["model_id"]: r for r in new["records"] if r["quant_method"] != "torch_dynamic"}
    gone = sorted(set(om) - set(nm))
    print(f"\n## Models removed ({len(gone)})\n")
    for m in gone:
        print(f"- {m}")
    role = sorted((m, om[m]["role"], nm[m]["role"], nm[m]["params_total"]) for m in set(om) & set(nm)
                  if om[m]["role"] != nm[m]["role"] or om[m]["params_total"] != nm[m]["params_total"])
    print(f"\n## Models whose size or role changed ({len(role)})\n")
    for m, a, b, p in role:
        print(f"- {m}: {a} -> {b}" + (f" ({p / 1e9:.2f}B)" if p else ""))
    lic = sorted((m, om[m]["license_tier"], nm[m]["license_tier"]) for m in set(om) & set(nm)
                 if om[m]["license_tier"] != nm[m]["license_tier"])
    print(f"\n## License tier changes ({len(lic)})\n")
    for m, a, b in lic:
        print(f"- {m}: {a} -> {b}")

    key = lambda x: (x["sub_area"], x["metric"], x["frontier"])
    ro = {key(x): x for x in old["references"]}
    rn = {key(x): x for x in new["references"]}
    ch = [(k, ro.get(k), rn.get(k)) for k in sorted(set(ro) | set(rn))
          if (ro.get(k) or {}).get("model_id") != (rn.get(k) or {}).get("model_id")
          or (ro.get(k) or {}).get("value") != (rn.get(k) or {}).get("value")]
    print(f"\n## Reference changes ({len(ch)})\n")
    for k, a, b in ch:
        print(f"- {'/'.join(k)}: {(a or {}).get('model_id')} ({(a or {}).get('value')}) -> "
              f"{(b or {}).get('model_id')} ({(b or {}).get('value')})")

    ck = lambda c: (c["sub_area"], c["model_id"], c["compute_tier"])
    co = {ck(c): c for c in old["cells"]}
    cn = {ck(c): c for c in new["cells"]}
    moved = collections.Counter()
    for k in set(co) & set(cn):
        a, b = co[k], cn[k]
        if a["feasibility"] != b["feasibility"]:
            moved[(k[2], a["feasibility"], b["feasibility"])] += 1
        elif a["best_variant_id"] != b["best_variant_id"]:
            moved[(k[2], "pick changed", "")] += 1
    print(f"\n## Matrix cells that changed, by tier\n\n| Tier | Before | After | Cells |\n|---|---|---|---:|")
    for (t, a, b), n in sorted(moved.items()):
        print(f"| {t} | {a} | {b} | {n:,} |")


if __name__ == "__main__":
    main()
