"""Classic-vision speed: ONNX Runtime on CPU, batch 1, images/s (higher is faster).

Input is random float32 of the configured size (speed does not depend on pixel
content); masks get ones. 10 warm-up inferences, then --repeats blocks of 20 timed
inferences; each block gives one images/s sample. intra-op threads = all logical cores.
"""
from __future__ import annotations

import argparse
import json
import os
import sys
import time
from importlib import metadata
from pathlib import Path

import numpy as np
import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
from lib.common import (BENCH_DIR, CsvSink, add_common_args, base_row, hf_download,  # noqa: E402
                        resolve_hf_file, stats, sysinfo)


def feeds(sess, size: int) -> dict:
    """Batch-1 inputs: static dims kept, dynamic dims filled with 1 (batch), 3 (channels), size (H, W)."""
    out = {}
    for i in sess.get_inputs():
        if "mask" in i.name:
            fill = [1, size, size][: len(i.shape)]
            shape = [d if isinstance(d, int) and d > 0 else f for d, f in zip(i.shape, fill)]
            out[i.name] = np.ones(shape, dtype=np.int64)
            continue
        fill = [1, 3, size, size] if len(i.shape) == 4 else [1] * len(i.shape)
        shape = [d if isinstance(d, int) and d > 0 else f for d, f in zip(i.shape, fill)]
        dtype = np.float16 if "float16" in i.type else np.float32
        out[i.name] = np.random.default_rng(0).standard_normal(shape).astype(dtype)
    return out


def main() -> int:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    add_common_args(p)
    p.add_argument("--models", default="", help="comma list of ids; default all")
    args = p.parse_args()
    import onnxruntime as ort

    cfg = yaml.safe_load(open(BENCH_DIR / "models.yaml"))
    models = [m for m in cfg["vision"] if not args.models or m["id"] in args.models.split(",")]
    threads = os.cpu_count() or 1
    info = sysinfo()
    print("sysinfo", json.dumps(info), flush=True)
    sink = CsvSink(args.out)
    base = base_row(args, info, None) | {"task": "vision", "backend": "onnxruntime_cpu",
                                         "backend_version": f"onnxruntime {metadata.version('onnxruntime')}",
                                         "threads": threads, "n_gpu_layers": 0, "context_depth": "",
                                         "metric": "images_s"}
    for m in models:
        for quant, fname in cfg["vision_files"].items():
            row = base | {"model_id": m["model_id"], "variant_repo": m["repo"], "variant_file": fname,
                          "quant": quant, "test": f"{m['task']}_{m['size']}px_b1"}
            try:
                f, size = resolve_hf_file(m["repo"], fname)
                if not f:
                    print(f"skip {m['id']} {quant}: {fname} not in {m['repo']}")
                    continue
                path = hf_download(m["repo"], f)
                so = ort.SessionOptions()
                so.intra_op_num_threads = threads
                sess = ort.InferenceSession(str(path), so, providers=["CPUExecutionProvider"])
                x = feeds(sess, m["size"])
                for _ in range(10):
                    sess.run(None, x)
                samples = []
                for _ in range(args.repeats):
                    t0 = time.perf_counter()
                    for _ in range(20):
                        sess.run(None, x)
                    samples.append(20 / (time.perf_counter() - t0))
                mean, std = stats(samples)
                sink.write(row | {"file_size_bytes": size, "value_mean": round(mean, 2), "value_std": round(std, 2),
                                  "n_repeats": len(samples), "values_raw": ";".join(f"{s:.2f}" for s in samples),
                                  "status": "ok", "notes": f"latency {1000/mean:.1f} ms/image"})
            except Exception as e:  # noqa: BLE001
                sink.write(row | {"status": "failed", "notes": str(e)[:300].replace("\n", " ")})
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
