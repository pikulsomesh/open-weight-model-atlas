"""Run XSB sessions through the hot-swap engine and write one trace line per turn.

    python -m bench.hotswap.run --assets xsb_assets --shard 1/3 --policy cost --prefetch warm \
        --memory packet --planner rules --out results/cost-warm-packet-rules

Writes <out>/traces.jsonl (+ <out>/sessions/<id>/... with every artifact) and <out>/meta.json.
The engine stays up across sessions of a shard (as a long-running local kit would).
"""
from __future__ import annotations

import argparse
import json
import os
import platform
import subprocess
import time
from pathlib import Path

from router.hotswap.engine import Engine


def drop_caches() -> bool:
    try:
        subprocess.run("sync && echo 3 | sudo tee /proc/sys/vm/drop_caches >/dev/null", shell=True, check=True, timeout=60)
        return True
    except Exception:  # noqa: BLE001
        return False


def cpu_info() -> dict:
    model = ""
    flags = ""
    try:
        for line in Path("/proc/cpuinfo").read_text().splitlines():
            if line.startswith("model name") and not model:
                model = line.split(":", 1)[1].strip()
            if line.startswith("flags") and not flags:
                flags = line
    except OSError:
        pass
    import psutil
    return {"cpu": model or platform.processor(), "cores": os.cpu_count(),
            "ram_gb": round(psutil.virtual_memory().total / 1e9, 1),
            "fast_bf16": any(f in flags for f in ("avx512_bf16", "amx_bf16", "amx_tile"))}


def load_sessions(path: Path, shard: str | None, only: str | None) -> list[dict]:
    ss = [json.loads(x) for x in path.read_text().splitlines() if x.strip()]
    if only:
        keep = set(only.split(","))
        ss = [s for s in ss if s["template"] in keep or s["id"] in keep]
    if shard:
        k, n = map(int, shard.split("/"))
        ss = ss[k - 1::n]
    return ss


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--assets", type=Path, default=Path("xsb_assets"))
    ap.add_argument("--sessions", type=Path)
    ap.add_argument("--shard")
    ap.add_argument("--only", help="comma list of templates or session ids")
    ap.add_argument("--limit", type=int, default=0, help="max sessions (smoke)")
    ap.add_argument("--per-template", type=int, default=0, help="keep the first N sessions of each template")
    ap.add_argument("--policy", default="cost")
    ap.add_argument("--prefetch", default="warm")
    ap.add_argument("--memory", default="packet")
    ap.add_argument("--planner", default="rules")
    ap.add_argument("--budget-gb", type=float)
    ap.add_argument("--think-s", type=float, default=3.0, help="idle time between turns (idle prefetch runs here)")
    ap.add_argument("--mode", default="real", choices=["real", "mock", "sim"])
    ap.add_argument("--out", type=Path, required=True)
    a = ap.parse_args()
    a.out.mkdir(parents=True, exist_ok=True)
    assets = json.loads((a.assets / "assets.json").read_text())
    by_id = {it["id"]: it for k in ("coco", "audio", "docs") for it in assets.get(k, [])}
    ss = load_sessions(a.sessions or a.assets / "sessions.jsonl", a.shard, a.only)
    if a.per_template:
        cnt: dict = {}
        ss = [s for s in ss if cnt.setdefault(s["template"], []).append(1) or len(cnt[s["template"]]) <= a.per_template]
    if a.limit:
        ss = ss[: a.limit]
    dropped = drop_caches() if a.mode == "real" else False
    eng = Engine.create(mode=a.mode, policy=a.policy, prefetch=a.prefetch, memory=a.memory, planner=a.planner,
                        sessions_dir=a.out / "sessions", budget_gb=a.budget_gb,
                        log=lambda m: print(m, flush=True))
    meta = {"config": {k: getattr(a, k) for k in ("policy", "prefetch", "memory", "planner", "budget_gb", "think_s",
                                                    "shard", "only", "mode")},
            "machine": cpu_info(), "kit": eng.kit.version, "usable_gb": eng.kit.usable_gb,
            "caches_dropped_at_start": dropped, "sessions": [s["id"] for s in ss],
            "github_run_id": os.environ.get("GITHUB_RUN_ID"), "started": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())}
    (a.out / "meta.json").write_text(json.dumps(meta, indent=1))
    print(json.dumps(meta["machine"]), flush=True)
    tf = open(a.out / "traces.jsonl", "a")
    t_all = time.time()
    for s in ss:
        sid = s["id"]
        for ti, turn in enumerate(s["turns"]):
            atts = [{"kind": x["kind"], "path": str(a.assets / by_id[x["asset"]]["path"])} for x in turn.get("attach", [])]
            t0 = time.time()
            res = eng.turn(sid, turn["text"], atts, seed=hash(sid) % 1000)
            idle = eng.idle_prefetch()
            rec = {"session": sid, "template": s["template"], "turn": ti, "text": turn["text"], "gold": turn["gold"],
                   "gold_alt": turn.get("gold_alt", []), "probe": bool(turn.get("probe")), "checks": turn.get("checks", []), "facts": s.get("facts", {}),
                   "result": res.to_dict(), "idle_prefetch": idle, "wall_s": time.time() - t0,
                   "available_min_gb": eng.sampler.available_min_gb if eng.sampler else None}
            tf.write(json.dumps(rec, default=str) + "\n")
            tf.flush()
            routes = [st.route for st in res.steps]
            loads = [round(st.load_s, 1) for st in res.steps]
            errs = [st.error for st in res.steps if st.error]
            print(f"{sid} t{ti}: plan={routes} gold={turn['gold']} load={loads} total={res.total_s:.1f}s "
                  f"peak={res.peak_rss_gb or 0:.2f}GB resident={res.resident_after} {errs or ''}", flush=True)
            if a.think_s and a.mode == "real":
                time.sleep(a.think_s)
    tf.close()
    meta["wall_s"] = time.time() - t_all
    (a.out / "meta.json").write_text(json.dumps(meta, indent=1))
    eng.close()


if __name__ == "__main__":
    main()
