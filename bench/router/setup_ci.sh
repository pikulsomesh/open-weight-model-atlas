#!/usr/bin/env bash
# CI setup for the router pilot. Usage: setup_ci.sh [llama] [julia]
# Installs into the GitHub-hosted runner; logs versions for the results.
set -euo pipefail
python -m pip install --quiet --upgrade pip
python -m pip install --quiet "huggingface_hub>=0.24" pyyaml psutil requests "datasets>=3"
for what in "$@"; do
  case "$what" in
    llama)
      # Latest llama.cpp CPU build for Ubuntu x64; the tag is logged so results can be tied to it.
      tag=$(gh release view --repo ggml-org/llama.cpp --json tagName -q .tagName)
      echo "llama.cpp release: $tag" | tee -a "$GITHUB_STEP_SUMMARY"
      mkdir -p "$RUNNER_TEMP/llama" && cd "$RUNNER_TEMP/llama"
      gh release download "$tag" --repo ggml-org/llama.cpp --pattern "llama-*-bin-ubuntu-x64.zip" \
        || gh release download "$tag" --repo ggml-org/llama.cpp --pattern "llama-*-bin-ubuntu-x64.tar.gz"
      for f in llama-*-bin-ubuntu-x64.*; do
        case "$f" in *.zip) unzip -q "$f" ;; *.tar.gz) tar xzf "$f" ;; esac
      done
      server=$(find "$RUNNER_TEMP/llama" -type f -name llama-server | head -1)
      chmod +x "$server"
      echo "LLAMA_SERVER=$server" >> "$GITHUB_ENV"
      echo "LD_LIBRARY_PATH=$(dirname "$server"):${LD_LIBRARY_PATH:-}" >> "$GITHUB_ENV"
      cd - >/dev/null
      echo "llama.cpp tag: $tag" > "$RUNNER_TEMP/llama/VERSION"
      ;;
    julia)
      # Julia-1 (SupersonicLabs, Apache-2.0) ships as a local Python package inside its HF repo.
      python -m pip install --quiet torch --index-url https://download.pytorch.org/whl/cpu
      python -c "from huggingface_hub import snapshot_download; snapshot_download('SupersonicLabs/Julia-1', local_dir='$RUNNER_TEMP/Julia-1')"
      python -m pip install --quiet -e "$RUNNER_TEMP/Julia-1"
      echo "JULIA_MODEL_DIR=$RUNNER_TEMP/Julia-1" >> "$GITHUB_ENV"
      python -c "import torch, transformers; print('torch', torch.__version__, 'transformers', transformers.__version__)" | tee -a "$GITHUB_STEP_SUMMARY"
      ;;
  esac
done
