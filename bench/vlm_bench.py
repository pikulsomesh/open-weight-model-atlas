"""Vision-language speed: llama.cpp `llama-mtmd-cli`, one fixed 896x672 image, batch 1.

Per run we parse llama.cpp's own timings: image encoder time (sum of "encoded in"),
prompt processing (text + image tokens, tok/s), generation of 128 tokens (EOS ignored,
tok/s) and end-to-end latency (encode + prompt + generation, model load excluded).
One warm-up run, then --repeats timed runs (each a fresh process).
"""
from __future__ import annotations

import argparse
import json
import os
import re
import subprocess
import sys
import time
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
from lib.common import (BENCH_DIR, CsvSink, add_common_args, base_row, hf_download,  # noqa: E402
                        repo_files, resolve_hf_file, stats, sysinfo)

PROMPT = "Describe this image in detail."


def find_mmproj(repo: str) -> tuple[str | None, str | None, int | None]:
    """(repo, file, size) of the vision projector. Names vary: "mmproj-model-f16.gguf" (ggml-org,
    bartowski, unsloth) or "<model>.mmproj-Q8_0.gguf" (mradermacher). mradermacher's imatrix repos
    ("-i1-GGUF") carry no projector: it lives in the static "-GGUF" sibling."""
    for r in dict.fromkeys([repo, repo.replace("-i1-GGUF", "-GGUF")]):
        try:
            files = repo_files(r)
        except Exception:  # noqa: BLE001
            continue
        cands = [f for f in files if "mmproj" in Path(f[0]).name.lower() and f[0].lower().endswith(".gguf")]
        for pref in ("q8_0", "f16", "bf16", ""):
            hit = [c for c in cands if pref in c[0].lower()]
            if hit:
                return r, hit[0][0], hit[0][1]
    return None, None, None


def _invoke(exe: str, model: Path, mmproj: Path, image: str, threads: int, ngl: int, n: int) -> tuple[str, float]:
    cmd = [exe, "-m", str(model), "--mmproj", str(mmproj), "--image", image, "-p", PROMPT,
           "-n", str(n), "--ignore-eos", "--temp", "0", "-t", str(threads), "-ngl", str(ngl), "-c", "4096"]
    t0 = time.perf_counter()
    r = subprocess.run(cmd, capture_output=True, text=True, timeout=3600)
    wall = time.perf_counter() - t0
    log = r.stdout + r.stderr
    if r.returncode != 0:
        raise RuntimeError(f"exit {r.returncode}: {log[-500:]}")
    return log, wall


def one_run(exe: str, model: Path, mmproj: Path, image: str, threads: int, ngl: int) -> dict:
    """Prefer llama.cpp's own perf lines; recent builds of llama-mtmd-cli stopped printing them, so
    fall back to a two-run difference: tg tok/s = 127 / (wall(n=128) - wall(n=1)), and report
    end-to-end wall time including model load (labelled as such)."""
    log, wall = _invoke(exe, model, mmproj, image, threads, ngl, 128)
    enc_ms = re.findall(r"(?:encoded in|encoding done in)\s+([\d.]+)\s*ms", log)
    enc = sum(float(x) for x in enc_ms) / 1000 if enc_ms else None
    pe = re.search(r"prompt eval time\s*=\s*([\d.]+)\s*ms\s*/\s*(\d+)\s*tokens", log)
    ev = re.search(r"\beval time\s*=\s*([\d.]+)\s*ms\s*/\s*(\d+)\s*runs", log)
    if pe and ev:
        pe_s, pe_n, ev_s, ev_n = float(pe.group(1)) / 1000, int(pe.group(2)), float(ev.group(1)) / 1000, int(ev.group(2))
        return {"image_encode_s": enc or 0.0, "prompt_tok_s": pe_n / pe_s, "tg_tok_s": ev_n / ev_s,
                "latency_s": (enc or 0.0) + pe_s + ev_s, "prompt_tokens": pe_n, "method": "llama_perf"}
    _, wall1 = _invoke(exe, model, mmproj, image, threads, ngl, 1)
    if wall - wall1 <= 0:
        print("---- llama-mtmd-cli output (tail) ----\n" + log[-3000:] + "\n----", flush=True)
        raise RuntimeError("timing fallback failed (n=128 not slower than n=1)")
    return {"image_encode_s": enc, "prompt_tok_s": None, "tg_tok_s": 127 / (wall - wall1),
            "latency_s": wall, "prompt_tokens": None, "method": "wall_difference"}


def main() -> int:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    add_common_args(p)
    p.add_argument("--model", default="", help="vlm id from bench/models.yaml")
    p.add_argument("--repo", default="", help="catalog mode: GGUF repo with an mmproj file")
    p.add_argument("--model-id", default="")
    p.add_argument("--params-b", type=float, default=0.0)
    p.add_argument("--mtmd-cli", required=True)
    p.add_argument("--backend", default="llama_cpp_cpu")
    p.add_argument("--backend-version", default="")
    p.add_argument("--ngl", type=int, default=0)
    p.add_argument("--image", required=True)
    p.add_argument("--max-file-gb", type=float, default=0)
    args = p.parse_args()

    if args.repo:
        m = {"model_id": args.model_id, "repo": args.repo, "params_b": args.params_b, "quants": ["Q8_0", "Q4_K_M"]}
    else:
        m = next(x for x in yaml.safe_load(open(BENCH_DIR / "models.yaml"))["vlm"] if x["id"] == args.model)
    threads = os.cpu_count() or 1
    info = sysinfo()
    print("sysinfo", json.dumps(info), flush=True)
    sink = CsvSink(args.out)
    base = base_row(args, info, None) | {"task": "vlm", "backend": args.backend, "backend_version": args.backend_version,
                                         "threads": threads, "n_gpu_layers": args.ngl, "model_id": m["model_id"],
                                         "variant_repo": m["repo"], "params_b": m["params_b"], "context_depth": 0}
    mm_repo, mm_name, mm_size = find_mmproj(m["repo"])
    for q in m["quants"]:
        fname, size = resolve_hf_file(m["repo"], q)
        if fname and "mmproj" in fname.lower():  # "<model>.mmproj-Q8_0.gguf" also ends in -Q8_0.gguf
            fname, size = None, None
        row = base | {"quant": q, "variant_file": f"{fname} + {mm_name}", "file_size_bytes": (size or 0) + (mm_size or 0)}
        if not fname or not mm_name:
            why = "no " + " or ".join(x for x, ok in (("model GGUF", fname), ("mmproj", mm_name)) if not ok)
            print(f"skip {q}: {why} in {m['repo']}")
            sink.write(row | {"test": "all", "status": "skipped", "notes": f"{why} in {m['repo']}"})
            continue
        if args.max_file_gb and (size + (mm_size or 0)) / 1e9 > args.max_file_gb:
            sink.write(row | {"test": "all", "status": "skipped", "notes": f"files exceed {args.max_file_gb} GB here"})
            continue
        try:
            model, mmproj = hf_download(m["repo"], fname), hf_download(mm_repo, mm_name)
            one_run(args.mtmd_cli, model, mmproj, args.image, threads, args.ngl)  # warm-up
            runs = [one_run(args.mtmd_cli, model, mmproj, args.image, threads, args.ngl) for _ in range(args.repeats)]
            wallm = runs[0]["method"] == "wall_difference"
            for key, test, metric in [("image_encode_s", "image_encode_896x672", "s"),
                                      ("prompt_tok_s", "prompt_with_image", "tok_s"),
                                      ("tg_tok_s", "tg128", "tok_s"),
                                      ("latency_s", "end_to_end_wall_incl_load_896x672_tg128" if wallm
                                       else "end_to_end_896x672_tg128", "s")]:
                vals = [r[key] for r in runs if r[key] is not None]
                if not vals:
                    continue
                mean, std = stats(vals)
                sink.write(row | {"test": test, "metric": metric, "value_mean": round(mean, 3), "value_std": round(std, 3),
                                  "n_repeats": len(vals), "values_raw": ";".join(f"{v:.3f}" for v in vals),
                                  "status": "ok", "notes": f"timing method {runs[0]['method']}; "
                                                           f"{runs[0]['prompt_tokens'] or '?'} prompt tokens incl. image"})
        except Exception as e:  # noqa: BLE001
            sink.write(row | {"test": "all", "status": "failed", "notes": str(e)[:300].replace("\n", " ")})
        finally:
            for f in Path(os.environ.get("HF_HOME", Path.home() / ".cache/huggingface")).rglob(Path(fname).name):
                f.resolve().unlink(missing_ok=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
