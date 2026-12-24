"""Score all RAIL shards of each model with RAIL's own scorer and write two tables.

  python rail/merge.py RAIL all-results docs/reports/rail_run<id>

<prefix>.csv: per model file, the five capability scores as RAIL pools them (rule-based accuracy; B-AUC for
processing efficiency), their mean, and the mean's 95% interval (items resampled within each task). For a
sample (--limit-per-task) RAIL's item-weighted capabilities use each task's share of the full benchmark.
<prefix>_items.csv: per item, whether it was correct, so that two models can be compared on the same items.
A model with fewer than all 5,306 items, or with items that ended in an error, is marked complete=False. An
item longer than the server's 16,384-token context ends in an error and counts as wrong (gsm-mm-0013 so far).
"""
from __future__ import annotations

import csv
import json
import random
import shutil
import sys
from collections import defaultdict
from pathlib import Path

N_ITEMS = 5306
BOOT = 1000


def scores(scored: list[dict], aggregate, sizes: dict[str, int]) -> dict[str, float]:
    """Capability code -> score, pooled as in rail_eval.report but with full-benchmark task sizes as weights
    (the same number as RAIL's own report when every item was run)."""
    s = aggregate(scored)
    out = {}
    for c in s["capabilities"]:
        tasks = [t for t in s["tasks"] if t["capability_code"] == c["code"]]
        if c["pooling"] == "items":
            out[c["code"]] = sum(t["acc"] * sizes[t["code"]] for t in tasks) / sum(sizes[t["code"]] for t in tasks)
        else:
            out[c["code"]] = c["headline"]
    return out


def interval(scored: list[dict], aggregate, sizes: dict[str, int], n: int = BOOT, seed: int = 0) -> tuple[float, float] | None:
    by_task = defaultdict(list)
    for r in scored:
        by_task[r["task_code"]].append(r)
    rng = random.Random(seed)
    vals = []
    for _ in range(n):
        s = scores([r for rows in by_task.values() for r in rng.choices(rows, k=len(rows))], aggregate, sizes)
        if len(s) < 5:
            return None
        vals.append(sum(s.values()) / len(s))
    vals.sort()
    return vals[int(0.025 * n)], vals[int(0.975 * n) - 1]


def main(rail: str, src: str, prefix: str) -> int:
    root = Path(rail).resolve()
    sys.path.insert(0, str(root / "eval"))
    import run_rail_eval
    from rail_eval.data import count_by_task, load_items
    from rail_eval.report import aggregate

    sizes = count_by_task(load_items(str(root)))

    groups = defaultdict(list)
    for cfg in sorted(Path(src).rglob("run_config.json")):
        m = json.loads(cfg.read_text())["model"]
        groups[(m["model_id"], m["file"])].append(cfg.parent)
    rows, items = [], []
    for g, ((mid, fil), dirs) in enumerate(groups.items()):
        out = Path(src) / f"_merged{g}"
        out.mkdir()
        shutil.copy(dirs[0] / "run_config.json", out)
        for d in dirs:
            for p in d.glob("predictions*.jsonl"):
                # shards of different runs keep separate names
                shutil.copy(p, out / f"predictions_{len(list(out.iterdir()))}_{p.name}")
        sys.argv = ["run_rail_eval.py", "score", "--out", str(out), "--data", str(root)]
        run_rail_eval.main()
        scored = [json.loads(line) for line in (out / "scored.jsonl").open(encoding="utf-8")]
        s = json.loads((out / "summary.json").read_text())
        m, o = s["run"]["model"], s["overall"]
        caps, ci = scores(scored, aggregate, sizes), interval(scored, aggregate, sizes)
        rows.append({
            "model_id": mid, "file": fil, "repo": m["repo"], "revision": m["revision"], "mmproj": m["mmproj"],
            "n": o["n"], "errors": o["errors"], "complete": o["n"] == N_ITEMS and not o["errors"],
            "sample_per_task": s["run"].get("limit_per_task") or "all",
            "mean_of_5": sum(caps.values()) / 5 if len(caps) == 5 else "", "ci_lo": ci[0] if ci else "", "ci_hi": ci[1] if ci else "",
            **{c.replace("/", "_") + ("_bauc" if c == "Gs" else "_acc"): v for c, v in caps.items()},
            "item_accuracy": o["acc_micro"],
            "hit_token_cap": sum(bool(r.get("hit_max_new_tokens")) for r in scored),
            "s_per_item": round(o["gen_seconds"] / max(1, o["n"]), 1), "scoring": "RAIL rules, no LLM judge",
            "rail_ref": m["rail_ref"], "llama_ref": m["llama_ref"], "run_url": m["run_url"]})
        print(json.dumps(rows[-1]), flush=True)
        items += [{"model_id": mid, "file": fil, "id": r["id"], "task_code": r["task_code"],
                   "correct": round(float(r["correct"]), 4), "reason_len": r.get("reason_len"),
                   "error": bool(r.get("error"))} for r in scored]
    if not rows:
        raise SystemExit("no results")
    Path(prefix).parent.mkdir(parents=True, exist_ok=True)
    for path, table in ((f"{prefix}.csv", rows), (f"{prefix}_items.csv", items)):
        fields = list(dict.fromkeys(k for r in table for k in r))
        with open(path, "w", newline="") as fh:
            w = csv.DictWriter(fh, fieldnames=fields, lineterminator="\n")
            w.writeheader()
            w.writerows(table)
    return 0


if __name__ == "__main__":
    sys.exit(main(*sys.argv[1:4]))
