"""Coverage audit: every v1 sub-area in config/taxonomy.yaml against the catalog, by evidence level.

For each sub-area it counts edge models (role=edge, primary sub-area) at four evidence levels,
each counted separately and never summed:

  cataloged          in site/data/atlas.json
  published_scored   any record of the model carries a PUBLISHED raw score
  measured_speed     a MEASURED speed in atlas.json, or an `ok` speed row in bench/results/*.csv
  measured_quality   a MEASURED raw score in atlas.json, an `ok` quality row in bench/results
                     (wer_pct, ndcg10), a row in data/measured/quality/*.csv, or a measured
                     retention row (curated/quant_retention_measured.csv)

Measured rows are read straight from the result files as well as from atlas.json, so the audit is
current even when the last data build predates the newest results.

It then lists the gaps and writes the fix queues:

  docs/reports/coverage_audit.md     per-sub-area table + gap summary by reason
  docs/reports/coverage_audit.json   the same numbers, machine readable
  bench/queue/speed_gaps.csv         every edge model with no measured speed, why, and its runner task
  bench/queue/speed_gaps.txt         the runnable subset, one model id per line (read by
                                     bench/catalog_matrix.py when a push says "[bench ... queue=1]")
  docs/reports/quality_gaps.csv      top models per sub-area (by downloads and by score) with no
                                     measured quality, and whether a quality harness exists for them

Run after `make build` (no network needed):  python3 tools/coverage_audit.py
"""
from __future__ import annotations

import argparse
import csv
import glob
import json
import re
import sys
from collections import Counter, defaultdict
from datetime import date
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "bench"))
from catalog_matrix import pick_gguf, route  # noqa: E402

SPEED_METRICS = {"tok_s", "texts_s", "images_s", "s_per_image", "s_per_video", "s_per_step", "rtf", "rtfx", "pairs_s", "s", "ms"}
QUALITY_METRICS = {"wer_pct", "ndcg10"}
TOP_N = 10

# Where a measured-quality number can come from today, per sub-area (prefix match, first wins).
QUALITY_HARNESS = [
    ("text.", "retention/ (arc_challenge, hellaswag accuracy via llama.cpp)"),
    ("retrieval.embeddings", "bench embed nDCG@10"),
    ("retrieval.reranking", "quality/ rerank nDCG@10"),
    ("speech.asr", "quality/ LibriSpeech WER"),
    ("speech.tts", "quality/ TTS WER + UTMOS"),
    ("vision.segmentation", "quality/ ADE20K mIoU, COCO box-prompted mIoU"),
    ("imagegen.t2i", "quality/ CLIPScore (Parti)"),
    ("speech.voice_cloning", "quality/ cross-sentence clone WER + speaker similarity"),
    ("audio.music_gen", "quality/ CLAP score (MusicCaps captions)"),
    ("imagegen.editing", "quality/ DINO similarity to MagicBrush targets"),
]

# Tasks other threads already own (coordinator, 2026-12-04): their gaps are listed but not queued here.
OWNED_ELSEWHERE = {"asr": "ASR speed re-runs (speed thread)", "tts": "TTS fixes (quality thread)"}


def harness_for(sub_area: str) -> str:
    for prefix, h in QUALITY_HARNESS:
        if sub_area.startswith(prefix):
            return h
    return ""


def failure_reason(note: str) -> str:
    n = (note or "").lower()
    if "gated" in n or "403" in n or "401" in n:
        return "gated repo"
    if "out of memory" in n or "oom" in n or "killed" in n or "cannot allocate" in n:
        return "out of memory"
    if "timeout" in n or "timed out" in n or "time limit" in n:
        return "timeout"
    if "doesn't match model" in n or "must be divisible by window" in n or "size of tensor a (197)" in n:
        return "input size mismatch (fixed: timm pretrained_cfg.input_size)"
    if "no space" in n:
        return "disk full"
    if "does not recognize" in n or "not supported" in n or "unknown model architecture" in n \
            or "unrecognized" in n or "trust_remote_code" in n or "keyerror" in n:
        return "architecture not supported by runner"
    if "modulenotfound" in n or "no module named" in n or "importerror" in n:
        return "missing dependency"
    if "404" in n or "entry not found" in n or "not found" in n:
        return "file not found"
    return "other failure"


def load_bench_rows():
    """Per model: set of tasks with an ok speed row, ok quality metrics, and failure notes."""
    speed_ok, qual_ok, fails, tried = defaultdict(set), defaultdict(set), defaultdict(list), set()
    skipped = defaultdict(list)
    files = sorted(glob.glob(str(ROOT / "bench/results/*.csv")) + glob.glob(str(ROOT / "bench/results/community/*.csv")))
    for f in files:
        if f.endswith(("calibration.csv", "TEMPLATE.csv")):
            continue
        with open(f, newline="") as fh:
            for r in csv.DictReader(fh):
                mid = (r.get("model_id") or "").strip()
                if not mid or r.get("evidence_level", "MEASURED") != "MEASURED":
                    continue
                tried.add(mid)
                st, met = r.get("status"), r.get("metric") or ""
                if st == "ok" and met in SPEED_METRICS:
                    speed_ok[mid].add(r.get("task"))
                elif st == "ok" and met in QUALITY_METRICS:
                    qual_ok[mid].add(met)
                elif st == "failed":
                    fails[mid].append(r.get("notes") or "")
                elif st == "skipped":
                    skipped[mid].append(r.get("notes") or "")
    return speed_ok, qual_ok, fails, tried, skipped


def load_quality_rows():
    out = defaultdict(set)
    for f in glob.glob(str(ROOT / "data/measured/quality/*.csv")):
        with open(f, newline="") as fh:
            for r in csv.DictReader(fh):
                if r.get("evidence_level") != "MEASURED":
                    continue
                try:
                    rid = json.loads(r.get("extra") or "{}").get("record_id", "")
                except json.JSONDecodeError:
                    rid = ""
                for mid in {rid.split("::")[0], r.get("match_hint"), r.get("source_model")} - {"", None}:
                    out[mid].add(r["metric"])
    p = ROOT / "curated/quant_retention_measured.csv"
    if p.exists():
        with open(p, newline="") as fh:
            for r in csv.DictReader(fh):
                if r.get("evidence_level") == "MEASURED":
                    out[r["model_id"]].add(f"{r['task']}_acc")
    return out


def v1_sub_areas(tax: dict) -> list[tuple[str, str]]:
    out = []
    for a in tax["areas"]:
        for s in a.get("sub_areas", []):
            if s.get("scope") == "v1":
                out.append((s["id"], s.get("name", s["id"])))
    return out


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--atlas", default=str(ROOT / "site/data/atlas.json"))
    ap.add_argument("--catalog", default=str(ROOT / "bench/catalog.json"))
    ap.add_argument("--out-dir", default=str(ROOT / "docs/reports"))
    ap.add_argument("--queue-dir", default=str(ROOT / "bench/queue"))
    a = ap.parse_args()

    tax = yaml.safe_load(open(ROOT / "config/taxonomy.yaml"))
    atlas = json.load(open(a.atlas))
    cat_raw = json.load(open(a.catalog))
    catalog = {m["model_id"]: m for m in (cat_raw["models"] if isinstance(cat_raw, dict) else cat_raw)}

    speed_ok, bench_q, fails, tried, skipped = load_bench_rows()
    qual_rows = load_quality_rows()

    # one entry per edge model (primary sub-area), evidence flags OR-ed over its records
    models: dict[str, dict] = {}
    secondary = Counter()
    for r in atlas["records"]:
        if r["role"] != "edge":
            continue
        m = models.setdefault(r["model_id"], {"model_id": r["model_id"], "sub_area": r["sub_area"],
                                              "params": r.get("params_total") or 0, "size_band": r.get("size_band"),
                                              "license_tier": r.get("license_tier"), "pub": False, "speed": False,
                                              "qual": False, "best_norm": None, "base": False})
        if r["id"].split("::")[0] == r["model_id"] and "base (pretrained) checkpoint" in (r.get("notes") or "").lower():
            m["base"] = True
        for s in r.get("secondary_sub_areas") or []:
            secondary[(s, r["model_id"])] += 1
        for v in (r.get("raw_scores") or {}).values():
            if v.get("evidence_level") == "PUBLISHED":
                m["pub"] = True
            elif v.get("evidence_level") == "MEASURED":
                m["qual"] = True
        for v in (r.get("speed") or {}).values():
            if v and v.get("evidence_level") == "MEASURED":
                m["speed"] = True
        for n in (r.get("norm_score") or {}).values():
            if n.get("value") is not None and (m["best_norm"] is None or n["value"] > m["best_norm"]):
                m["best_norm"] = n["value"]
    for mid, m in models.items():
        m["speed"] = m["speed"] or bool(speed_ok.get(mid))
        m["qual"] = m["qual"] or bool(bench_q.get(mid)) or bool(qual_rows.get(mid))
        c = catalog.get(mid)
        m["downloads"] = (c or {}).get("hf_downloads") or 0
        m["in_catalog"] = c is not None

    subs = v1_sub_areas(tax)
    by_sa = defaultdict(list)
    for m in models.values():
        by_sa[m["sub_area"]].append(m)
    sec_by_sa = Counter(s for (s, _mid) in secondary)

    # ---- speed gaps (every edge model without measured speed) with a reason
    speed_gaps = []
    for m in sorted(models.values(), key=lambda x: (x["sub_area"], -x["downloads"])):
        if m["speed"]:
            continue
        task, backend = route(m["sub_area"])
        c = catalog.get(m["model_id"])
        if not c:
            reason = "base checkpoint (not benchmarked)" if m["base"] else "not in bench catalog"
        elif not task:
            reason = "no runner for this sub-area"
        elif backend == "gguf" and not pick_gguf(c.get("variants", [])):
            reason = "no GGUF build"
        elif m["model_id"] in fails:
            reason = "failed: " + Counter(failure_reason(n) for n in fails[m["model_id"]]).most_common(1)[0][0]
        elif any("budget" in n or "limit" in n or "exceed" in n for n in skipped.get(m["model_id"], [])):
            reason = "skipped: too large for the runner (FP32 or file size)"
        elif m["model_id"] in tried:
            reason = "tried, no speed row"
        else:
            reason = "not run yet"
        owner = OWNED_ELSEWHERE.get(task or "", "")
        # only models a plain re-run can close; failures wait for the harness fix named in the report
        queue = (reason in ("not run yet", "tried, no speed row", "failed: timeout", "failed: disk full")
                 or reason.startswith("failed: input size mismatch")) and not owner
        note = (fails.get(m["model_id"]) or [""])[-1][:160].replace("\n", " ")
        speed_gaps.append({"model_id": m["model_id"], "sub_area": m["sub_area"], "task": task or "",
                           "params_b": round(m["params"] / 1e9, 3), "hf_downloads": m["downloads"],
                           "reason": reason, "owned_by": owner, "queued": int(queue), "last_error": note})

    # ---- quality gaps: top-N by downloads and top-N by normalized score, no measured quality
    quality_gaps = []
    for sa, _ in subs:
        ms = by_sa.get(sa, [])
        top_dl = sorted(ms, key=lambda x: -x["downloads"])[:TOP_N]
        top_sc = sorted([x for x in ms if x["best_norm"] is not None], key=lambda x: -x["best_norm"])[:TOP_N]
        seen = set()
        for why, group in (("downloads", top_dl), ("score", top_sc)):
            for rank, m in enumerate(group, 1):
                if m["qual"] or m["model_id"] in seen:
                    continue
                seen.add(m["model_id"])
                quality_gaps.append({"sub_area": sa, "model_id": m["model_id"], "top_by": why, "rank": rank,
                                     "params_b": round(m["params"] / 1e9, 3), "has_published": int(m["pub"]),
                                     "harness": harness_for(sa) or "none yet"})

    # ---- per-sub-area summary
    rows = []
    for sa, name in subs:
        ms = by_sa.get(sa, [])
        top = sorted(ms, key=lambda x: -x["downloads"])[:TOP_N]
        n_q_gaps = sum(1 for g in quality_gaps if g["sub_area"] == sa)
        rows.append({"sub_area": sa, "name": name, "cataloged": len(ms), "secondary_listings": sec_by_sa.get(sa, 0),
                     "in_bench_catalog": sum(m["in_catalog"] for m in ms),
                     "published_scored": sum(m["pub"] for m in ms),
                     "measured_speed": sum(m["speed"] for m in ms),
                     "measured_quality": sum(m["qual"] for m in ms),
                     "top10_measured_quality": sum(m["qual"] for m in top),
                     "speed_gaps": sum(1 for g in speed_gaps if g["sub_area"] == sa),
                     "speed_gaps_queued": sum(g["queued"] for g in speed_gaps if g["sub_area"] == sa),
                     "quality_gaps_top": n_q_gaps, "quality_harness": harness_for(sa) or "none yet"})

    tot = {k: sum(r[k] for r in rows) for k in ("cataloged", "published_scored", "measured_speed", "measured_quality",
                                                 "speed_gaps", "speed_gaps_queued", "quality_gaps_top")}
    reasons = Counter(g["reason"] for g in speed_gaps)

    out, qd = Path(a.out_dir), Path(a.queue_dir)
    out.mkdir(parents=True, exist_ok=True)
    qd.mkdir(parents=True, exist_ok=True)
    gen = atlas.get("generated_at", "")
    (out / "coverage_audit.json").write_text(json.dumps(
        {"audited": date.today().isoformat(), "atlas_generated_at": gen, "totals": tot,
         "speed_gap_reasons": dict(reasons.most_common()), "sub_areas": rows}, indent=1) + "\n")

    def write_csv(path: Path, items: list[dict]):
        with open(path, "w", newline="") as fh:
            if not items:
                return
            w = csv.DictWriter(fh, fieldnames=list(items[0]))
            w.writeheader()
            w.writerows(items)

    write_csv(qd / "speed_gaps.csv", speed_gaps)
    (qd / "speed_gaps.txt").write_text("".join(g["model_id"] + "\n" for g in speed_gaps if g["queued"]))
    write_csv(out / "quality_gaps.csv", quality_gaps)

    L = [f"# Coverage audit ({date.today().isoformat()})", "",
         f"Generated by `tools/coverage_audit.py` from `site/data/atlas.json` (built {gen}), `bench/catalog.json`, "
         "`bench/results/`, `data/measured/quality/` and `curated/quant_retention_measured.csv`. "
         "Counts are distinct edge models by primary sub-area. Each evidence level is counted on its own; "
         "the columns are never summed.", "",
         f"- Edge models cataloged: **{tot['cataloged']}**",
         f"- With a PUBLISHED score: **{tot['published_scored']}**",
         f"- With MEASURED speed: **{tot['measured_speed']}** ({tot['measured_speed'] / max(1, tot['cataloged']):.0%})",
         f"- With MEASURED quality: **{tot['measured_quality']}**",
         f"- Speed gaps: {tot['speed_gaps']} edge models without measured speed; {tot['speed_gaps_queued']} queued "
         "for the next bench batches (`bench/queue/speed_gaps.txt`)",
         f"- Quality gaps: {tot['quality_gaps_top']} top-{TOP_N} models (by downloads or by score) without measured "
         "quality (`docs/reports/quality_gaps.csv`)", "",
         "## By sub-area", "",
         "| Sub-area | Cataloged | Published score | Measured speed | Measured quality | Top-10 with measured quality | Speed gaps (queued) | Quality harness |",
         "|---|---:|---:|---:|---:|---:|---:|---|"]
    for r in rows:
        sec = f" (+{r['secondary_listings']} secondary)" if r["secondary_listings"] and not r["cataloged"] else ""
        L.append(f"| {r['sub_area']} | {r['cataloged']}{sec} | {r['published_scored']} | {r['measured_speed']} | "
                 f"{r['measured_quality']} | {r['top10_measured_quality']}/{min(TOP_N, r['cataloged'])} | "
                 f"{r['speed_gaps']} ({r['speed_gaps_queued']}) | {r['quality_harness']} |")
    L += ["", "Sub-areas with 0 cataloged edge models are scored through other sub-areas' models "
          "(secondary listings) or have no edge-sized open model in the catalog yet.", "",
          "## Why edge models lack measured speed", "", "| Reason | Models |", "|---|---:|"]
    for k, v in reasons.most_common():
        L.append(f"| {k} | {v} |")
    L += ["", "Queued = not run yet, a run that timed out, or a failure the harness now fixes (timm input sizes). Every other reason needs a change first: a harness fix "
          "for failures (the error is in `last_error`), a quantized or BF16 path for models too large in FP32, "
          "a GGUF build or a transformers path for models without one, a runner for sub-areas with none, and "
          "access for gated repos. Base checkpoints are listed, not benchmarked. ASR and TTS gaps are listed "
          "but left to the threads that own those re-runs.", "",
          "## Fix queue", "",
          "1. Speed: push `[bench tasks=catalog runners=linux-x64 breadth=1 batch=8 queue=1]` to run every model "
          "in `bench/queue/speed_gaps.txt` (batch it with `areas=` to share the runner pool).",
          "2. Quality: models in `docs/reports/quality_gaps.csv` whose harness exists go to `quality/models.yaml` "
          "or the retention list; sub-areas marked \"none yet\" need a quality harness before they can be measured.",
          "3. Re-run this audit after each data build to refresh the numbers."]
    (out / "coverage_audit.md").write_text("\n".join(L) + "\n")
    print(json.dumps(tot), file=sys.stderr)
    print(json.dumps(dict(reasons.most_common())), file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
