#!/usr/bin/env bash
# Make sure build tools exist on a GitHub-hosted runner and print what we run on.
set -euo pipefail
if ! command -v cmake >/dev/null; then
  if command -v apt-get >/dev/null; then sudo apt-get update -q && sudo apt-get install -y -q cmake; else brew install cmake; fi
fi
python3 -m pip install -q --upgrade pip pyyaml huggingface_hub
echo "runner: ${RUNNER_OS:-?} ${RUNNER_ARCH:-?} image ${ImageOS:-?} ${ImageVersion:-?}"
(lscpu 2>/dev/null || sysctl -a 2>/dev/null | grep -E 'machdep.cpu.brand|hw.(physical|logical)cpu|hw.memsize') | head -30
df -h "$HOME" | tail -1
