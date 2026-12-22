#!/usr/bin/env bash
# LLM speed harness (llama.cpp llama-bench). Protocol: docs/project-knowledge/06_speed_protocol.md
#
# Example (the maintainer's own Mac mini M2 16 GB, CPU and Metal):
#   bench/run_llm.sh --model qwen3-4b --machine-id maintainer_mac_mini_m2_16g --measured-by project \
#       --out bench/results/$(date +%F)_mac-mini-m2-16gb.csv
# Extra arguments go straight to bench/llm_bench.py (see --help).
#
# Env: LLAMA_REF (llama.cpp git ref, default master), ATLAS_BENCH_CACHE (build dir).
set -euo pipefail
HERE=$(cd "$(dirname "$0")" && pwd)
CACHE=${ATLAS_BENCH_CACHE:-$HOME/.cache/atlas-bench}
REF=${LLAMA_REF:-master}
python3 -c "import yaml, huggingface_hub, numpy" 2>/dev/null || python3 -m pip install -q pyyaml huggingface_hub numpy

"$HERE/tools/build_llama.sh" "$REF" "$CACHE/llama-cpu" cpu
python3 "$HERE/llm_bench.py" --llama-bench "$CACHE/llama-cpu/bin/llama-bench" \
  --backend llama_cpp_cpu --ngl 0 "$@"

if [ "$(uname -s)" = Darwin ] && [ "${SKIP_METAL:-0}" != 1 ]; then
  "$HERE/tools/build_llama.sh" "$REF" "$CACHE/llama-metal" metal
  python3 "$HERE/llm_bench.py" --llama-bench "$CACHE/llama-metal/bin/llama-bench" \
    --backend llama_cpp_metal --ngl 99 --no-bandwidth "$@"
fi
