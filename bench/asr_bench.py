"""ASR speed and quality for every variant (whisper.cpp quant files; faster-whisper compute types).

Speed: RTFx = audio seconds / processing seconds (higher is faster) on the fixed 600 s clip
from prepare_audio.py. Greedy decoding (beam 1), English, no VAD, CPU only, model load
excluded; one warm-up pass on the first 30 s, then --repeats timed passes.
Quality (--quality): WER (%) on the first N LibriSpeech test-clean utterances
(models.yaml `asr_quality`), same decoding settings, simple normalisation.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import string
import subprocess
import sys
import time
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
from lib.common import (BENCH_DIR, CsvSink, add_common_args, base_row, hf_download,  # noqa: E402
                        measure_bandwidth, stats, sysinfo)

WHISPER_ARGS = ["-l", "en", "-bs", "1", "-bo", "1", "-nt", "-np"]


def norm(t: str) -> str:
    t = t.lower().replace("-", " ")
    t = t.translate(str.maketrans("", "", string.punctuation))
    return " ".join(t.split())


def wer(refs: list[str], hyps: list[str]) -> float:
    import jiwer

    return 100 * jiwer.wer([norm(r) for r in refs], [norm(h) or "<empty>" for h in hyps])


def whisper_cpp_time(exe: str, model: Path, wav: Path, threads: int) -> float:
    # no "-np" here: whisper-cli now skips whisper_print_timings() under --no-prints
    args = [a for a in WHISPER_ARGS if a != "-np"]
    r = subprocess.run([exe, "-m", str(model), "-f", str(wav), "-t", str(threads), *args],
                       capture_output=True, text=True)
    if r.returncode != 0:
        raise RuntimeError(r.stderr[-600:])
    total = re.search(r"total time\s*=\s*([\d.]+)\s*ms", r.stderr)
    load = re.search(r"load time\s*=\s*([\d.]+)\s*ms", r.stderr)
    if not (total and load):
        raise RuntimeError("whisper timings not found: " + r.stderr[-300:].replace("\n", " "))
    return (float(total.group(1)) - float(load.group(1))) / 1000


def whisper_cpp_transcribe(exe: str, model: Path, wavs: list[Path], threads: int) -> list[str]:
    out = []
    for i in range(0, len(wavs), 50):  # many -f per process; model loads once per chunk
        chunk = wavs[i:i + 50]
        cmd = [exe, "-m", str(model), "-t", str(threads), *WHISPER_ARGS, "-otxt"]
        for w in chunk:
            cmd += ["-f", str(w)]
        r = subprocess.run(cmd, capture_output=True, text=True)
        if r.returncode != 0:
            raise RuntimeError(r.stderr[-600:])
        out += [Path(str(w) + ".txt").read_text().strip() for w in chunk]
    return out


def main() -> int:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    add_common_args(p)
    p.add_argument("--backend", required=True, choices=["whisper_cpp", "faster_whisper"])
    p.add_argument("--audio", required=True, help="600 s WAV from prepare_audio.py")
    p.add_argument("--quality-refs", default="", help="refs.tsv from prepare_audio.prepare_quality_set")
    p.add_argument("--whisper-cli", default="")
    p.add_argument("--whisper-version", default="")
    p.add_argument("--models", default="", help="comma list of ids; default all for the backend")
    p.add_argument("--threads", type=int, default=0)
    args = p.parse_args()

    allcfg = yaml.safe_load(open(BENCH_DIR / "models.yaml"))["asr"]
    if args.backend == "whisper_cpp":
        variants = [dict(m) for m in allcfg["whisper_cpp"]]
    else:
        fw = allcfg["faster_whisper"]
        variants = [{**m, "quant": ct.upper(), "compute_type": ct} for m in fw["models"] for ct in fw["compute_types"]]
    if args.models:
        variants = [v for v in variants if v["id"] in args.models.split(",")]
    threads = args.threads or os.cpu_count() or 1
    wav, warm = Path(args.audio), Path(args.audio).with_suffix(".30s.wav")
    meta = Path(args.audio).with_suffix(".meta")
    clip_note = meta.read_text().replace("\n", " ").strip() if meta.exists() else ""
    qrefs = []
    if args.quality_refs:
        rp = Path(args.quality_refs)
        qrefs = [(rp.parent / a, b) for a, b in (l.split("\t", 1) for l in rp.read_text().splitlines() if l)]
    info = sysinfo()
    print("sysinfo", json.dumps(info), flush=True)
    bw = None if args.no_bandwidth else measure_bandwidth(threads)
    sink = CsvSink(args.out)
    base = base_row(args, info, bw) | {"task": "asr", "backend": args.backend, "threads": threads,
                                       "n_gpu_layers": 0, "context_depth": ""}

    for v in variants:
        row = base | {"model_id": v["model_id"], "quant": v.get("quant", "F16")}
        try:
            if args.backend == "whisper_cpp":
                path = hf_download("ggerganov/whisper.cpp", v["file"])
                row |= {"variant_repo": "ggerganov/whisper.cpp", "variant_file": v["file"],
                        "file_size_bytes": path.stat().st_size,
                        "backend_version": f"whisper.cpp {args.whisper_version}"}
                whisper_cpp_time(args.whisper_cli, path, warm, threads)
                times = [whisper_cpp_time(args.whisper_cli, path, wav, threads) for _ in range(args.repeats)]
                transcribe = lambda ws: whisper_cpp_transcribe(args.whisper_cli, path, ws, threads)  # noqa: E731
            else:
                from importlib import metadata

                from faster_whisper import WhisperModel

                model = WhisperModel(v["name"], device="cpu", compute_type=v["compute_type"], cpu_threads=threads)
                row |= {"variant_repo": f"faster-whisper:{v['name']}", "variant_file": "",
                        "backend_version": f"faster-whisper {metadata.version('faster-whisper')}"}

                import numpy as np
                import soundfile as sf

                def run(f: Path) -> str:
                    # Decode with soundfile (16 kHz mono WAVs from prepare_audio.py) instead of faster-whisper's
                    # PyAV path: PyAV <15 has no wheels left on PyPI and >=15 breaks faster-whisper's av.open().
                    audio, sr = sf.read(str(f), dtype="float32", always_2d=True)
                    assert sr == 16000, f"{f}: expected 16 kHz, got {sr}"
                    segs, _ = model.transcribe(np.ascontiguousarray(audio.mean(axis=1)), beam_size=1,
                                               language="en", vad_filter=False)
                    return " ".join(s.text for s in segs)

                def timed(f: Path) -> float:
                    t0 = time.perf_counter()
                    run(f)
                    return time.perf_counter() - t0

                timed(warm)
                times = [timed(wav) for _ in range(args.repeats)]
                transcribe = lambda ws: [run(w) for w in ws]  # noqa: E731
            rtfx = [600.0 / t for t in times]
            mean, std = stats(rtfx)
            sink.write(row | {"test": "rtfx_600s_en", "metric": "rtfx", "value_mean": round(mean, 2),
                              "value_std": round(std, 2), "n_repeats": len(rtfx),
                              "values_raw": ";".join(f"{x:.2f}" for x in rtfx), "status": "ok",
                              "notes": f"greedy, no VAD; clip {clip_note}"})
            if qrefs:
                hyps = transcribe([w for w, _ in qrefs])
                sink.write(row | {"test": f"wer_librispeech_test_clean_{len(qrefs)}", "metric": "wer_pct",
                                  "value_mean": round(wer([r for _, r in qrefs], hyps), 2), "value_std": "",
                                  "n_repeats": 1, "status": "ok",
                                  "notes": "greedy, lowercase/no-punctuation normalisation; quality row, not speed"})
        except Exception as e:  # noqa: BLE001
            sink.write(row | {"test": "all", "status": "failed", "notes": f"{type(e).__name__}: {str(e)[:280]}".replace("\n", " ")})
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
