"""Score MathVista testmini answers with VLMEvalKit's own functions (MathVista_auxeval, MathVista_acc).

  python mathvista/merge.py VLMEvalKit all-results docs/reports/mathvista_run<id> --server llama-server

VLMEvalKit first reads the answer by rule and asks a judge model (gpt-4o-mini by default, paid) only to copy
the final answer out of the replies the rule cannot read. Here a fixed open model does that copying for every
model, so scores are our own runs and can differ from the leaderboard's by the judge. The items table keeps
each extracted answer for checking.

The judge needs hours for a full run on a CPU, so the workflow first runs "--judge-part k/n" in n jobs (each reads
every n-th reply and writes prefix_judged<k>.jsonl); the final call takes those answers with --judged DIR.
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


class LazyJudge:
    """Starts the judge model at the first reply that needs it."""

    def __init__(self, server_bin: str):
        self.server_bin, self.server, self.judge = server_bin, None, None

    def generate(self, prompt: str, temperature: float = 0) -> str:
        if self.judge is None:
            from huggingface_hub import hf_hub_download

            self.server = Server(self.server_bin, ["-m", retry(lambda: hf_hub_download(*JUDGE)), "-c", "8192", "-np", "1",
                                                   "--jinja", "--reasoning", "off"], Path("judge.log"))
            self.judge = LocalJudge(self.server)
        return self.judge.generate(prompt, temperature)

    def close(self) -> None:
        if self.server is not None:
            self.server.close()


def in_part(n: int, part: str) -> bool:
    k, of = map(int, part.split("/"))
    return n % of == k


def read_judged(folder: str) -> dict:
    """(model_id, file, index) -> (prediction, {"log", "res"}) from the judge jobs."""
    out = {}
    for path in sorted(Path(folder).rglob("*_judged*.jsonl")) if folder else []:
        for line in open(path, encoding="utf-8"):
            j = json.loads(line)
            out[j["model_id"], j["file"], j["index"]] = (j["prediction"], {"log": j["log"], "res": j["res"]})
    return out


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("vlmevalkit")
    ap.add_argument("src")
    ap.add_argument("prefix")
    ap.add_argument("--server", required=True)
    ap.add_argument("--judge-part", default="", help="k/n: only read every n-th reply and write the answers")
    ap.add_argument("--judged", default="", help="folder with the answers of the --judge-part jobs")
    a = ap.parse_args()
    import pandas as pd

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
    judge, table, items = LazyJudge(a.server), [], []
    done = read_judged(a.judged)

    def read_answer(row: dict) -> dict:
        # an empty reply is a wrong answer; the judge must not invent one
        return mv.MathVista_auxeval(judge, row) if row["prediction"] else {"log": "empty", "res": ""}

    if a.judge_part:
        out = Path(f"{a.prefix}_judged{a.judge_part.split('/')[0]}.jsonl")
        out.parent.mkdir(parents=True, exist_ok=True)
        todo = [(key, i, ps[i]["prediction"]) for key, ps in sorted(preds.items()) for i in sorted(ps)]
        try:
            with open(out, "w", encoding="utf-8") as fh:
                for n, (key, i, prediction) in enumerate(todo):
                    if in_part(n, a.judge_part):
                        ans = read_answer({**data[i], "prediction": prediction})
                        fh.write(json.dumps({"model_id": key[0], "file": key[1], "index": i, "prediction": prediction,
                                             "log": ans["log"], "res": ans["res"]}) + "\n")
                        fh.flush()
        finally:
            judge.close()
        return 0

    try:
        for g, (key, ps) in enumerate(preds.items()):
            rows = []
            for i, p in ps.items():
                row = {**data[i], "prediction": p["prediction"]}
                prediction, ans = done.get((*key, i), (None, None))
                row.update(ans if ans and prediction == p["prediction"] else read_answer(row))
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
        judge.close()
    Path(a.prefix).parent.mkdir(parents=True, exist_ok=True)
    for path, t in ((f"{a.prefix}.csv", table), (f"{a.prefix}_items.csv", items)):
        with open(path, "w", newline="", encoding="utf-8") as fh:
            w = csv.DictWriter(fh, fieldnames=list(t[0]), lineterminator="\n")
            w.writeheader()
            w.writerows(t)
    return 0


if __name__ == "__main__":
    sys.exit(main())
