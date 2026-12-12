"""Real llama.cpp 4-bit files for an embedding model, converted in the job: quality (nDCG@10) per file.

Paper question (reviewers, 2026-12-08): does the simulated Q4_0 (round-to-nearest weights, FP32 compute;
hf_bench.py W4-RTN) predict what a real 4-bit file loses? This script converts the Hugging Face checkpoint
with llama.cpp's convert_hf_to_gguf.py to F16, quantizes it with llama-quantize to Q8_0, Q4_0 and Q4_K_M,
and scores every file on the same SciFact subset as embed_quality.py. Retention of a real file is measured
against the converted F16 file (same pipeline, same pooling and prefixes), so it can be set beside the
simulated file's retention against FP32 PyTorch. Quality rows only; no speed rows.

Usage (run_catalog.sh, HF_VARIANTS=GGUF-CONV):
  python3 gguf_conv_embed.py --model-id BAAI/bge-small-en-v1.5 --params-b 0.03 --llama-src <src> \
      --llama-bin <dir with llama-quantize, llama-embedding> --machine-id gh_ubuntu_x64_4c --out out.csv
"""
from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
from lib.common import BENCH_DIR, CsvSink, add_common_args, base_row, hf_retry, sysinfo  # noqa: E402

QUANTS = ["F16", "Q8_0", "Q4_0", "Q4_K_M"]


def run(cmd: list[str], timeout: int = 3600) -> None:
    print("+", " ".join(cmd), flush=True)
    r = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout)
    if r.returncode != 0:
        raise RuntimeError(f"{Path(cmd[1] if cmd[0].endswith('python3') else cmd[0]).name} exit {r.returncode}: "
                           f"{(r.stderr or r.stdout)[-600:]}")


def main() -> int:
    p = argparse.ArgumentParser(description=__doc__)
    add_common_args(p)
    p.add_argument("--model-id", required=True)
    p.add_argument("--params-b", type=float, default=0)
    p.add_argument("--llama-src", required=True)
    p.add_argument("--llama-bin", required=True)
    p.add_argument("--threads", type=int, default=0)
    args = p.parse_args()

    from huggingface_hub import snapshot_download

    from embed_quality import evaluate

    cfg = yaml.safe_load(open(BENCH_DIR / "models.yaml"))["embed_quality"]
    threads = args.threads or os.cpu_count() or 1
    info = sysinfo()
    sha = subprocess.run(["git", "-C", args.llama_src, "rev-parse", "--short", "HEAD"], capture_output=True,
                         text=True).stdout.strip()
    sink = CsvSink(args.out)
    base = base_row(args, info, None) | {
        "task": "embed", "backend": "llama_cpp_cpu", "backend_version": f"llama.cpp {sha}", "threads": threads,
        "n_gpu_layers": 0, "model_id": args.model_id, "params_b": args.params_b, "variant_repo": args.model_id,
        "test": "ndcg10_scifact_subset", "metric": "ndcg10", "n_repeats": 1}
    note = (f"real llama.cpp file converted in-job (convert_hf_to_gguf.py + llama-quantize, llama.cpp {sha}) "
            "from the original checkpoint; quality row, not speed")
    work = Path(tempfile.mkdtemp(prefix="gguf_conv_"))
    try:
        src = Path(hf_retry(snapshot_download, args.model_id,
                            allow_patterns=["*.json", "*.safetensors", "*.txt", "*.model", "tokenizer*",
                                            "*.py", "1_Pooling/*", "2_Dense/*", "modules.json"],
                            ignore_patterns=["onnx/*", "openvino/*", "*.onnx"]))
        f16 = work / "model-F16.gguf"
        run([sys.executable, str(Path(args.llama_src) / "convert_hf_to_gguf.py"), str(src), "--outtype", "f16",
             "--outfile", str(f16)])
    except Exception as e:  # noqa: BLE001 - unsupported architecture, missing safetensors, ...
        sink.write(base | {"quant": "F16", "variant_file": "converted:F16", "status": "failed",
                           "notes": ("conversion failed: " + str(e)[-280:]).replace("\n", " ")})
        return 0
    for q in QUANTS:
        g = f16 if q == "F16" else work / f"model-{q}.gguf"
        row = base | {"quant": q, "variant_file": f"converted:{q}"}
        try:
            if q != "F16":
                run([str(Path(args.llama_bin) / "llama-quantize"), str(f16), str(g), q, str(threads)])
            score, desc = evaluate(str(Path(args.llama_bin) / "llama-embedding"), g, args.model_id.split("/")[-1].lower(),
                                   cfg, threads)
            sink.write(row | {"file_size_bytes": g.stat().st_size, "value_mean": round(score, 2), "status": "ok",
                              "notes": f"{desc}; {note}"})
            print("ROW", json.dumps({"model": args.model_id, "quant": q, "ndcg10": round(score, 2)}), flush=True)
        except Exception as e:  # noqa: BLE001
            sink.write(row | {"status": "failed", "notes": str(e)[:300].replace("\n", " ")})
        finally:
            if q != "F16":
                g.unlink(missing_ok=True)
    f16.unlink(missing_ok=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
