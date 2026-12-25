"""Measured and predicted speeds per compute tier.

calibrate() summarizes how well "bandwidth x efficiency / file size" describes our llama.cpp runs (paper figure input).
Predictions for the site come from pipeline/speed_model.py: they carry a low-high range, count only the weights a
mixture-of-experts model reads per token, and use published speeds for devices we have not measured.

Every output of `estimate()` is PREDICTED evidence; where the data cannot support a prediction there is none.

`python -m pipeline.estimate_speed` (no subcommand, as `make build` runs it) calibrates
and, if raw/records_base.json exists, writes raw/speed.json = {record_id: {tier_id: entry}}:
MEASURED entries from bench CSVs (matched by model_id + quant slug), PREDICTED entries for
the remaining tiers where compute_fit is not "no".

CLI:
    python -m pipeline.estimate_speed calibrate [results_glob ...]
    python -m pipeline.estimate_speed speed-json
    python -m pipeline.estimate_speed estimate --size-gb 4.7 --tier cpu_4c_16g [--quant Q4_K_M] [--active-share 1]
"""
from __future__ import annotations

import argparse
import csv
import functools
import glob
import json
import statistics
import sys
from collections import defaultdict
from pathlib import Path

import yaml

from . import speed_model

ROOT = Path(__file__).resolve().parent.parent
TIERS = ROOT / "config" / "compute_tiers.yaml"
CALIB_DIR = ROOT / "bench" / "calibration"
CALIB_JSON = CALIB_DIR / "backend_efficiency.json"
DEFAULT_GLOBS = ["bench/results/*.csv"]


def half_precision_rows() -> set[tuple[str, str]]:
    """(run_id, model_id) of PyTorch rows labelled FP32 that ran in the checkpoint's FP16/BF16 (06_speed_protocol.md,
    2026-12-22 change). They are not FP32 speeds, so load_rows drops them. The list is added with the re-runs."""
    f = ROOT / "bench" / "half_precision_runs.csv"
    return {(r["run_id"], r["model_id"]) for r in csv.DictReader(open(f))} if f.exists() else set()


def half_precision_rows() -> set[tuple[str, str]]:
    """(run_id, model_id) of PyTorch rows labelled FP32 that ran in the checkpoint's FP16/BF16 (06_speed_protocol.md,
    2026-12-22 change). They are not FP32 speeds, so load_rows drops them. The list is added with the re-runs."""
    f = ROOT / "bench" / "half_precision_runs.csv"
    return {(r["run_id"], r["model_id"]) for r in csv.DictReader(open(f))} if f.exists() else set()


def load_rows(globs: list[str]) -> list[dict]:
    rows, half = [], half_precision_rows()
    for g in globs:
        for f in sorted(glob.glob(str(ROOT / g))):
            if Path(f).name.upper().startswith(("TEMPLATE", "CALIBRATION")):
                continue
            for r in csv.DictReader(open(f)):
                r["_file"] = Path(f).name
                if (r.get("backend") or "").startswith("pytorch_cpu"):
                    if r.get("quant") == "AS-STORED":   # diagnosis variant of hf_bench.py
                        continue
                    if r.get("quant") == "FP32" and (r.get("run_id"), r["model_id"]) in half:
                        continue
                rows.append(r)
    return rows


def calibration_points(rows: list[dict]) -> list[dict]:
    pts = []
    for r in rows:
        try:
            if (r["task"] != "llm" or r["status"] != "ok" or r["test"] != "tg128"
                    or not r["mem_bw_gbps"] or not r["file_size_bytes"]):
                continue
            tok_s, size, bw = float(r["value_mean"]), float(r["file_size_bytes"]), float(r["mem_bw_gbps"])
        except (KeyError, ValueError):
            continue
        pts.append({"record_id": f"{r['model_id']}::{quant_slug(r)}", "tier_id": r.get("tier_id", ""),
                    "tok_s_sd": r.get("value_std", ""), "n_runs": r.get("n_repeats", ""),
                    "backend": r["backend"], "machine_id": r["machine_id"], "model_id": r["model_id"],
                    "quant": r["quant"], "size_gb": size / 1e9, "bw_gbps": bw, "tok_s": tok_s,
                    "eff": tok_s * size / (bw * 1e9)})
    return pts


def calibrate(globs: list[str]) -> dict:
    pts = calibration_points(load_rows(globs))
    by_backend: dict[str, list[dict]] = defaultdict(list)
    for p in pts:
        by_backend[p["backend"]].append(p)
    out = {"method": "median of tok_s*file_bytes/(triad_bw) per (machine, quant family); "
                     "leave-one-model-out errors", "backends": {}}
    loo_rows = []
    for be, ps in sorted(by_backend.items()):
        effs = [p["eff"] for p in ps]
        med = statistics.median(effs)
        global_errs, errs = [], []
        for p in ps:  # leave-one-model-out: refit without any variant of this model
            others = [x["eff"] for x in ps if x["model_id"] != p["model_id"]]
            if others:
                g = statistics.median(others)
                global_errs.append(abs(p["bw_gbps"] * g / p["size_gb"] - p["tok_s"]) / p["tok_s"])
            # The headline fit is per machine and quant family: 16-bit weights are compute-bound on
            # CPUs without native BF16, and IQ1/IQ2/ternary dequantisation is not bandwidth-bound.
            others = [x["eff"] for x in ps if x["model_id"] != p["model_id"]
                      and x["machine_id"] == p["machine_id"] and quant_family(x["quant"]) == quant_family(p["quant"])]
            if not others:
                continue
            eta = statistics.median(others)
            pred = p["bw_gbps"] * 1e9 * eta / (p["size_gb"] * 1e9)
            errs.append(abs(pred - p["tok_s"]) / p["tok_s"])
            loo_rows.append({**p, "eta_lomo": round(eta, 4), "pred_tok_s_lomo": round(pred, 3),
                             "abs_pct_err": round(100 * errs[-1], 1)})
        q = statistics.quantiles(effs, n=4) if len(effs) >= 4 else [min(effs), med, max(effs)]
        per_machine, per_family = defaultdict(list), defaultdict(list)
        for p in ps:
            per_machine[p["machine_id"]].append(p)
            per_family[quant_family(p["quant"])].append(p["eff"])
        out["backends"][be] = {
            "efficiency": round(med, 3), "iqr": [round(q[0], 3), round(q[-1], 3)], "n_points": len(ps),
            "lomo_mape_pct": round(100 * statistics.fmean(errs), 1) if errs else None,
            "lomo_median_ape_pct": round(100 * statistics.median(errs), 1) if errs else None,
            "lomo_mape_pct_single_eta": round(100 * statistics.fmean(global_errs), 1) if global_errs else None,
            "by_quant_family": {f: {"efficiency": round(statistics.median(v), 3), "n_points": len(v)}
                                for f, v in sorted(per_family.items())},
            "by_machine": {m: {"efficiency": round(statistics.median([x["eff"] for x in v]), 3),
                               "triad_bw_gbps": round(statistics.median([x["bw_gbps"] for x in v]), 1),
                               "n_points": len(v)} for m, v in sorted(per_machine.items())},
            "evidence_level": "PREDICTED (fitted on MEASURED rows)",
        }
    CALIB_DIR.mkdir(parents=True, exist_ok=True)
    CALIB_JSON.write_text(json.dumps(out, indent=2) + "\n")
    if loo_rows:
        with open(CALIB_DIR / "calibration_points.csv", "w", newline="") as fh:
            w = csv.DictWriter(fh, fieldnames=list(loo_rows[0].keys()))
            w.writeheader()
            w.writerows(loo_rows)
        # Paper figure input (paper/figures.py): one row per variant x tier x machine.
        with open(ROOT / "bench" / "results" / "calibration.csv", "w", newline="") as fh:
            w = csv.writer(fh)
            w.writerow(["record_id", "compute_tier", "machine_id", "backend", "measured", "measured_sd",
                        "n_runs", "estimated", "bandwidth_gbps", "weights_gb", "eta"])
            for r in loo_rows:
                w.writerow([r["record_id"], r["tier_id"], r["machine_id"], r["backend"], round(r["tok_s"], 3),
                            r["tok_s_sd"], r["n_runs"], r["pred_tok_s_lomo"], r["bw_gbps"],
                            round(r["size_gb"], 3), r["eta_lomo"]])
    return out


def quant_family(quant: str) -> str:
    q = (quant or "").upper()
    if q in ("BF16", "F16", "F32"):
        return "16bit"
    if q.startswith(("IQ1", "IQ2", "TQ", "I2_S")):
        return "low_bit"
    return "k_quant"


@functools.lru_cache(maxsize=8)
def _parsed(path: Path, mtime_ns: int) -> dict:
    return yaml.safe_load(path.read_text()) if path.suffix == ".yaml" else json.loads(path.read_text())


def load_cached(path: Path) -> dict:
    """Parsed YAML/JSON file, parsed again only when the file changes. estimate() runs once per
    record and tier; parsing the tiers file every time took 94 of the 98 build minutes on 2026-12-21.
    Callers must not modify the result."""
    return _parsed(path, path.stat().st_mtime_ns)


def moe_models() -> set[str]:
    """Models that read only part of their weights per token (mixture of experts), or whose active share is unknown.
    Whole-file efficiencies do not describe them, so the fit leaves them out."""
    f = RECORDS if RECORDS.exists() else ROOT / "site" / "data" / "atlas.json"
    if not f.exists():
        return set()
    recs = json.loads(f.read_text())
    return {r["model_id"] for r in (recs if isinstance(recs, list) else recs["records"]) if record_share(r) != 1.0}


def record_share(rec: dict) -> float | None:
    return speed_model.active_share(rec.get("params_total"), rec.get("params_active"),
                                    (rec.get("kv") or {}).get("n_experts"), rec["model_id"])


def estimate(size_gb: float, tier_id: str, quant: str = "", share: float | None = 1.0) -> dict | None:
    """PREDICTED gen tok/s, with a low-high range, for a file of `size_gb` GB on `tier_id`; `share` is the part of the
    weights read per token (below 1 for mixture-of-experts models, None = unknown). None if the data cannot support a
    prediction. Method and held-out errors: pipeline/speed_model.py, docs/project-knowledge/04_compute_tiers.md."""
    tier = next((t for t in load_cached(TIERS)["tiers"] if t["id"] == tier_id), None)
    if tier is None:
        raise KeyError(tier_id)
    if not speed_model.MODEL_JSON.exists():
        return None
    p = speed_model.predict(load_cached(speed_model.MODEL_JSON), tier, size_gb, quant, share)
    if p is None:
        return None
    return {**p, "metric": "gen_tok_s", "evidence_level": "PREDICTED",
            "backend": {"cpu": "llama.cpp (CPU)", "sbc": "llama.cpp (CPU)", "mobile": "llama.cpp (CPU)",
                        "apple": "llama.cpp (Metal)", "gpu": "llama.cpp (CUDA)"}.get(tier["class"], "GPU runtime"),
            "context_tokens": 0}


# Preferred machine per tier when several measured it (headline value).
PREFERRED_MACHINE = {"cpu_4c_16g": "gh_ubuntu_x64_4c", "apple_16g": "maintainer_mac_mini_m2_16g"}
RECORDS = ROOT / "raw" / "records_base.json"
SPEED_JSON = ROOT / "raw" / "speed.json"
HEADLINE = {"llm": ("tg128", "gen_tok_s"), "embed": ("pp512|b32_128tok", None), "rerank": ("pp512|b32_pairs_256tok", None),
            "vlm": ("tg128", "gen_tok_s"), "asr": ("rtfx_600s_en", "rtfx"), "tts": (None, "rtf"),
            "vision": (None, "images_s"), "image": ("512x512_1step|512x512_4step", "s_per_image"),
            "video": ("256x256x17f_4step", "s_per_video")}


def quant_slug(row: dict) -> str:
    """Record-id suffix for a bench row (agreed with the data pipeline):
    GGUF quants -> gguf-<quant>; ternary -> ternary-<type>; PyTorch FP32/BF16 -> the model's base
    record (resolved later, marker "__base__": original safetensors weights, else pytorch_bin); torch dynamic INT8 -> torch-int8-dynamic."""
    q = row["quant"].lower()
    if row.get("backend", "").startswith("pytorch_cpu"):
        return "torch-int8-dynamic" if q == "int8-dynamic" else "__base__"
    if q.startswith(("tq", "i2_s")):
        return f"ternary-{q}"
    return f"gguf-{q}"


def measured_entries(rows: list[dict]) -> dict:
    """{record_id: {tier_id: entry}} from MEASURED rows on machines that map to a tier."""
    out: dict = defaultdict(dict)
    f = ROOT / "bench" / "unlogged_precision_models.csv"
    unlogged = {(r["model_id"], r["task"]) for r in csv.DictReader(open(f))} if f.exists() else set()
    for r in rows:
        if r.get("status") != "ok" or not r.get("tier_id"):
            continue
        if r["task"] not in HEADLINE or r.get("metric") in ("wer_pct", "ndcg10", "ms", "s_per_step"):
            continue
        test, metric = HEADLINE[r["task"]]
        if test and r["test"] not in test.split("|"):
            continue
        metric = metric or {"tok_s": "pp_tok_s"}.get(r["metric"], r["metric"])
        rid = f"{r['model_id']}::{quant_slug(r)}"
        tier = r["tier_id"]
        prev = out[rid].get(tier)
        pref = PREFERRED_MACHINE.get(tier)
        # a later run that logged FP32 replaces one whose loaded precision nobody recorded
        relogged = prev and prev.get("basis") == "precision_not_logged" and "loaded dtype" in (r.get("notes") or "") \
            and r["machine_id"] == prev["machine_id"]
        if prev and not relogged and (prev["machine_id"] == pref or (r["machine_id"] != pref and prev["backend"] != "llama_cpp_cpu")):
            continue
        basis = {}
        if r["backend"].startswith("pytorch_cpu") and r["quant"] == "FP32" and "loaded dtype" not in (r.get("notes") or "") \
                and (r["model_id"], r["task"]) in unlogged:
            basis = {"basis": "precision_not_logged"}
        out[rid][tier] = {
            **basis,
            "value": float(r["value_mean"]), "metric": metric, "evidence_level": "MEASURED",
            "measured_by": r["measured_by"], "machine_id": r["machine_id"], "backend": r["backend"],
            "context_tokens": int(r["context_depth"] or 0),
            "hardware": f"{r['cpu_model']}, {r['cores_logical']} threads, {r['ram_gb']} GB"
                        + (f", {r['accelerator']}" if r.get("accelerator") not in ("", "none") else ""),
            "std": float(r["value_std"] or 0), "n_repeats": int(r["n_repeats"] or 0),
            "_source": {"kind": "bench_run", "title": f"bench-cpu run {r['run_id']} ({r['_file']})",
                        "url": f"https://github.com/pikulsomesh/open-weight-model-atlas/actions/runs/{r['run_id']}"
                               if r["run_id"].isdigit() else "", "accessed": r["date_utc"][:10]},
        }
    return out


def write_speed_json(globs: list[str] = DEFAULT_GLOBS) -> int:
    if not RECORDS.exists():
        print(f"estimate_speed: {RECORDS.relative_to(ROOT)} not found; skipping speed.json", file=sys.stderr)
        return 0
    records = json.loads(RECORDS.read_text())
    measured = measured_entries(load_rows(globs))
    cfg = load_cached(TIERS)
    base_ids = {}
    for fmt in ("safetensors", "pytorch_bin"):  # base record = original weights (safetensors first)
        for rec in records:
            if rec.get("format") == fmt and rec.get("quant_method") in (None, "none") and not rec.get("is_variant"):
                base_ids.setdefault(rec["model_id"], rec["id"])
    for rid in [k for k in measured if k.endswith("::__base__")]:
        mid = rid.split("::")[0]
        if mid in base_ids:
            measured[base_ids[mid]] = {**measured.get(base_ids[mid], {}), **measured.pop(rid)}
    out, n_meas, n_est = {}, 0, 0
    for rec in records:
        rid = rec["id"]
        entries = dict(measured.get(rid, {}))
        n_meas += len(entries)
        is_text_gen = rec.get("speed_unit") in (None, "gen_tok_s") and rec.get("format") == "gguf"
        for t in cfg["tiers"]:
            tid = t["id"]
            if t.get("status") == "retired":
                continue
            if tid in entries or (rec.get("compute_fit") or {}).get(tid) == "no" or not is_text_gen:
                continue
            q = rid.rsplit("::gguf-", 1)[-1] if "::gguf-" in rid else (rec.get("quant_type") or "")
            est = estimate(rec.get("disk_gb") or 0, tid, q, record_share(rec))
            if est:
                est["machine_id"] = None
                est["measured_by"] = None
                est["hardware"] = t.get("representative")
                est["_source"] = {"kind": "derived", "title": "Speed prediction method and held-out errors",
                                  "url": "https://github.com/pikulsomesh/open-weight-model-atlas/blob/main/"
                                         "docs/project-knowledge/04_compute_tiers.md#speed-estimation-predicted-rows"}
                entries[tid] = est
                n_est += 1
        if entries:
            out[rid] = entries
    SPEED_JSON.parent.mkdir(parents=True, exist_ok=True)
    SPEED_JSON.write_text(json.dumps(out, indent=1) + "\n")
    print(f"estimate_speed: wrote {SPEED_JSON.relative_to(ROOT)} ({n_meas} measured, {n_est} estimated entries)")
    return 0


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd")
    c = sub.add_parser("calibrate")
    c.add_argument("globs", nargs="*", default=DEFAULT_GLOBS)
    e = sub.add_parser("estimate")
    e.add_argument("--size-gb", type=float, required=True)
    e.add_argument("--tier", required=True)
    e.add_argument("--quant", default="Q4_K_M")
    e.add_argument("--active-share", type=float, default=1.0)
    sub.add_parser("speed-json")
    a = p.parse_args(argv)
    if a.cmd == "speed-json":
        return write_speed_json()
    if a.cmd == "estimate":
        print(json.dumps(estimate(a.size_gb, a.tier, a.quant, a.active_share)))
        return 0
    globs = getattr(a, "globs", DEFAULT_GLOBS)
    out = calibrate(globs)
    if not out["backends"]:
        print("estimate_speed: no MEASURED tg128 rows with bandwidth yet; nothing calibrated.", file=sys.stderr)
    else:
        print(json.dumps(out, indent=2))
        speed_model.main()
    if a.cmd is None:
        write_speed_json()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
