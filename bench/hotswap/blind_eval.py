"""Score planners on the blind requests (bench/hotswap/blind/README.md).

    python -m bench.hotswap.blind_eval --half dev --planners rules --show
    python -m bench.hotswap.blind_eval --half test --planners rules llm --out out/blind_test.json

A plan is correct when its routes match the gold list, or one of gold_alt, in the same order.
With a test half, only totals are printed and saved, so the test half stays unseen.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

from bench.hotswap.aggregate import boot, wilson
from bench.hotswap.plan_eval import f1, make_planner
from router.hotswap.planner import OUTPUT_KIND
from router.hotswap.session import Artifact, Session

HERE = Path(__file__).parent / "blind"


def session_for(item: dict) -> Session | None:
    """A one-exchange session whose last assistant turn came from `prev_route`."""
    route = item.get("prev_route")
    if not route:
        return None
    s = Session("blind")
    kind = OUTPUT_KIND.get(route)
    arts = [Artifact(id="a1", kind=kind, ref="artifacts/a1", surrogate_text="earlier output")] if kind else []
    s.add_turn("user", "(earlier request)")
    s.add_turn("assistant", "" if kind else "Earlier answer.", route=route, artifacts=arts)
    return s


def evaluate(planner, items: list[dict]) -> tuple[dict, list[dict]]:
    rows = []
    for it in items:
        p = planner.plan(it["text"], it["attachments"], session_for(it))
        golds = [it["gold"], *it.get("gold_alt", [])]
        pred = p.routes()
        rows.append({"id": it["id"], "pred": pred, "gold": it["gold"], "ok": pred in golds,
                     "f1": max(f1(pred, g) for g in golds), "len": len(it["gold"]), "tricky": it["tricky"],
                     "follow_up": bool(it.get("prev_route")), "ms": p.latency_ms, "fallback": "fallback" in p.planner})
    n, k = len(rows), sum(r["ok"] for r in rows)

    def acc(sel):
        xs = [r["ok"] for r in rows if sel(r)]
        return {"right": sum(xs), "n": len(xs)}
    return {"n": n, "exact": k / n, "exact_ci95": wilson(k, n), "step_f1": sum(r["f1"] for r in rows) / n,
            "step_f1_ci95": boot([r["f1"] for r in rows]),
            "by_steps": {str(i): acc(lambda r, i=i: r["len"] == i) for i in (1, 2, 3)},
            "tricky": acc(lambda r: r["tricky"]), "follow_up": acc(lambda r: r["follow_up"]),
            "fallbacks": sum(r["fallback"] for r in rows),
            "median_ms": sorted(r["ms"] for r in rows)[n // 2]}, rows


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--half", choices=["dev", "dev2", "test", "test2"], required=True)
    ap.add_argument("--planners", nargs="+", default=["rules"])
    ap.add_argument("--show", action="store_true", help="print wrong plans (dev halves only)")
    ap.add_argument("--out", type=Path)
    a = ap.parse_args()
    raw = (HERE / f"{a.half}.jsonl").read_bytes()
    items = [json.loads(x) for x in raw.decode().splitlines() if x.strip()]
    res = {"half": a.half, "sha256": hashlib.sha256(raw).hexdigest(), "planners": {}}
    for name in a.planners:
        planner, close = make_planner(name)
        summary, rows = evaluate(planner, items)
        close()
        res["planners"][name] = summary
        print(name, json.dumps(summary), flush=True)
        if a.show and a.half.startswith("dev"):
            text = {i["id"]: i for i in items}
            for r in rows:
                if not r["ok"]:
                    i = text[r["id"]]
                    print(f"  {r['id']} {i['text'][:300]!r} att={i['attachments']} prev={i['prev_route']}\n"
                          f"      pred={r['pred']}\n      gold={r['gold']}")
    if a.out:
        a.out.parent.mkdir(parents=True, exist_ok=True)
        a.out.write_text(json.dumps(res, indent=1) + "\n")


if __name__ == "__main__":
    main()
