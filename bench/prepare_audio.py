"""Build the fixed ASR clip: 600 s, 16 kHz mono 16-bit WAV, English read speech.

Source: LibriSpeech (CC BY 4.0) long-form concatenation `distil-whisper/librispeech_long`
on the HF Hub, tiled to exactly 600 s. Fallback: whisper.cpp's samples/jfk.wav (public
domain) tiled. Speed metrics do not depend on transcript accuracy, so tiling is fine;
the CSV notes record which source and the WAV sha256 were used.
Usage: python bench/prepare_audio.py <out.wav>   (also writes <out>.30s.wav for warm-up)
"""
from __future__ import annotations

import hashlib
import io
import sys
import urllib.request
import wave
from pathlib import Path

import numpy as np

SR, SECONDS = 16000, 600


def from_librispeech_long() -> np.ndarray:
    import pyarrow.parquet as pq
    import soundfile as sf
    from huggingface_hub import HfApi, hf_hub_download

    repo = "distil-whisper/librispeech_long"
    files = sorted(f for f in HfApi().list_repo_files(repo, repo_type="dataset") if f.endswith(".parquet"))
    clean = [f for f in files if "clean" in f] or files
    table = pq.read_table(hf_hub_download(repo, clean[0], repo_type="dataset"))
    col = next(c for c in table.column_names if c == "audio")
    chunks = []
    for item in table.column(col).to_pylist():
        data, sr = sf.read(io.BytesIO(item["bytes"]), dtype="float32")
        if data.ndim > 1:
            data = data.mean(axis=1)
        if sr != SR:
            idx = np.arange(0, len(data), sr / SR)
            data = np.interp(idx, np.arange(len(data)), data).astype("float32")
        chunks.append(data)
    return np.concatenate(chunks)


def from_jfk() -> np.ndarray:
    url = "https://raw.githubusercontent.com/ggml-org/whisper.cpp/master/samples/jfk.wav"
    with urllib.request.urlopen(url, timeout=60) as r, wave.open(io.BytesIO(r.read())) as w:
        assert w.getframerate() == SR and w.getnchannels() == 1
        return np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype("float32") / 32768


def write(path: Path, x: np.ndarray) -> str:
    pcm = (np.clip(x, -1, 1) * 32767).astype(np.int16)
    with wave.open(str(path), "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> int:
    out = Path(sys.argv[1] if len(sys.argv) > 1 else "asr_clip_600s.wav")
    try:
        src, x = "distil-whisper/librispeech_long (LibriSpeech, CC BY 4.0)", from_librispeech_long()
    except Exception as e:  # noqa: BLE001
        print(f"librispeech_long unavailable ({e}); falling back to jfk.wav")
        src, x = "whisper.cpp samples/jfk.wav (public domain)", from_jfk()
    n = SR * SECONDS
    x = np.tile(x, int(np.ceil(n / len(x))))[:n]
    sha = write(out, x)
    write(out.with_suffix(".30s.wav"), x[: SR * 30])
    out.with_suffix(".meta").write_text(f"source={src}\nseconds={SECONDS}\nsha256={sha}\n")
    print(f"wrote {out} ({SECONDS} s) from {src}, sha256={sha}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())


def prepare_quality_set(out_dir: Path, repo: str, revision: str, config: str, split: str, n: int) -> Path:
    """Write the first n utterances of a LibriSpeech parquet split as 16 kHz WAVs plus refs.tsv
    (file<TAB>reference). Returns the refs.tsv path."""
    import pyarrow.parquet as pq
    import soundfile as sf
    from huggingface_hub import HfApi, hf_hub_download

    out_dir.mkdir(parents=True, exist_ok=True)
    refs = out_dir / "refs.tsv"
    if refs.exists():
        return refs
    files = sorted(f for f in HfApi().list_repo_files(repo, repo_type="dataset", revision=revision)
                   if f.endswith(".parquet") and f"{config}/" in f and f"/{split}" in f.replace("-", "/"))
    if not files:
        raise RuntimeError(f"no {config}/{split} parquet in {repo}@{revision}")
    lines = []
    for f in files:
        t = pq.read_table(hf_hub_download(repo, f, repo_type="dataset", revision=revision))
        for item in t.to_pylist():
            data, sr = sf.read(io.BytesIO(item["audio"]["bytes"]), dtype="float32")
            if sr != SR:
                idx = np.arange(0, len(data), sr / SR)
                data = np.interp(idx, np.arange(len(data)), data).astype("float32")
            wav = out_dir / f"{len(lines):04d}.wav"
            write(wav, data)
            lines.append(f"{wav.name}\t{item['text']}")
            if len(lines) >= n:
                break
        if len(lines) >= n:
            break
    refs.write_text("\n".join(lines) + "\n")
    return refs
