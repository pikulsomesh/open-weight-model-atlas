"""Pool qeval job outputs into committed CSVs (no model responses; those stay in the run's artifacts).

  python qeval/merge.py all-results docs/reports/qeval <run_id>

Writes, for each task in the inputs:
  <task>_run<id>_items.csv.gz   one row per (model, quant, mode, item): score and task-specific fields
  <task>_run<id>_summary.csv    per (model, quant, mode): n, mean, 95% CI (Wilson for 0/1 scores, bootstrap otherwise)
  <task>_run<id>_paired.csv     per (model, mode, quant vs reference): paired delta, bootstrap CI, exact McNemar /
                                sign-test p, discordant counts (reference = BF16 if present, else Q8_0)
  <task>_run<id>_speed.csv      speed task only: one row per (model, quant, runner, test) with samples
  qeval_run<id>_provenance.json  one record per scored file (revisions, hashes, build, CPU, settings)
Prints the summary/paired CSVs between QEVAL_CSV_BEGIN/END so they survive a failed commit.
"""
from __future__ import annotations

import csv
import gzip
import io
import json
import math
import random
import sys
from collections import defaultdict
from pathlib import Path

REF_ORDER = ["BF16", "F16", "Q8_0"]
ITEM_FIELDS = ["prompt_strict", "prompt_loose", "base_pass", "plus_pass", "lang", "cs", "subject", "gold", "pred",
               "cat", "n_calls", "error", "json_parsed", "exact", "field_acc", "task_kind", "length", "hay",
               "invalid", "prompt_tokens",
               "finish", "tokens", "forced", "reasoning_chars", "s"]


def wilson(k: float, n: int, z: float = 1.96) -> tuple[float, float]:
    if n == 0:
        return float("nan"), float("nan")
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return c - h, c + h


def boot_ci(xs: list[float], reps: int = 4000, seed: int = 0) -> tuple[float, float]:
    if not xs:
        return float("nan"), float("nan")
    rng = random.Random(seed)
    n = len(xs)
    ms = sorted(sum(xs[rng.randrange(n)] for _ in range(n)) / n for _ in range(reps))
    return ms[int(0.025 * reps)], ms[int(0.975 * reps) - 1]


def binom_two_sided(k: int, n: int) -> float:
    """Exact two-sided binomial test at p = 0.5 (McNemar exact on discordant pairs / sign test)."""
    if n == 0:
        return 1.0
    pk = [math.comb(n, i) / 2 ** n for i in range(n + 1)]
    obs = pk[k]
    return min(1.0, sum(p for p in pk if p <= obs * (1 + 1e-9)))


def fmt(x, nd=4):
    return "" if x is None or (isinstance(x, float) and math.isnan(x)) else round(x, nd)


def main() -> int:
    src, dst, run_id = Path(sys.argv[1]), Path(sys.argv[2]), sys.argv[3]
    recs = []
    for p in sorted(src.rglob("*.json")):
        try:
            d = json.loads(p.read_text())
        except Exception:  # noqa: BLE001
            continue
        if "rows" in d and "task" in d:
            recs.append(d)
    dst.mkdir(parents=True, exist_ok=True)
    prov = [{k: v for k, v in d.items() if k != "rows"} for d in recs]
    (dst / f"qeval_run{run_id}_provenance.json").write_text(json.dumps(prov, indent=1))
    printed = io.StringIO()
    for task in sorted({d["task"] for d in recs}):
        tr = [d for d in recs if d["task"] == task]
        if task == "speed":
            buf = io.StringIO()
            w = csv.writer(buf)
            w.writerow(["model_id", "repo", "revision", "file", "file_sha256", "quant", "machine_id", "cpu_model", "test",
                        "n_prompt", "n_gen", "depth", "tok_s_mean", "tok_s_sd", "tok_s_samples", "ttft_s_median",
                        "ttft_s_samples", "flash_attn", "n_threads", "llama_build", "date_utc"])
            for d in tr:
                for r in d["rows"]:
                    tt = sorted(r.get("ttft_s_samples") or [])
                    w.writerow([d["model_id"], d["repo"], d["revision"], d["file"], d["file_sha256"], d["quant"],
                                d["env"]["machine_id"], d["env"]["cpu_model"], r["test"], r["n_prompt"], r["n_gen"],
                                r["depth"], fmt(r["tok_s_mean"], 3), fmt(r["tok_s_sd"], 3),
                                ";".join(f"{x:.3f}" for x in r.get("tok_s_samples") or []),
                                fmt(tt[len(tt) // 2], 3) if tt else "", ";".join(str(x) for x in tt),
                                r.get("flash_attn"), r.get("n_threads"), d["llama_build"], d["date_utc"]])
            (dst / f"speed_run{run_id}_speed.csv").write_text(buf.getvalue())
            printed.write(f"## speed\n{buf.getvalue()}\n")
            continue
        # items: dedupe by (model, quant, mode, item); keep the latest record (re-runs of failed shards)
        items: dict[tuple, dict] = {}
        meta: dict[tuple, dict] = {}
        failed: dict[tuple, dict] = defaultdict(dict)   # request/server failures, kept apart from quality
        for d in sorted(tr, key=lambda d: d["date_utc"]):
            if d.get("limit"):
                continue
            for r in d["rows"]:
                if r.get("score") is None:  # request error (flagged in the JSON); dropped from every pair
                    failed[(d["id"], d["quant"], d["mode"])][str(r["item"])] = r.get("error", "")
                    continue
                items[(d["id"], d["quant"], d["mode"], str(r["item"]))] = r
            meta[(d["id"], d["quant"], d["mode"])] = d
        with gzip.open(dst / f"{task}_run{run_id}_items.csv.gz", "wt", newline="") as fh:
            w = csv.writer(fh)
            w.writerow(["id", "model_id", "quant", "mode", "item", "score", *ITEM_FIELDS])
            for (mid, q, mode, item), r in sorted(items.items()):
                w.writerow([mid, meta[(mid, q, mode)]["model_id"], q, mode, item, r.get("score"),
                            *[r.get(k, "") for k in ITEM_FIELDS]])
        groups: dict[tuple, dict[str, float]] = defaultdict(dict)
        for (mid, q, mode, item), r in items.items():
            groups[(mid, q, mode)][item] = float(r.get("score") or 0.0)
        binary = all(v in (0.0, 1.0) for g in groups.values() for v in g.values())
        buf = io.StringIO()
        w = csv.writer(buf)
        w.writerow(["id", "model_id", "quant", "mode", "n", "mean", "ci95_lo", "ci95_hi", "truncated", "mean_tokens",
                    "repo", "revision", "file", "file_sha256", "llama_build", "cpu_models", "dataset_revision",
                    "n_failed", "failures", "n_invalid"])
        for key, g in sorted(groups.items()):
            d = meta[key]
            xs = list(g.values())
            lo, hi = wilson(sum(xs), len(xs)) if binary else boot_ci(xs)
            rows = [items[(*key, i)] for i in g]
            cpus = sorted({x["env"]["cpu_model"] for x in tr if (x["id"], x["quant"], x["mode"]) == key})
            w.writerow([key[0], d["model_id"], key[1], key[2], len(xs), fmt(sum(xs) / len(xs)), fmt(lo), fmt(hi),
                        sum(1 for r in rows if r.get("finish") == "length"),
                        fmt(sum(r.get("tokens") or 0 for r in rows) / len(rows), 1), d["repo"], d["revision"], d["file"],
                        d["file_sha256"], d["llama_build"], " | ".join(cpus), (d.get("dataset") or {}).get("revision", ""),
                        len(failed.get(key, {})), ";".join(sorted(set(failed.get(key, {}).values()))),
                        sum(1 for r in rows if r.get("invalid"))])
        (dst / f"{task}_run{run_id}_summary.csv").write_text(buf.getvalue())
        printed.write(f"## {task} summary\n{buf.getvalue()}\n")
        buf = io.StringIO()
        w = csv.writer(buf)
        w.writerow(["id", "model_id", "mode", "reference", "quant", "n_pairs", "ref_mean", "quant_mean", "delta",
                    "delta_ci95_lo", "delta_ci95_hi", "n_ref_only", "n_quant_only", "p_exact", "test"])
        by_model = defaultdict(dict)
        for (mid, q, mode), g in groups.items():
            by_model[(mid, mode)][q] = g
        for (mid, mode), qs in sorted(by_model.items()):
            ref = next((r for r in REF_ORDER if r in qs), None)
            if not ref:
                continue
            for q, g in sorted(qs.items()):
                if q == ref:
                    continue
                common = sorted(set(g) & set(qs[ref]))
                diffs = [g[i] - qs[ref][i] for i in common]
                if not diffs:
                    continue
                lo, hi = boot_ci(diffs, seed=1)
                ref_only = sum(1 for x in diffs if x < 0)
                q_only = sum(1 for x in diffs if x > 0)
                w.writerow([mid, meta[(mid, q, mode)]["model_id"], mode, ref, q, len(common),
                            fmt(sum(qs[ref][i] for i in common) / len(common)), fmt(sum(g[i] for i in common) / len(common)),
                            fmt(sum(diffs) / len(diffs)), fmt(lo), fmt(hi), ref_only, q_only,
                            fmt(binom_two_sided(min(ref_only, q_only), ref_only + q_only), 6),
                            "exact McNemar" if binary else "exact sign test on per-item differences"])
        (dst / f"{task}_run{run_id}_paired.csv").write_text(buf.getvalue())
        printed.write(f"## {task} paired\n{buf.getvalue()}\n")
    print("QEVAL_CSV_BEGIN")
    print(printed.getvalue())
    print("QEVAL_CSV_END")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
