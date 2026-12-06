"""LLM speed: llama.cpp `llama-bench`, batch 1, one model with its quant ladder.

Tests (protocol 06_speed_protocol.md):
  pp512            prompt processing of 512 tokens, empty context
  tg128            generation of 128 tokens, empty context
  tg128@d4096      generation of 128 tokens after a 4096-token context (if 4096 in depths)
llama-bench does one warm-up run, then --repeats timed runs; we keep every sample.
"""
from __future__ import annotations

import argparse
import json
import os
import platform
import subprocess
import sys
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
from lib.common import (BENCH_DIR, CsvSink, add_common_args, base_row, hf_download,  # noqa: E402
                        measure_bandwidth, resolve_hf_file, stats, sysinfo)


def load_model(model_id: str) -> tuple[dict, dict]:
    cfg = yaml.safe_load(open(BENCH_DIR / "models.yaml"))
    for m in cfg["llm"] + cfg.get("ternary", []) + cfg.get("tq_models", []) + [{**e, "task": t, "depths": [0]} for t in ("embed", "rerank") for e in cfg.get(t, [])]:
        if m["id"] == model_id:
            m.setdefault("repo", m.get("i2s_repo", ""))
            m = {**cfg["defaults"], **m}
            m["quants"] = m.get("quants") or cfg["ladders"][m["ladder"]]
            m["depths"] = m.get("depths", cfg["defaults"]["depths"])
            return m, cfg
    raise SystemExit(f"unknown llm id {model_id!r} (see bench/models.yaml)")


def llama_bench(exe: str, gguf: Path, threads: int, ngl: int, repeats: int, extra: list[str]) -> list[dict]:
    cmd = [exe, "-m", str(gguf), "-t", str(threads), "-ngl", str(ngl), "-r", str(repeats),
           "-o", "json", *extra]
    print("+", " ".join(cmd), flush=True)
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        raise RuntimeError(f"llama-bench exit {r.returncode}: {r.stderr[-800:]}")
    return json.loads(r.stdout)


def rows_from_bench(results: list[dict], depth_default: int = 0) -> list[dict]:
    out = []
    for res in results:
        n_p, n_g, depth = res.get("n_prompt", 0), res.get("n_gen", 0), res.get("n_depth", depth_default)
        test = f"pp{n_p}" if n_p and not n_g else f"tg{n_g}"
        if depth:
            test += f"@d{depth}"
        samples = res.get("samples_ts") or [res["avg_ts"]]
        mean, std = stats(samples)
        out.append({
            "test": test, "context_depth": depth, "metric": "tok_s",
            "value_mean": round(mean, 3), "value_std": round(std, 3), "n_repeats": len(samples),
            "values_raw": ";".join(f"{s:.3f}" for s in samples),
            "backend_version": f"llama.cpp b{res.get('build_number', '?')} ({res.get('build_commit', '?')})",
            "threads": res.get("n_threads", ""),
            "params_from_gguf": res.get("model_n_params"),
        })
    return out


def main() -> int:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    add_common_args(p)
    p.add_argument("--model", default="", help="id from bench/models.yaml (or use --repo/--model-id for catalog models)")
    p.add_argument("--repo", default="", help="catalog mode: GGUF repo to measure")
    p.add_argument("--model-id", default="", help="catalog mode: original-weights repo id")
    p.add_argument("--params-b", type=float, default=0.0, help="catalog mode: parameters in billions")
    p.add_argument("--task", default="llm", help="catalog mode: llm | embed | rerank")
    p.add_argument("--ladder", default="catalog", help="catalog mode: ladder name in models.yaml")
    p.add_argument("--gguf", default="", help="measure this local GGUF instead of downloading (needs --quants with one label)")
    p.add_argument("--variant-repo", default="", help="with --gguf: repo the file came from or was made from")
    p.add_argument("--quants", default="", help="comma list; default = the model's ladder")
    p.add_argument("--llama-bench", required=True, help="path to llama-bench")
    p.add_argument("--backend", default="llama_cpp_cpu", help="llama_cpp_cpu | llama_cpp_metal | ...")
    p.add_argument("--ngl", type=int, default=0, help="layers on GPU (0 = CPU only)")
    p.add_argument("--threads", type=int, default=0, help="default: all logical cores")
    p.add_argument("--max-file-gb", type=float, default=0, help="skip files larger than this")
    p.add_argument("--keep-files", action="store_true", help="do not delete GGUFs after measuring")
    p.add_argument("--depths", default="", help="override context depths, e.g. 0,4096")
    p.add_argument("--quality", action="store_true", help="embed task: also measure nDCG@10 per quant")
    args = p.parse_args()

    if args.repo:
        cfg = yaml.safe_load(open(BENCH_DIR / "models.yaml"))
        m = {"id": args.model_id.split("/")[-1].lower(), "model_id": args.model_id, "repo": args.repo,
             "params_b": args.params_b, "task": args.task,
             "quants": cfg["ladders"][args.ladder if args.task == "llm" or args.ladder == "large9" else "embed"],
             "depths": [0, 4096] if args.task == "llm" and args.params_b <= 2.0 else [0]}
    else:
        m, cfg = load_model(args.model)
    quants = [q for q in (args.quants.split(",") if args.quants else m["quants"]) if q]
    depths = [int(d) for d in args.depths.split(",")] if args.depths else m["depths"]
    threads = args.threads or os.cpu_count() or 1
    info = sysinfo()
    print("sysinfo", json.dumps(info), flush=True)
    bw = None if args.no_bandwidth else measure_bandwidth(threads)
    print("mem_bw_gbps", bw, flush=True)
    sink = CsvSink(args.out)
    embed = m.get("task") in ("embed", "rerank")
    first = ["-p", "512", "-n", "0", "-embd", "1"] if embed else ["-p", "512", "-n", "128"]
    base = base_row(args, info, bw) | {
        "task": m.get("task", "llm"), "backend": args.backend, "n_gpu_layers": args.ngl,
        "model_id": m["model_id"], "params_b": m["params_b"],
    }

    if args.gguf:
        g = Path(args.gguf)
        base["variant_repo"] = args.variant_repo or str(m["repo"])
        row = base | {"quant": quants[0], "variant_file": g.name, "file_size_bytes": g.stat().st_size}
        try:
            results = llama_bench(args.llama_bench, g, threads, args.ngl, args.repeats, first)
            for d in [d for d in depths if d]:
                results += llama_bench(args.llama_bench, g, threads, args.ngl, args.repeats,
                                       ["-p", "0", "-n", "128", "-d", str(d)])
            for r in rows_from_bench(results):
                r.pop("params_from_gguf", None)
                sink.write(row | r | {"status": "ok"})
        except Exception as e:  # noqa: BLE001
            sink.write(row | {"test": "all", "status": "failed", "notes": str(e)[:300].replace("\n", " ")})
        return 0

    repos = m["repo"] if isinstance(m["repo"], list) else [m["repo"]]
    have_unquantized = False
    # Breadth ladders measure one or two common quants; a repo that ships neither (e.g. only Q8_0 for a
    # 7B, or only Q4_K_S) used to get no row at all. Fall back to the first other quant it has.
    fallback = [q for q in ("Q4_K_S", "IQ4_XS", "Q5_K_M", "Q4_0", "Q8_0", "Q6_K", "Q5_0") if q not in quants]
    last_planned, found_any, in_fallback = quants[-1] if quants else None, False, False
    quants = list(quants)
    i = -1
    while i + 1 < len(quants):
        i += 1
        q = quants[i]
        if q == "F16" and have_unquantized:
            continue  # BF16 already measured; one unquantized reference is enough
        fname = size = repo = None
        for repo in repos:
            fname, size = resolve_hf_file(repo, q)
            if fname:
                break
        row = base | {"quant": q, "variant_repo": repo, "variant_file": fname or "", "file_size_bytes": size or ""}
        if not fname:
            print(f"skip {q}: not in {repos}")
            if q == last_planned and not found_any and not in_fallback and args.ladder in ("breadth", "breadth9"):
                in_fallback = True
                quants += fallback
                print(f"breadth fallback: trying {fallback}")
            continue
        found_any = True
        if in_fallback:
            del quants[i + 1:]  # one fallback quant is enough for the breadth pass
        if args.max_file_gb and size and size / 1e9 > args.max_file_gb:
            sink.write(row | {"test": "all", "status": "skipped",
                              "notes": f"file {size/1e9:.1f} GB > {args.max_file_gb} GB limit on this machine"})
            continue
        try:
            path = hf_download(repo, fname)
            results = llama_bench(args.llama_bench, path, threads, args.ngl, args.repeats, first)
            for d in [d for d in depths if d]:
                results += llama_bench(args.llama_bench, path, threads, args.ngl, args.repeats,
                                       ["-p", "0", "-n", "128", "-d", str(d)])
            for r in rows_from_bench(results):
                r.pop("params_from_gguf", None)
                sink.write(row | r | {"status": "ok"})
            have_unquantized = have_unquantized or q in ("BF16", "F16")
            qcfg = cfg.get("embed_quality", {})
            if args.quality and m.get("task") == "embed" and m["params_b"] <= qcfg.get("max_params_b", 0):
                from embed_quality import evaluate

                exe = str(Path(args.llama_bench).with_name("llama-embedding"))
                try:
                    score, note = evaluate(exe, path, m["id"], qcfg, threads)
                    sink.write(row | {"test": "ndcg10_scifact_subset", "metric": "ndcg10", "value_mean": round(score, 2),
                                      "n_repeats": 1, "status": "ok", "notes": note + "; quality row, not speed"})
                except Exception as e:  # noqa: BLE001
                    sink.write(row | {"test": "ndcg10_scifact_subset", "status": "failed", "notes": str(e)[:300]})
        except Exception as e:  # noqa: BLE001 - record and continue with the next quant
            sink.write(row | {"test": "all", "status": "failed", "notes": str(e)[:300].replace("\n", " ")})
        finally:
            if not args.keep_files and fname:
                for f in Path(os.environ.get("HF_HOME", Path.home() / ".cache/huggingface")).rglob(Path(fname).name):
                    try:
                        f.resolve().unlink(missing_ok=True)
                        f.unlink(missing_ok=True)
                    except OSError:
                        pass
    print(f"done: {platform.node()} -> {args.out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
