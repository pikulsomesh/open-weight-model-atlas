#!/usr/bin/env bash
# Text-to-image speed harness (stable-diffusion.cpp, CPU). Protocol: docs/project-knowledge/06_speed_protocol.md
# Usage: bench/run_image.sh --model <image id> --machine-id <id> --out <csv> [--max-pixels N] [...]
set -euo pipefail
HERE=$(cd "$(dirname "$0")" && pwd)
CACHE=${ATLAS_BENCH_CACHE:-$HOME/.cache/atlas-bench}
python3 -m pip install -q pyyaml huggingface_hub
OUT=$("$HERE/tools/build_sd.sh" "${SD_REF:-master}" "$CACHE/sd-cpu")
echo "$OUT"
SD=$(echo "$OUT" | tail -1)
VER=$(echo "$OUT" | grep '^built' | sed 's/^built //')
python3 "$HERE/image_bench.py" --sd-cli "$SD" --backend-version "$VER" "$@"
