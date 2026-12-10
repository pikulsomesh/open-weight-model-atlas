"""Hot-swap router results for the site's Findings page.

Reads the cross-modal session benchmark (XSB) results written by bench/hotswap (summary.json,
plans_mnms.json in one run directory), the simulation sweep (bench/hotswap/results/sim_measured.json)
and the measured swap costs (router/hotswap/measured_profile.json), and writes a slim
site/data/router.json. It copies numbers only; nothing is recomputed here.

    python tools/build_router_findings.py [run_dir] [site/data/router.json]

Default run_dir = the newest bench/hotswap/results/run*/ that has summary.json and plans_mnms.json
with all memory configs. Skips with a message (exit 0) when no such run exists.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RES = ROOT / "bench/hotswap/results"
MEM = ("none", "last", "packet", "full")


def key(policy="cost+warm", mem="packet", plan="rules"):
    return f"{policy} / mem={mem} / plan={plan}"


def pick_run() -> Path | None:
    runs = []
    for d in RES.glob("run*/"):
        s = d / "summary.json"
        if not (s.exists() and (d / "plans_mnms.json").exists()):
            continue
        cfg = json.loads(s.read_text()).get("configs", {})
        if all(key(mem=m) in cfg for m in MEM):
            runs.append(d)
    return max(runs, key=lambda d: int(d.name[3:]) if d.name[3:].isdigit() else 0) if runs else None


def r(x, k=3):
    return None if x is None else round(float(x), k)


def main(argv: list[str]) -> int:
    run = Path(argv[1]) if len(argv) > 1 and argv[1] else pick_run()
    out_p = Path(argv[2]) if len(argv) > 2 else ROOT / "site/data/router.json"
    if run is None or not (run / "summary.json").exists():
        print("no complete hot-swap benchmark run found; router.json not built")
        return 0
    S = json.loads((run / "summary.json").read_text())
    P = json.loads((run / "plans_mnms.json").read_text())
    sim_p, prof_p = RES / "sim_measured.json", ROOT / "router/hotswap/measured_profile.json"
    sim = json.loads(sim_p.read_text()) if sim_p.exists() else None
    prof = json.loads(prof_p.read_text()) if prof_p.exists() else {}

    configs = []
    for name, c in S["configs"].items():
        pol, mem, plan = [p.split("=")[-1].strip() for p in name.split("/")]
        lat, m = c.get("latency", {}), c.get("memory", {})
        configs.append({
            "name": name, "policy": pol, "memory": mem, "planner": plan, "sessions": c.get("n_sessions"), "turns": c.get("n_turns"),
            "probe": r(c["probe_acc"]["mean"]), "probe_ci": [r(v) for v in c["probe_acc"]["ci95"]], "probe_n": c["probe_acc"]["n"],
            "route_exact": r(c["route_exact"]["mean"]), "n_loads": lat.get("n_loads"), "hit_rate": r(lat.get("resident_hit_rate")),
            "load_share": r(lat.get("load_share")), "turn_median_s": r(lat.get("turn_total_median_s"), 1),
            "session_median_s": r(lat.get("session_median_s"), 1), "peak_rss_gb": r(m.get("peak_rss_max_gb"), 2),
            "errors": c.get("errors", 0),
            "checks": {k: {"mean": r(v["mean"]), "n": v["n"]} for k, v in (c.get("checks") or {}).items()},
        })
    planners = {k: {"exact": r(v["exact_seq"]), "exact_ci": [r(x) for x in v["exact_seq_ci95"]], "tool_f1": r(v["tool_f1"]),
                    "tool_f1_ci": [r(x) for x in v["tool_f1_ci95"]], "median_ms": r(v["median_ms"], 1),
                    "by_len": {kk: r(vv) for kk, vv in (v.get("by_len") or {}).items()}}
                for k, v in P["planners"].items()}
    sim_rows = [{k: (r(v, 1) if isinstance(v, float) else v) for k, v in row.items()
                 if k in ("policy", "prefetch", "budget_gb", "usable_gb", "total_s", "load_s", "n_loads", "hit_rate", "failed_steps",
                          "session_median_s")} for row in (sim or {}).get("rows", [])]
    out = {
        "schema": "atlas-router/0.1", "run": run.name, "machines": S.get("machines", []),
        "sources": {"summary": str((run / "summary.json").relative_to(ROOT)), "plans": str((run / "plans_mnms.json").relative_to(ROOT)),
                    "sim": str(sim_p.relative_to(ROOT)) if sim else None, "profile": str(prof_p.relative_to(ROOT)) if prof else None},
        "configs": configs,
        "planner_test": {"dataset": P.get("dataset"), "split": P.get("split"), "n": P.get("n"), "planners": planners},
        "sim": {"sessions": (sim or {}).get("sessions"), "rows": sim_rows},
        "profile": {k: {kk: r(vv, 2) for kk, vv in v.items()} for k, v in prof.items()},
        "caveats": [
            "XSB (60 sessions, 240 turns) is the development set of the rule planner, so its 240/240 routing does not show how "
            "routing generalizes; m&m's (101 requests) is the held-out planner test.",
            "Sessions are short (3 to 5 turns) and written by the author from templates; probes check recall of planted facts.",
            "GitHub runners mixed CPU types within the run, so timings are not comparable between configurations.",
            "Several per-task checks have small n (8 to 30).",
        ],
    }
    out_p.write_text(json.dumps(out, separators=(",", ":"), ensure_ascii=False))
    print(f"wrote {out_p} ({out_p.stat().st_size / 1024:.0f} KB) from {run.relative_to(ROOT)}: {len(configs)} configs")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
