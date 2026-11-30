#!/usr/bin/env bash
# Classic-vision speed harness (ONNX Runtime, CPU). Protocol: docs/project-knowledge/06_speed_protocol.md
# Usage: bench/run_vision.sh --machine-id <id> --out <csv> [--tier-id ...] [--measured-by ...]
set -euo pipefail
HERE=$(cd "$(dirname "$0")" && pwd)
python3 -m pip install -q pyyaml huggingface_hub numpy onnxruntime
python3 "$HERE/vision_bench.py" "$@"
