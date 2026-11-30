#!/usr/bin/env bash
# ASR speed harness (whisper.cpp + faster-whisper, CPU). Protocol: docs/project-knowledge/06_speed_protocol.md
# Usage: bench/run_asr.sh --machine-id <id> --out <csv> [--tier-id ...] [--measured-by ...]
set -euo pipefail
HERE=$(cd "$(dirname "$0")" && pwd)
CACHE=${ATLAS_BENCH_CACHE:-$HOME/.cache/atlas-bench}
REF=${WHISPER_REF:-master}
python3 -m pip install -q pyyaml huggingface_hub numpy soundfile pyarrow faster-whisper
CLIP=$CACHE/asr_clip_600s.wav
mkdir -p "$CACHE"; [ -f "$CLIP" ] || python3 "$HERE/prepare_audio.py" "$CLIP"

"$HERE/tools/build_whisper.sh" "$REF" "$CACHE/whisper-cpu"
VER=$(git -C "${WHISPER_SRC:-$CACHE/whisper.cpp-src}" rev-parse --short HEAD)
python3 "$HERE/asr_bench.py" --backend whisper_cpp --audio "$CLIP" \
  --whisper-cli "$CACHE/whisper-cpu/bin/whisper-cli" --whisper-version "$VER" "$@"
python3 "$HERE/asr_bench.py" --backend faster_whisper --audio "$CLIP" --no-bandwidth "$@"
