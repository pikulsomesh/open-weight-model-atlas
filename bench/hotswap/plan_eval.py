"""Held-out planner test on m&m's (Ma et al., ECCV 2024; HF dataset zixianma/mms).

    python -m bench.hotswap.plan_eval --planners rules embed llm --out plans.json

Uses the tasks whose every tool maps to a kit route (text generation, summarization, question
answering, OCR, image generation, image captioning, VQA, ASR). Captioning and VQA are one
class ("vision.understand"), as both go to the same vision model. Reports tool-F1 (multiset,
as in m&m's), exact plan match, and order-aware exact match, with Wilson / bootstrap 95% CIs.
The rule planner was developed on XSB, never on m&m's.
"""
from __future__ import annotations

import argparse
import json
import re
import time
from collections import Counter
from pathlib import Path

TOOL2ROUTE = {"text generation": "text.chat", "question answering": "text.chat",
              "text summarization": "text.summarization", "optical character recognition": "vision.ocr_document",
              "image generation": "imagegen.t2i", "image captioning": "vision.understand",
              "visual question answering": "vision.understand", "automatic speech recognition": "speech.asr"}
NORM = {"vision.vqa": "vision.understand", "vision.caption": "vision.understand",
        "text.reasoning": "text.chat"}


def norm_route(r: str) -> str:
    return NORM.get(r, r)


def tool_name(step) -> str:
    if isinstance(step, dict):
        return (step.get("name") or step.get("tool") or "").strip().lower()
    return str(step).strip().lower()


def load_tasks(split: str | None) -> tuple[list[dict], str]:
    from datasets import get_dataset_split_names, load_dataset
    splits = get_dataset_split_names("zixianma/mms")
    print("m&m's splits:", splits)
    pick = split or next((s for s in splits if "human" in s and "filter" in s), None) or \
        next((s for s in splits if "human" in s), splits[0])
    ds = load_dataset("zixianma/mms", split=pick)
    print("using split", pick, len(ds), "fields", ds.column_names)
    tasks = []
    for r in ds:
        plan = r.get("plan") or r.get("plan_str") or r.get("nodes")
        if isinstance(plan, str):
            try:
                plan = json.loads(plan)
            except json.JSONDecodeError:
                plan = re.findall(r"['\"]name['\"]\s*:\s*['\"]([^'\"]+)", plan)
        if isinstance(plan, dict):
            plan = plan.get("nodes") or plan.get("steps") or []
        names = [tool_name(s) for s in plan or []]
        if not names or any(n not in TOOL2ROUTE for n in names):
            continue
        tasks.append({"id": r.get("id"), "request": r.get("user_request") or r.get("query"),
                      "gold": [TOOL2ROUTE[n] for n in names]})
    return tasks, pick


def attachments(text: str) -> list[str]:
    k = []
    if re.search(r"\.(jpe?g|png|gif|bmp|webp)\b", text, re.I):
        k.append("image")
    if re.search(r"\.(flac|wav|mp3|m4a|ogg)\b", text, re.I):
        k.append("audio")
    return k


def f1(pred: list[str], gold: list[str]) -> float:
    p, g = Counter(pred), Counter(gold)
    tp = sum((p & g).values())
    if not pred and not gold:
        return 1.0
    prec, rec = tp / max(sum(p.values()), 1), tp / max(sum(g.values()), 1)
    return 0.0 if tp == 0 else 2 * prec * rec / (prec + rec)


_EMBED = None


def make_planner(name: str):
    """(planner, close function) for rules | embed | llm | llm:<kit.yaml model key>."""
    global _EMBED
    from router.hotswap.planner import EmbedPlanner, LLMPlanner, RulePlanner
    if name == "rules":
        return RulePlanner(), lambda: None
    if name == "embed" and _EMBED is None:
        from sentence_transformers import SentenceTransformer
        st = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2", device="cpu")
        _EMBED = lambda xs: st.encode(list(xs), normalize_embeddings=True).tolist()  # noqa: E731
    if name == "embed":
        return EmbedPlanner(_EMBED), lambda: None
    from router.hotswap.kit import load_kit
    from router.hotswap.workers.llama import LlamaWorker
    kit = load_kit()
    srv = LlamaWorker(kit.models[name.partition(":")[2] or kit.planner_key])
    srv.start()
    return LLMPlanner(srv, fallback=RulePlanner()), srv.stop


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--planners", nargs="+", default=["rules", "embed"])
    ap.add_argument("--split")
    ap.add_argument("--half", default="all", choices=["all", "dev", "test"],
                    help="dev = even task ids (look at errors here), test = odd ids (report only)")
    ap.add_argument("--out", type=Path, required=True)
    a = ap.parse_args()
    from bench.hotswap.aggregate import boot, wilson
    tasks, split = load_tasks(a.split)
    if a.half != "all":
        par = 0 if a.half == "dev" else 1
        tasks = [t for i, t in enumerate(sorted(tasks, key=lambda t: str(t["id"]))) if i % 2 == par]
    print(f"{len(tasks)} tasks with only kit-mappable tools; gold lengths {Counter(len(t['gold']) for t in tasks)}")
    res = {"dataset": "zixianma/mms", "split": split, "half": a.half, "n": len(tasks), "planners": {}}
    for name in a.planners:
        pl, close = make_planner(name)
        rows = []
        t0 = time.time()
        for t in tasks:
            p = pl.plan(t["request"], attachments(t["request"]))
            pred = [norm_route(r) for r in p.routes()]
            rows.append({"id": t["id"], "pred": pred, "gold": t["gold"], "f1": f1(pred, t["gold"]),
                         "exact_set": Counter(pred) == Counter(t["gold"]), "exact_seq": pred == t["gold"],
                         "ms": p.latency_ms, "fallback": "fallback" in p.planner})
        close()
        n = len(rows)
        es = sum(r["exact_seq"] for r in rows)
        res["planners"][name] = {
            "tool_f1": sum(r["f1"] for r in rows) / n, "tool_f1_ci95": boot([r["f1"] for r in rows]),
            "exact_set": sum(r["exact_set"] for r in rows) / n, "exact_seq": es / n, "exact_seq_ci95": wilson(es, n),
            "median_ms": sorted(r["ms"] for r in rows)[n // 2], "fallbacks": sum(r["fallback"] for r in rows),
            "by_len": {str(k): sum(r["exact_seq"] for r in rows if len(r["gold"]) == k) /
                       max(1, sum(1 for r in rows if len(r["gold"]) == k)) for k in (1, 2, 3)},
            "wall_s": time.time() - t0, "examples_wrong": [{**r, "request": next(t["request"] for t in tasks if t["id"] == r["id"])}
                               for r in rows if not r["exact_seq"]][:40]}
        print(name, json.dumps({k: v for k, v in res["planners"][name].items() if k != "examples_wrong"}), flush=True)
        if a.half != "test":
            for r in res["planners"][name]["examples_wrong"][:25]:
                print(f"  WRONG {name}: {r['request'][:160]!r} pred={r['pred']} gold={r['gold']}", flush=True)
    a.out.parent.mkdir(parents=True, exist_ok=True)
    a.out.write_text(json.dumps(res, indent=1))


if __name__ == "__main__":
    main()
