"""Build Q4_K_M vs Q8_0 response pairs for pairwise LLM judging (Arena-Hard style).

Inputs are the per-prompt IFEval responses that the ifeval workflow already produced on GitHub-hosted
runners (Q8_0: run 47686575302, Q4_K_M: run 48226983155; same HF repo per model, greedy decoding,
max 1280 new tokens). No new generation.

  python build_pairs.py --q8 DIR --q4 DIR --out paper-acl/generated/qjudge [--per-model 80] [--controls 48]

Writes pairs.jsonl.gz (sampled differing pairs + identical-pair placebo controls) and pairs_stats.json
(per model: prompts matched, share byte-identical after removing think blocks, lengths, IFEval pass
counts). Sampling is stratified by model with a fixed seed so every model counts equally.
"""
from __future__ import annotations

import argparse
import gzip
import json
import random
import re
from collections import defaultdict
from pathlib import Path

THINK = re.compile(r"<think>.*?(</think>|$)", re.S)
SEED = 20261214


def clean(text: str) -> str:
    return THINK.sub("", text or "").strip()


def load(root: Path) -> dict[str, dict[int, dict]]:
    """model_id -> IFEval key -> row (pooled over shards)."""
    by: dict[str, dict[int, dict]] = defaultdict(dict)
    meta: dict[str, dict] = {}
    for f in sorted(root.rglob("*.json")):
        try:
            d = json.loads(f.read_text())
        except Exception:  # noqa: BLE001 - partial artifacts
            continue
        if "rows" not in d or d.get("limit"):
            continue
        for r in d["rows"]:
            by[d["model_id"]][int(r["key"])] = r
        meta[d["model_id"]] = {k: d.get(k) for k in ("repo", "file", "quant", "llama_build", "chat_template", "max_tokens")}
    return by, meta


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--q8", required=True)
    ap.add_argument("--q4", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--per-model", type=int, default=80)
    ap.add_argument("--controls", type=int, default=48, help="identical-response placebo pairs (judge should say tie)")
    a = ap.parse_args(argv)

    from datasets import load_dataset
    prompts = {int(r["key"]): r["prompt"] for r in load_dataset("google/IFEval", split="train")}

    q8, m8 = load(Path(a.q8))
    q4, m4 = load(Path(a.q4))
    models = sorted(set(q8) & set(q4))
    rng = random.Random(SEED)
    pairs, stats, ident_pool = [], {}, []
    for mid in models:
        keys = sorted(set(q8[mid]) & set(q4[mid]))
        diff, same = [], []
        for k in keys:
            a8, a4 = clean(q8[mid][k]["response"]), clean(q4[mid][k]["response"])
            (same if a8 == a4 else diff).append(k)
        L8 = [len(clean(q8[mid][k]["response"])) for k in keys]
        L4 = [len(clean(q4[mid][k]["response"])) for k in keys]
        stats[mid] = {
            "n_matched": len(keys), "n_identical": len(same), "n_differ": len(diff),
            "share_identical": round(len(same) / max(1, len(keys)), 4),
            "mean_chars_q8": round(sum(L8) / max(1, len(L8)), 1), "mean_chars_q4": round(sum(L4) / max(1, len(L4)), 1),
            "ifeval_strict_q8": sum(q8[mid][k]["prompt_strict"] for k in keys),
            "ifeval_strict_q4": sum(q4[mid][k]["prompt_strict"] for k in keys),
            "q8": m8.get(mid), "q4": m4.get(mid),
        }
        take = sorted(rng.sample(diff, min(a.per_model, len(diff))))
        stats[mid]["n_sampled"] = len(take)
        for k in take:
            pairs.append({"pair_id": f"{mid}#{k}", "model_id": mid, "key": k, "kind": "differ",
                          "prompt": prompts[k], "q8": clean(q8[mid][k]["response"]), "q4": clean(q4[mid][k]["response"]),
                          "q8_strict": bool(q8[mid][k]["prompt_strict"]), "q4_strict": bool(q4[mid][k]["prompt_strict"]),
                          "q8_finish": q8[mid][k].get("finish"), "q4_finish": q4[mid][k].get("finish")})
        ident_pool += [(mid, k) for k in same]
    for mid, k in sorted(rng.sample(ident_pool, min(a.controls, len(ident_pool)))):
        r = clean(q8[mid][k]["response"])
        pairs.append({"pair_id": f"{mid}#{k}#ctrl", "model_id": mid, "key": k, "kind": "identical_control",
                      "prompt": prompts[k], "q8": r, "q4": r,
                      "q8_strict": bool(q8[mid][k]["prompt_strict"]), "q4_strict": bool(q4[mid][k]["prompt_strict"]),
                      "q8_finish": q8[mid][k].get("finish"), "q4_finish": q4[mid][k].get("finish")})
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    with gzip.open(out / "pairs.jsonl.gz", "wt") as f:
        for p in pairs:
            f.write(json.dumps(p, ensure_ascii=False) + "\n")
    tot = {k: sum(s[k] for s in stats.values()) for k in ("n_matched", "n_identical", "n_differ", "n_sampled")}
    summary = {"seed": SEED, "per_model": a.per_model, "n_models": len(models), "n_pairs": len(pairs),
               "n_controls": sum(p["kind"] == "identical_control" for p in pairs), "totals": tot,
               "share_identical_pooled": round(tot["n_identical"] / max(1, tot["n_matched"]), 4),
               "q8_only": sorted(set(q8) - set(q4)), "q4_only": sorted(set(q4) - set(q8)), "models": stats}
    (out / "pairs_stats.json").write_text(json.dumps(summary, indent=1))
    print(json.dumps({k: v for k, v in summary.items() if k != "models"}, indent=1))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
