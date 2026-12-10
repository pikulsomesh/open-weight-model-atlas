"""Summarize scored XSB turns per configuration: retention, task quality, routing, latency, memory.

    python -m bench.hotswap.aggregate --scores scored/scores.jsonl --out bench/hotswap/results/<tag>

Writes summary.json and report.md. Intervals: Wilson 95% for rates, bootstrap 95% (2k) for means.
"""
from __future__ import annotations

import argparse
import json
import math
import random
import statistics as stx
from collections import defaultdict
from pathlib import Path


def wilson(k: int, n: int, z: float = 1.96) -> tuple[float, float]:
    if n == 0:
        return (float("nan"), float("nan"))
    p = k / n
    d = 1 + z * z / n
    c = p + z * z / (2 * n)
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n))
    return ((c - h) / d, (c + h) / d)


def boot(xs: list[float], b: int = 2000, seed: int = 0) -> tuple[float, float]:
    if len(xs) < 2:
        return (float("nan"), float("nan"))
    r = random.Random(seed)
    ms = sorted(stx.fmean(r.choices(xs, k=len(xs))) for _ in range(b))
    return (ms[int(0.025 * b)], ms[int(0.975 * b) - 1])


def cfg_key(c: dict) -> str:
    return f"{c['policy']}+{c['prefetch']} / mem={c['memory']} / plan={c['planner']}" + (f" / {c['budget_gb']}GB" if c.get("budget_gb") else "")


def swaps_between(turns: list[dict], probe_idx: int) -> int:
    """Model loads (cache misses) after the first turn and before the probe turn."""
    return sum(sum(1 for h in t["latency"]["hits"] if not h) for t in turns[1:probe_idx])


def summarize(rows: list[dict]) -> dict:
    out = {"n_turns": len(rows), "n_sessions": len({r["session"] for r in rows})}
    pr = [r["checks"].get("probe") for r in rows if r["probe"] and r["checks"].get("probe") is not None]
    out["probe_acc"] = {"mean": stx.fmean(pr) if pr else None, "n": len(pr), "ci95": wilson(int(sum(pr)), len(pr))}
    out["route_exact"] = {"mean": stx.fmean(r["route_exact"] for r in rows), "n": len(rows),
                          "ci95": wilson(sum(r["route_exact"] for r in rows), len(rows))}
    metrics = defaultdict(list)
    for r in rows:
        for k, v in r["checks"].items():
            if isinstance(v, (int, float)) and not k.endswith("_error"):
                metrics[k].append(float(v))
    out["checks"] = {k: {"mean": stx.fmean(v), "n": len(v), "ci95": boot(v)} for k, v in sorted(metrics.items())}
    tot = [r["latency"]["total_s"] for r in rows]
    load = [r["latency"]["load_s"] for r in rows]
    fo = [r["latency"]["first_output_s"] for r in rows if r["latency"]["first_output_s"] is not None]
    hits = [h for r in rows for h in r["latency"]["hits"]]
    out["latency"] = {"turn_total_median_s": stx.median(tot), "turn_total_p90_s": sorted(tot)[int(0.9 * (len(tot) - 1))],
                      "turn_total_sum_s": sum(tot), "load_sum_s": sum(load), "load_share": sum(load) / max(sum(tot), 1e-9),
                      "first_output_median_s": stx.median(fo) if fo else None,
                      "resident_hit_rate": sum(hits) / max(len(hits), 1), "n_loads": sum(1 for h in hits if not h)}
    by_s = defaultdict(float)
    for r in rows:
        by_s[r["session"]] += r["latency"]["total_s"]
    out["latency"]["session_median_s"] = stx.median(by_s.values())
    pk = [r["peak_rss_gb"] for r in rows if r.get("peak_rss_gb")]
    out["memory"] = {"peak_rss_max_gb": max(pk) if pk else None, "peak_rss_median_gb": stx.median(pk) if pk else None,
                     "available_min_gb": min((r["available_min_gb"] for r in rows if r.get("available_min_gb") is not None), default=None)}
    out["errors"] = sum(len(r["errors"]) for r in rows)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--scores", type=Path, nargs="+", required=True)
    ap.add_argument("--out", type=Path, required=True)
    a = ap.parse_args()
    rows = [json.loads(x) for p in a.scores for x in p.read_text().splitlines() if x.strip()]
    by_cfg = defaultdict(list)
    for r in rows:
        by_cfg[cfg_key(r["config"])].append(r)
    summ = {"configs": {}, "machines": sorted({r["machine"]["cpu"] for r in rows})}
    for k, rs in sorted(by_cfg.items()):
        s = summarize(rs)
        s["by_template"] = {t: summarize([r for r in rs if r["template"] == t]) for t in sorted({r["template"] for r in rs})}
        # retention vs swaps since the fact was stated
        sess = defaultdict(list)
        for r in rs:
            sess[r["session"]].append(r)
        curve = defaultdict(list)
        for turns in sess.values():
            turns.sort(key=lambda r: r["turn"])
            for i, t in enumerate(turns):
                if t["probe"] and t["checks"].get("probe") is not None:
                    curve[swaps_between(turns, i)].append(t["checks"]["probe"])
        s["probe_by_swaps"] = {str(n): {"mean": stx.fmean(v), "n": len(v)} for n, v in sorted(curve.items())}
        summ["configs"][k] = s
    a.out.mkdir(parents=True, exist_ok=True)
    (a.out / "summary.json").write_text(json.dumps(summ, indent=1))
    lines = ["| Config | Sessions | Probe acc. (95% CI) | Route exact | Turn median s | Load share | Hit rate | Peak RSS GB |",
             "|---|---|---|---|---|---|---|---|"]
    for k, s in summ["configs"].items():
        p = s["probe_acc"]
        pa = f"{p['mean']:.2f} ({p['ci95'][0]:.2f}–{p['ci95'][1]:.2f}), n={p['n']}" if p["mean"] is not None else "–"
        lines.append(f"| {k} | {s['n_sessions']} | {pa} | {s['route_exact']['mean']:.2f} | "
                     f"{s['latency']['turn_total_median_s']:.1f} | {s['latency']['load_share']:.2f} | "
                     f"{s['latency']['resident_hit_rate']:.2f} | {s['memory']['peak_rss_max_gb'] or float('nan'):.2f} |")
    lines += ["", "Task checks per config (mean, n):", ""]
    for k, s in summ["configs"].items():
        lines.append(f"- **{k}**: " + "; ".join(f"{m} {v['mean']:.3f} (n={v['n']})" for m, v in s["checks"].items()))
    (a.out / "report.md").write_text("\n".join(lines) + "\n")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
