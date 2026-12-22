"""Per-device "kits": the best model for every task that fits each compute tier.

Writes site/data/kits.json for the site's "What your device can run" page, using the same
selection as the local kit (kit/profile_from_atlas.py): per sub-area, the top models whose
atlas record fits the tier, at 4 bits or more, under a license filter. Scores are copied
from the atlas (normalized: % of the best open model in that sub-area), with evidence level.

    python tools/build_kits.py [site/data/atlas.json] [site/data/meta.json] [site/data/kits.json]
"""
from __future__ import annotations

import importlib.util
import json
import statistics
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
_spec = importlib.util.spec_from_file_location("profile_from_atlas", ROOT / "kit/profile_from_atlas.py")
pfa = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(pfa)

ROUTABLE_SKIP = {"multimodal.generalist"}  # a model type, not a task


def speed_of(cell: dict | None) -> dict | None:
    """Speed on this tier from the atlas cell, with its own quant label and evidence level."""
    sp = (cell or {}).get("speed") or {}
    if sp.get("value") is None:
        return None
    return {"v": sp["value"], "u": sp.get("metric"), "ev": sp.get("evidence_level"), "q": (cell or {}).get("quant_label")}


def slim(c: dict, cell: dict | None = None) -> dict:
    r = c["run"]
    return {"sp": speed_of(cell), "m": c["atlas_model_id"], "s": c["norm_score"], "ev": c["evidence"], "lic": c["license_tier"],
            "p": c["params_b"], "q": r.get("quant"), "mem": r.get("min_mem_gb"), "disk": r.get("disk_gb"),
            "run": r["runner"], "repo": r["repo"], "file": r.get("file")}


def main(argv: list[str]) -> int:
    atlas_p = Path(argv[1]) if len(argv) > 1 else ROOT / "site/data/atlas.json"
    meta_p = Path(argv[2]) if len(argv) > 2 else ROOT / "site/data/meta.json"
    out_p = Path(argv[3]) if len(argv) > 3 else ROOT / "site/data/kits.json"
    atlas, meta = json.loads(atlas_p.read_text()), json.loads(meta_p.read_text())
    subs = [s["id"] for a in meta["areas"] for s in a["sub_areas"] if s.get("scope") == "v1" and s["id"] not in ROUTABLE_SKIP]
    pfa.SUB_AREAS = subs
    cells = {(c["sub_area"], c["model_id"], c["compute_tier"]): c for c in atlas.get("cells", [])}
    lp = atlas_p.with_name("lineage.json")
    same_as = {m: e["same_as"] for m, e in json.loads(lp.read_text())["models"].items() if e["same_as"]} if lp.exists() else {}
    kits = {}
    for t in meta["tiers"]:
        for lic in ("commercial", "any"):
            prof = pfa.build(atlas, t["id"], lic, 3, same_as)
            routes = {k: [slim(c, cells.get((k, c["atlas_model_id"], t["id"]))) for c in v]
                      for k, v in prof["routes"].items()}
            best = [v[0]["s"] for v in routes.values()]
            kits[f"{t['id']}|{lic}"] = {
                "covered": len(routes), "of": len(subs),
                "median_best": round(statistics.median(best), 1) if best else None,
                "routes": routes,
            }
    out = {"schema": "atlas-kits/0.2", "atlas_snapshot": atlas.get("generated_at", "")[:10], "sub_areas": subs,
           "note": "Best models per task that fit each compute tier (atlas compute_fit), at 4 bits or more. "
                   "Scores are atlas normalized scores (% of the best open model in the sub-area). "
                   "sp = speed on that tier from the atlas cell (its own quant and evidence level), when known. Not legal advice.",
           "kits": kits}
    out_p.write_text(json.dumps(out, separators=(",", ":"), ensure_ascii=False))
    print(f"wrote {out_p} ({out_p.stat().st_size / 1024:.0f} KB): {len(kits)} kits over {len(subs)} tasks")
    for k, v in kits.items():
        if k.endswith("|commercial"):
            print(f"  {k:24s} {v['covered']:2d}/{v['of']} tasks, median best {v['median_best']}%")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
