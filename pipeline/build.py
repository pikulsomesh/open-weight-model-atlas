"""Merge everything into site/data/atlas.json (schema 0.2.0) plus a coverage report.

Inputs : raw/records_scored.json, raw/references.json, config/compute_tiers.yaml,
         optional raw/speed.json ({record_id: {tier: speed_entry + "_source"}}) written by
         the speed pipeline (estimate_speed.py / bench results).
Outputs: site/data/atlas.json, docs/reports/coverage.md, docs/reports/coverage.json

Each record's sources[] gets S1.. ids: the HF API entry for the variant repo, the
license source, and one entry per leaderboard used. Internal "_" fields are dropped.
Cells follow the cell rule in 04_compute_tiers.md.
"""
from __future__ import annotations

import datetime as dt
import json
from collections import Counter, defaultdict

from pipeline.common import RAW, ROOT, SITE_DATA, load_config, log, now_iso, today, write_json

SCHEMA_VERSION = "0.2.0"
EV_ORDER = {"ESTIMATED": 0, "PUBLISHED": 1, "MEASURED": 2}
RECORD_KEYS = ["id", "model_id", "variant_repo_id", "variant_file", "family", "base_model", "area",
               "sub_area", "secondary_sub_areas", "release_date", "params_total", "params_active",
               "quant_method", "native_low_bit", "quant_type", "quant_bits", "bits_per_weight",
               "format", "disk_gb", "min_mem_gb", "context_length", "license_id", "license_tier",
               "license_conditions", "license_use_cases", "license_decision",
               "license_treatment_note", "gated_access", "raw_scores", "norm_score",
               "quality_retained_pct", "speed", "speed_unit", "compute_fit", "evidence", "sources",
               "last_checked", "notes"]


class Sources:
    def __init__(self) -> None:
        self.items: list[dict] = []
        self.index: dict[tuple, str] = {}

    def ref(self, url: str, kind: str, title: str, accessed: str, redistributable) -> str:
        k = (url, kind)
        if k not in self.index:
            sid = f"S{len(self.items) + 1}"
            self.index[k] = sid
            self.items.append({"id": sid, "url": url, "title": title, "kind": kind,
                               "accessed": accessed, "redistributable": redistributable})
        return self.index[k]


def label_for(r: dict) -> str:
    if r["quant_method"] in ("none", "fp8"):
        return r.get("quant_type") or "original"
    if r["quant_method"] in ("ternary", "binary"):
        return f"{r['quant_method']} {r['quant_bits']:g}-bit" + (" (native)" if r.get("native_low_bit") else f" {r.get('quant_type') or ''}").rstrip()
    return r.get("quant_type") or f"{r['quant_method']} {r['quant_bits']:g}-bit"


def run_recipe(recipes: list[dict], tier_class: str, r: dict) -> dict | None:
    best = None
    for rc in recipes:
        if rc["tier_class"] != tier_class or rc["format"] != r["format"]:
            continue
        if rc.get("quant_method") and rc["quant_method"] != r["quant_method"]:
            continue
        if rc.get("quant_method") or best is None:
            best = rc
    return {"backend": best["backend"], "command": best.get("command")} if best else None


def main() -> int:
    recs = json.loads((RAW / "records_scored.json").read_text())
    references = json.loads((RAW / "references.json").read_text())
    ct = load_config("compute_tiers.yaml")
    tiers = ct["tiers"]
    tier_class = {t["id"]: t["class"] for t in tiers}
    recipes = ct.get("run_recipes", [])
    speed_path = RAW / "speed.json"
    speeds = json.loads(speed_path.read_text()) if speed_path.exists() else {}

    out_records = []
    for r in recs:
        S = Sources()
        acc = r.get("variant_accessed") or r["accessed"]
        s_hf = S.ref(f"https://huggingface.co/{r['variant_repo_id']}", "hf_api",
                     f"Hugging Face Hub metadata: {r['variant_repo_id']}", acc, True)
        if r.get("license_url"):
            S.ref(r["license_url"], "license_text", "License", acc, None)
        raw_scores = {}
        for metric, sc in r["raw_scores"].items():
            src = sc["_source"]
            sid = S.ref(src["url"], "leaderboard" if src["source_id"] != "hf_model_index" else "model_card",
                        src["title"], sc["as_of"], src["redistributable"])
            raw_scores[metric] = {k: v for k, v in sc.items() if not k.startswith("_")} | {"source": sid}
        qr = r.get("quality_retained_pct")
        if qr:
            src = qr.pop("_source")
            qr["source"] = S.ref(src["url"], "derived", src["title"], today(), True)
        speed = {}
        for tier, sp in (speeds.get(r["id"]) or {}).items():
            if r["compute_fit"].get(tier) == "no":
                continue
            src = sp.pop("_source", None) or {"url": "https://github.com/pikulsomesh/open-weight-model-atlas/tree/main/bench",
                                             "kind": "derived", "title": "Speed estimate"}
            sp["source"] = S.ref(src["url"], src.get("kind", "derived"), src.get("title", "speed"),
                                 src.get("accessed", today()), True)
            speed[tier] = sp
        ev = dict(r["evidence"])
        ev["license_tier"] = "PUBLISHED" if r["license_decision"] == "curated" else "ESTIMATED"
        rec = {**r, "raw_scores": raw_scores, "quality_retained_pct": qr, "speed": speed,
               "evidence": ev, "sources": S.items, "last_checked": acc}
        out_records.append({k: rec.get(k) for k in RECORD_KEYS})

    # ---- cells
    by_model = defaultdict(list)
    for r in out_records:
        by_model[r["model_id"]].append(r)
    cells = []
    for mid, variants in by_model.items():
        orig = next((v for v in variants if v["variant_repo_id"] == mid), variants[0])
        for sid in [orig["sub_area"]] + list(orig.get("secondary_sub_areas") or []):
            for t in tiers:
                tid = t["id"]
                feas = [v for v in variants if v["compute_fit"].get(tid) in ("fits", "tight")]

                def ns(v, key="value"):
                    x = (v["norm_score"].get(sid) or {}).get(key)
                    return -1.0 if x is None else x

                def ev_rank(v):
                    e = (v["norm_score"].get(sid) or {}).get("evidence_level")
                    return EV_ORDER.get(e, -1)

                def sp(v):
                    s = v["speed"].get(tid)
                    return s["value"] if s else -1.0

                if not feas:
                    fits = [v["compute_fit"].get(tid) for v in variants]
                    status = "unknown" if "unknown" in fits else "no"
                    cells.append({"sub_area": sid, "model_id": mid, "compute_tier": tid,
                                  "feasibility": status, "best_variant_id": None, "quant_label": None,
                                  "norm_score": None, "norm_score_commercial": None, "speed": None,
                                  "run": None, "alternatives": [], "evidence_level": None})
                    continue
                feas.sort(key=lambda v: (ns(v), ev_rank(v), sp(v), v["quant_bits"]), reverse=True)
                best = feas[0]
                bns = best["norm_score"].get(sid) or {}
                spd = best["speed"].get(tid)
                levels = [x for x in (bns.get("evidence_level") if bns.get("value") is not None else None,
                                      spd["evidence_level"] if spd else None) if x]
                fit_best = "fits" if any(v["compute_fit"][tid] == "fits" for v in feas) else "tight"
                cells.append({
                    "sub_area": sid, "model_id": mid, "compute_tier": tid,
                    "feasibility": fit_best, "best_variant_id": best["id"], "quant_label": label_for(best),
                    "norm_score": bns.get("value"), "norm_score_commercial": bns.get("value_commercial"),
                    "speed": spd, "run": run_recipe(recipes, tier_class[tid], best),
                    "alternatives": [v["id"] for v in feas[1:]],
                    "evidence_level": min(levels, key=lambda x: EV_ORDER[x]) if levels else None})

    atlas = {"schema_version": SCHEMA_VERSION, "atlas_version": dt.date.today().strftime("%Y-%m"),
             "generated_at": now_iso(),
             "references": [{k: v for k, v in x.items() if not k.startswith("_")} for x in references],
             "records": out_records, "cells": cells}
    SITE_DATA.mkdir(parents=True, exist_ok=True)
    (SITE_DATA / "atlas.json").write_text(json.dumps(atlas, ensure_ascii=False, separators=(",", ":")))

    # ---- coverage report
    targets = load_config("pipeline.yaml")["coverage_targets"]
    models_by_area = Counter(r["area"] for r in out_records if r["variant_repo_id"] == r["model_id"])
    scored = defaultdict(set)
    members = defaultdict(set)
    for r in out_records:
        for sid, n in r["norm_score"].items():
            members[sid].add(r["model_id"])
            if n["value"] is not None:
                scored[sid].add(r["model_id"])
    tiers_lic = Counter(r["license_tier"] for r in out_records if r["variant_repo_id"] == r["model_id"])
    sizes = Counter()
    for r in out_records:
        if r["area"] == "text" and r["variant_repo_id"] == r["model_id"] and r["params_total"]:
            p = r["params_total"]
            sizes["<1B (tiny)" if p < 1e9 else "1-4B (small/edge)" if p <= 4e9 else "4-15B" if p <= 15e9
                  else "15-40B" if p <= 40e9 else ">40B"] += 1
    qm = Counter(r["quant_method"] for r in out_records)
    cov = {"generated_at": atlas["generated_at"], "records": len(out_records), "cells": len(cells),
           "models_by_area": dict(models_by_area), "license_tiers": dict(tiers_lic),
           "text_size_bands": dict(sizes), "quant_methods": dict(qm),
           "sub_areas": {k: {"models": len(members[k]), "scored": len(scored[k])} for k in sorted(members)},
           "targets": {"text_models": [models_by_area.get("text", 0), targets["text_models"]],
                       **{f"{a}_models": [n, targets["per_other_area_models"]]
                          for a, n in models_by_area.items() if a != "text"}}}
    rep = ROOT / "docs" / "reports"
    write_json(rep / "coverage.json", cov)
    lines = [f"# Atlas coverage ({today()})", "",
             "Generated by `pipeline/build.py`. Models = original-weight records; variants are extra records.", "",
             f"- Records: {len(out_records)} (model x quant variant), matrix cells: {len(cells)}",
             f"- License tiers (models): {dict(sorted(tiers_lic.items()))}",
             f"- Text size bands: {dict(sizes)}", f"- Quant methods (records): {dict(qm)}", "",
             "| Area | Models | Target |", "|---|---|---|"]
    for a, n in sorted(models_by_area.items()):
        tgt = targets["text_models"] if a == "text" else targets["per_other_area_models"]
        lines.append(f"| {a} | {n} | {'OK' if n >= tgt else 'below'} ({tgt}) |")
    lines += ["", "| Sub-area | Models | With a normalized score |", "|---|---|---|"]
    for k in sorted(members):
        lines.append(f"| {k} | {len(members[k])} | {len(scored[k])} |")
    lines += ["", "References (overall / commercial frontier):", ""]
    for x in references:
        lines.append(f"- {x['sub_area']} · {x['metric']} · {x['frontier']}: `{x['model_id']}` = {x['value']:.4g}"
                     f" (from {x.get('_n_candidates', '?')} candidates)")
    (rep / "coverage.md").write_text("\n".join(lines) + "\n")
    log(f"build: atlas.json with {len(out_records)} records, {len(cells)} cells; models by area {dict(models_by_area)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
