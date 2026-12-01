#!/usr/bin/env bash
# Text-to-image speed harness (stable-diffusion.cpp, CPU). Protocol: docs/project-knowledge/06_speed_protocol.md
# Usage: bench/run_image.sh --model <image id> --machine-id <id> --out <csv> [--max-pixels N] [...]
set -euo pipefail
HERE=$(cd "$(dirname "$0")" && pwd)
CACHE=${ATLAS_BENCH_CACHE:-$HOME/.cache/atlas-bench}
python3 -m pip install -q pyyaml huggingface_hub
ARGS=("$@")
if ! OUT=$("$HERE/tools/build_sd.sh" "${SD_REF:-master}" "$CACHE/sd-cpu"); then
  for ((i=0; i<${#ARGS[@]}; i++)); do
    case "${ARGS[$i]}" in --out) CSV=${ARGS[$((i+1))]};; --machine-id) MID=${ARGS[$((i+1))]};; --model) MOD=${ARGS[$((i+1))]};; esac
  done
  python3 "$HERE/tools/write_row.py" "$CSV" "$MID" image "$MOD" failed "stable-diffusion.cpp build failed (see job log)"
  exit 0
fi
echo "$OUT"
SD=$(echo "$OUT" | tail -1)
VER=$(echo "$OUT" | grep '^built' | sed 's/^built //')
python3 "$HERE/image_bench.py" --sd-cli "$SD" --backend-version "$VER" "$@"
