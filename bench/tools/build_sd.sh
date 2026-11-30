#!/usr/bin/env bash
# Build stable-diffusion.cpp (CPU, native) at a given ref. Prints the CLI path on the last line.
# Usage: bench/tools/build_sd.sh <ref> <prefix>
set -euo pipefail
REF=${1:-master}; PREFIX=${2:-$HOME/.cache/atlas-bench/sd-cpu}
SRC=${SD_SRC:-$HOME/.cache/atlas-bench/stable-diffusion.cpp-src}
[ -d "$SRC/.git" ] || git clone --recursive https://github.com/leejet/stable-diffusion.cpp "$SRC"
git -C "$SRC" fetch -q origin "$REF" 2>/dev/null || true
git -C "$SRC" checkout -q --detach "$REF" 2>/dev/null || git -C "$SRC" checkout -q --detach FETCH_HEAD
git -C "$SRC" submodule update -q --init --recursive
cmake -S "$SRC" -B "$PREFIX" -DCMAKE_BUILD_TYPE=Release -DGGML_NATIVE=ON >/dev/null
JOBS=$( (nproc || sysctl -n hw.logicalcpu) 2>/dev/null )
cmake --build "$PREFIX" -j "$JOBS" >/dev/null
BIN=$(ls "$PREFIX"/bin/sd-cli "$PREFIX"/bin/sd 2>/dev/null | head -1)
echo "built stable-diffusion.cpp $(git -C "$SRC" rev-parse --short HEAD)"
echo "$BIN"
