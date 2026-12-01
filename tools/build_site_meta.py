"""Write site/data/meta.json: taxonomy and compute-tier labels for the site.

The site is plain JS and reads JSON only, so the YAML configs are flattened
here. Run after editing config/taxonomy.yaml or config/compute_tiers.yaml:
    python tools/build_site_meta.py
"""
import json
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]


def main() -> None:
    tax = yaml.safe_load((ROOT / "config/taxonomy.yaml").read_text())
    ct = yaml.safe_load((ROOT / "config/compute_tiers.yaml").read_text())
    areas = []
    for a in tax["areas"]:
        subs = []
        for s in a.get("sub_areas", []):
            subs.append({
                "id": s["id"], "name": s["name"], "scope": s.get("scope"),
                "definition": s.get("definition"), "notes": s.get("notes"),
                "benchmark_gap": bool(s.get("benchmark_gap")), "proxy_of": s.get("proxy_of"),
                "metrics": [{"id": m["id"], "name": m["name"], "higher_is_better": m.get("higher_is_better", True),
                             "weight": m.get("weight")} for m in s.get("primary_metrics") or []],
            })
        areas.append({"id": a["id"], "name": a["name"], "scope": a.get("scope"), "sub_areas": subs})
    keep = ["id", "name", "class", "status", "cpu_cores", "ram_gb", "vram_gb", "unified_memory", "representative", "reference_machines"]
    # Retired tiers (schema 0.3.0 edge scope) have no cells and are not shown.
    tiers = [{k: t.get(k) for k in keep} for t in ct["tiers"] if t.get("status") != "retired"]
    machines = [{k: m.get(k) for k in ["id", "name", "tier", "kind", "cpu", "cpu_cores", "ram_gb", "accelerator", "os"]}
                for m in ct.get("reference_machines", [])]
    out = {"taxonomy_version": tax.get("version"), "compute_tiers_version": ct.get("version"),
           "areas": areas, "tiers": tiers, "machines": machines,
           # Edge bound: the site reads its cutoff from here so it follows taxonomy.yaml.
           "edge": {k: v for k, v in {
               "max_params": float(tax["edge"]["max_params"]),
               "full_ladder_max_params": tax["edge"].get("full_ladder_max_params"),
               "fit_tiers": tax["edge"].get("fit_tiers"),
               "size_bands": tax["edge"].get("size_bands", [])}.items() if v is not None}}
    path = ROOT / "site/data/meta.json"
    path.write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n")
    print(f"wrote {path.relative_to(ROOT)}: {sum(len(a['sub_areas']) for a in areas)} sub-areas, {len(tiers)} tiers")


if __name__ == "__main__":
    main()
