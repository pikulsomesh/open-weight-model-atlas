"""TTS speed: real-time factor RTF = synthesis seconds / audio seconds (lower is faster)
for the fixed ~500-character paragraph in bench/assets/tts_paragraph.txt. CPU only,
default voice/speaker, speed 1.0. One warm-up synthesis, then --repeats timed runs.
Model loading is excluded. Backends: piper (piper-tts) and kokoro (kokoro-onnx).
"""
from __future__ import annotations

import argparse
import io
import json
import os
import sys
import time
import urllib.request
import wave
from importlib import metadata
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
from lib.common import (BENCH_DIR, CsvSink, add_common_args, base_row, hf_download,  # noqa: E402
                        stats, sysinfo)

KOKORO_RELEASE = "https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/"


def fetch(url: str, dest: Path) -> Path:
    if not dest.exists():
        dest.parent.mkdir(parents=True, exist_ok=True)
        urllib.request.urlretrieve(url, dest)
    return dest


def piper_synth_factory(model_path: Path):
    from piper import PiperVoice

    voice = PiperVoice.load(str(model_path))

    def synth(text: str) -> float:
        buf = io.BytesIO()
        with wave.open(buf, "wb") as w:
            if hasattr(voice, "synthesize_wav"):  # piper-tts >= 1.3
                voice.synthesize_wav(text, w)
            else:
                voice.synthesize(text, w)
        buf.seek(0)
        with wave.open(buf) as w:
            return w.getnframes() / w.getframerate()
    return synth


def kokoro_synth_factory(model_path: Path, voices: Path):
    from kokoro_onnx import Kokoro

    k = Kokoro(str(model_path), str(voices))

    def synth(text: str) -> float:
        samples, sr = k.create(text, voice="af_heart", speed=1.0, lang="en-us")
        return len(samples) / sr
    return synth


def main() -> int:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    add_common_args(p)
    p.add_argument("--backend", required=True, choices=["piper", "kokoro"])
    args = p.parse_args()

    text = (BENCH_DIR / "assets" / "tts_paragraph.txt").read_text().strip()
    cfg = yaml.safe_load(open(BENCH_DIR / "models.yaml"))["tts"][args.backend]
    info = sysinfo()
    print("sysinfo", json.dumps(info), flush=True)
    sink = CsvSink(args.out)
    cache = Path(os.environ.get("ATLAS_BENCH_CACHE", Path.home() / ".cache/atlas-bench")) / "tts"
    pkg = "piper-tts" if args.backend == "piper" else "kokoro-onnx"
    base = base_row(args, info, None) | {
        "task": "tts", "backend": args.backend, "backend_version": f"{pkg} {metadata.version(pkg)}",
        "threads": os.cpu_count(), "n_gpu_layers": 0, "test": f"rtf_{len(text)}char_en",
        "context_depth": "", "metric": "rtf"}

    for m in cfg:
        row = base | {"model_id": m["model_id"], "variant_file": m["file"], "quant": m.get("quant", "FP32")}
        try:
            if args.backend == "piper":
                onnx = hf_download("rhasspy/piper-voices", m["file"])
                hf_download("rhasspy/piper-voices", m["file"] + ".json")
                row |= {"variant_repo": "rhasspy/piper-voices", "file_size_bytes": onnx.stat().st_size,
                        "notes": f"voice {m['id']}"}
                synth = piper_synth_factory(onnx)
            else:
                onnx = fetch(KOKORO_RELEASE + m["file"], cache / m["file"])
                voices = fetch(KOKORO_RELEASE + "voices-v1.0.bin", cache / "voices-v1.0.bin")
                row |= {"variant_repo": "github:thewh1teagle/kokoro-onnx model-files-v1.0",
                        "file_size_bytes": onnx.stat().st_size, "notes": "voice af_heart"}
                synth = kokoro_synth_factory(onnx, voices)
            synth(text)  # warm-up
            rtf = []
            for _ in range(args.repeats):
                t0 = time.perf_counter()
                audio_s = synth(text)
                rtf.append((time.perf_counter() - t0) / audio_s)
            mean, std = stats(rtf)
            sink.write(row | {"value_mean": round(mean, 4), "value_std": round(std, 4), "n_repeats": len(rtf),
                              "values_raw": ";".join(f"{v:.4f}" for v in rtf), "status": "ok",
                              "notes": row["notes"] + f"; audio {audio_s:.1f} s"})
        except Exception as e:  # noqa: BLE001
            sink.write(row | {"status": "failed", "notes": str(e)[:300].replace("\n", " ")})
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
