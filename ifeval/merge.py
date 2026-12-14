"""Pool IFEval shard JSONs into one row per model (complete shard sets only) and compare with
the PUBLISHED value in ifeval/models.yaml.

  python ifeval/merge.py results_dir out.csv

score = mean of prompt-level and instruction-level strict accuracy (the Open LLM Leaderboard v2
"IFEval" convention); the four lm-eval accuracies are kept too. 95% CIs: bootstrap over prompts
(2,000 resamples, seed 0). delta = measured - published, in points of accuracy.
"""
from __future__ import annotations

import csv
import json
import random
import sys
from collections import defaultdict
from pathlib import Path

import yaml

HERE = Path(__file__).resolve().parent


def score(rows: list[dict]) -> dict:
    ps = sum(r["prompt_strict"] for r in rows) / len(rows)
    inst = [x for r in rows for x in r["inst_strict"]]
    pl = sum(r["prompt_loose"] for r in rows) / len(rows)
    il = [x for r in rows for x in r["inst_loose"]]
    return {"prompt_strict": ps, "inst_strict": sum(inst) / len(inst), "prompt_loose": pl,
            "inst_loose": sum(il) / len(il), "score": (ps + sum(inst) / len(inst)) / 2}


def main() -> int:
    src, out = Path(sys.argv[1]), Path(sys.argv[2])
    cfg = {m["model_id"]: m for m in yaml.safe_load((HERE / "models.yaml").read_text())["models"]}
    by = defaultdict(list)
    for p in sorted(src.rglob("*.json")):
        try:
            d = json.loads(p.read_text())
        except Exception:  # noqa: BLE001
            continue
        if "rows" in d and not d.get("limit"):
            by[d["model_id"]].append(d)
    fields = ["model_id", "source", "published", "measured", "ci95_lo", "ci95_hi", "delta_pts",
              "prompt_strict", "inst_strict", "prompt_loose", "inst_loose", "n_prompts", "truncated_pct",
              "mean_tokens", "variant_repo", "variant_file", "quant", "chat_template", "max_tokens",
              "llama_build", "machine_id", "date_utc", "run_url", "evidence_level", "settings", "revision"]
    items = {}
    rows_out = []
    for mid, parts in sorted(by.items()):
        n = int(parts[0]["shard"].split("/")[1])
        shards = {p["shard"] for p in parts}
        if len(shards) != n:
            print(f"{mid}: {len(shards)}/{n} shards, skipped", file=sys.stderr)
            continue
        rows = sorted((r for p in parts for r in p["rows"]), key=lambda r: r["i"])
        s = score(rows)
        rng = random.Random(0)
        boots = sorted(score([rows[rng.randrange(len(rows))] for _ in rows])["score"] for _ in range(2000))
        m = cfg.get(mid, {})
        pub = m.get("published")
        p0 = parts[0]
        rows_out.append({
            "model_id": mid, "source": m.get("source", ""), "published": pub,
            "measured": round(s["score"], 4), "ci95_lo": round(boots[49], 4), "ci95_hi": round(boots[1949], 4),
            "delta_pts": round(100 * (s["score"] - pub), 1) if pub is not None else "",
            **{k: round(v, 4) for k, v in s.items() if k != "score"},
            "n_prompts": len(rows), "truncated_pct": round(100 * sum(r["finish"] == "length" for r in rows) / len(rows), 1),
            "mean_tokens": round(sum(r["tokens"] for r in rows) / len(rows)),
            "variant_repo": p0["repo"], "variant_file": p0["file"], "quant": p0["quant"],
            "chat_template": "on" if p0["chat_template"] else "off", "max_tokens": p0["max_tokens"],
            "llama_build": p0["llama_build"], "machine_id": p0["machine_id"], "date_utc": max(p["date_utc"] for p in parts),
            "run_url": p0["run_url"], "evidence_level": "MEASURED", "revision": p0.get("revision", ""),
            "settings": "google/IFEval 541 prompts, 0-shot, greedy, "
                        + (f"transformers {p0['quant']} generate" if p0["quant"] in ("FP32", "BF16") else f"llama.cpp llama-server {p0['quant']}")
                        + ", lm-eval IFEval checker; score = mean(prompt strict, instruction strict)"})
    out.parent.mkdir(parents=True, exist_ok=True)
    for mid, parts in sorted(by.items()):
        rows = sorted((r for p in parts for r in p["rows"]), key=lambda r: r["i"])
        items[mid] = [[r["i"], int(r["prompt_strict"]), sum(r["inst_strict"]), len(r["inst_strict"]), r["finish"] == "length",
                       r["tokens"]] for r in rows]
    if items:   # per-prompt results for paired tests: [i, prompt_strict, inst_strict_correct, n_inst, truncated, tokens]
        import gzip
        with gzip.open(out.with_name(out.stem.replace("ifeval_recheck", "ifeval_items") + ".json.gz"), "wt") as fh:
            json.dump(items, fh)
    with open(out, "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=fields)
        w.writeheader()
        w.writerows(rows_out)
    print(f"{len(rows_out)} models -> {out}")
    print("IFEVAL_CSV_BEGIN")
    print(out.read_text(), end="")
    print("IFEVAL_CSV_END")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
