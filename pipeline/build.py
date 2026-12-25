"""Merge everything into site/data/atlas.json (schema 0.4.0) plus a coverage report and the
benchmark catalog for the speed harness (bench/catalog.json).

Inputs : raw/records_scored.json, raw/references.json, config/compute_tiers.yaml,
         optional raw/speed.json ({record_id: {tier: speed_entry + "_source"}}) written by
         the speed pipeline (estimate_speed.py / bench results).
Outputs: site/data/atlas.json, docs/reports/coverage.md, docs/reports/coverage.json

Each record's sources[] gets S1.. ids: the HF API entry for the variant repo, the
license source, and one entry per leaderboard used. Internal "_" fields are dropped.
Cells follow the cell rule in 04_compute_tiers.md.
"""
from __future__ import annotations

import csv
import datetime as dt
import json
import re
from collections import Counter, defaultdict

from pipeline.atlas_file import pack
from pipeline.classify import usable_mem
from pipeline.common import RAW, ROOT, SITE_DATA, edge_cfg, load_config, log, now_iso, today, write_json

SCHEMA_VERSION = "0.4.0"
EV_ORDER = {"PREDICTED": 0, "PUBLISHED": 1, "MEASURED": 2}
RECORD_KEYS = ["id", "model_id", "role", "size_band", "variant_repo_id", "variant_file", "family", "base_model", "area",
               "sub_area", "secondary_sub_areas", "release_date", "params_total", "params_active",
               "quant_method", "native_low_bit", "quant_type", "quant_bits", "bits_per_weight",
               "format", "disk_gb", "min_mem_gb", "context_length", "license_id", "license_tier",
               "license_conditions", "license_use_cases", "license_decision",
               "license_treatment_note", "license_from", "gated_access", "raw_scores", "norm_score",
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


MIN_CELL_BITS = 3.5
WITHHELD_NOTE = ("Speed withheld: the weights are stored in 16-bit and the earlier run, labelled 32-bit, most likely "
                 "used them that way (it did not log the precision). It has not been measured again in 32-bit.")
TASK_AREA = {"asr": "speech", "embed": "retrieval", "rerank": "retrieval", "vision": "vision", "music": "audio"}


def no_reason(variants: list[dict], tid: str, usable_gb: float) -> str:
    """Why a cell is "no": only very low-bit files fit, or a file is small enough but not in a format the tier runs,
    or everything is too large."""
    if any(v["compute_fit"].get(tid) in ("fits", "tight") for v in variants):
        return "low_bit_only"
    return "format" if any(v.get("min_mem_gb") and v["min_mem_gb"] <= usable_gb for v in variants) else "memory"


def withheld_speeds() -> set[tuple[str, str]]:
    """(model_id, area) whose CPU speed was timed in half precision under an FP32 label (estimate_speed drops the rows)."""
    f = ROOT / "bench" / "half_precision_runs.csv"
    if not f.exists():
        return set()
    return {(r["model_id"], TASK_AREA.get(r["task"], r["task"])) for r in csv.DictReader(open(f))}


def label_for(r: dict) -> str:
    if r["quant_method"] in ("none", "fp8"):
        return r.get("quant_type") or "original"
    if r["quant_method"] in ("ternary", "binary"):
        return f"{r['quant_method']} {r['quant_bits']:g}-bit" + (" (native)" if r.get("native_low_bit") else f" {r.get('quant_type') or ''}").rstrip()
    return r.get("quant_type") or f"{r['quant_method']} {r['quant_bits']:g}-bit"


def pick_file(feas: list[dict], sid: str, tid: str) -> tuple[list[dict], dict | None]:
    """(files that run on a tier, the one to use first; the file whose score the cell shows).

    File: where GGUF files exist, the guide's rule (site/guide.html): Q4_K_M, else the smallest file named
    4-bit or higher, Q8_0 first for long reasoning, a file named 1- to 3-bit only when nothing larger runs,
    and one that fits over a tight one. Without GGUF files (images, speech, retrieval): score, evidence, speed.
    Score: the best MEASURED or PUBLISHED score of a file that runs on the tier, else the chosen file's own
    PREDICTED score, else the best PREDICTED one; it can belong to another file than the chosen one.
    Until 2026-12-22 PREDICTED file scores (a table by file type), then speed, chose the file."""
    def ns(v):
        n = v["norm_score"].get(sid) or {}
        return (-1.0 if n.get("value") is None else n["value"]), EV_ORDER.get(n.get("evidence_level"), -1)

    def speed(v):
        s = v["speed"].get(tid)
        return s["value"] if s else -1.0

    def guide(v):
        label, bits = v.get("quant_type") or "", v.get("quant_bits") or 0
        fits = v["compute_fit"].get(tid) == "fits"
        named = re.match(r"I?Q(\d)", label)
        if v["quant_method"] != "gguf" or not named:      # original weights, other runtimes, F16
            return (1, fits, 0, -bits)
        if int(named.group(1)) < 4:
            return (0, fits, 0, bits)
        first = 2 if sid == "text.reasoning" and label == "Q8_0" and fits else 1 if label == "Q4_K_M" else 0
        return (2, fits, first, -bits)

    by_score = sorted(feas, key=lambda v: (*ns(v), speed(v), v["quant_bits"]), reverse=True)
    files = sorted(by_score, key=guide, reverse=True) if any(v["quant_method"] == "gguf" for v in feas) else by_score
    scored = [v for v in by_score if ns(v)[0] >= 0]
    real = [v for v in scored if ns(v)[1] >= EV_ORDER["PUBLISHED"]]
    score = real[0] if real else files[0] if files[0] in scored else scored[0] if scored else None
    return files, score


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


REPO_URL = "https://github.com/pikulsomesh/open-weight-model-atlas"


def anonymize_repo_urls(text: str) -> str:
    """Links into this project's own repo (bench runs, curated tables, Actions runs) become
    "repo:<path>" so site/data names no account (tools/check_anonymity.py; double-blind
    review). The site resolves them against ATLAS_CONFIG.repoUrl, or shows plain text
    when the anonymous config leaves it empty."""
    return text.replace(REPO_URL + "/", "repo:").replace(REPO_URL, "repo:")


# Cell fields that are always written (the schema's required list). Every other cell field is left out when empty.
CELL_REQUIRED = ("sub_area", "model_id", "compute_tier", "feasibility", "best_variant_id", "evidence_level")


def compact_cell(c: dict) -> dict:
    """The cell without its empty optional fields: a missing field means null (or an empty list for alternatives).
    Two thirds of the cells have no score or speed, so writing those nulls cost about 4 MB of atlas.json."""
    return {k: v for k, v in c.items() if k in CELL_REQUIRED or not (v is None or v == [] or v == {})}


def is_original(r: dict) -> bool:
    """The original-weights record of a model (torch_dynamic variants and the author's own GGUF files share its repo id)."""
    return r["variant_repo_id"] == r["model_id"] and r["quant_method"] != "torch_dynamic" and not r.get("variant_file")


def write_catalog(recs: list[dict], cfg: dict) -> None:
    """bench/catalog.json: edge models ranked by downloads within each sub-area, capped per
    sub-area, with every runnable variant the atlas knows (record ids join speed rows)."""
    caps = cfg.get("per_sub_area", {})
    ecfg = edge_cfg()
    ladder_max = float(ecfg.get("full_ladder_max_params") or ecfg["max_params"])
    fit_tiers = list(ecfg.get("fit_tiers") or [])
    fmt_of = {"torch_dynamic": "torch_dynamic"}
    by_model = defaultdict(list)
    for r in recs:
        by_model[r["model_id"]].append(r)
    picked = defaultdict(list)
    for mid, rs in by_model.items():
        o = next((r for r in rs if not r["is_variant"]), None)
        if not o or o.get("role") != "edge" or (o["is_base_checkpoint"] and not cfg.get("include_base_checkpoints")):
            continue
        if caps.get(o["sub_area"], 0) <= 0:
            continue
        picked[o["sub_area"]].append((o, rs))
    out = []
    for sid, items in sorted(picked.items()):
        items.sort(key=lambda x: (-x[0].get("downloads", 0), x[0]["model_id"]))
        for o, rs in items[:caps[sid]]:
            if (o.get("params_total") or 0) > ladder_max:   # 4-10B: only variants that fit 16 GB / 4-core
                rs = [r for r in rs if any(r["compute_fit"].get(t) == "fits" for t in fit_tiers)]
                if not rs:
                    continue
            out.append({"model_id": o["model_id"], "sub_area": sid, "params_total": o["params_total"],
                        "params_evidence": (o.get("evidence") or {}).get("params_total"),
                        "size_band": o.get("size_band"), "hf_downloads": o.get("downloads", 0),
                        "license_tier": o["license_tier"],
                        "variants": [{"record_id": r["id"], "repo": r["variant_repo_id"], "file": r.get("variant_file"),
                                      "format": fmt_of.get(r["quant_method"], r["format"]),
                                      "quant_type": r.get("quant_type"), "quant_method": r["quant_method"],
                                      "disk_gb": r.get("disk_gb"), "min_mem_gb": r.get("min_mem_gb")}
                                     for r in sorted(rs, key=lambda r: (r["is_variant"], -(r.get("quant_bits") or 0)))]})
    path = ROOT / "bench" / "catalog.json"
    path.parent.mkdir(parents=True, exist_ok=True)
    write_json(path, {"generated_at": now_iso(), "selection": {"max_params": ecfg["max_params"],
                      "full_ladder_max_params": ladder_max, "fit_tiers": fit_tiers,
                      "rank": "hf_downloads within sub_area", "caps": caps}, "models": out})
    log(f"build: bench/catalog.json with {len(out)} models")


def main() -> int:
    recs = json.loads((RAW / "records_scored.json").read_text())
    references = json.loads((RAW / "references.json").read_text())
    ct = load_config("compute_tiers.yaml")
    tiers = [t for t in ct["tiers"] if t.get("status") != "retired"]
    tier_class = {t["id"]: t["class"] for t in tiers}
    recipes = ct.get("run_recipes", [])
    usable = {t["id"]: usable_mem(t, load_config("pipeline.yaml")["fit_fallback"]) or 0 for t in tiers}
    withheld = withheld_speeds()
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
                        src["title"], sc["retrieved_at"], src["redistributable"])
            raw_scores[metric] = {k: v for k, v in sc.items() if not k.startswith("_")} | {"source": sid}
        qr = r.get("quality_retained_pct")
        if qr:
            src = qr.pop("_source")
            qr["source"] = S.ref(src["url"], "derived", src["title"], today(), True)
        speed = {}
        for tier, sp in (speeds.get(r["id"]) or {}).items():
            if r.get("role") != "edge" or tier not in tier_class:
                continue
            if r["compute_fit"].get(tier) == "no":
                if sp.get("evidence_level") != "MEASURED":
                    continue
                # A measured run beats the PREDICTED memory rule: it ran on this tier's machine.
                r["compute_fit"] = {**r["compute_fit"], tier: "tight"}
                r["notes"] = "; ".join(x for x in [r.get("notes"), f"Fit on {tier} set to tight: measured run "
                                                   "completed although PREDICTED memory exceeds the tier"] if x)
            src = sp.pop("_source", None) or {"url": "https://github.com/pikulsomesh/open-weight-model-atlas/tree/main/bench",
                                             "kind": "derived", "title": "Speed estimate"}
            sp["source"] = S.ref(src["url"], src.get("kind", "derived"), src.get("title", "speed"),
                                 src.get("accessed", today()), True)
            speed[tier] = sp
        if (r["model_id"], r["area"]) in withheld and not r.get("is_variant") \
                and not any(sp["evidence_level"] == "MEASURED" for sp in speed.values()):
            r["notes"] = "; ".join(x for x in [r.get("notes"), WITHHELD_NOTE] if x)
        ev = dict(r["evidence"])
        ev["license_tier"] = "PUBLISHED" if r["license_decision"] == "curated" else "PREDICTED"
        rec = {**r, "raw_scores": raw_scores, "quality_retained_pct": qr, "speed": speed,
               "evidence": ev, "sources": S.items, "last_checked": acc}
        out_records.append({k: rec.get(k) for k in RECORD_KEYS})

    # ---- cells
    by_model = defaultdict(list)
    for r in out_records:
        by_model[r["model_id"]].append(r)
    cells = []
    for mid, variants in by_model.items():
        orig = next((v for v in variants if is_original(v)), variants[0])
        if orig.get("role") != "edge":
            continue   # reference ceilings: no matrix cells
        for sid in [orig["sub_area"]] + list(orig.get("secondary_sub_areas") or []):
            for t in tiers:
                tid = t["id"]
                # 2026-12.1 fix: the matrix never picks a file below MIN_CELL_BITS bits per weight
                # (natively low-bit models excepted); such files stay in the records
                feas = [v for v in variants if v["compute_fit"].get(tid) in ("fits", "tight")
                        and (v.get("native_low_bit")   # 2026-12.2: only natively low-bit models are exempt
                             or (v.get("bits_per_weight") or v.get("quant_bits") or 16) >= MIN_CELL_BITS)]

                if not feas:
                    fits = [v["compute_fit"].get(tid) for v in variants]
                    status = "unknown" if "unknown" in fits else "no"
                    why = {} if status != "no" else {"no_reason": no_reason(variants, tid, usable[tid])}
                    cells.append({"sub_area": sid, "model_id": mid, "compute_tier": tid,
                                  "feasibility": status, **why, "best_variant_id": None, "quant_label": None,
                                  "norm_score": None, "norm_score_commercial": None, "speed": None,
                                  "run": None, "alternatives": [], "evidence_level": None})
                    continue
                feas, scored = pick_file(feas, sid, tid)
                best = feas[0]
                bns = (scored["norm_score"].get(sid) if scored else None) or {}
                spd = best["speed"].get(tid)
                levels = [x for x in (bns.get("evidence_level") if bns.get("value") is not None else None,
                                      spd["evidence_level"] if spd else None) if x]
                fit_best = best["compute_fit"][tid]   # the named file's own fit (was: any feasible file's best fit)
                cells.append({
                    "sub_area": sid, "model_id": mid, "compute_tier": tid,
                    "feasibility": fit_best, "best_variant_id": best["id"], "quant_label": label_for(best),
                    "norm_score": bns.get("value"), "norm_score_commercial": bns.get("value_commercial"),
                    # only where it differs from best_variant_id: atlas.json is near GitHub's file size limit
                    **({"score_variant_id": scored["id"]} if scored and scored is not best else {}),
                    "speed": spd, "run": run_recipe(recipes, tier_class[tid], best),
                    "alternatives": [v["id"] for v in feas[1:]],
                    "evidence_level": min(["PREDICTED" if x == "ESTIMATED" else x for x in levels], key=lambda x: EV_ORDER[x]) if levels else None})

    atlas = {"schema_version": SCHEMA_VERSION, "atlas_version": dt.date.today().strftime("%Y-%m"),
             "generated_at": now_iso(),
             "references": [{k: v for k, v in x.items() if not k.startswith("_")} for x in references],
             "records": out_records, "cells": [compact_cell(c) for c in cells]}
    SITE_DATA.mkdir(parents=True, exist_ok=True)
    (SITE_DATA / "atlas.json").write_text(anonymize_repo_urls(json.dumps(atlas, ensure_ascii=False, separators=(",", ":"))))
    pack(SITE_DATA / "atlas.json")   # the committed copy, atlas.json.gz

    # ---- coverage report (edge scope: targets count role=edge models)
    targets = load_config("pipeline.yaml")["coverage_targets"]
    origs = [r for r in out_records if is_original(r)]
    edge = [r for r in origs if r["role"] == "edge"]
    models_by_area = Counter(r["area"] for r in edge)
    ref_by_area = Counter(r["area"] for r in origs if r["role"] != "edge")
    scored = defaultdict(set)
    members = defaultdict(set)
    for r in out_records:
        if r["role"] != "edge":
            continue
        for sid, n in r["norm_score"].items():
            members[sid].add(r["model_id"])
            if n["value"] is not None:
                scored[sid].add(r["model_id"])
    # counts by evidence level (never mixed): a model counts once per level if any of its
    # records carries a value at that level
    ev_models = defaultdict(set)
    for r in out_records:
        if r["role"] != "edge":
            continue
        mid_ = r["model_id"]
        for n in (r["norm_score"] or {}).values():
            if n.get("value") is not None and n.get("evidence_level"):
                ev_models[f"quality_{n['evidence_level']}"].add(mid_)
        for sp_ in (r["speed"] or {}).values():
            if sp_ and sp_.get("evidence_level"):
                ev_models[f"speed_{sp_['evidence_level']}"].add(mid_)
        qr_ = r.get("quality_retained_pct") or {}
        if qr_.get("evidence_level"):
            ev_models[f"retention_{qr_['evidence_level']}"].add(mid_)
    by_evidence = {"cataloged": len(edge), **{k: len(v) for k, v in sorted(ev_models.items())}}
    edge_sa = {r["sub_area"] for r in edge}
    tiers_lic = Counter(r["license_tier"] for r in edge)
    bands = Counter(r["size_band"] for r in edge)
    est = sum(1 for r in edge if (r["evidence"] or {}).get("params_total") == "PREDICTED")
    qm = Counter(r["quant_method"] for r in out_records if r["role"] == "edge")
    per_area = targets.get("edge_models_per_area", {})
    cov = {"generated_at": atlas["generated_at"], "records": len(out_records), "cells": len(cells),
           "edge_models": len(edge), "reference_models": len(origs) - len(edge),
           "edge_models_by_evidence": by_evidence, "edge_sub_areas": len(edge_sa),
           "models_by_area": dict(models_by_area), "reference_models_by_area": dict(ref_by_area),
           "license_tiers": dict(tiers_lic), "size_bands": dict(bands), "params_estimated": est,
           "quant_methods": dict(qm),
           "sub_areas": {k: {"models": len(members[k]), "scored": len(scored[k])} for k in sorted(members)},
           "targets": {"edge_models": [len(edge), targets["edge_models"]],
                       **{f"{a}_models": [models_by_area.get(a, 0), n] for a, n in per_area.items()}}}
    rep = ROOT / "docs" / "reports"
    write_json(rep / "coverage.json", cov)
    lines = [f"# Atlas coverage ({today()})", "",
             "Generated by `pipeline/build.py`. Edge models (role edge) = models that run on the 16 GB / 4-core CPU "
             "tier: <= taxonomy edge.full_ladder_max_params with every quant variant, or up to edge.max_params "
             "with only the variants that fit. Reference models are larger ceilings with published scores only.", "",
             f"- Edge models: {len(edge)} (target {targets['edge_models']}); reference ceilings: {len(origs) - len(edge)}",
             f"- Edge models by evidence level (each counted separately, never summed): "
             + ", ".join(f"{k} {v}" for k, v in by_evidence.items()) + f"; across {len(edge_sa)} sub-areas",
             f"- Records: {len(out_records)} (model x quant variant), matrix cells: {len(cells)}",
             f"- Size bands (edge): {dict(sorted(bands.items(), key=lambda x: str(x[0])))}; params PREDICTED from file size: {est}",
             f"- License tiers (edge models): {dict(sorted(tiers_lic.items()))}",
             f"- Quant methods (edge records): {dict(qm)}", "",
             "| Area | Edge models | Target | Reference ceilings |", "|---|---|---|---|"]
    for a in sorted(set(models_by_area) | set(per_area)):
        n, tgt = models_by_area.get(a, 0), per_area.get(a, 0)
        lines.append(f"| {a} | {n} | {'OK' if n >= tgt else 'below'} ({tgt}) | {ref_by_area.get(a, 0)} |")
    lines += ["", "| Sub-area | Edge models | With a normalized score |", "|---|---|---|"]
    for k in sorted(members):
        lines.append(f"| {k} | {len(members[k])} | {len(scored[k])} |")
    lines += ["", "References (overall = open SOTA of any size / commercial = tier A+B / edge = best edge model):", ""]
    for x in references:
        lines.append(f"- {x['sub_area']} · {x['metric']} · {x['frontier']}: `{x['model_id']}` = {x['value']:.4g}"
                     f" (from {x.get('_n_candidates', '?')} candidates)")
    (rep / "coverage.md").write_text("\n".join(lines) + "\n")

    # ---- benchmark catalog for the speed harness (bench/plan_matrix.py)
    write_catalog(recs, load_config("pipeline.yaml").get("catalog", {}))
    log(f"build: atlas.json with {len(out_records)} records, {len(cells)} cells; models by area {dict(models_by_area)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
