"""Edge catch-up results for the site ("How fast does the edge catch up?", paper Sec. 5.5).

Writes site/data/catchup.json from the same code the paper uses (paper/analyses.py: score_rows,
edge_lag, scaling), so the page and the paper can only differ by the atlas they read. Scores are
PUBLISHED or MEASURED only (never PREDICTED); release date = Hugging Face repository creation date.

    python tools/build_catchup.py [site/data/atlas.json] [site/data/catchup.json]

Skips with a message (exit 0) when paper/analyses.py is not present.
"""
from __future__ import annotations

import importlib.util
import json
import sys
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
    for x in metrics:
        print(f"  {x['label']:16s} steps {x['steps']:3d} (edge {x['steps_by_edge']}) matched {x['matched']}/{x['steps_by_larger']} "
              f"KM median {x['km_median_months']} (at risk {x['km_at_risk']}) year≈{x['year_as_params']}x")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
