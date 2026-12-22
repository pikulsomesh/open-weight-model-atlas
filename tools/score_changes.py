"""What a score-source rebuild changed: old atlas.json vs new atlas.json, per sub-area.

    python tools/score_changes.py old.json new.json --metrics omnidocbench coco_box_map > report.md

Only original weights are compared (one row per model). A rebuild from the same raw snapshot plus the rows of
a new source must not lose a score. With --metrics, a changed or lost score in a sub-area that none of those
metrics feeds makes the exit code 1, because a new source has no business there.
"""
from __future__ import annotations

import argparse
import json
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def scores(atlas: dict) -> dict[tuple[str, str], dict]:
    out = {}
    for r in atlas["records"]:
        if r["variant_repo_id"] == r["model_id"] and r["quant_method"] != "torch_dynamic":
            for sid, n in (r.get("norm_score") or {}).items():
                out[(sid, r["model_id"])] = {"value": n.get("value"), "ev": n.get("evidence_level"), "role": r["role"]}
    return out


def refs(atlas: dict) -> dict[tuple, tuple]:
    return {(x["sub_area"], x["metric"], x["frontier"]): (x["model_id"], x["value"]) for x in atlas["references"]}


def compare(old: dict, new: dict) -> dict[str, dict]:
    a, b = scores(old), scores(new)
    rep: dict[str, dict] = defaultdict(lambda: {"new": [], "lost": [], "changed": []})
    for k in sorted(set(a) | set(b)):
        x, y = (a.get(k) or {}).get("value"), (b.get(k) or {}).get("value")
        if x == y:
            continue
        kind = "new" if x is None else "lost" if y is None else "changed"
        rep[k[0]][kind].append((k[1], x, y, (b.get(k) or a[k])["role"], (b.get(k) or {}).get("ev")))
    return dict(rep)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("old")
    ap.add_argument("new")
    ap.add_argument("--metrics", nargs="*", default=[])
    a = ap.parse_args(argv)
    old, new = json.loads(Path(a.old).read_text()), json.loads(Path(a.new).read_text())
    rep = compare(old, new)
    print("# Score changes\n\n| Sub-area | Newly scored (small models) | Changed | Lost |\n|---|---:|---:|---:|")
    for sid, d in rep.items():
        print(f"| {sid} | {len(d['new'])} ({sum(x[3] == 'edge' for x in d['new'])}) | {len(d['changed'])} | {len(d['lost'])} |")
    ro, rn = refs(old), refs(new)
    print("\n## Frontier references that changed\n")
    for k in sorted(set(ro) | set(rn)):
        if ro.get(k) != rn.get(k):
            print(f"- {' / '.join(k)}: {ro.get(k)} -> {rn.get(k)}")
    for sid, d in rep.items():
        print(f"\n## {sid}\n")
        for kind in ("new", "changed", "lost"):
            for mid, x, y, role, ev in d[kind][:200]:
                print(f"- {kind}: `{mid}` ({role}) {x} -> {y} {ev or ''}")
    fsize = {c["model_id"] for c in new["cells"] if c.get("full_size_score") and c["compute_tier"] == "cpu_4c_16g"}
    print(f"\nModels on the 16 GB CPU tier scored at full size only (loss not measured): {len(fsize)}")
    if not a.metrics:
        return 0
    import yaml
    tax = yaml.safe_load((ROOT / "config/taxonomy.yaml").read_text())
    ok = {s["id"] for ar in tax["areas"] for s in ar["sub_areas"]
          if any(m["id"] in a.metrics for m in s.get("primary_metrics") or [])}
    bad = [sid for sid, d in rep.items() if sid not in ok and (d["changed"] or d["lost"])]
    if bad:
        print(f"\n**Unexpected:** scores moved outside {sorted(ok)}: {bad}")
    return 1 if bad else 0


if __name__ == "__main__":
    raise SystemExit(main())
