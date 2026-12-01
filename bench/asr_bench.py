"""ASR speed: RTFx (audio seconds / processing seconds; higher is faster) on the fixed
600 s clip from prepare_audio.py. Greedy decoding (beam 1), English, no VAD, CPU only.
Model loading is excluded; one warm-up pass on the 30 s clip, then --repeats timed passes.
Backends: whisper_cpp (whisper-cli) and faster_whisper (CTranslate2 int8).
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
                        measure_bandwidth, stats, sysinfo)


def whisper_cpp_pass(exe: str, model: Path, wav: Path, threads: int) -> float:
    cmd = [exe, "-m", str(model), "-f", str(wav), "-t", str(threads), "-l", "en",
           "-bs", "1", "-bo", "1", "-nt", "-np"]
    t0 = time.perf_counter()
    r = subprocess.run(cmd, capture_output=True, text=True)
    wall = time.perf_counter() - t0
    if r.returncode != 0:
        raise RuntimeError(r.stderr[-600:])
    total = re.search(r"total time\s*=\s*([\d.]+)\s*ms", r.stderr)
    load = re.search(r"load time\s*=\s*([\d.]+)\s*ms", r.stderr)
    if total and load:
        return (float(total.group(1)) - float(load.group(1))) / 1000
    return wall


def main() -> int:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    add_common_args(p)
    p.add_argument("--backend", required=True, choices=["whisper_cpp", "faster_whisper"])
    p.add_argument("--audio", required=True, help="600 s WAV from prepare_audio.py")
    p.add_argument("--whisper-cli", default="", help="path to whisper-cli (whisper_cpp backend)")
    p.add_argument("--whisper-version", default="", help="whisper.cpp commit, for the CSV")
    p.add_argument("--models", default="", help="comma list of ids; default all for the backend")
    p.add_argument("--threads", type=int, default=0)
    args = p.parse_args()

    cfg = yaml.safe_load(open(BENCH_DIR / "models.yaml"))["asr"][args.backend]
    if args.models:
        cfg = [m for m in cfg if m["id"] in args.models.split(",")]
    threads = args.threads or os.cpu_count() or 1
    wav, warm = Path(args.audio), Path(args.audio).with_suffix(".30s.wav")
    meta = Path(args.audio).with_suffix(".meta")
    clip_note = meta.read_text().replace("\n", " ").strip() if meta.exists() else ""
    seconds = 600.0
    info = sysinfo()
    print("sysinfo", json.dumps(info), flush=True)
    bw = None if args.no_bandwidth else measure_bandwidth(threads)
    sink = CsvSink(args.out)
    base = base_row(args, info, bw) | {"task": "asr", "backend": args.backend, "threads": threads,
                                       "n_gpu_layers": 0, "test": "rtfx_600s_en", "context_depth": "",
                                       "metric": "rtfx"}

    for m in cfg:
        row = base | {"model_id": m["model_id"]}
        try:
            if args.backend == "whisper_cpp":
                path = hf_download("ggerganov/whisper.cpp", m["file"])
                row |= {"variant_repo": "ggerganov/whisper.cpp", "variant_file": m["file"],
                        "quant": m.get("quant", "F16"), "file_size_bytes": path.stat().st_size,
                        "backend_version": f"whisper.cpp {args.whisper_version}"}
                whisper_cpp_pass(args.whisper_cli, path, warm, threads)
                times = [whisper_cpp_pass(args.whisper_cli, path, wav, threads) for _ in range(args.repeats)]
            else:
                import faster_whisper
                from faster_whisper import WhisperModel

                model = WhisperModel(m["name"], device="cpu", compute_type="int8", cpu_threads=threads)
                row |= {"variant_repo": f"faster-whisper:{m['name']}", "variant_file": "",
                        "quant": "INT8", "backend_version": f"faster-whisper {faster_whisper.__version__}"}

                def one(f: Path) -> float:
                    t0 = time.perf_counter()
                    segs, _ = model.transcribe(str(f), beam_size=1, language="en", vad_filter=False)
                    for _ in segs:
                        pass
                    return time.perf_counter() - t0

                one(warm)
                times = [one(wav) for _ in range(args.repeats)]
            rtfx = [seconds / t for t in times]
            mean, std = stats(rtfx)
            sink.write(row | {"value_mean": round(mean, 2), "value_std": round(std, 2),
                              "n_repeats": len(rtfx), "values_raw": ";".join(f"{v:.2f}" for v in rtfx),
                              "status": "ok", "notes": f"greedy, no VAD; clip {clip_note}"})
        except Exception as e:  # noqa: BLE001
            sink.write(row | {"status": "failed", "notes": str(e)[:300].replace("\n", " ")})
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
