"""Data for the site's Findings page, computed by the paper's own analysis code (paper/analyses.py).

Writes, next to the output path given (default site/data/):
  catchup.json  edge catch-up (score_rows, edge_lag, scaling)          paper "How fast does the edge catch up?"
  pareto.json   quality / speed / memory Pareto fronts (pareto)          paper appendix "Pareto frontiers"
  family.json   family effects on quantization loss (family_effects)     paper appendix "Family effects"
  retro.json    two-year month-by-month replay (retrospective)           paper appendix "Retrospective"
The page and the paper can only differ by the atlas they read. Scores are PUBLISHED or MEASURED only
(never PREDICTED); release date = Hugging Face repository creation date.

    python tools/build_findings.py [site/data/atlas.json] [site/data/catchup.json]

Skips with a message (exit 0) when paper/analyses.py is not present; a section whose function is
missing from analyses.py is skipped the same way.
"""
from __future__ import annotations

import importlib.util
import json
import math
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class Nums:
    """Stand-in for the paper's Numbers object: keeps the values, ignores formats."""

    def __init__(self):
        self.v = {}

    def set(self, key, value, fmt=None):
        self.v[key] = value


def load_analyses():
    p = ROOT / "paper/analyses.py"
    if not p.exists():
        return None
    sys.path.insert(0, str(ROOT / "paper"))
    spec = importlib.util.spec_from_file_location("analyses", p)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def r1(x, k=1):
    return None if x is None else round(float(x), k)


def frontier(group, sign):
    """Running best as step points: [(date, value, model)] at each new best."""
    out, best = [], -1e18
    for x in group:
        if x["y"] > best:
            best = x["y"]
            out.append([x["rel"][:10], r1(best * sign, 2), x["model"]])
    return out


def label(A, F, m):
    """Short metric name: the paper's LABEL, else the taxonomy name up to its first parenthesis."""
    if m in A.LABEL:
        return A.LABEL[m]
    for s in F.taxonomy():
        for pm in s.get("primary_metrics") or []:
            if pm["id"] == m:
                return pm["name"].split(" (")[0]
    return m


def clean(x):
    """JSON-safe: numpy scalars to float, NaN to None."""
    if isinstance(x, dict):
        return {k: clean(v) for k, v in x.items()}
    if isinstance(x, (list, tuple)):
        return [clean(v) for v in x]
    if hasattr(x, "item"):
        x = x.item()
    if isinstance(x, float) and (math.isnan(x) or math.isinf(x)):
        return None
    return x


def write(path, obj):
    path.write_text(json.dumps(clean(obj), separators=(",", ":"), ensure_ascii=False))
    print(f"wrote {path} ({path.stat().st_size / 1024:.0f} KB)")


def pareto_data(A, F, atlas, rows, snap):
    par = A.pareto(atlas, rows, Nums(), Path(tempfile.mkdtemp()) / "pareto.tex")
    out = []
    for d in sorted(par, key=lambda d: -d["n"]):
        sign = 1 if d["hib"] else -1
        pts = [[p["model"], r1(sign * p["q"], 2), r1(abs(p["s"]), 4), r1(-p["m"], 3), p["f"]["q"], int(p["model"] in d["front3"]),
                int(p["model"] in d["fronts"]), int(p["model"] in d["frontm"]), r1((p["x"]["params"] or 0) / 1e9, 2)] for p in d["pts"]]
        out.append({"metric": d["metric"], "label": label(A, F, d["metric"]), "sub": d["sub"], "higher_is_better": d["hib"],
                    "speed_unit": d["unit"], "speed_name": A.SPEED_NAME[d["unit"]], "faster_is_higher": A.SPEED_DIR[d["unit"]] > 0,
                    "n": d["n"], "n_files": d["nf"], "front_speed": d["fs"], "front_memory": d["fm"], "front_joint": d["f3"],
                    "dominated": d["dom"], "speedup": r1(d["speedup"], 2), "memsave": r1(d["memsave"], 2),
                    "top": {"model": d["top"]["model"], "quant": d["top"]["f"]["q"]},
                    "fastest_near": {"model": d["fast"]["model"], "quant": d["fast"]["f"]["q"]},
                    "smallest_near": {"model": d["small"]["model"], "quant": d["small"]["f"]["q"]},
                    "median_params_front": r1(d["med_par"], 2), "median_params_all": r1(d["med_all"], 2),
                    "points": pts})
    return {"schema": "atlas-pareto/0.1", "atlas_snapshot": snap, "near_pct": A.NEAR, "min_models": A.PARETO_MIN,
            "host": A.HOST, "points_columns": ["model", "quality", "speed", "file_gb", "quant", "joint_front", "speed_front",
                                               "memory_front", "params_b"],
            "method": "Scored edge models with a MEASURED speed on the 4-core, 16 GB CPU runner for a file of 3.5 bits or more "
                      "that fits. A file inherits its original model's score (an upper bound; the quantization section measures "
                      "the cost). A model is dominated when another is at least as good, as fast and as small, and better on one. "
                      "Speed-up and memory saving compare the fastest and the smallest file within 95% of the top score with the "
                      "top model's own fastest and smallest file. Benchmarks with fewer than 10 models are left out.",
            "metrics": out}


def family_data(A, F, atlas, root, snap):
    ret = A.load_retention(root)
    fe = A.family_effects(ret, atlas, root, Nums(), Path(tempfile.mkdtemp()) / "family.tex")
    text = []
    for m, v in fe["text"].items():
        any_ = next(iter(v.values()))
        text.append({"model": m, "family": any_["fam"], "params_b": r1(any_["p"], 2), "reference": any_["ref"],
                     "kld": {q: r1(v[q]["kld"], 4) for q in A.FAM_QUANTS if q in v},
                     "retained": {q: r1(v[q]["ret"], 1) for q in A.FAM_QUANTS if q in v and v[q]["ret"] is not None}})
    text.sort(key=lambda t: (t["reference"] not in ("BF16", "F16"), t["family"], t["params_b"]))
    emb = [{"model": e["model"], "backbone": "decoder" if e["dec"] else "encoder", "w4": r1(e["w4"], 2), "i8": r1(e["i8"], 2),
            "params_b": r1(e["p"], 3)} for e in fe["emb"]]
    asr = [{"model": a["model"], "family": a["fam"], "w4": r1(a["w4"], 3), "i8": r1(a["i8"], 3), "fp32_wer": r1(a["fp"], 3),
            "params_b": r1(a["p"], 3)} for a in fe["asr"]]
    return {"schema": "atlas-family/0.1", "atlas_snapshot": snap, "quants": list(A.FAM_QUANTS),
            "method": "All MEASURED. Text: KL divergence of each llama.cpp quantization to the 16-bit model (mean over three "
                      "tasks; lower is better); rows whose reference is Q8_0 are kept apart. Embeddings and speech recognition: "
                      "PyTorch FP32 against simulated 4-bit weights (round-to-nearest, weights only) and dynamic INT8 (weights and "
                      "activations), as % of FP32 nDCG@10 on a SciFact subset and as change in LibriSpeech test-clean WER "
                      "(200 utterances).",
            "text": text, "embeddings": emb, "asr": asr, "asr_families": [k for k, _ in A.ASR_ARCH] + ["Other"]}


def retro_data(A, F, atlas, snap):
    rt = A.retrospective(atlas, F.taxonomy(), Nums(), Path(tempfile.mkdtemp()) / "retro.tex")
    months = rt["months"]
    rows = []
    for r in rt["rows"]:
        rows.append({"sub": r["sub"], "metric": r["metric"], "label": label(A, F, r["metric"]), "n_edge": r["n"],
                     "under_review": r["under"], "has_larger": r["big"],
                     "ratio": [r1(x["r"], 1) for x in r["ser"]],
                     "edge": [[x["e"]["model"], r1(x["e"]["y"], 3)] if x["e"] else None for x in r["ser"]],
                     "open": [[x["o"]["model"], r1(x["o"]["y"], 3)] if x["o"] else None for x in r["ser"]],
                     "progress": [r1(p, 1) for p in r["prog"]],
                     "new_best_edge": r["changes"], "new_best_open": r["fchanges"]})
    return {"schema": "atlas-retro/0.1", "atlas_snapshot": snap, "months": months, "min_edge_models": A.RETRO_MIN,
            "releases": [rt["rel"].get(k, 0) for k in range(len(months))],
            "releases_scored": [rt["sc"].get(k, 0) for k in range(len(months))],
            "method": "A replay of the snapshot by release date. At each month end of the last two years: the best scored model "
                      "that fits 16 GB and the best open model of any size released by then, per sub-area (its most-scored "
                      "primary metric with at least 3 fitting models). Ratio = the edge model's score as % of the open best "
                      "(the atlas normalization). Scores are today's, attached at release date: this shows what existed, not "
                      "what a reader could have seen then.",
            "rows": rows}


def main(argv: list[str]) -> int:
    A = load_analyses()
    if A is None:
        print("paper/analyses.py not found; catch-up data not built")
        return 0
    atlas_p = Path(argv[1]) if len(argv) > 1 else ROOT / "site/data/atlas.json"
    out_p = Path(argv[2]) if len(argv) > 2 else ROOT / "site/data/catchup.json"
    atlas = json.loads(atlas_p.read_text())
    rows = A.score_rows(atlas)
    nums = Nums()
    lag = A.edge_lag(rows, nums)
    scal = {o["metric"]: o for o in A.scaling(rows, nums)}

    metrics = []
    for m, r in lag.items():
        hib = r["d"][0]["hib"] if r["d"] else True
        sign = 1 if hib else -1  # per_model stores lower-is-better metrics negated
        med = A.km_median(r["km"]) if r["st"] else None
        med4 = A.km_median(r["km4"]) if r["n4"] else None
        sc = scal.get(m) or {}
        metrics.append({
            "id": m, "label": A.LABEL.get(m, m), "unit": A.UNIT.get(m, "pts"), "higher_is_better": hib,
            "data_end": r["end"].isoformat(), "n_models": len(r["d"]), "n_edge": len(r["edge"]),
            "steps": len(r["st"]) + r["by_edge"], "steps_by_edge": r["by_edge"], "steps_by_larger": len(r["st"]),
            "matched": len(r["matched"]),
            "km_median_months": r1(med, 0), "km_at_risk": A.at_risk(r["st"], med) if med is not None else None,
            "km_within_6": r1(100 * A.km_at(r["km"], 6), 0) if r["st"] else None,
            "km_within_12": r1(100 * A.km_at(r["km"], 12), 0) if r["st"] else None,
            "km_curve": [[r1(t, 2), r1(s, 3)] for t, s in r["km"]],
            "le4b_km_median_months": r1(med4, 0), "le4b_open": r["u4"], "le4b_steps": r["n4"],
            "step_log": [{"date": x["rel"][:10], "model": x["model"], "value": r1(x["y"] * sign, 2),
                          "months": r1(t, 1), "matched": bool(e)} for x, t, e in r["st"]],
            "frontier_all": frontier(r["d"], sign), "frontier_edge": frontier(r["edge"], sign),
            "points": [[x["rel"][:10], r1(x["y"] * sign, 2), x["model"], int(x["role"] == A.EDGE_ROLE),
                        r1((x["params"] or 0) / 1e9, 2)] for x in r["d"]],
            "year_as_params": r1(sc.get("equiv"), 1),
            "year_as_params_ci": [r1(v, 1) for v in sc["eq_ci"]] if sc.get("eq_ci") else None,
            "scaling_n": sc.get("n"), "scaling_families": sc.get("nfam"),
        })
    min_at_risk = getattr(A, "MIN_AT_RISK", 3)
    out = {
        "schema": "atlas-catchup/0.1", "atlas_snapshot": atlas.get("generated_at", "")[:10],
        "edge_definition": "role = edge in the atlas (fits a 4-core CPU with 16 GB of RAM)", "min_at_risk": min_at_risk,
        "method": "A frontier step is a new best score on a benchmark. For each step set by a model that does not fit "
                  "the edge tier, the lag is the time until the first edge model scores at least as high. Steps not "
                  "yet matched are censored at the benchmark's last scored release; Kaplan-Meier gives the median lag. "
                  "Release date = Hugging Face repository creation date. PUBLISHED and MEASURED scores only; "
                  "model-card self-reports excluded. Descriptive: benchmark contamination can inflate later scores.",
        "metrics": metrics,
    }
    out_p.write_text(json.dumps(out, separators=(",", ":"), ensure_ascii=False))
    print(f"wrote {out_p} ({out_p.stat().st_size / 1024:.0f} KB): {len(metrics)} benchmarks")
    import figures as F  # paper/figures.py, on sys.path via load_analyses()
    snap = out["atlas_snapshot"]
    for name, fn, args in (("pareto", "pareto", (A, F, atlas, rows, snap)), ("family", "family_effects", (A, F, atlas, ROOT, snap)),
                           ("retro", "retrospective", (A, F, atlas, snap))):
        if not hasattr(A, fn):
            print(f"paper/analyses.py has no {fn}(); {name}.json not built")
            continue
        builder = {"pareto": pareto_data, "family": family_data, "retro": retro_data}[name]
        write(out_p.parent / f"{name}.json", builder(*args))
    for x in metrics:
        print(f"  {x['label']:16s} steps {x['steps']:3d} (edge {x['steps_by_edge']}) matched {x['matched']}/{x['steps_by_larger']} "
              f"KM median {x['km_median_months']} (at risk {x['km_at_risk']}) year≈{x['year_as_params']}x")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
