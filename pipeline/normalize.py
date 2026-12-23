"""0-100 scores per sub-area, implementing docs/project-knowledge/05_normalization.md (ratio_v1).

Inputs : raw/records_base.json, raw/benchmarks_matched.parquet, curated/quant_retention.csv,
         previous site/data/atlas.json (for references[].previous_model_id)
Output : raw/records_scored.json, raw/references.json, raw/normalize_report.json

Summary of the method (see the doc for the reasoning):
  * per metric: higher-better 100*m/ref; lower-better 100*ref/m; arena 200/(1+10^((Rref-R)/400));
    clipped to [0, 100].
  * reference per sub-area x metric x frontier: best canonical-settings PUBLISHED/MEASURED
    score among original-precision, non-base records; overall = any tier, commercial = A/B.
    Ties -> earliest release_date, then model_id.
  * aggregate: weighted mean over available metrics; coverage = available weight share;
    value null if coverage < 0.5. No imputation.
  * quantized variants: own score if present, else original x retention (PREDICTED) from
    curated/quant_retention.csv; no retention row -> no score (never invented).
  * proxy sub-areas copy the proxied score with proxy_of set.
"""
from __future__ import annotations

import csv
import json
import math
from collections import defaultdict

import pandas as pd

from pipeline.atlas_file import present
from pipeline.common import CURATED, RAW, SITE_DATA, load_config, log, none_nan, raw_ingest_date, sub_areas, today, write_json

METHOD = "ratio_v1"
EV_ORDER = {"PREDICTED": 0, "PUBLISHED": 1, "MEASURED": 2}
MIN_COVERAGE = 0.5


def weakest(levels: list[str]) -> str:
    # "ESTIMATED" is the pre-2026-12-06 name of PREDICTED; inputs written before the rename map over.
    levels = ["PREDICTED" if x == "ESTIMATED" else x for x in levels]
    return min(levels, key=lambda x: EV_ORDER[x]) if levels else "PREDICTED"


def canonical_ok(settings: str | None, canon: str | None) -> bool:
    if not canon or not settings:
        return False
    return settings == canon or settings.startswith(canon + ";")

# Compressed files do not join these tasks: memory is computed for a 4k context, so a file that "fits" could
# not hold the 128k documents the benchmark uses.
FULL_CONTEXT_TASKS = {"text.long_context"}
# Quality loss is measured on general-knowledge questions. Applied to these tasks it is an estimate.
LOSS_FROM_OTHER_TASK = {"text.coding", "text.reasoning"}


def per_metric(m: float, ref: float, kind: str, hib: bool) -> float:
    if kind == "arena_elo":
        s = 200.0 / (1.0 + 10 ** ((ref - m) / 400.0))
    elif hib:
        s = 100.0 * m / ref if ref else 0.0
    else:
        s = 100.0 if m == 0 else 100.0 * ref / m
    return max(0.0, min(100.0, s))


def size_bucket(params: float | None) -> str | None:
    if not params:
        return None
    b = params / 1e9
    return "lt1b" if b < 1 else "1-4b" if b <= 4 else "4-15b" if b <= 15 else "15-40b" if b <= 40 else "gt40b"


def load_retention() -> list[dict]:
    p = CURATED / "quant_retention.csv"
    if not p.exists():
        return []
    with p.open() as f:
        return [r for r in csv.DictReader(f) if r.get("retained_pct")]


def load_retention_refs() -> dict:
    """(model_id, quant_type) -> the quant the measured retention was computed against (BF16, F16 or
    a Q8_0 fallback when no unquantized GGUF fits the runner); from curated/quant_retention_measured.csv."""
    p = CURATED / "quant_retention_measured.csv"
    if not p.exists():
        return {}
    with p.open() as f:
        return {(r["model_id"], (r.get("quant_type") or "").upper()): (r.get("reference_quant") or "").upper()
                for r in csv.DictReader(f) if r.get("reference_quant")}


def find_retention(rows: list[dict], rec: dict) -> dict | None:
    """Most specific match on (quant_method, quant_type, size_bucket, area); blanks are wildcards.
    A row with model_id applies only to that model (same-model comparison, wins over bucket rows)."""
    best, best_spec = None, -1
    for r in rows:
        spec = 0
        ok = True
        if r.get("model_id"):
            if r["model_id"] != rec["model_id"]:
                continue
            spec += 10
        for col, val in (("quant_method", rec["quant_method"]), ("quant_type", rec.get("quant_type")),
                         ("size_bucket", size_bucket(rec["params_total"])), ("area", rec["area"])):
            if r.get(col):
                if str(r[col]).lower() != str(val or "").lower():
                    ok = False
                    break
                spec += 1
        if ok and spec > best_spec:
            best, best_spec = r, spec
    return best


def join_tasks_by_evidence(recs: list[dict], tax: dict, metric_owner: dict[str, set[str]]) -> None:
    """Add a model to other tasks it has a benchmark score for, and its compressed files with it."""
    added: dict[str, list[str]] = defaultdict(list)  # model_id -> tasks joined by evidence
    for r in recs:
        if r["is_base_checkpoint"]:
            continue
        for metric, sc in r["raw_scores"].items():
            # Any area: a canonical PUBLISHED/MEASURED score on another v1 task's primary metric makes the
            # original a member there too (an omni model on MMAU joins audio.understanding, a VLM on Video-MME
            # joins video.understanding). Text models join text tasks with any score; elsewhere self-reported
            # card values never do.
            counts = sc["_canonical"] and sc["evidence_level"] in ("PUBLISHED", "MEASURED") and not r["is_variant"]
            for sid in metric_owner.get(metric, ()):
                if sid == r["sub_area"] or tax[sid]["scope"] != "v1" or sid in r["secondary_sub_areas"]:
                    continue
                if counts or (r["area"] == "text" and tax[sid]["area"] == "text"):
                    r["secondary_sub_areas"].append(sid)
                    if not r["is_variant"]:
                        added[r["model_id"]].append(sid)
    for r in recs:
        if r["is_variant"]:
            for sid in added.get(r["model_id"], []):
                if sid not in FULL_CONTEXT_TASKS and sid != r["sub_area"] and sid not in r["secondary_sub_areas"]:
                    r["secondary_sub_areas"].append(sid)


def score_interval(value: float, ex: dict) -> dict:
    """{"ci95": [low, high], "n": items} of a score measured by the quality harness (08_quality_protocol.md), from the
    row's extra; {} when the row carries no usable interval, so a score never shows a made-up margin."""
    ci = ex.get("ci95")
    if not (isinstance(ci, (list, tuple)) and len(ci) == 2 and all(isinstance(x, (int, float)) for x in ci)):
        return {}
    lo, hi = float(ci[0]), float(ci[1])
    if not lo <= value <= hi:
        return {}
    return {"ci95": [lo, hi]} | ({"n": int(ex["n"])} if isinstance(ex.get("n"), int) else {})


def main() -> int:
    tax = sub_areas()
    srcs = {s["id"]: s for s in load_config("sources.yaml")["sources"]}
    canon = {}
    for s in srcs.values():
        for k, v in (s.get("canonical_settings") or {}).items():
            canon[(s["id"], k)] = v
    recs = json.loads((RAW / "records_base.json").read_text())
    bpath = RAW / "benchmarks_matched.parquet"
    bdf = none_nan(pd.read_parquet(bpath)) if bpath.exists() else pd.DataFrame()
    retention = load_retention()
    # build and ingest dates: an as_of equal to either is a stamp, not an evaluation date (R8)
    stamp_dates = {today()[:10]} | ({raw_ingest_date()} - {None})

    # ---- attach raw scores to original records (variants only if a row names them)
    # rows whose extra.record_id names a variant record (e.g. <model_id>::torch-int8-dynamic)
    # attach to that variant, so its own MEASURED score wins over a retention estimate
    variant_ids = {r["id"] for r in recs if r["is_variant"]}
    by_model: dict[str, dict[str, dict]] = defaultdict(dict)
    for _, b in bdf.iterrows():
        try:
            ex = json.loads(b.get("extra") or "{}")
        except (TypeError, ValueError):
            ex = {}
        rid = ex.get("record_id")
        # schema: MEASURED scores say who measured them; the quality harness writes it in extra
        mby = (ex.get("measured_by") or "project") if b["evidence_level"] == "MEASURED" else None
        # "<model_id>::original" (or any id that is not a variant) = the original-weights record
        key = rid if rid in variant_ids else b["model_id"]
        sc = {"metric": b["metric"], "value": float(b["value"]), "unit": b["unit"],
              "higher_is_better": bool(b["higher_is_better"]), "evidence_level": b["evidence_level"],
              # 2026-12.2 fix: an unknown evaluation date stays empty instead of taking the build date
              "measured_by": mby, "settings": b["settings"], "as_of": (b["as_of"] if b["as_of"] and str(b["as_of"])[:10] not in stamp_dates else None),  # 2026-12.2: never the build or ingest date
              "retrieved_at": today(),
              "_source": {"source_id": b["source"], "url": b["url"],
                          "title": srcs.get(b["source"], {}).get("name", b["source"]),
                          "redistributable": srcs.get(b["source"], {}).get("redistributable")},
              "_canonical": canonical_ok(b["settings"], canon.get((b["source"], b["metric"]))),
              "_source_model": b["source_model"], "_match": b["match_method"]}
        if b["evidence_level"] == "MEASURED":
            sc |= score_interval(sc["value"], ex)
        # 2026-12.2 fix: self-reported model-card values and IFEval runs without the chat template are kept
        # as raw values but never enter a normalized score or a reference
        if b["source"] == "hf_model_index" or (b["metric"] == "ifeval" and "chat template off" in (b["settings"] or "")):
            sc["_canonical"] = False
        # A score measured on a quantized file (extra.weights_quant) with no record of its own is kept as a raw
        # value of the model, but it is not the original weights' score: never a normalized score or a reference.
        if ex.get("weights_quant") and key not in variant_ids:
            sc["_canonical"] = False
        cur = by_model[key].get(b["metric"])
        better = (cur is None or (sc["_canonical"] and not cur["_canonical"])
                  or (sc["_canonical"] == cur["_canonical"]
                      and (sc["value"] > cur["value"]) == sc["higher_is_better"]))
        if better:
            by_model[key][b["metric"]] = sc

    metric_owner = defaultdict(set)
    for sid, sa in tax.items():
        for m in sa.get("primary_metrics") or []:
            metric_owner[m["id"]].add(sid)

    for r in recs:
        r["raw_scores"] = dict(by_model.get(r["id"], {})) if r["is_variant"] else dict(by_model.get(r["model_id"], {}))
    join_tasks_by_evidence(recs, tax, metric_owner)

    # ---- references
    prev_refs = {}
    prev = SITE_DATA / "atlas.json"
    if present(prev):
        try:
            for ref in json.loads(prev.read_text()).get("references", []):
                prev_refs[(ref["sub_area"], ref["metric"], ref["frontier"])] = ref["model_id"]
        except (json.JSONDecodeError, KeyError):
            pass

    def members(sid: str) -> list[dict]:
        return [r for r in recs if r["sub_area"] == sid or sid in r["secondary_sub_areas"]]

    references, refs = [], {}
    for sid, sa in tax.items():
        if sa["scope"] != "v1" or sa.get("proxy_of"):
            continue
        for m in sa.get("primary_metrics") or []:
            cands = []
            for r in members(sid):
                if r["is_variant"] or r["is_base_checkpoint"]:
                    continue
                if r["quant_method"] not in ("none",) and not r.get("native_low_bit"):
                    continue
                sc = r["raw_scores"].get(m["id"])
                if not sc or not sc["_canonical"] or sc["evidence_level"] not in ("PUBLISHED", "MEASURED"):
                    continue
                if r.get("disk_gb") is None:   # 2026-12.2 fix (R7): a reference needs a known weight file
                    continue
                cands.append((r, sc["value"]))
            for frontier in ("overall", "commercial", "edge"):
                # overall = open SOTA of any size (reference ceilings included); edge = best model
                # inside the edge bound, so the site can rank edge models against each other too.
                pool = [c for c in cands if frontier == "overall"
                        or (frontier == "commercial" and c[0]["license_tier"] in ("A", "B"))
                        or (frontier == "edge" and c[0].get("role") == "edge")]
                if not pool:
                    continue
                sign = 1 if m["higher_is_better"] else -1
                pool.sort(key=lambda c: (-sign * c[1], c[0]["release_date"] or "9999", c[0]["model_id"]))
                r0, v0 = pool[0]
                refs[(sid, m["id"], frontier)] = v0
                # measured_edge: every candidate is an edge model measured by us, so the reference
                # is "best measured edge model", not open SOTA; the site and paper must say so
                scope = ("measured_edge" if all(c[0].get("role") == "edge" and
                                                c[0]["raw_scores"][m["id"]]["evidence_level"] == "MEASURED"
                                                for c in pool) else "open_sota")
                references.append({"sub_area": sid, "metric": m["id"], "model_id": r0["model_id"],
                                   "reference_scope": scope,
                                   "value": v0,
                                   "as_of": r0["raw_scores"][m["id"]]["as_of"] or (r0.get("release_date") or "")[:10] or None,
                                   "as_of_basis": "score" if r0["raw_scores"][m["id"]]["as_of"] else "release_date",
                                   "previous_model_id": prev_refs.get((sid, m["id"], frontier)),
                                   "frontier": frontier, "_n_candidates": len(pool)})

    # ---- scores
    by_id = {r["id"]: r for r in recs}
    originals = {r["model_id"]: r for r in recs if not r["is_variant"]}
    ret_refs = load_retention_refs()
    rec_ids = {r["id"] for r in recs}
    report = defaultdict(lambda: {"members": 0, "scored": 0})

    def score_for(r: dict, sid: str) -> dict:
        sa = tax[sid]
        metrics = sa.get("primary_metrics") or []
        if r["is_base_checkpoint"] and sa["area"] == "text":
            return {"value": None, "value_commercial": None, "evidence_level": "PREDICTED",
                    "coverage": 0.0, "method": f"{METHOD}:not_scored_base_checkpoint", "components": {}}
        if not metrics:
            return {"value": None, "value_commercial": None, "evidence_level": "PREDICTED",
                    "coverage": 0.0, "method": f"{METHOD}:no_benchmark", "components": {}}
        total_w = sum(m.get("weight", 1.0) for m in metrics)
        comp, comp_c, w_av, w_av_c, levels = {}, {}, 0.0, 0.0, []
        sum_s = sum_c = 0.0
        src_rec = r
        retained = None
        if r["is_variant"]:
            own = any(k in r["raw_scores"] for k in (m["id"] for m in metrics))
            if not own:
                src_rec = originals.get(r["model_id"])
                retained = find_retention(retention, r)
                if not src_rec or not retained:
                    return {"value": None, "value_commercial": None, "evidence_level": "PREDICTED",
                            "coverage": 0.0, "method": f"{METHOD}:no_retention_data", "components": {}}
        for m in metrics:
            sc = src_rec["raw_scores"].get(m["id"])
            ref = refs.get((sid, m["id"], "overall"))
            if not sc or not sc["_canonical"] or ref is None:
                continue
            factor = float(retained["retained_pct"]) / 100.0 if retained else 1.0
            w = m.get("weight", 1.0)
            s = per_metric(sc["value"], ref, m["kind"], m["higher_is_better"]) * factor
            comp[m["id"]] = round(min(100.0, s), 2)
            sum_s += w * comp[m["id"]]
            w_av += w
            levels.append(sc["evidence_level"])
            if retained:
                levels.append("PREDICTED" if sid in LOSS_FROM_OTHER_TASK else retained.get("evidence_level") or "PREDICTED")
            ref_c = refs.get((sid, m["id"], "commercial"))
            if ref_c is not None:
                sc_c = per_metric(sc["value"], ref_c, m["kind"], m["higher_is_better"]) * factor
                comp_c[m["id"]] = min(100.0, sc_c)
                sum_c += w * comp_c[m["id"]]
                w_av_c += w
        cov = w_av / total_w if total_w else 0.0
        cov_c = w_av_c / total_w if total_w else 0.0
        val = round(sum_s / w_av, 2) if w_av and cov >= MIN_COVERAGE - 1e-9 else None
        val_c = round(sum_c / w_av_c, 2) if w_av_c and cov_c >= MIN_COVERAGE - 1e-9 else None
        return {"value": val, "value_commercial": val_c, "evidence_level": weakest(levels),
                "coverage": round(cov, 3), "method": METHOD + ("+retention" if retained else ""),
                "components": comp, "_retention": retained}

    for r in recs:
        r["norm_score"] = {}
        r["quality_retained_pct"] = None
        for sid in [r["sub_area"]] + r["secondary_sub_areas"]:
            sa = tax[sid]
            if sa.get("proxy_of"):
                continue
            ns = score_for(r, sid)
            ret = ns.pop("_retention", None)
            if ret and r["quality_retained_pct"] is None:
                orig = originals.get(r["model_id"])
                vs = orig["id"] if orig else r["model_id"]
                ref_q = ret_refs.get((r["model_id"], str(r.get("quant_type") or "").upper()), "")
                if ref_q and ref_q not in ("BF16", "F16", "F32"):  # e.g. 7-9B ladders measured against Q8_0
                    vs = f"{r['model_id']}::gguf-{ref_q.lower()}"
                    vs = vs if vs in rec_ids else f"{r['model_id']}::{ref_q.lower()}"
                r["quality_retained_pct"] = {
                    "value": float(ret["retained_pct"]), "evidence_level": ret.get("evidence_level") or "PREDICTED",
                    "vs": vs, "reference_quant": ref_q or None, "metric": ret.get("metric") or None,
                    "_source": {"source_id": "quant_retention", "url": ret.get("source_url") or
                                "https://github.com/pikulsomesh/open-weight-model-atlas/blob/main/curated/quant_retention.csv",
                                "title": "Curated quantization retention table", "redistributable": True}}
            r["norm_score"][sid] = ns
            report[sid]["members"] += 1
            report[sid]["scored"] += ns["value"] is not None
        for sid in [r["sub_area"]] + r["secondary_sub_areas"]:
            px = tax[sid].get("proxy_of")
            if px:
                base = r["norm_score"].get(px)
                if base is None:
                    base = score_for(r, px)
                    base.pop("_retention", None)
                r["norm_score"][sid] = {**base, "proxy_of": px}
                report[sid]["members"] += 1
                report[sid]["scored"] += base["value"] is not None

    write_json(RAW / "records_scored.json", recs)
    write_json(RAW / "references.json", references)
    changes = [f"{x['sub_area']}/{x['metric']}/{x['frontier']}: {x['previous_model_id']} -> {x['model_id']}"
               for x in references if x["previous_model_id"] and x["previous_model_id"] != x["model_id"]]
    write_json(RAW / "normalize_report.json", {"per_sub_area": report, "reference_changes": changes})
    _ = by_id, math
    log(f"normalize: {len(references)} references; scored per sub-area: "
        + ", ".join(f"{k} {v['scored']}/{v['members']}" for k, v in sorted(report.items())))
    if changes:
        log("normalize: reference changes (review before merge): " + "; ".join(changes))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
