#!/usr/bin/env bash
# ASR speed + WER harness (whisper.cpp + faster-whisper, CPU). Protocol: docs/project-knowledge/06_speed_protocol.md
# Usage: bench/run_asr.sh --machine-id <id> --out <csv> [--tier-id ...] [--measured-by ...]
set -euo pipefail
HERE=$(cd "$(dirname "$0")" && pwd)
CACHE=${ATLAS_BENCH_CACHE:-$HOME/.cache/atlas-bench}
REF=${WHISPER_REF:-master}
python3 -m pip install -q pyyaml huggingface_hub numpy soundfile pyarrow faster-whisper jiwer 'av<15'
CLIP=$CACHE/asr_clip_600s.wav
mkdir -p "$CACHE"; [ -f "$CLIP" ] || python3 "$HERE/prepare_audio.py" "$CLIP"
QREFS=$(cd "$HERE" && python3 -c "
import yaml, sys; from pathlib import Path; from prepare_audio import prepare_quality_set
q = yaml.safe_load(open('models.yaml'))['asr_quality']
try: print(prepare_quality_set(Path('$CACHE/asr_quality'), q['repo'], q['revision'], q['config'], q['split'], q['n']))
except Exception as e: print(f'quality set unavailable: {e}', file=sys.stderr); print('')
" | tail -1)
QARG=(); [ -n "$QREFS" ] && QARG=(--quality-refs "$QREFS")

# ASR_BACKENDS selects backends (default both); pass --models to limit model ids.
for B in ${ASR_BACKENDS:-whisper_cpp faster_whisper}; do
  if [ "$B" = whisper_cpp ]; then
    "$HERE/tools/build_whisper.sh" "$REF" "$CACHE/whisper-cpu"
    VER=$(git -C "${WHISPER_SRC:-$CACHE/whisper.cpp-src}" rev-parse --short HEAD)
    python3 "$HERE/asr_bench.py" --backend whisper_cpp --audio "$CLIP" "${QARG[@]}" \
      --whisper-cli "$CACHE/whisper-cpu/bin/whisper-cli" --whisper-version "$VER" "$@"
  else
    python3 "$HERE/asr_bench.py" --backend faster_whisper --audio "$CLIP" "${QARG[@]}" "$@"
  fi
done
