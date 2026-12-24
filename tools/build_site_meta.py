"""Write site/data/meta.json: taxonomy and compute-tier labels for the site.

The site is plain JS and reads JSON only, so the YAML configs are flattened
here. Run after editing config/taxonomy.yaml or config/compute_tiers.yaml:
    python tools/build_site_meta.py
"""
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from pipeline.atlas_file import present  # noqa: E402


def mixed_tests(records: list[dict]) -> list[str]:
    """Tasks whose models were mostly scored on different tests, so close scores may reflect the test.

    A task counts when at least two combinations of tests each cover two or more original models, and
    fewer than half of the scored models took every test in use.
    """
    sets = defaultdict(Counter)
    for r in records:
        if r.get("variant_repo_id") != r["model_id"] or r.get("variant_file"):
            continue
        for sub, ns in (r.get("norm_score") or {}).items():
            if ns and ns.get("value") is not None and ns.get("components"):
                sets[sub][frozenset(ns["components"])] += 1
    return sorted(sub for sub, c in sets.items()
                  if sum(n >= 2 for n in c.values()) >= 2
                  and c[frozenset().union(*c)] < sum(c.values()) / 2)


def main() -> None:
    tax = yaml.safe_load((ROOT / "config/taxonomy.yaml").read_text())
    ct = yaml.safe_load((ROOT / "config/compute_tiers.yaml").read_text())
    atlas = ROOT / "site/data/atlas.json"
    mixed = mixed_tests(json.loads(atlas.read_text())["records"]) if present(atlas) else []
    areas = []
    for a in tax["areas"]:
        subs = []
        for s in a.get("sub_areas", []):
            subs.append({
                "id": s["id"], "name": s["name"], "scope": s.get("scope"),
                "definition": s.get("definition"), "notes": s.get("notes"),
                "benchmark_gap": bool(s.get("benchmark_gap")), "proxy_of": s.get("proxy_of"), "mixed_tests": s["id"] in mixed,
                "metrics": [{"id": m["id"], "name": m["name"], "higher_is_better": m.get("higher_is_better", True),
                             "weight": m.get("weight")} for m in s.get("primary_metrics") or []],
            })
        areas.append({"id": a["id"], "name": a["name"], "scope": a.get("scope"), "sub_areas": subs})
    keep = ["id", "name", "class", "status", "cpu_cores", "ram_gb", "vram_gb", "unified_memory", "representative", "reference_machines"]
    # Retired tiers (schema 0.3.0 edge scope) have no cells and are not shown.
    tiers = [{k: t.get(k) for k in keep} for t in ct["tiers"] if t.get("status") != "retired"]
    # Memory the fit rule may use per tier (same rule as pipeline/classify.py usable_mem), so the site can
    # re-check fit at a longer context or with an 8-bit KV cache without the pipeline.
    pipe = yaml.safe_load((ROOT / "config/pipeline.yaml").read_text())
    fb = pipe["fit_fallback"]["by_class"]
    for t, src in zip(tiers, [t for t in ct["tiers"] if t.get("status") != "retired"]):
        v = (src.get("usable_mem_gb") or {}).get("value")
        c = fb.get(src["class"], {})
        t["usable_mem_gb"] = round(float(v) if v is not None else src["memory_gb"] * c["share"] if "share" in c
                                   else src["memory_gb"] - c.get("reserve_gb", 0), 3)
    mm = pipe["memory_model"]
    memory_model = {"kv_context_tokens": mm["kv_context_tokens"], "kv_bytes_per_elem": mm["kv_bytes_per_elem"],
                    "overhead_gb_text": mm["overhead_gb"]["text"], "overhead_gb": mm["overhead_gb"], "fits_fraction": ct["fit_rule"]["fits_fraction"]}
    machines = [{k: m.get(k) for k in ["id", "name", "tier", "kind", "cpu", "cpu_cores", "ram_gb", "accelerator", "os"]}
                for m in ct.get("reference_machines", [])]
    out = {"taxonomy_version": tax.get("version"), "compute_tiers_version": ct.get("version"),
           "areas": areas, "tiers": tiers, "machines": machines, "memory_model": memory_model,
           # Sentences behind the short basis codes on speed entries.
           "speed_basis": json.loads((ROOT / "bench/calibration/speed_model.json").read_text())["basis_text"],
           # Edge bound: the site reads its cutoff from here so it follows taxonomy.yaml.
           "edge": {k: v for k, v in {
               "max_params": float(tax["edge"]["max_params"]),
               "full_ladder_max_params": tax["edge"].get("full_ladder_max_params"),
               "fit_tiers": tax["edge"].get("fit_tiers"),
               "size_bands": tax["edge"].get("size_bands", [])}.items() if v is not None}}
    path = ROOT / "site/data/meta.json"
    path.write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n")
    print(f"wrote {path.relative_to(ROOT)}: {sum(len(a['sub_areas']) for a in areas)} sub-areas, {len(tiers)} tiers")
    write_licenses()


EMAIL = re.compile(r"[\w.+-]+@[\w-]+\.[\w.]+")


def write_licenses() -> None:
    """Write site/data/licenses.json: what the license card needs, loaded on first use.

    licenses: per license id (lower case), its name and link, the quoted clauses that set the tier, a plain
              note per use where the audit has one.
    families: model family -> the license the audit found, and where and when it was read.
    """
    audit = yaml.safe_load((ROOT / "curated/license_audit.yaml").read_text())
    licenses = {}
    for lic in audit["licenses"].values():
        # Email addresses inside a quoted clause are replaced: the site holds no contact details
        # (tools/check_anonymity.py), and the license link carries the full text.
        clauses = [{"type": c["type"], "clause": EMAIL.sub("[email address]", c["clause"])}
                   for c in lic.get("conditions") or [] if c.get("clause")]
        licenses[lic["license_id"].lower()] = {
            "name": lic["license_name"], "url": lic["license_url"], "clauses": clauses,
            **({"notes": lic["use_case_notes"]} if lic.get("use_case_notes") else {})}
    families = {f["family"]: {"license_id": f["license_id"], "source_url": f["source_url"], "checked": f["last_checked"]}
                for f in audit["families"]}
    out = {"version": audit.get("version"), "not_legal_advice": audit.get("not_legal_advice"),
           "licenses": licenses, "families": families}
    path = ROOT / "site/data/licenses.json"
    path.write_text(json.dumps(out, separators=(",", ":"), ensure_ascii=False) + "\n")
    print(f"wrote {path.relative_to(ROOT)}: {len(licenses)} license texts, {len(families)} audited families, "
          f"{path.stat().st_size / 1e3:.0f} kB")


if __name__ == "__main__":
    main()
