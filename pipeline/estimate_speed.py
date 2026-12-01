"""Bandwidth-based LLM decode-speed estimates per compute tier, calibrated on MEASURED runs.

Model (docs/project-knowledge/04_compute_tiers.md, 06_speed_protocol.md):

    gen_tok_s ~= bandwidth_gbps * 1e9 * efficiency[backend] / bytes_read_per_token

bytes_read_per_token is approximated by the GGUF file size (all weights are streamed
once per generated token at batch 1). efficiency[backend] is fitted from bench CSVs:
for every MEASURED tg128 row at context depth 0 that has an in-job STREAM triad
bandwidth, efficiency = tok_s * file_bytes / (triad_gbps * 1e9). The fitted value is
the median across rows; its error is reported by leave-one-out MAPE.

Every output of `estimate()` is ESTIMATED evidence. With no calibration for a backend,
no estimate is produced (no guessed fudge factor).

CLI:
    python -m pipeline.estimate_speed calibrate [results_glob ...]
    python -m pipeline.estimate_speed estimate --size-gb 4.7 --tier cpu_4c_16g [--backend llama_cpp_cpu]
"""
from __future__ import annotations

import argparse
import csv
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


def load_rows(globs: list[str]) -> list[dict]:
    rows = []
    for g in globs:
        for f in sorted(glob.glob(str(ROOT / g))):
            if Path(f).name.upper().startswith("TEMPLATE"):
                continue
            for r in csv.DictReader(open(f)):
                r["_file"] = Path(f).name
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
        pts.append({"backend": r["backend"], "machine_id": r["machine_id"], "model_id": r["model_id"],
                    "quant": r["quant"], "size_gb": size / 1e9, "bw_gbps": bw, "tok_s": tok_s,
                    "eff": tok_s * size / (bw * 1e9)})
    return pts


def calibrate(globs: list[str]) -> dict:
    pts = calibration_points(load_rows(globs))
    by_backend: dict[str, list[dict]] = defaultdict(list)
    for p in pts:
        by_backend[p["backend"]].append(p)
    out = {"method": "median of tok_s*file_bytes/(triad_bw); leave-one-out MAPE", "backends": {}}
    loo_rows = []
    for be, ps in sorted(by_backend.items()):
        effs = [p["eff"] for p in ps]
        med = statistics.median(effs)
        errs = []
        for i, p in enumerate(ps):
            others = effs[:i] + effs[i + 1:]
            if not others:
                continue
            pred = p["bw_gbps"] * 1e9 * statistics.median(others) / (p["size_gb"] * 1e9)
            errs.append(abs(pred - p["tok_s"]) / p["tok_s"])
            loo_rows.append({**p, "pred_tok_s_loo": round(pred, 3), "abs_pct_err": round(100 * errs[-1], 1)})
        q = statistics.quantiles(effs, n=4) if len(effs) >= 4 else [min(effs), med, max(effs)]
        per_machine = defaultdict(list)
        for p in ps:
            per_machine[p["machine_id"]].append(p)
        out["backends"][be] = {
            "efficiency": round(med, 3), "iqr": [round(q[0], 3), round(q[-1], 3)], "n_points": len(ps),
            "loo_mape_pct": round(100 * statistics.fmean(errs), 1) if errs else None,
            "by_machine": {m: {"efficiency": round(statistics.median([x["eff"] for x in v]), 3),
                               "triad_bw_gbps": round(statistics.median([x["bw_gbps"] for x in v]), 1),
                               "n_points": len(v)} for m, v in sorted(per_machine.items())},
            "evidence_level": "ESTIMATED (fitted on MEASURED rows)",
        }
    CALIB_DIR.mkdir(parents=True, exist_ok=True)
    CALIB_JSON.write_text(json.dumps(out, indent=2) + "\n")
    if loo_rows:
        with open(CALIB_DIR / "calibration_points.csv", "w", newline="") as fh:
            w = csv.DictWriter(fh, fieldnames=list(loo_rows[0].keys()))
            w.writeheader()
            w.writerows(loo_rows)
    return out


def efficiency_for(backend: str) -> float | None:
    if CALIB_JSON.exists():
        be = json.loads(CALIB_JSON.read_text())["backends"].get(backend)
        if be:
            return be["efficiency"]
    cfg = yaml.safe_load(open(TIERS))
    return (cfg.get("backend_efficiency", {}).get(backend) or {}).get("value")


def estimate(size_gb: float, tier_id: str, backend: str = "llama_cpp_cpu") -> dict | None:
    """ESTIMATED gen tok/s for a model whose weights are `size_gb` GB, on `tier_id`. None if
    the tier has no bandwidth or the backend has no calibration."""
    cfg = yaml.safe_load(open(TIERS))
    tier = next((t for t in cfg["tiers"] if t["id"] == tier_id), None)
    if tier is None:
        raise KeyError(tier_id)
    bw = (tier.get("bandwidth_gbps") or {}).get("value")
    eff = efficiency_for(backend)
    if not bw or eff is None or size_gb <= 0:
        return None
    return {"value": round(bw * eff / size_gb, 2), "metric": "gen_tok_s", "evidence_level": "ESTIMATED",
            "backend": backend, "context_tokens": 0,
            "source": f"bandwidth {bw} GB/s x efficiency {eff} / {size_gb:.2f} GB"}


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd")
    c = sub.add_parser("calibrate")
    c.add_argument("globs", nargs="*", default=DEFAULT_GLOBS)
    e = sub.add_parser("estimate")
    e.add_argument("--size-gb", type=float, required=True)
    e.add_argument("--tier", required=True)
    e.add_argument("--backend", default="llama_cpp_cpu")
    a = p.parse_args(argv)
    if a.cmd == "estimate":
        print(json.dumps(estimate(a.size_gb, a.tier, a.backend)))
        return 0
    globs = getattr(a, "globs", DEFAULT_GLOBS)
    out = calibrate(globs)
    if not out["backends"]:
        print("estimate_speed: no MEASURED tg128 rows with bandwidth yet; nothing calibrated.", file=sys.stderr)
    else:
        print(json.dumps(out, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
