"""Copy atlas facts onto the in-browser demo catalog (site/data/demo_models.json).

For every demo model with an atlas_model_id, writes an `atlas` block: the sub-area the
demo uses it for, its normalized score there (% of the best open model, with evidence
level), its license tier, and the best edge model the atlas lists for that sub-area that fits 16 GB, so
the demo can say how a browser-sized model compares with what a 16 GB machine can run.

    python tools/annotate_demo_models.py [site/data/atlas.json] [site/data/demo_models.json]
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def _score(rec: dict, sub: str):
    ns = (rec.get("norm_score") or {}).get(sub) or {}
    return ns.get("value"), ns.get("evidence_level")


def base_record(records: list[dict], model_id: str) -> dict | None:
    rows = [r for r in records if r.get("model_id") == model_id]
    plain = [r for r in rows if not r.get("quant_method") or r.get("quant_method") == "none"]
    return (plain or rows or [None])[0]


FIT_GB = 16.0  # the atlas edge tier: a 16 GB machine


def best_edge(records: list[dict], sub: str) -> dict | None:
    """Highest-scoring edge record (any quantization) whose memory need fits FIT_GB."""
    best = None
    for r in records:
        if r.get("role") != "edge" or (r.get("min_mem_gb") or 1e9) > FIT_GB:
            continue
        v, ev = _score(r, sub)
        if v is None:
            continue
        if best is None or v > best[0]:
            best = (v, ev, r)
    if not best:
        return None
    v, ev, r = best
    return {"model_id": r["model_id"], "quant": r.get("quant_type") or r.get("quant_method"), "norm_score": round(v, 1), "evidence": ev,
            "license_tier": r.get("license_tier"), "min_mem_gb": r.get("min_mem_gb")}


def annotate(atlas: dict, demo: dict) -> dict:
    recs = atlas["records"]
    as_of = atlas.get("generated_at", "")[:10]
    best_cache: dict[str, dict | None] = {}
    for m in demo["models"]:
        sub = demo["route_sub_area"].get(m["route"])
        rec = base_record(recs, m.get("atlas_model_id", ""))
        if sub not in best_cache:
            best_cache[sub] = best_edge(recs, sub)
        block = {"sub_area": sub, "as_of": as_of, "best_edge": best_cache[sub]}
        if rec:
            v, ev = _score(rec, sub)
            block.update(in_atlas=True, license_tier=rec.get("license_tier"),
                         norm_score=None if v is None else round(v, 1), evidence=ev if v is not None else None)
        else:
            block.update(in_atlas=False)
        m["atlas"] = block
    for route, k in (demo.get("kit_only") or {}).items():
        sub = demo["route_sub_area"].get(route)
        for c in k.get("candidates", []):
            rec = base_record(recs, c["atlas_model_id"])
            if rec:
                v, ev = _score(rec, c["sub_area"])
                c.update(norm_score=None if v is None else round(v, 1), evidence=ev,
                         license_tier=rec.get("license_tier"), min_mem_gb=rec.get("min_mem_gb"))
    return demo


def main(argv: list[str]) -> int:
    atlas_p = Path(argv[1]) if len(argv) > 1 else ROOT / "site/data/atlas.json"
    demo_p = Path(argv[2]) if len(argv) > 2 else ROOT / "site/data/demo_models.json"
    demo = annotate(json.loads(atlas_p.read_text()), json.loads(demo_p.read_text()))
    demo_p.write_text(json.dumps(demo, indent=2, ensure_ascii=False) + "\n")
    print(f"annotated {len(demo['models'])} demo models")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
