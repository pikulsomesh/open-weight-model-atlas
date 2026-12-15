"""Pool hosted-API shards into one row per (bench, model, mode, repeat) and one row per item.

  python nim/merge.py results_dir docs/reports/nim_run<id>.csv [nim_catalog.json]

IFEval score = mean(prompt-level strict, instruction-level strict), as in ifeval/merge.py, with a 95% bootstrap CI
over prompts (2,000 resamples, seed 0). GPQA = accuracy over 198 questions with a Wilson 95% interval, as in
gpqa/merge.py. A (bench, model, mode, repeat) whose shards do not cover every item is written with complete=0.
Item rows go to <out>_items.csv (correctness per item, for paired comparisons and repeat agreement).
"""
from __future__ import annotations

import csv
import io
import json
import math
import random
import sys
from collections import defaultdict
from pathlib import Path

FULL = {"ifeval": 541, "gpqa": 198}


def wilson(k: int, n: int, z: float = 1.96) -> tuple[float, float]:
    if n == 0:
        return float("nan"), float("nan")
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return c - h, c + h


def if_score(rows):
    ps = sum(r["prompt_strict"] for r in rows) / len(rows)
    inst = [x for r in rows for x in r["inst_strict"]]
    pl = sum(r["prompt_loose"] for r in rows) / len(rows)
    il = [x for r in rows for x in r["inst_loose"]]
    return dict(prompt_strict=ps, inst_strict=sum(inst) / len(inst), prompt_loose=pl, inst_loose=sum(il) / len(il),
                score=(ps + sum(inst) / len(inst)) / 2)


def main() -> int:
    src, dst = Path(sys.argv[1]), Path(sys.argv[2])
    cat = {}
    if len(sys.argv) > 3 and Path(sys.argv[3]).exists():
        cat = {c["id"]: c for c in json.loads(Path(sys.argv[3]).read_text())}
    g, meta = defaultdict(dict), {}
    for p in sorted(src.rglob("*.json")):
        try:
            d = json.loads(p.read_text())
        except Exception:  # noqa: BLE001
            continue
        if "rows" not in d or "bench" not in d:
            continue
        key = (d["bench"], d["model_id"], d["mode"], d["rep"])
        for r in d["rows"]:
            g[key][r.get("i", r.get("k"))] = r
        m = meta.setdefault(key, dict(d, errors=[], notes=set(), served=set(), shards=set(), limit=d["limit"]))
        m["errors"] += d["errors"]
        m["notes"].update(d["client_notes"])
        m["served"].update(d["served_model"])
        m["shards"].add(d["shard"])
        m["runs"] = sorted(set(m.get("runs", [])) | {d["run_url"]})   # resume: the run_url column lists every run pooled
        m["date_utc"] = max(m["date_utc"], d["date_utc"])
    buf, ibuf = io.StringIO(), io.StringIO()
    w, wi = csv.writer(buf), csv.writer(ibuf)
    w.writerow(["bench", "model_id", "api_id", "served_model", "api_created", "api_owned_by", "mode", "rep", "n",
                "complete", "score", "ci95_lo", "ci95_hi", "prompt_strict", "inst_strict", "prompt_loose",
                "inst_loose", "truncated", "forced", "think_seen", "median_tokens", "errors", "budget_tokens",
                "decoding", "thinking_requested", "thinking_kwargs_sent", "client_notes", "precision",
                "evidence_level", "machine_id", "date_utc", "run_url", "settings"])
    wi.writerow(["bench", "model_id", "mode", "rep", "item", "correct", "inst_frac", "finish", "tokens",
                 "reasoning_chars"])
    for key, items in sorted(g.items()):
        bench, mid, mode, rep = key
        rows = [items[i] for i in sorted(items)]
        m = meta[key]
        n = len(rows)
        complete = int(n == FULL[bench] and not m["limit"])
        sc = {}
        if bench == "ifeval":
            sc = if_score(rows)
            rng = random.Random(0)
            boots = sorted(if_score([rows[rng.randrange(n)] for _ in range(n)])["score"] for _ in range(2000))
            lo, hi, score = boots[49], boots[1949], sc["score"]
        else:
            k = sum(r["correct"] for r in rows)
            score, (lo, hi) = k / n, wilson(k, n)
        toks = sorted(r["tokens"] for r in rows)
        c = cat.get(m["api_id"], {})
        settings = (f"NVIDIA hosted API ({m['api_base']}), {m['api_id']}; precision as served (not disclosed); "
                    + ("google/IFEval 541 prompts, 0-shot, greedy, max 1280 tokens, lm-eval IFEval checker; "
                       "score = mean(prompt strict, instruction strict)" if bench == "ifeval" else
                       f"GPQA Diamond 198, simple-evals zero-shot CoT, options shuffled (seed 1000+k), greedy, "
                       f"budget {m['budget_tokens']} tokens, mode {mode}; no letter = wrong")
                    + f"; thinking requested={m['thinking_requested']}")
        w.writerow([bench, mid, m["api_id"], ";".join(sorted(m["served"])), c.get("created", ""), c.get("owned_by", ""),
                    mode, rep, n, complete, round(score, 4), round(lo, 4), round(hi, 4),
                    *(round(sc[x], 4) if sc else "" for x in ("prompt_strict", "inst_strict", "prompt_loose",
                                                               "inst_loose")),
                    sum(1 for r in rows if r["finish"] == "length"), sum(1 for r in rows if r.get("forced")),
                    sum(1 for r in rows if r["reasoning_chars"]), toks[n // 2] if toks else "", len(m["errors"]),
                    m["budget_tokens"], json.dumps(m["decoding"]), m["thinking_requested"], m["thinking_kwargs_sent"],
                    " | ".join(sorted(m["notes"]))[:400], m["precision"], "MEASURED", m["machine_id"], m["date_utc"],
                    " ".join(m["runs"]), settings])
        for r in rows:
            if bench == "ifeval":
                wi.writerow([bench, mid, mode, rep, r["key"], int(r["prompt_strict"]),
                             round(sum(r["inst_strict"]) / max(1, len(r["inst_strict"])), 4), r["finish"], r["tokens"],
                             r["reasoning_chars"]])
            else:
                wi.writerow([bench, mid, mode, rep, r["k"], int(r["correct"]), "", r["finish"], r["tokens"],
                             r["reasoning_chars"]])
    pooled = Path("pooled")   # every answered item per key, uploaded as an artifact so a later resume sees all runs
    pooled.mkdir(exist_ok=True)
    for (bench, mid, mode, rep), items in g.items():
        m = meta[(bench, mid, mode, rep)]
        d = {k: v for k, v in m.items() if k not in ("notes", "served", "shards", "runs", "rows")}
        d.update(rows=[items[i] for i in sorted(items)], served_model=sorted(m["served"]), client_notes=sorted(m["notes"]),
                 shard="pooled", run_url=" ".join(m["runs"]))
        (pooled / f"{bench}_{mid.replace('/', '_')}_{mode}_r{rep}.json").write_text(json.dumps(d))
    dst.parent.mkdir(parents=True, exist_ok=True)
    dst.write_text(buf.getvalue())
    dst.with_name(dst.stem + "_items.csv").write_text(ibuf.getvalue())
    print("NIM_CSV_BEGIN")
    print(buf.getvalue())
    print("NIM_CSV_END")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
