"""Validate config files, the schema fixture and (if present) site/data/atlas.json.

Exit code 1 on any error. Warnings (e.g. UNVERIFIED hardware figures) never fail
the build in the draft phase; flip STRICT_UNVERIFIED once Phase 1 is frozen.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import yaml
from jsonschema import Draft202012Validator, FormatChecker

ROOT = Path(__file__).resolve().parent.parent
CONFIG = ROOT / "config"
SCHEMA_PATH = CONFIG / "atlas.schema.json"
FIXTURE = ROOT / "tests" / "fixtures" / "example_atlas.json"
ATLAS = ROOT / "site" / "data" / "atlas.json"

STRICT_UNVERIFIED = False
LICENSE_TIERS = {"A", "B", "C", "D", "E"}


class Report:
    def __init__(self) -> None:
        self.errors: list[str] = []
        self.warnings: list[str] = []

    def err(self, msg: str) -> None:
        self.errors.append(msg)

    def warn(self, msg: str) -> None:
        self.warnings.append(msg)


def load_yaml(name: str) -> dict:
    return yaml.safe_load((CONFIG / name).read_text())


def check_taxonomy(r: Report) -> set[str]:
    tax = load_yaml("taxonomy.yaml")
    ids: set[str] = set()
    for area in tax["areas"]:
        if area["scope"] not in {"v1", "v1.1"}:
            r.err(f"taxonomy: area {area['id']} has bad scope {area['scope']}")
        for sa in area["sub_areas"]:
            sid = sa["id"]
            if sid in ids:
                r.err(f"taxonomy: duplicate sub-area {sid}")
            ids.add(sid)
            for key in ("definition", "inclusion_rule", "hf_pipeline_tags", "primary_metrics",
                        "sources", "benchmark_gap", "scope"):
                if key not in sa:
                    r.err(f"taxonomy: {sid} missing {key}")
            metrics = sa.get("primary_metrics") or []
            if not metrics and not sa.get("benchmark_gap"):
                r.err(f"taxonomy: {sid} has no metrics but benchmark_gap is false")
            if len(metrics) > 2:
                r.err(f"taxonomy: {sid} has more than 2 primary metrics")
            for m in metrics:
                if "higher_is_better" not in m:
                    r.err(f"taxonomy: {sid}/{m.get('id')} missing higher_is_better")
            if metrics:
                total = sum(m.get("weight", 1.0) for m in metrics)
                if abs(total - 1.0) > 1e-6:
                    r.err(f"taxonomy: {sid} metric weights sum to {total}, expected 1")
    return ids


def check_license_rules(r: Report) -> None:
    rules = load_yaml("license_rules.yaml")
    seen: set[str] = set()
    for rule in rules["rules"]:
        if rule["id"] in seen:
            r.err(f"license_rules: duplicate id {rule['id']}")
        seen.add(rule["id"])
        if rule["tier"] not in LICENSE_TIERS:
            r.err(f"license_rules: {rule['id']} has bad tier {rule['tier']}")
        if rule.get("expected_tier") and rule["tier"] != "E":
            r.err(f"license_rules: {rule['id']} has expected_tier but tier is not E")
    for tier in LICENSE_TIERS:
        if tier not in rules["tier_use_case_defaults"]:
            r.err(f"license_rules: no use-case defaults for tier {tier}")


def check_compute_tiers(r: Report, schema: dict) -> None:
    ct = load_yaml("compute_tiers.yaml")
    ids = [t["id"] for t in ct["tiers"]]
    schema_ids = schema["$defs"]["compute_tier_id"]["enum"]
    if sorted(ids) != sorted(schema_ids):
        r.err(f"compute_tiers: ids {ids} differ from schema enum {schema_ids}")
    for t in ct["tiers"]:
        bw = t.get("bandwidth_gbps", {})
        if bw.get("value") is not None and bw.get("status") not in {"UNVERIFIED", "DERIVED", "VERIFIED"}:
            r.err(f"compute_tiers: {t['id']} bandwidth has value but no valid status")
        if bw.get("status") == "UNVERIFIED":
            msg = f"compute_tiers: {t['id']} bandwidth is UNVERIFIED"
            r.err(msg) if STRICT_UNVERIFIED else r.warn(msg)


def check_atlas(r: Report, path: Path, validator: Draft202012Validator, sub_areas: set[str]) -> None:
    data = json.loads(path.read_text())
    label = path.relative_to(ROOT)
    for e in validator.iter_errors(data):
        r.err(f"{label}: {e.json_path}: {e.message}")
    if r.errors:
        return
    seen: set[str] = set()
    for rec in data["records"]:
        rid = rec["id"]
        if rid in seen:
            r.err(f"{label}: duplicate id {rid}")
        seen.add(rid)
        if rec["sub_area"] not in sub_areas:
            r.err(f"{label}: {rid} sub_area {rec['sub_area']} not in taxonomy")
        for s in rec.get("secondary_sub_areas", []):
            if s not in sub_areas:
                r.err(f"{label}: {rid} secondary sub_area {s} not in taxonomy")
        if rec["sub_area"] not in rec["norm_score"]:
            r.err(f"{label}: {rid} norm_score lacks its own sub_area")
        source_ids = {s["id"] for s in rec["sources"]}
        refs = [v["source"] for v in rec["raw_scores"].values()]
        refs += [v["source"] for v in rec["speed"].values()]
        if rec.get("quality_retained_pct") and rec["quality_retained_pct"].get("source"):
            refs.append(rec["quality_retained_pct"]["source"])
        for ref in refs:
            if ref not in source_ids:
                r.err(f"{label}: {rid} references missing source {ref}")
        for tier in rec["speed"]:
            if rec["compute_fit"].get(tier) == "no":
                r.err(f"{label}: {rid} has speed for tier {tier} where it does not fit")


def main() -> int:
    r = Report()
    schema = json.loads(SCHEMA_PATH.read_text())
    Draft202012Validator.check_schema(schema)
    validator = Draft202012Validator(schema, format_checker=FormatChecker())

    sub_areas = check_taxonomy(r)
    check_license_rules(r)
    check_compute_tiers(r, schema)
    check_atlas(r, FIXTURE, validator, sub_areas)
    if ATLAS.exists():
        check_atlas(r, ATLAS, validator, sub_areas)
    else:
        r.warn("site/data/atlas.json not built yet; validated fixture only")

    for w in r.warnings:
        print(f"WARN  {w}")
    for e in r.errors:
        print(f"ERROR {e}")
    print(f"validate: {len(r.errors)} error(s), {len(r.warnings)} warning(s)")
    return 1 if r.errors else 0


if __name__ == "__main__":
    sys.exit(main())
