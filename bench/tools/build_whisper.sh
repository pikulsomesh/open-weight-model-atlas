#!/usr/bin/env bash
# Build whisper-cli from ggml-org/whisper.cpp at a given ref (native CPU build, no GPU).
# Usage: bench/tools/build_whisper.sh <ref> <prefix>
set -euo pipefail
REF=${1:-master}; PREFIX=${2:-$HOME/.cache/atlas-bench/whisper-cpu}
SRC=${WHISPER_SRC:-$HOME/.cache/atlas-bench/whisper.cpp-src}
[ -d "$SRC/.git" ] || git clone --filter=blob:none https://github.com/ggml-org/whisper.cpp "$SRC"
git -C "$SRC" fetch -q origin "$REF" 2>/dev/null || git -C "$SRC" fetch -q origin
git -C "$SRC" checkout -q --detach "$REF" 2>/dev/null || git -C "$SRC" checkout -q --detach FETCH_HEAD
cmake -S "$SRC" -B "$PREFIX" -DCMAKE_BUILD_TYPE=Release -DGGML_NATIVE=ON -DGGML_METAL=OFF \
  -DWHISPER_BUILD_TESTS=OFF >/dev/null
JOBS=$( (nproc || sysctl -n hw.logicalcpu) 2>/dev/null )
cmake --build "$PREFIX" --target whisper-cli -j "$JOBS" >/dev/null
echo "built whisper.cpp $(git -C "$SRC" rev-parse --short HEAD) -> $PREFIX/bin"
