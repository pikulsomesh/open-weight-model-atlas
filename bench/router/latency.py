"""Latency of on-demand loading vs an always-loaded large model.

Measures, on the machine it runs on:
  1. per model: cold load (page cache dropped), warm load (file in page cache),
     time to first token (TTFT), decode speed, resident memory;
  2. Julia-1 router load time (cold and warm, in a fresh process);
  3. a mixed 12-request session served four ways:
       big_resident   one large generalist loaded for the whole session (no routing)
       ondemand_warm  route -> load specialist -> answer -> unload (page cache warm)
       ondemand_cold  same, page cache dropped before every load (worst case)
       lru1           route -> keep the current model, swap only when the route changes
"""
from __future__ import annotations

import argparse
import os
import statistics
import subprocess
import sys
import time
from pathlib import Path

from router.decide import JuliaRouter, KeywordRouter
from router.memory import choose
from router.serve import LlamaServer, resolve_gguf
from router.tree import build_tree, load_catalog

from .common import drop_caches, load_items, machine_info, write_json

PROBE = [{"role": "user", "content": "Explain in two sentences why the sky is blue."}]


def one_shot(path, ctx, cold: bool, max_tokens: int = 128) -> dict:
    dropped = drop_caches() if cold else False
    srv = LlamaServer(path, ctx=ctx)
    try:
        load_s = srv.start()
        out = srv.chat(PROBE, max_tokens=max_tokens)
        rss = srv.rss_gb()
    finally:
        srv.stop()
    t = out.get("timings") or {}
    dec = t.get("predicted_per_second") or (out["n_tokens"] / max(out["total_s"] - (out["ttft_s"] or 0), 1e-9))
    return {"cold": cold, "cache_dropped": dropped, "load_s": load_s, "ttft_s": out["ttft_s"],
            "decode_tok_s": dec, "rss_gb": rss}


def julia_load(cold: bool) -> float | None:
    if cold:
        drop_caches()
    code = ("import time,os;t=time.perf_counter();from julia import load_model;"
            "load_model(os.environ.get('JULIA_MODEL_DIR','Julia-1'),device='cpu',strict_encoding=True,"
            "max_length=8192,head_length=512);print(time.perf_counter()-t)")
    try:
        r = subprocess.run([sys.executable, "-c", code], capture_output=True, text=True, timeout=600)
        return float(r.stdout.strip().splitlines()[-1])
    except Exception:
        return None


def session(strategy, reqs, router, tree, cat, paths, big_key, max_tokens) -> list[dict]:
    rows, current, srv = [], None, None
    try:
        if strategy == "big_resident":
            srv = LlamaServer(paths[big_key], ctx=cat["context_tokens"])
            srv.start()
        for it in reqs:
            t0 = time.perf_counter()
            if strategy == "big_resident":
                key, route_ms = big_key, 0.0
            else:
                d = router.decide(it["prompt"], "hierarchical")
                route_ms = d.latency_ms
                chain = tree[d.area].sub_areas[d.sub_area].candidates if d.area in tree else []
                ch = choose([c for c in chain if c.key in paths], 1e9, 0)  # memory not binding on the runner
                key = ch.candidate.key if ch.candidate else cat["routes"]["text.chat"][0]
            load_s = 0.0
            if key != current or strategy.startswith("ondemand"):
                if srv:
                    srv.stop()
                if strategy == "ondemand_cold":
                    drop_caches()
                srv = LlamaServer(paths[key], ctx=cat["context_tokens"])
                load_s = srv.start()
                current = key
            t_chat = time.perf_counter()
            out = srv.chat([{"role": "user", "content": it["prompt"]}], max_tokens=max_tokens)
            rss = srv.rss_gb()
            if strategy.startswith("ondemand"):
                srv.stop()
                srv, current = None, None
            rows.append({"strategy": strategy, "id": it["id"], "label": it["label"], "model": key,
                         "route_ms": route_ms, "load_s": load_s, "ttft_s": out["ttft_s"],
                         "first_token_from_submit_s": (t_chat - t0) + (out["ttft_s"] or out["total_s"]),
                         "total_s": time.perf_counter() - t0, "n_tokens": out["n_tokens"], "model_rss_gb": rss})
            print(f"{strategy} {it['id']} -> {key}: first token {rows[-1]['first_token_from_submit_s']:.2f}s, "
                  f"total {rows[-1]['total_s']:.1f}s", flush=True)
    finally:
        if srv:
            srv.stop()
    return rows


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--repeats", type=int, default=5)
    ap.add_argument("--session-repeats", type=int, default=3)
    ap.add_argument("--max-tokens", type=int, default=256)
    ap.add_argument("--out", type=Path, default=Path("bench/router/results"))
    ap.add_argument("--no-julia", action="store_true")
    args = ap.parse_args()

    cat = load_catalog()
    tree = build_tree()
    keys = list(cat["models"])
    paths = {k: resolve_gguf(cat["models"][k]["gguf"], os.environ.get("HF_TOKEN")) for k in keys}
    res = {"machine": machine_info(), "models": {}, "julia": {}, "session": []}

    for k in keys:
        runs = []
        for _ in range(args.repeats):
            runs.append(one_shot(paths[k], cat["context_tokens"], cold=True))
            runs.append(one_shot(paths[k], cat["context_tokens"], cold=False))
        res["models"][k] = {"gguf": paths[k].name, "file_gb": sum(p.stat().st_size for p in paths[k].parent.glob(
            paths[k].name.removesuffix(".gguf").split("-00001-of-")[0] + "*.gguf")) / 1e9, "runs": runs}
        print(k, "cold load median", statistics.median(r["load_s"] for r in runs if r["cold"]), flush=True)

    if not args.no_julia:
        res["julia"] = {"cold_load_s": [julia_load(True) for _ in range(3)],
                        "warm_load_s": [julia_load(False) for _ in range(3)]}
        router = JuliaRouter(tree)
    else:
        router = KeywordRouter(tree)

    text_labels = ["text.chat", "text.reasoning", "text.coding", "text.summarization"]
    pool = {lab: [p for p in load_items("prompts") if p["label"] == lab] for lab in text_labels}
    reqs = [pool[text_labels[i % 4]][i // 4] for i in range(12)]   # interleaved: worst case for swapping
    big = cat["baselines"]["generalist_large"]
    for _ in range(args.session_repeats):
        for strat in ["big_resident", "ondemand_warm", "ondemand_cold", "lru1"]:
            res["session"] += session(strat, reqs, router, tree, cat, paths, big, args.max_tokens)
    write_json(args.out / "latency.json", res)


if __name__ == "__main__":
    main()
