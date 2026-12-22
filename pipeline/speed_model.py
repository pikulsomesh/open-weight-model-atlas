"""Speed predictions with a range, from measured runs and published device speeds.

    gen_tok_s = bandwidth_gbps * efficiency / GB read per token

GB read per token is the file size times the share of parameters a token uses: 1 for ordinary models,
params_active / params_total for mixture-of-experts (MoE) models. An MoE model whose active share is
unknown gets no prediction, because the whole-file figure is about 3x too slow.

efficiency and its low/high bounds come from:
- CPU tiers: our llama.cpp runs on GitHub x64 runners (bench/results), one value per quantization class;
- other tiers: bench/calibration/published_device_speeds.csv, one value per device class.

`python -m pipeline.speed_model` refits and writes bench/calibration/speed_model.json with held-out errors.
"""
from __future__ import annotations

import csv
import json
import re
import statistics as st
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PUBLISHED = ROOT / "bench" / "calibration" / "published_device_speeds.csv"
MODEL_JSON = ROOT / "bench" / "calibration" / "speed_model.json"

# Sustained / theoretical memory bandwidth, used where a tier states a theoretical figure but the efficiency was
# fitted on measured bandwidth: Raspberry Pi 5, 13.8 of 17.1 GB/s (Arm roofline page in PUBLISHED).
SUSTAINED = 0.81
# Device classes whose published speeds cover one 7B model only: no prediction for GPUs below this file size, and
# a low bound halved on Macs, because fixed per-token costs matter more for small files.
SMALL_GB = 3.0
# 1- and 2-bit files relative to 4-bit ones on GPUs: IQ2_XS against Q4_0, 7B, llama.cpp discussion 5617
# (M2 Max: 53.9 or 50 against 63 tok/s; RTX 4080: 175 against 128), times the file-size ratio 2.03 / 3.83.
LOW_BIT_GPU = {"apple": 0.43, "gpu": 0.72, "jetson": 0.72}
# Phones: one 16 GB flagship was tested, and phones slow down when hot, so its range is widened by hand (ASSUMPTION).
WIDEN = {"mobile": (0.5, 1.5)}
MIN_SPREAD = 0.2   # never claim a range tighter than +-20% from a handful of published points


def quant_class(quant: str) -> str:
    q = (quant or "").upper().replace("-", "_")
    if q in ("BF16", "F16", "F32"):
        return "16bit"
    if q.startswith(("IQ1", "IQ2", "IQ3_XXS", "TQ", "I2_S")):
        return "low_bit"
    if q.startswith("Q8"):
        return "8bit"
    if q.startswith(("Q5", "Q6")):
        return "5_6bit"
    if q.startswith(("Q2", "Q3", "IQ3")):
        return "2_3bit"
    return "4bit"


def active_share(params_total, params_active, n_experts=None, model_id: str = "") -> float | None:
    """Share of the parameters one token uses. None = a mixture-of-experts model whose share is unknown."""
    if params_total and params_active:
        return min(1.0, params_active / params_total)
    m = re.search(r"[-_]a(\d+(?:\.\d+)?)([mb])(?![a-z0-9])", model_id.lower())   # granite-3.1-3b-a800m
    if m and params_total:
        act = float(m[1]) * (1e6 if m[2] == "m" else 1e9)
        if act < params_total:
            return act / params_total
    if n_experts or (params_total and params_active is None):
        return None
    return 1.0


def _q(vals: list[float], p: float) -> float:
    v = sorted(vals)
    k = (len(v) - 1) * p
    i = int(k)
    return v[i] + (v[min(i + 1, len(v) - 1)] - v[i]) * (k - i)


def _lineage(model_id: str) -> str:
    """Coarse family key (first letters of the repo name), so fine-tunes of one model are held out together."""
    return re.sub(r"[^a-z]", "", model_id.split("/")[-1].lower())[:6]


def fit_cpu(points: list[dict]) -> dict:
    """points: calibration rows {model_id, quant, size_gb, tok_s, bw_gbps, machine_id} (MoE already removed)."""
    x64 = [p for p in points if p["machine_id"] == "gh_ubuntu_x64_4c"]
    bw = st.median(p["bw_gbps"] for p in x64)
    by = defaultdict(list)
    for p in x64:
        by[quant_class(p["quant"])].append(p)
    out, ratios_all, covered, n_cov = {}, [], 0, 0
    for c, ps in sorted(by.items()):
        eff = lambda rows: st.median(p["tok_s"] * p["size_gb"] for p in rows) / bw
        ratios = []
        for p in ps:   # held out: every model of the same lineage
            rest = [x for x in ps if _lineage(x["model_id"]) != _lineage(p["model_id"])]
            if rest:
                ratios.append((p["tok_s"] * p["size_gb"] / bw / eff(rest), _lineage(p["model_id"])))
        r = [x for x, _ in ratios]
        lo, hi = (_q(r, .1), _q(r, .9)) if len(r) >= 10 else (min(r, default=.6), max(r, default=1.5))
        lo, hi = min(lo, 1 - MIN_SPREAD), max(hi, 1 + MIN_SPREAD)
        for x, fam in ratios:   # coverage of a range whose quantiles never saw this lineage
            o = [y for y, f in ratios if f != fam]
            if len(o) >= 10:
                n_cov += 1
                covered += min(_q(o, .1), 1 - MIN_SPREAD) <= x <= max(_q(o, .9), 1 + MIN_SPREAD)
        ratios_all += r
        out[c] = {"efficiency": round(eff(ps), 3), "low": round(eff(ps) * lo, 3), "high": round(eff(ps) * hi, 3),
                  "n_points": len(ps)}
    err = [abs(1 / r - 1) for r in ratios_all]
    return {"basis": "MEASURED: llama.cpp on GitHub x64 runners; efficiency relative to measured bandwidth",
            "bandwidth_gbps": round(bw, 1), "by_quant_class": out,
            "held_out": {"by": "model lineage", "n": len(err), "median_abs_pct_err": round(100 * st.median(err), 1),
                         "p90_abs_pct_err": round(100 * _q(err, .9), 1),
                         "range_coverage_pct": round(100 * covered / n_cov, 1) if n_cov else None}}


def fit_devices(path: Path = PUBLISHED) -> dict:
    by = defaultdict(list)
    for r in csv.DictReader(open(path)):
        by[r["tier_class"]].append({**r, "eff": float(r["gen_tok_s"]) * float(r["file_gb"]) / float(r["peak_bw_gbps"])})
    out = {}
    for c, ps in sorted(by.items()):
        # hold out the device where several devices were tested, else the model
        key = "device" if len({p["device"] for p in ps}) > 2 else "model"
        err = []
        for p in ps:
            rest = [x["eff"] for x in ps if x[key] != p[key]]
            err.append(abs(st.median(rest) / p["eff"] - 1))
        eff = st.median(p["eff"] for p in ps)
        lo, hi = min(p["eff"] for p in ps), max(p["eff"] for p in ps)
        w = WIDEN.get(c, (1 - MIN_SPREAD, 1 + MIN_SPREAD))
        out[c] = {"efficiency": round(eff, 3), "low": round(min(lo, eff * w[0]), 3),
                  "high": round(max(hi, eff * w[1]), 3), "n_points": len(ps),
                  "n_devices": len({p["device"] for p in ps}), "n_models": len({p["model"] for p in ps}),
                  "held_out": {"by": key, "median_abs_pct_err": round(100 * st.median(err), 1),
                               "max_abs_pct_err": round(100 * max(err), 1)},
                  "sources": sorted({p["source_url"] for p in ps})}
    return out


def basis_text(devices: dict) -> dict:
    """{speed entry basis code: sentence}. The site reads it from meta.json (tools/build_site_meta.py)."""
    out = {"cpu": "Based on speeds measured on GitHub's x64 servers."}
    for c, e in devices.items():
        out[c] = (f"Based on {e['n_points']} published speeds on {e['n_devices']} "
                  f"device{'s' if e['n_devices'] > 1 else ''} of this kind.")
    return out | {"precision_not_logged": "The weight precision of this run was not recorded (32-bit or 16-bit); "
                                          "re-check planned."}


def fit(points: list[dict]) -> dict:
    devices = fit_devices()
    return {"evidence_level": "PREDICTED (fitted on MEASURED and PUBLISHED speeds)",
            "range": "middle 80% of held-out errors on CPU tiers; lowest to highest published point elsewhere; "
                     f"never tighter than +-{100 * MIN_SPREAD:.0f}% (phones: half to 1.5 times, an assumption)",
            "basis_text": basis_text(devices), "cpu": fit_cpu(points), "devices": devices}


def _round(v: float) -> float:
    return float(f"{v:.2g}")


def predict(model: dict, tier: dict, size_gb: float, quant: str, share: float | None) -> dict | None:
    """{value, low, high, basis} in tokens per second, or None when the data cannot support a prediction.
    basis is a key of basis_text(): the sentence would add megabytes if every entry repeated it."""
    bw = (tier.get("bandwidth_gbps") or {}).get("value")
    if not bw or not size_gb or size_gb <= 0 or not share:
        return None
    cls, qc = tier["class"], quant_class(quant)
    cpu = model["cpu"]["by_quant_class"]
    if cls == "cpu":
        e = cpu.get(qc) or cpu["4bit"]
        scale = 1.0 if (tier["bandwidth_gbps"].get("status") == "MEASURED") else SUSTAINED
    else:
        e = model["devices"].get(cls)
        if e is None or (cls == "gpu" and size_gb < SMALL_GB):
            return None
        scale = 1.0
        if qc == "low_bit":
            scale = LOW_BIT_GPU.get(cls) or cpu["low_bit"]["efficiency"] / cpu["4bit"]["efficiency"]
    k = bw * scale / (size_gb * share)
    low = e["low"] * (0.5 if cls == "apple" and size_gb < SMALL_GB else 1)
    return {"value": _round(k * e["efficiency"]), "low": _round(k * low), "high": _round(k * e["high"]), "basis": cls}


def main() -> int:
    from .estimate_speed import DEFAULT_GLOBS, calibration_points, load_rows
    from .estimate_speed import moe_models
    skip = moe_models()
    out = fit([p for p in calibration_points(load_rows(DEFAULT_GLOBS))
               if p["backend"] == "llama_cpp_cpu" and p["model_id"] not in skip])
    MODEL_JSON.write_text(json.dumps(out, indent=2) + "\n")
    print(json.dumps(out, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
