#!/usr/bin/env bash
# TTS speed harness (Piper + Kokoro-82M, CPU). Protocol: docs/project-knowledge/06_speed_protocol.md
# Usage: bench/run_tts.sh --machine-id <id> --out <csv> [--tier-id ...] [--measured-by ...]
set -euo pipefail
HERE=$(cd "$(dirname "$0")" && pwd)
python3 -m pip install -q pyyaml huggingface_hub piper-tts kokoro-onnx
python3 "$HERE/tts_bench.py" --backend piper "$@"
python3 "$HERE/tts_bench.py" --backend kokoro "$@"
