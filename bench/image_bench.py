"""Text-to-image speed: stable-diffusion.cpp on CPU, seconds per image (lower is faster).

Fixed prompt, seed 42, sampler euler_a, cfg 1.0 for the turbo models (7.0 for SD 1.5).
Weights are converted at load time to each --type (f16, q8_0, q4_0), which stands in for
the quantization ladder. Timed value = the CLI's reported generation time (model loading
excluded); falls back to wall time if the line is missing. One warm-up, then --repeats runs.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import subprocess
import sys
import tempfile
import time
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
from lib.common import (BENCH_DIR, CsvSink, add_common_args, base_row, hf_download,  # noqa: E402
                        stats, sysinfo)

PROMPT = "a red bicycle leaning against a stone wall, morning light, photograph"


def one_run(exe: str, model: Path, wtype: str, w: int, h: int, steps: int, cfg: float, threads: int) -> float:
    out = Path(tempfile.mkdtemp()) / "img.png"
    cmd = [exe, "-m", str(model), "-p", PROMPT, "-W", str(w), "-H", str(h), "--steps", str(steps),
           "--cfg-scale", str(cfg), "--sampling-method", "euler_a", "-s", "42", "-t", str(threads),
           "--type", wtype, "-o", str(out)]
    t0 = time.perf_counter()
    r = subprocess.run(cmd, capture_output=True, text=True, timeout=5400)
    wall = time.perf_counter() - t0
    log = r.stdout + r.stderr
    if r.returncode != 0 or not out.exists():
        raise RuntimeError(f"exit {r.returncode}: {log[-500:]}")
    m = re.search(r"(?:txt2img|generate_image|generating image)\w*\s+completed in\s+([\d.]+)\s*s", log)
    return float(m.group(1)) if m else wall


def main() -> int:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    add_common_args(p)
    p.add_argument("--model", required=True, help="image id from bench/models.yaml")
    p.add_argument("--sd-cli", required=True)
    p.add_argument("--backend-version", default="")
    p.add_argument("--max-pixels", type=int, default=0, help="skip settings above this many pixels")
    args = p.parse_args()

    m = next(x for x in yaml.safe_load(open(BENCH_DIR / "models.yaml"))["image"] if x["id"] == args.model)
    threads = os.cpu_count() or 1
    info = sysinfo()
    print("sysinfo", json.dumps(info), flush=True)
    sink = CsvSink(args.out)
    base = base_row(args, info, None) | {"task": "image", "backend": "stable_diffusion_cpp_cpu",
                                         "backend_version": args.backend_version, "threads": threads,
                                         "n_gpu_layers": 0, "model_id": m["model_id"], "variant_repo": m["repo"],
                                         "variant_file": m["file"], "context_depth": "", "metric": "s_per_image"}
    try:
        path = hf_download(m["repo"], m["file"])
    except Exception as e:  # noqa: BLE001
        sink.write(base | {"test": "all", "status": "failed", "notes": f"download: {str(e)[:250]}"})
        return 0
    cfg_scale = 1.0 if "turbo" in m["id"] else 7.0
    for wtype in m["types"]:
        for s in m["settings"]:
            row = base | {"quant": wtype.upper(), "file_size_bytes": path.stat().st_size,
                          "test": f"{s['w']}x{s['h']}_{s['steps']}step"}
            if args.max_pixels and s["w"] * s["h"] > args.max_pixels:
                sink.write(row | {"status": "skipped", "notes": "resolution too large for this machine's RAM"})
                continue
            try:
                one_run(args.sd_cli, path, wtype, s["w"], s["h"], s["steps"], cfg_scale, threads)
                vals = [one_run(args.sd_cli, path, wtype, s["w"], s["h"], s["steps"], cfg_scale, threads)
                        for _ in range(args.repeats)]
                mean, std = stats(vals)
                sink.write(row | {"value_mean": round(mean, 2), "value_std": round(std, 2), "n_repeats": len(vals),
                                  "values_raw": ";".join(f"{v:.2f}" for v in vals), "status": "ok",
                                  "notes": f"euler_a, cfg {cfg_scale}, seed 42"})
            except Exception as e:  # noqa: BLE001
                sink.write(row | {"status": "failed", "notes": str(e)[:300].replace("\n", " ")})
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
