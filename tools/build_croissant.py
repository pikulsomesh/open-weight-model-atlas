"""Generate the Croissant 1.0 record (with Responsible-AI fields) for an atlas snapshot.

    python tools/build_croissant.py                       # site/data/atlas.json -> paper/metadata/croissant.json
    python tools/build_croissant.py --atlas snapshots/atlas-2027-01.json --version 0.9.0

Counts, checksums and dates are read from the snapshot, so the record never goes
stale by hand. File URLs point at this repository; the anonymized copy rewrites
them to the anonymous mirror (tools/anonymize_repo.py). Validate with
`mlcroissant validate --jsonld paper/metadata/croissant.json`.
"""
from __future__ import annotations

import argparse
import collections
import hashlib
import json
import sys
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
from atlas_counts import is_original  # noqa: E402

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from pipeline.atlas_file import packed  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
REPO = "https://github.com/pikulsomesh/open-weight-model-atlas"
RAW = REPO + "/raw/main/"
LIVE = ROOT / "site" / "data" / "atlas.json"

CONTEXT = {
    "@language": "en",
    "@vocab": "https://schema.org/",
    "citeAs": "cr:citeAs",
    "column": "cr:column",
    "conformsTo": "dct:conformsTo",
    "cr": "http://mlcommons.org/croissant/",
    "rai": "http://mlcommons.org/croissant/RAI/",
    "data": {"@id": "cr:data", "@type": "@json"},
    "dataType": {"@id": "cr:dataType", "@type": "@vocab"},
    "equivalentProperty": "cr:equivalentProperty",
    "dct": "http://purl.org/dc/terms/",
    "examples": {"@id": "cr:examples", "@type": "@json"},
    "extract": "cr:extract",
    "field": "cr:field",
    "fileProperty": "cr:fileProperty",
    "fileObject": "cr:fileObject",
    "fileSet": "cr:fileSet",
    "format": "cr:format",
    "includes": "cr:includes",
    "isLiveDataset": "cr:isLiveDataset",
    "jsonPath": "cr:jsonPath",
    "key": "cr:key",
    "md5": "cr:md5",
    "parentField": "cr:parentField",
    "path": "cr:path",
    "recordSet": "cr:recordSet",
    "references": "cr:references",
    "regex": "cr:regex",
    "repeated": "cr:repeated",
    "replace": "cr:replace",
    "samplingRate": "cr:samplingRate",
    "sc": "https://schema.org/",
    "separator": "cr:separator",
    "source": "cr:source",
    "subField": "cr:subField",
    "transform": "cr:transform",
}

# (record set, json root, key field, [(field, dataType, description)])
RECORD_SETS = [
    ("records", "records", "id", [
        ("id", "sc:Text", "<model_id>::<quant_slug>: one model x one quantization variant (originals are quant_method none)."),
        ("model_id", "sc:Text", "Hugging Face repository id of the original weights."),
        ("role", "sc:Text", "edge = in the edge set (fits a 4-core CPU with 16 GB RAM); reference = larger model kept only as a frontier reference."),
        ("size_band", "sc:Text", "Edge size band (null for reference records)."),
        ("family", "sc:Text", "Family slug used by the license audit."),
        ("area", "sc:Text", "Area id from config/taxonomy.yaml."),
        ("sub_area", "sc:Text", "Primary sub-area id from config/taxonomy.yaml."),
        ("release_date", "sc:Date", "Release date of the original weights."),
        ("params_total", "sc:Float", "Total parameters (count)."),
        ("params_active", "sc:Float", "Active parameters per token (equals params_total for dense models)."),
        ("quant_method", "sc:Text", "Quantization method (none for the original weights)."),
        ("quant_type", "sc:Text", "Method-specific label, e.g. Q4_K_M."),
        ("quant_bits", "sc:Float", "Nominal bits per weight."),
        ("format", "sc:Text", "Weight file format."),
        ("disk_gb", "sc:Float", "Weight file size in GB (10^9 bytes)."),
        ("min_mem_gb", "sc:Float", "Estimated minimum memory to run at batch 1."),
        ("license_id", "sc:Text", "SPDX id, Hub license tag or LicenseRef-<slug>."),
        ("license_tier", "sc:Text", "License tier A-E (A and B are commercially usable). Guidance, not legal advice."),
        ("license_decision", "sc:Text", "curated (hand audit, quoted clause) or rule (rule table)."),
    ]),
    ("cells", "cells", None, [
        ("sub_area", "sc:Text", "Sub-area id."),
        ("model_id", "sc:Text", "Model (original weights) id."),
        ("compute_tier", "sc:Text", "Compute tier id from config/compute_tiers.yaml."),
        ("feasibility", "sc:Text", "Whether and how the model runs on the tier."),
        ("best_variant_id", "sc:Text", "Best feasible variant (a records.id) on the tier."),
        ("quant_label", "sc:Text", "Quantization label of that variant."),
        ("norm_score", "sc:Float", "Normalized score against the best open-weight model in the sub-area (overall frontier)."),
        ("norm_score_commercial", "sc:Float", "Normalized score against the best commercially usable (tier A or B) model."),
        ("evidence_level", "sc:Text", "MEASURED, PUBLISHED or PREDICTED."),
    ]),
    ("references", "references", None, [
        ("sub_area", "sc:Text", "Sub-area id."),
        ("metric", "sc:Text", "Metric id from config/taxonomy.yaml."),
        ("frontier", "sc:Text", "overall or commercial."),
        ("model_id", "sc:Text", "Reference (best) model for this sub-area, metric and frontier."),
        ("value", "sc:Float", "Reference score in the metric's own unit."),
        ("as_of", "sc:Date", "Date of the reference score."),
    ]),
]


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def v1_subareas(tax: dict) -> list[str]:
    return [s["id"] for a in tax["areas"] if a.get("scope") == "v1"
            for s in a["sub_areas"] if s.get("scope") == "v1"]


def summarize(atlas: dict) -> dict:
    recs = atlas["records"]
    model_role = {}
    for r in recs:  # a model is edge if any of its variants is in the edge set
        if model_role.get(r["model_id"]) != "edge":
            model_role[r["model_id"]] = r["role"]
    role = collections.Counter(model_role.values())
    ev = collections.Counter()
    for r in recs:
        for s in (r.get("raw_scores") or {}).values():
            ev[s.get("evidence_level")] += 1
    measured_speed = sum(1 for r in recs if any((e or {}).get("evidence_level") == "MEASURED"
                                                  for e in (r.get("speed") or {}).values()))
    return {
        "variants": len(recs),
        "quantized_files": sum(r["quant_method"] != "torch_dynamic" and not is_original(r) for r in recs),
        "int8_settings": sum(r["quant_method"] == "torch_dynamic" for r in recs),
        "models": len(model_role),
        "edge_models": role.get("edge", 0),
        "reference_models": role.get("reference", 0),
        "cells": len(atlas.get("cells", [])),
        "references": len(atlas.get("references", [])),
        "score_evidence": dict(ev),
        "variants_with_measured_speed": measured_speed,
    }


def readable_fields(rows: list[dict], fields: list[tuple]) -> list[tuple]:
    """The declared fields that every row carries. mlcroissant reads one column per jsonPath and fails when their
    lengths differ, so a field the build leaves out of some rows (empty cell fields, since 2026-12-22) can't be declared."""
    return [f for f in fields if all(f[0] in r for r in rows)]


def field(rs: str, root: str, name: str, dtype: str, desc: str) -> dict:
    return {
        "@type": "cr:Field", "@id": f"{rs}/{name}", "name": name, "description": desc, "dataType": dtype,
        "source": {"fileObject": {"@id": f"atlas-{rs}"}, "extract": {"jsonPath": f"$.{root}[*].{name}"}},
    }


def build(atlas_path: Path, version: str, tax_path: Path | None = None) -> dict:
    atlas = json.loads(atlas_path.read_text())
    tax = yaml.safe_load((tax_path or ROOT / "config" / "taxonomy.yaml").read_text())
    subs = v1_subareas(tax)
    areas = [a["name"] for a in tax["areas"] if a.get("scope") == "v1"]
    n = summarize(atlas)
    date = atlas["generated_at"][:10]
    files = [
        ("atlas.json", atlas_path, "application/json",
         f"Snapshot {atlas['atlas_version']} (schema {atlas['schema_version']}, generated {atlas['generated_at']}): "
         "{schema_version, atlas_version, generated_at, references[], records[], cells[]}. "
         "Schema: config/atlas.schema.json (JSON Schema 2020-12)."),
        ("licenses.json", ROOT / "site" / "data" / "licenses.json", "application/json",
         "License audit: per license, the tier, conditions, per-use-case verdicts and the quoted governing clause with its source link."),
        ("atlas.schema.json", ROOT / "config" / "atlas.schema.json", "application/schema+json",
         "JSON Schema for atlas.json; every field's meaning and allowed values."),
        ("taxonomy.yaml", ROOT / "config" / "taxonomy.yaml", "application/x-yaml",
         "Areas, sub-areas, metrics, benchmark sources and inclusion rules."),
        ("compute_tiers.yaml", ROOT / "config" / "compute_tiers.yaml", "application/x-yaml",
         "Compute tiers (cores, memory, reference machines)."),
    ]
    # mlcroissant reads a JSON FileObject once with every jsonPath that points at it,
    # so each record set gets its own FileObject over the same atlas.json.
    for rs, root, _, _ in RECORD_SETS:
        files.insert(1, (f"atlas-{rs}", atlas_path, "application/json",
                         f"atlas.json (same file and checksum), read for the {rs} record set ($.{root}[*])."))
    distribution = []
    for fid, path, fmt, desc in files:
        if path.resolve() == LIVE and packed(LIVE).exists():   # committed as .gz only; mlcroissant opens it as JSON
            path, desc = packed(LIVE), desc + " Compressed with gzip."
        rel = path.resolve()
        rel = rel.relative_to(ROOT).as_posix() if rel.is_relative_to(ROOT) else rel.name
        distribution.append({
            "@type": "cr:FileObject", "@id": fid, "name": fid, "description": desc,
            "contentUrl": RAW + rel, "encodingFormat": fmt, "sha256": sha256(path),
        })
    record_sets = []
    for rs, root, key, fields in RECORD_SETS:
        fields = readable_fields(atlas.get(root, []), fields)
        entry = {"@type": "cr:RecordSet", "@id": rs, "name": rs,
                 "description": {"records": "One entry per model x quantization variant.",
                                 "cells": "Compute-tier x model matrix per sub-area: the best feasible variant of each model on each tier.",
                                 "references": "Reference (best open-weight) model per sub-area, metric and frontier."}[rs],
                 "field": [field(rs, root, *f) for f in fields]}
        if key:
            entry["key"] = {"@id": f"{rs}/{key}"}
        record_sets.append(entry)
    ev = n["score_evidence"]
    description = (
        f"A versioned atlas, rebuilt weekly, of open-weight AI models that run on a 4-core CPU with 16 GB RAM, "
        f"compared with the best open-weight models in their sub-area. It covers {len(subs)} sub-areas "
        f"({', '.join(areas)}). Snapshot {atlas['atlas_version']}: {n['models']:,} models "
        f"({n['edge_models']:,} edge, {n['reference_models']:,} larger reference models), {n['quantized_files']:,} "
        f"quantized files and {n['int8_settings']:,} load-time 8-bit settings ({n['variants']:,} records in total), {n['cells']:,} compute-tier x model cells and {n['references']:,} reference entries. "
        "Each variant carries a normalized score per sub-area (against the best open-weight model overall and among "
        "commercially usable licenses, tier A or B), a license tier A-E from quoted clauses, quality retained after "
        "quantization, memory fit and speed per compute tier. Every number carries an evidence level: "
        f"MEASURED, PUBLISHED or PREDICTED (benchmark values in this snapshot: "
        + ", ".join(f"{k} {v:,}" for k, v in sorted(ev.items()) if k)
        + f"; records with a MEASURED speed: {n['variants_with_measured_speed']:,}). "
        "Not legal advice; scores compare models within a sub-area only."
    )
    return {
        "@context": CONTEXT,
        "@type": "sc:Dataset",
        "conformsTo": "http://mlcommons.org/croissant/1.0",
        "name": "open-weight-model-atlas",
        "description": description,
        "license": "https://creativecommons.org/licenses/by/4.0/",
        "url": REPO,
        "version": version,
        "datePublished": date,
        "dateModified": date,
        "isLiveDataset": True,
        "inLanguage": "en",
        "keywords": ["open-weight models", "benchmark", "quantization", "licensing", "edge inference",
                     "model selection", "on-device AI"],
        "citeAs": "@misc{atlas2027, title={Small, Open and Local: An Atlas of Edge-Sized Open-Weight Models}, "
                  "author={Anonymous}, year={2027}}",
        "creator": {"@type": "sc:Person", "name": "Anonymous (for review)"},
        "distribution": distribution,
        "recordSet": record_sets,
        "rai:dataCollection": (
            "Automated collection from public sources (daily new releases, weekly full refresh): Hugging Face Hub model metadata (API), public "
            "leaderboards and benchmark result repositories per sub-area (each listed with URL, access date and reuse "
            "terms in config/sources.yaml), model cards and papers. Speed and part of the quality data are MEASURED "
            "by pinned harnesses on GitHub-hosted CI runners (4 vCPU / 16 GB). License tiers come from a rule table "
            "plus a hand audit of the most-downloaded families, with the governing clause quoted."),
        "rai:dataCollectionType": ["Web Scraping", "Software Collection", "Manual Human Curation", "Experiments"],
        "rai:dataCollectionTimeframe": f"Weekly full refreshes, monthly snapshots from 2026-12; this record describes the snapshot generated {atlas['generated_at']}.",
        "rai:dataCollectionMissingData": (
            "Missing benchmark values are never imputed. Scores with coverage below 0.5 are null. Sub-areas without "
            "a credible benchmark use a documented proxy metric. Speed for variants without a measurement is "
            "PREDICTED from a bandwidth model fitted on measured runs only, or null."),
        "rai:dataCollectionRawData": (
            "Raw measurement rows (all repeats, machine spec, runtime version) are in data/measured/ and bench/ "
            "results; raw ingested source files are kept per run as CI artifacts."),
        "rai:dataPreprocessingProtocol": (
            "Matching of benchmark entries to Hub repositories (auto-accept above a confidence threshold, human "
            "review below; precision audited on a 50-item sample), unit normalization, ratio-to-best normalization "
            "per sub-area and metric against the overall and commercial references, memory and fit estimates. "
            "Evidence levels propagate as the weakest input."),
        "rai:dataAnnotationProtocol": (
            "License tiers: a fixed decision procedure applied to the license text; the first rule that fires "
            "wins; the governing clause is quoted with a link. Debatable cases take the stricter tier and are "
            "marked. A random sample was coded a second time and agreement is reported as Cohen's kappa."),
        "rai:dataAnnotationPlatform": "Plain YAML files in a version-controlled repository, reviewed through pull requests.",
        "rai:annotationsPerItem": "1 (2 for the double-coded reliability sample)",
        "rai:dataBiases": (
            "Coverage follows Hub popularity and benchmark presence, which favours well-documented, English-centric "
            "models from larger organisations. Arena-based metrics inherit the arenas' sampling and selective-"
            "disclosure biases. Normalized scores inherit benchmark contamination and saturation. Measured speed "
            "covers CPU runners; other tiers are predicted or published."),
        "rai:dataLimitations": (
            "Scores are relative to a moving frontier and comparable only within a sub-area and snapshot. Many "
            "quantized scores are PREDICTED rather than measured. License tiers are guidance, not legal advice, and "
            "do not cover training-data provenance. Not suitable for ranking models across sub-areas or as evidence "
            "of real-world task quality without separate validation."),
        "rai:dataUseCases": (
            "Choosing an open-weight model for a task, hardware tier and license need; studying quantization "
            "retention across modalities; studying the gap between the commercially usable and overall open "
            "frontiers; calibrating speed predictions. Not intended for vendor ranking claims or legal decisions."),
        "rai:dataSocialImpact": (
            "Lowers the cost of running models locally (privacy, cost, energy) and reduces accidental license "
            "violations; also lowers the barrier to unmonitored local use of capable models. Each model's "
            "acceptable-use terms are linked from its license entry."),
        "rai:personalSensitiveInformation": (
            "None. The dataset holds model metadata and benchmark results only; organisation and model names are "
            "public identifiers."),
        "rai:hasSyntheticData": False,
        "rai:dataReleaseMaintenancePlan": (
            "Weekly automated refresh through a pull request that lists reference-model and license-tier changes "
            "for review before merge. Snapshots are immutable and checksummed; corrections go into the next "
            "snapshot and its changelog; a DOI per release follows the review period."),
    }


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--atlas", default=str(ROOT / "site" / "data" / "atlas.json"))
    ap.add_argument("--version", default="0.9.0-dev")
    ap.add_argument("--out", default=str(ROOT / "paper" / "metadata" / "croissant.json"))
    args = ap.parse_args()
    rec = build(Path(args.atlas), args.version)
    Path(args.out).write_text(json.dumps(rec, indent=1, ensure_ascii=False) + "\n")
    print(f"wrote {args.out}")


if __name__ == "__main__":
    main()
