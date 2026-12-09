#!/usr/bin/env bash
# VLM speed harness (llama.cpp llama-mtmd-cli). Protocol: docs/project-knowledge/06_speed_protocol.md
# Usage: bench/run_vlm.sh --model <vlm id> --machine-id <id> --out <csv> [--max-file-gb N] [...]
set -euo pipefail
HERE=$(cd "$(dirname "$0")" && pwd)
CACHE=${ATLAS_BENCH_CACHE:-$HOME/.cache/atlas-bench}
REF=${LLAMA_REF:-master}
python3 -m pip install -q pyyaml huggingface_hub pillow
IMG=$CACHE/vlm_test.png; mkdir -p "$CACHE"; [ -f "$IMG" ] || python3 "$HERE/tools/make_test_image.py" "$IMG"
"$HERE/tools/build_llama.sh" "$REF" "$CACHE/llama-cpu" cpu
VER="llama.cpp $(git -C "${LLAMA_SRC:-$CACHE/llama.cpp-src}" rev-parse --short HEAD)"
python3 "$HERE/vlm_bench.py" --mtmd-cli "$CACHE/llama-cpu/bin/llama-mtmd-cli" --backend llama_cpp_cpu \
  --backend-version "$VER" --image "$IMG" "$@"
if [ "$(uname -s)" = Darwin ] && [ "${SKIP_METAL:-0}" != 1 ]; then
  "$HERE/tools/build_llama.sh" "$REF" "$CACHE/llama-metal" metal
  python3 "$HERE/vlm_bench.py" --mtmd-cli "$CACHE/llama-metal/bin/llama-mtmd-cli" --backend llama_cpp_metal \
    --backend-version "$VER" --ngl 99 --image "$IMG" "$@"
fi
