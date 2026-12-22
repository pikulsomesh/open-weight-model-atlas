"""Bandwidth-based LLM decode-speed estimates per compute tier, calibrated on MEASURED runs.

Model (docs/project-knowledge/04_compute_tiers.md, 06_speed_protocol.md):

    gen_tok_s ~= bandwidth_gbps * 1e9 * efficiency[backend] / bytes_read_per_token

bytes_read_per_token is approximated by the GGUF file size (all weights are streamed
once per generated token at batch 1). efficiency[backend] is fitted from bench CSVs:
for every MEASURED tg128 row at context depth 0 that has an in-job STREAM triad
bandwidth, efficiency = tok_s * file_bytes / (triad_gbps * 1e9). The fitted value is
the median across rows; its error is reported by leave-one-out MAPE.

Every output of `estimate()` is PREDICTED evidence. With no calibration for a backend,
no estimate is produced (no guessed fudge factor).

`python -m pipeline.estimate_speed` (no subcommand, as `make build` runs it) calibrates
and, if raw/records_base.json exists, writes raw/speed.json = {record_id: {tier_id: entry}}:
MEASURED entries from bench CSVs (matched by model_id + quant slug), PREDICTED entries for
the remaining tiers where compute_fit is not "no".

CLI:
    python -m pipeline.estimate_speed calibrate [results_glob ...]
    python -m pipeline.estimate_speed speed-json
    python -m pipeline.estimate_speed estimate --size-gb 4.7 --tier cpu_4c_16g [--backend llama_cpp_cpu]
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

ROOT = Path(__file__).resolve().parent.parent
TIERS = ROOT / "config" / "compute_tiers.yaml"
CALIB_DIR = ROOT / "bench" / "calibration"
CALIB_JSON = CALIB_DIR / "backend_efficiency.json"
DEFAULT_GLOBS = ["bench/results/*.csv", "bench/results/community/*.csv"]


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


def efficiency_for(backend: str, quant: str = "") -> float | None:
    if CALIB_JSON.exists():
        be = load_cached(CALIB_JSON)["backends"].get(backend)
        if be:
            fam = (be.get("by_quant_family") or {}).get(quant_family(quant)) if quant else None
            return fam["efficiency"] if fam else be["efficiency"]
    cfg = load_cached(TIERS)
    return (cfg.get("backend_efficiency", {}).get(backend) or {}).get("value")


def estimate(size_gb: float, tier_id: str, backend: str = "llama_cpp_cpu", quant: str = "") -> dict | None:
    """PREDICTED gen tok/s for a model whose weights are `size_gb` GB, on `tier_id`. None if
    the tier has no bandwidth or the backend has no calibration."""
    cfg = load_cached(TIERS)
    tier = next((t for t in cfg["tiers"] if t["id"] == tier_id), None)
    if tier is None:
        raise KeyError(tier_id)
    bw = (tier.get("bandwidth_gbps") or {}).get("value")
    eff = efficiency_for(backend, quant)
    if not bw or eff is None or size_gb <= 0:
        return None
    return {"value": round(bw * eff / size_gb, 2), "metric": "gen_tok_s", "evidence_level": "PREDICTED",
            "backend": backend, "context_tokens": 0,
            "source": f"bandwidth {bw} GB/s x efficiency {eff} / {size_gb:.2f} GB"}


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
        if prev and (prev["machine_id"] == pref or (r["machine_id"] != pref and prev["backend"] != "llama_cpp_cpu")):
            continue
        out[rid][tier] = {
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
            backend = {"cpu": "llama_cpp_cpu", "apple": "llama_cpp_metal"}.get(t["class"], "llama_cpp_cuda")
            q = rid.rsplit("::gguf-", 1)[-1] if "::gguf-" in rid else ""
            est = estimate(rec.get("disk_gb") or 0, tid, backend, q) if rec.get("disk_gb") else None
            # 2026-12.1 fix: no CPU-calibrated predictions on discrete-GPU tiers (they show published speeds only)
            if est is None and backend != "llama_cpp_cpu" and t["class"] not in ("gpu", "gpu_node"):
                est = estimate(rec.get("disk_gb") or 0, tid, "llama_cpp_cpu", q) if rec.get("disk_gb") else None
                if est:
                    est["source"] += " (CPU-calibrated efficiency borrowed; no data for this backend yet)"
            if est:
                est["machine_id"] = None
                est["measured_by"] = None
                est["hardware"] = t.get("representative")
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
    e.add_argument("--backend", default="llama_cpp_cpu")
    sub.add_parser("speed-json")
    a = p.parse_args(argv)
    if a.cmd == "speed-json":
        return write_speed_json()
    if a.cmd == "estimate":
        print(json.dumps(estimate(a.size_gb, a.tier, a.backend)))
        return 0
    globs = getattr(a, "globs", DEFAULT_GLOBS)
    out = calibrate(globs)
    if not out["backends"]:
        print("estimate_speed: no MEASURED tg128 rows with bandwidth yet; nothing calibrated.", file=sys.stderr)
    else:
        print(json.dumps(out, indent=2))
    if a.cmd is None:
        write_speed_json()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
