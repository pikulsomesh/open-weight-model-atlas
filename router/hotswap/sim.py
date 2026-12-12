"""Trace-driven simulation of residency policies and prefetch over XSB sessions.

    python -m router.hotswap.sim --sessions xsb_assets/sessions.jsonl --out sim.json \
        [--profile router/hotswap/measured_profile.json] [--budgets 6 8 12 16 24] [--think-s 5]

Same planner, engine and SlotManager as the real runs; workers are mocks whose load and run
times come from the kit (estimates) or the measured profile, in virtual time. Swap cost only:
answer quality is not simulated (it does not depend on the policy, only on the memory strategy).
"""
from __future__ import annotations

import argparse
import json
import statistics as stx
import tempfile
from pathlib import Path

from .engine import Engine, plan_keys
from .kit import load_kit
from .slots import POLICIES, Markov


def fake_assets(d: Path) -> dict:
    (d / "a").mkdir(parents=True, exist_ok=True)
    for n in ("img.png", "aud.flac"):
        (d / "a" / n).write_bytes(b"x")
    return {"image": str(d / "a" / "img.png"), "audio": str(d / "a" / "aud.flac")}


def simulate(sessions: list[dict], policy: str, prefetch: str, budget: float, think_s: float,
             profile: str | None, memory: str = "packet", warmup: int = 0) -> dict:
    kit = load_kit(profile=profile, budget_gb=budget)
    with tempfile.TemporaryDirectory() as td:
        files = fake_assets(Path(td))
        eng = Engine.create(mode="sim", policy=policy, prefetch=prefetch, memory=memory, kit=kit,
                            sessions_dir=Path(td) / "s", log=lambda m: None, markov=Markov())
        per_s, loads, hits, waits, over, unsupported = [], 0.0, [], 0.0, 0, 0
        fos = []
        turn_keys = [plan_keys(eng, t["text"], [x["kind"] for x in t.get("attach", [])])
                     for s in sessions for t in s["turns"]] if policy == "belady" else []
        n = 0
        for i, s in enumerate(sessions):
            t0 = eng.clock()
            for turn in s["turns"]:
                atts = [{"kind": x["kind"], "path": files[x["kind"]]} for x in turn.get("attach", [])]
                n += 1
                if policy == "belady":       # the oracle sees every later turn
                    eng.lookahead = [k for ks in turn_keys[n:] for k in ks]
                r = eng.turn(s["id"], turn["text"], atts)
                for st in r.steps:
                    unsupported += bool(st.error)
                    loads += st.load_s
                    waits += st.waited_preload_s
                    hits += st.hits
                    if st.first_output_s is not None:
                        fos.append(st.first_output_s)
                if eng.slots.used_gb > eng.kit.usable_gb + 1e-6:
                    over += 1
                eng.idle_prefetch()
                eng.clock.advance(think_s)
            if i >= warmup:
                per_s.append(eng.clock() - t0 - think_s * len(s["turns"]))
        eng.close()
    return {"policy": policy, "prefetch": prefetch, "budget_gb": budget, "think_s": think_s,
            "usable_gb": kit.usable_gb, "session_median_s": stx.median(per_s), "session_mean_s": stx.fmean(per_s),
            "total_s": sum(per_s), "load_s": loads, "preload_wait_s": waits,
            "hit_rate": sum(hits) / max(len(hits), 1), "n_loads": sum(1 for h in hits if not h),
            "first_output_median_s": stx.median(fos) if fos else None, "over_budget_turns": over,
            "failed_steps": unsupported}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--sessions", type=Path, required=True)
    ap.add_argument("--profile", default=None)
    ap.add_argument("--budgets", type=float, nargs="+", default=[8, 12, 16, 24, 32])
    ap.add_argument("--think-s", type=float, default=5.0)
    ap.add_argument("--policies", nargs="+", default=[p for p in POLICIES])
    ap.add_argument("--prefetch", nargs="+", default=["none", "warm", "preload"])
    ap.add_argument("--out", type=Path, required=True)
    a = ap.parse_args()
    ss = [json.loads(x) for x in a.sessions.read_text().splitlines() if x.strip()]
    rows = []
    for b in a.budgets:
        for pol in a.policies:
            for pf in a.prefetch:
                if pol == "cold" and pf == "preload":
                    continue
                r = simulate(ss, pol, pf, b, a.think_s, a.profile)
                rows.append(r)
                print(f"{b:>4} GB {pol:6s} {pf:7s} total {r['total_s']:8.0f} s  load {r['load_s']:7.0f} s  "
                      f"hit {r['hit_rate']:.2f}  loads {r['n_loads']:4d}  session median {r['session_median_s']:.0f} s  "
                      f"failed steps {r['failed_steps']}", flush=True)
    a.out.write_text(json.dumps({"sessions": len(ss), "profile": a.profile, "rows": rows}, indent=1))


if __name__ == "__main__":
    main()
