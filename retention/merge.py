"""Merge retention-harness results into the curated tables.

Inputs : result JSONs from retention/run_task.py (any directory tree), retention/models.yaml
Outputs: curated/quant_retention_measured.csv  one row per (model, quant, task) plus one
                                               'mean' row per (model, quant) carrying KLD stats
         curated/quant_retention.csv           rows owned by this harness (notes start with
                                               "harness:") are regenerated; other rows are kept

Retention is chance-adjusted, so a model that collapses to random guessing scores 0, not 50
(Winogrande) or 25 (HellaSwag, ARC):
    retained_adj_pct = 100 * (acc_quant - chance) / (acc_ref - chance)
CIs are paired bootstrap 95% intervals over tasks (the same task subset is scored for every
quant of a model). Tasks where the reference is within 5 points of chance are left out of
the mean because the ratio is meaningless there.

In quant_retention.csv:
  * same-model rows (model_id set) are MEASURED comparisons of this repo's files;
  * bucket rows (no model_id) are the median over measured models in that size bucket and
    are ESTIMATED when applied to other models. Buckets we did not measure get no row,
    so larger models get no retention-based score (never extrapolated upward).
"""
from __future__ import annotations

import argparse
import csv
import json
import random
import statistics
from collections import defaultdict
from pathlib import Path

import yaml

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
MEASURED = ROOT / "curated" / "quant_retention_measured.csv"
CURATED = ROOT / "curated" / "quant_retention.csv"
NOMINAL_BITS = {
    "BF16": 16, "F16": 16, "Q8_0": 8.5, "Q6_K": 6.56, "Q5_K_M": 5.69, "Q4_K_M": 4.89, "Q4_0": 4.55,
    "IQ4_XS": 4.25, "Q3_K_M": 3.91, "IQ3_M": 3.66, "IQ3_XXS": 3.06, "Q2_K": 2.63, "IQ2_M": 2.7,
    "IQ2_XXS": 2.06, "IQ1_M": 1.75, "IQ1_S": 1.56,
}
MEAS_COLS = ["model_id", "variant_repo_id", "variant_file", "quant_type", "quant_bits", "bits_per_weight",
             "size_bucket", "task", "n_tasks", "acc_ref", "acc_quant", "retained_raw_pct",
             "retained_adj_pct", "ci95_lo", "ci95_hi", "kld_mean", "kld_mean_se", "kld_p99",
             "same_top_p_pct", "ppl_ratio", "ppl_ratio_se", "reference_quant", "llama_cpp_sha", "runner",
             "run_url", "date", "evidence_level"]
CUR_COLS = ["model_id", "quant_method", "quant_type", "quant_bits", "size_bucket", "area", "metric",
            "retained_pct", "evidence_level", "source_url", "notes"]
TASKS_LABEL = "mean_chance_adjusted(hellaswag,winogrande,arc_challenge)"
REPO_FILE = "https://github.com/pikulsomesh/open-weight-model-atlas/blob/main/curated/quant_retention_measured.csv"


def size_bucket(params_b: float) -> str:
    return "lt1b" if params_b < 1 else "1-4b" if params_b <= 4 else "4-15b" if params_b <= 15 else "gt15b"


def adj(acc_q: float, acc_r: float, chance: float) -> float:
    return 100.0 * (acc_q - chance) / (acc_r - chance)


def bootstrap(pairs: list[tuple[list[int], list[int], float]], n_boot: int = 2000, seed: int = 0):
    """Paired bootstrap of the mean chance-adjusted retention over the given tasks."""
    rng = random.Random(seed)
    stats = []
    for _ in range(n_boot):
        vals = []
        for vq, vr, c in pairs:
            n = len(vr)
            idx = [rng.randrange(n) for _ in range(n)]
            ar = sum(vr[i] for i in idx) / n
            aq = sum(vq[i] for i in idx) / n
            if ar - c > 1e-9:
                vals.append(adj(aq, ar, c))
        if vals:
            stats.append(sum(vals) / len(vals))
    stats.sort()
    if not stats:
        return None, None
    return round(stats[int(0.025 * len(stats))], 2), round(stats[int(0.975 * len(stats)) - 1], 2)


def load_results(dirs: list[Path]) -> tuple[list[dict], list[dict]]:
    ev, kl = [], []
    for d in dirs:
        for p in sorted(d.rglob("*.json")):
            try:
                r = json.loads(p.read_text())
            except json.JSONDecodeError:
                continue
            if r.get("kind") == "eval":
                ev.append(r)
            elif r.get("kind") == "kld":
                kl.append(r)
    return ev, kl


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("results", nargs="+", type=Path)
    a = ap.parse_args()
    cfg = yaml.safe_load((HERE / "models.yaml").read_text())
    params = {m["model_id"]: m["params_b"] for m in cfg["llm"]}
    ev, kl = load_results(a.results)
    print(f"{len(ev)} eval results, {len(kl)} kld results")

    # keep previous measured rows that this run did not re-measure
    old = list(csv.DictReader(MEASURED.open())) if MEASURED.exists() else []
    by_key = {(r["model_id"], r["variant_repo_id"], r["quant_type"], r["task"]): r for r in old}

    groups: dict[tuple, dict] = defaultdict(dict)   # (model, repo) -> {(quant, task): result}
    for r in ev:
        groups[(r["model_id"], r["variant_repo_id"])][(r["quant_type"], r["task"])] = r
    kld = {(r["model_id"], r["variant_repo_id"], r["quant_type"]): r for r in kl}

    for (mid, repo), res in groups.items():
        refs = {t: r for (q, t), r in res.items() if r.get("reference")}
        quants = sorted({q for q, _ in res}, key=lambda q: -NOMINAL_BITS.get(q, 0))
        pb = params.get(mid)
        for q in quants:
            pairs, adjs, any_row = [], [], None
            for t, ref in refs.items():
                r = res.get((q, t))
                if not r:
                    continue
                c = r["chance"]
                vq, vr = r.get("correct_vector", ""), ref.get("correct_vector", "")
                raw = 100.0 * r["acc"] / ref["acc"] if ref["acc"] else None
                ok = ref["acc"] - c > 0.05
                a_pct = adj(r["acc"], ref["acc"], c) if ok else None
                lo = hi = None
                if ok and vq and vr and len(vq) == len(vr):
                    pv = ([int(x) for x in vq], [int(x) for x in vr], c)
                    pairs.append(pv)
                    lo, hi = bootstrap([pv])
                if a_pct is not None:
                    adjs.append(a_pct)
                any_row = r
                by_key[(mid, repo, q, t)] = {
                    "model_id": mid, "variant_repo_id": repo, "variant_file": r["variant_file"], "quant_type": q,
                    "quant_bits": NOMINAL_BITS.get(q, ""),
                    "bits_per_weight": round(r["file_bytes"] * 8 / (pb * 1e9), 2) if pb and r.get("file_bytes") else "",
                    "size_bucket": size_bucket(pb) if pb else "", "task": t, "n_tasks": r["n"],
                    "acc_ref": round(ref["acc"], 4), "acc_quant": round(r["acc"], 4),
                    "retained_raw_pct": round(raw, 2) if raw is not None else "",
                    "retained_adj_pct": round(a_pct, 2) if a_pct is not None else "",
                    "ci95_lo": lo if lo is not None else "", "ci95_hi": hi if hi is not None else "",
                    "reference_quant": next(iter({x["quant_type"] for x in refs.values()})),
                    "llama_cpp_sha": r.get("llama_cpp_sha", ""), "runner": r.get("runner", ""),
                    "run_url": r.get("run_url", ""), "date": r.get("date", ""), "evidence_level": "MEASURED"}
            if not any_row:
                continue
            k = kld.get((mid, repo, q), {})
            lo, hi = bootstrap(pairs) if pairs and len(pairs) == len(adjs) else (None, None)
            mean = sum(adjs) / len(adjs) if adjs else None
            by_key[(mid, repo, q, "mean")] = {
                **{c: "" for c in MEAS_COLS},
                "model_id": mid, "variant_repo_id": repo, "variant_file": any_row["variant_file"], "quant_type": q,
                "quant_bits": NOMINAL_BITS.get(q, ""), "size_bucket": size_bucket(pb) if pb else "",
                "task": "mean", "n_tasks": len(adjs),
                "retained_adj_pct": round(mean, 2) if mean is not None else "",
                "ci95_lo": lo if lo is not None else "", "ci95_hi": hi if hi is not None else "",
                "kld_mean": k.get("kld_mean", ""), "kld_mean_se": k.get("kld_mean_se", ""),
                "kld_p99": k.get("kld_p99", ""), "same_top_p_pct": k.get("same_top_p_pct", ""),
                "ppl_ratio": k.get("ppl_ratio", ""), "ppl_ratio_se": k.get("ppl_ratio_se", ""),
                "reference_quant": next(iter({x["quant_type"] for x in refs.values()}), ""),
                "llama_cpp_sha": any_row.get("llama_cpp_sha", ""), "runner": any_row.get("runner", ""),
                "run_url": any_row.get("run_url", ""), "date": any_row.get("date", ""),
                "evidence_level": "MEASURED"}

    # KLD-only results (accuracy jobs not run) still get a mean row with KLD columns
    for (mid, repo, q), k in kld.items():
        row = by_key.get((mid, repo, q, "mean"))
        if row is None:
            pb = params.get(mid)
            by_key[(mid, repo, q, "mean")] = {
                **{c: "" for c in MEAS_COLS}, "model_id": mid, "variant_repo_id": repo,
                "variant_file": k["variant_file"], "quant_type": q, "quant_bits": NOMINAL_BITS.get(q, ""),
                "size_bucket": size_bucket(pb) if pb else "", "task": "mean", "n_tasks": 0,
                **{c: k.get(c, "") for c in ("kld_mean", "kld_mean_se", "kld_p99", "same_top_p_pct",
                                              "ppl_ratio", "ppl_ratio_se")},
                "reference_quant": k.get("reference_quant", ""), "llama_cpp_sha": k.get("llama_cpp_sha", ""),
                "runner": k.get("runner", ""), "run_url": k.get("run_url", ""), "date": k.get("date", ""),
                "evidence_level": "MEASURED"}

    rows = sorted(by_key.values(), key=lambda r: (r["model_id"], -float(r["quant_bits"] or 0), r["task"]))
    MEASURED.parent.mkdir(parents=True, exist_ok=True)
    with MEASURED.open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=MEAS_COLS, extrasaction="ignore")
        w.writeheader()
        w.writerows(rows)

    # ---- curated retention table
    keep = []
    if CURATED.exists():
        keep = [r for r in csv.DictReader(CURATED.open()) if not (r.get("notes") or "").startswith("harness:")]
    out = []
    bucket_vals: dict[tuple[str, str], list[tuple[str, float]]] = defaultdict(list)
    for r in rows:
        if r["task"] != "mean" or r["retained_adj_pct"] == "" or r["reference_quant"] == r["quant_type"]:
            continue
        v = float(r["retained_adj_pct"])
        capped = max(0.0, min(100.0, v))   # schema range 0..110; below chance -> 0
        ci = f" (95% CI {r['ci95_lo']}-{r['ci95_hi']})" if r["ci95_lo"] != "" else ""
        out.append({"model_id": r["model_id"], "quant_method": "gguf", "quant_type": r["quant_type"],
                    "quant_bits": r["quant_bits"], "size_bucket": "", "area": "text", "metric": TASKS_LABEL,
                    "retained_pct": round(capped, 2), "evidence_level": "MEASURED",
                    "source_url": r["run_url"] or REPO_FILE,
                    "notes": f"harness: {r['variant_repo_id']} vs {r['reference_quant']}, measured {v:.2f}%{ci}"
                             + ("; capped at 100" if v > 100 else "; floored at 0 (below chance)" if v < 0 else "")})
        bucket_vals[(r["quant_type"], r["size_bucket"])].append((r["model_id"], capped))
    for (q, b), vals in sorted(bucket_vals.items()):
        if len({m for m, _ in vals}) < 2 or not b:
            continue
        med = statistics.median(v for _, v in vals)
        out.append({"model_id": "", "quant_method": "gguf", "quant_type": q, "quant_bits": NOMINAL_BITS.get(q, ""),
                    "size_bucket": b, "area": "text", "metric": TASKS_LABEL, "retained_pct": round(med, 2),
                    "evidence_level": "ESTIMATED", "source_url": REPO_FILE,
                    "notes": f"harness: median of {len(vals)} measured models in bucket {b} "
                             f"({', '.join(sorted(m for m, _ in vals))})"})
    with CURATED.open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=CUR_COLS, extrasaction="ignore")
        w.writeheader()
        w.writerows(keep + out)
    print(f"wrote {len(rows)} measured rows, {len(out)} curated retention rows ({len(keep)} hand rows kept)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
