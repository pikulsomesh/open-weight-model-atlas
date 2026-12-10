#!/usr/bin/env bash
# CI setup for the hot-swap benchmark on a GitHub-hosted runner (4 vCPU, 16 GB, 14 GB SSD).
# Usage: bench/hotswap/setup_ci.sh [engine|score]
set -euo pipefail
what=${1:-engine}
# Free disk: the kit needs ~35 GB (LTX-Video alone is 25 GB before the encoder is converted).
sudo rm -rf /usr/share/dotnet /usr/local/lib/android /opt/ghc /opt/hostedtoolcache/CodeQL /usr/local/share/boost || true
df -h / | tail -1
python -m pip install --quiet --upgrade pip
python -m pip install --quiet torch --index-url https://download.pytorch.org/whl/cpu
python -m pip install --quiet "huggingface_hub>=0.24" pyyaml psutil requests numpy soundfile pillow "datasets>=3" \
  "transformers>=4.48" "diffusers>=0.33" accelerate sentencepiece protobuf sentence-transformers
if [ "$what" = "score" ]; then
  sudo apt-get install -y -qq ffmpeg >/dev/null || true
fi
if [ "$what" = "engine" ]; then
  sudo apt-get install -y -qq espeak-ng >/dev/null
  python -m pip install --quiet kokoro "misaki[en]"
  bash bench/router/setup_ci.sh llama
fi
python - <<'PY' | tee -a "${GITHUB_STEP_SUMMARY:-/dev/null}"
import importlib
for m in ("torch", "transformers", "diffusers", "kokoro", "sentence_transformers"):
    try:
        print(m, importlib.import_module(m).__version__)
    except Exception as e:
        print(m, "not installed", type(e).__name__)
PY
