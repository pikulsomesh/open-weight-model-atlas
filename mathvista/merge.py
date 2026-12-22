"""Score MathVista testmini answers with VLMEvalKit's own functions (MathVista_auxeval, MathVista_acc).

  python mathvista/merge.py VLMEvalKit all-results docs/reports/mathvista_run<id> --server llama-server

VLMEvalKit first reads the answer by rule and asks a judge model (gpt-4o-mini by default, paid) only to copy
the final answer out of the replies the rule cannot read. Here a fixed open model does that copying for every
model, so scores are our own runs and can differ from the leaderboard's by the judge. The items table keeps
each extracted answer for checking.
"""
from __future__ import annotations

import argparse
import csv
import json
import random
import re
import sys
import types
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from mathvista.run import load_rows  # noqa: E402
from rail.run import Server, retry  # noqa: E402

JUDGE = ("unsloth/Qwen3-4B-GGUF", "Qwen3-4B-Q8_0.gguf")
N_ITEMS = 1000


def harness(vlmevalkit: Path):
    """VLMEvalKit's MathVista scorer without its package __init__ files, which import every benchmark."""
    sys.path.insert(0, str(vlmevalkit))
    for name in ("vlmeval", "vlmeval.dataset", "vlmeval.dataset.utils"):
        mod = types.ModuleType(name)
        mod.__path__ = [str(vlmevalkit / name.replace(".", "/"))]
        sys.modules[name] = mod
    from vlmeval.dataset.utils import mathvista

    return mathvista


def clean(reply: str) -> str:
    """The judge's reply without a repeated "Extracted answer:" label, first line only."""
    reply = re.sub(r"^\s*(\**)extracted answer:?\1\s*:?", "", reply.strip(), flags=re.I).strip()
    return reply.splitlines()[0].strip() if reply else ""


class LocalJudge:
    def __init__(self, server: Server):
        self.server = server

    def generate(self, prompt: str, temperature: float = 0) -> str:
        r = self.server.chat({"messages": [{"role": "user", "content": prompt}], "temperature": temperature,
                              "seed": 0, "max_tokens": 128, "chat_template_kwargs": {"enable_thinking": False}})
        return clean(r["choices"][0]["message"].get("content") or "")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("vlmevalkit")
    ap.add_argument("src")
    ap.add_argument("prefix")
    ap.add_argument("--server", required=True)
    a = ap.parse_args()
    import pandas as pd
    from huggingface_hub import hf_hub_download

    mv = harness(Path(a.vlmevalkit).resolve())
    data = {r["index"]: {k: v for k, v in r.items() if k != "image"}
            for r in load_rows(Path("mvdata/MathVista_MINI.tsv"))}
    preds, meta = defaultdict(dict), {}
    for cfg in sorted(Path(a.src).rglob("run_config.json")):
        m = json.loads(cfg.read_text())
        key = (m["model_id"], m["file"])
        meta[key] = m
        for line in open(cfg.parent / "predictions.jsonl", encoding="utf-8"):
            p = json.loads(line)
            if p["index"] not in preds[key] or preds[key][p["index"]]["error"]:
                preds[key][p["index"]] = p
    if not preds:
        raise SystemExit("no results")
    server = Server(a.server, ["-m", retry(lambda: hf_hub_download(*JUDGE)), "-c", "8192", "-np", "1", "--jinja",
                               "--reasoning", "off"], Path("judge.log"))
    judge, table, items = LocalJudge(server), [], []
    try:
        for g, (key, ps) in enumerate(preds.items()):
            rows = []
            for i, p in ps.items():
                row = {**data[i], "prediction": p["prediction"]}
                # an empty reply is a wrong answer; the judge must not invent one
                row.update(mv.MathVista_auxeval(judge, row) if p["prediction"] else {"log": "empty", "res": ""})
                row["correct"] = bool(mv.post_check(row, prefetch=False))
                rows.append(row)
            path = f"mathvista_scored{g}.xlsx"
            pd.DataFrame(rows).to_excel(path, index=False)
            acc = mv.MathVista_acc(path).set_index("Task&Skill")
            ok = [r["correct"] for r in rows]
            rng = random.Random(0)
            boot = sorted(sum(rng.choices(ok, k=len(ok))) / len(ok) for _ in range(2000))
            m = meta[key]
            table.append({
                "model_id": key[0], "file": key[1], "repo": m["repo"], "revision": m["revision"], "mmproj": m["mmproj"],
                "n": len(ok), "errors": sum(bool(p["error"]) for p in ps.values()),
                "complete": len(ok) == N_ITEMS and not any(p["error"] for p in ps.values()),
                "accuracy": round(acc.loc["Overall", "acc"] / 100, 4), "ci_lo": round(boot[50], 4),
                "ci_hi": round(boot[1949], 4), "read_by_rule": round(acc.loc["Overall", "prefetch_rate"] / 100, 4),
                "hit_token_cap": sum(bool(p.get("hit_cap")) for p in ps.values()),
                "s_per_item": round(sum(p["s"] for p in ps.values()) / len(ps), 1),
                "judge": "/".join(JUDGE), "thinking": "off", "llama_ref": m["llama_ref"], "run_url": m["run_url"]})
            print(json.dumps(table[-1]), flush=True)
            items += [{"model_id": key[0], "file": key[1], "index": r["index"], "correct": int(r["correct"]),
                       "by_rule": int(r["log"] == "Prefetch succeed"), "extracted": str(r["res"])[:80],
                       "gold": r["answer_option"] if r["question_type"] == "multi_choice" else r["answer"]}
                      for r in rows]
    finally:
        server.close()
    Path(a.prefix).parent.mkdir(parents=True, exist_ok=True)
    for path, t in ((f"{a.prefix}.csv", table), (f"{a.prefix}_items.csv", items)):
        with open(path, "w", newline="", encoding="utf-8") as fh:
            w = csv.DictWriter(fh, fieldnames=list(t[0]), lineterminator="\n")
            w.writeheader()
            w.writerows(t)
    return 0


if __name__ == "__main__":
    sys.exit(main())
