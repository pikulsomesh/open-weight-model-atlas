#!/usr/bin/env bash
# Build llama-bench, llama-quantize and llama-mtmd-cli from ggml-org/llama.cpp at a given ref.
# Usage: bench/tools/build_llama.sh <ref> <prefix> [cpu|metal]
# Builds natively on the machine it runs on (GGML_NATIVE), so binaries are never
# cached across runners: GitHub's pools mix CPU models with different ISA extensions.
set -euo pipefail
REF=${1:-master}; PREFIX=${2:-$HOME/.cache/atlas-bench/llama-cpu}; FLAVOR=${3:-cpu}
SRC=${LLAMA_SRC:-$HOME/.cache/atlas-bench/llama.cpp-src}
if [ ! -d "$SRC/.git" ]; then
  git clone --filter=blob:none https://github.com/ggml-org/llama.cpp "$SRC"
fi
git -C "$SRC" fetch -q origin "$REF" 2>/dev/null || git -C "$SRC" fetch -q origin
git -C "$SRC" checkout -q --detach "$REF" 2>/dev/null || git -C "$SRC" checkout -q --detach FETCH_HEAD
EXTRA=()
if [ "$FLAVOR" = metal ]; then EXTRA+=(-DGGML_METAL=ON); else EXTRA+=(-DGGML_METAL=OFF); fi
cmake -S "$SRC" -B "$PREFIX" -DCMAKE_BUILD_TYPE=Release -DGGML_NATIVE=ON \
  -DLLAMA_CURL=OFF -DLLAMA_BUILD_SERVER=OFF -DLLAMA_BUILD_TESTS=OFF "${EXTRA[@]}" >/dev/null
JOBS=$( (nproc || sysctl -n hw.logicalcpu) 2>/dev/null )
cmake --build "$PREFIX" --target llama-bench llama-quantize llama-mtmd-cli llama-embedding -j "$JOBS" >/dev/null
echo "built llama.cpp $(git -C "$SRC" rev-parse --short HEAD) ($FLAVOR) -> $PREFIX/bin"
