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
      mkdir -p "$RUNNER_TEMP/llama" && cd "$RUNNER_TEMP/llama"
      # Newest release that ships a plain CPU build for Linux x86-64 (asset naming and
      # release layout have changed over time, so search instead of hard-coding).
      asset=""
      tags=$(gh release list --repo ggml-org/llama.cpp --limit 30 --exclude-drafts --json tagName -q '.[].tagName')
      echo "candidate llama.cpp releases: $(echo $tags | head -c 300)"
      for tag in $tags; do : ; done
      for tag in $(gh release list --repo ggml-org/llama.cpp --limit 30 --exclude-drafts --json tagName -q '.[].tagName'); do
        gh release view "$tag" --repo ggml-org/llama.cpp --json assets -q '.assets[].name' > assets.txt || continue
        asset=$(grep -Ei '(ubuntu|linux)' assets.txt | grep -Ei '(x64|x86_64|amd64)' \
                | grep -Eiv '(vulkan|cuda|rocm|hip|sycl|openvino|musa|kompute|arm|aarch64|cudart|\.sha|\.sig)' \
                | grep -Ei '\.(zip|tar\.gz|tgz)$' | head -1 || true)
        [ -n "$asset" ] && break
      done
      [ -n "$asset" ] || { echo "no Linux x64 CPU asset in the last 30 releases"; exit 1; }
      echo "llama.cpp release: $tag" | tee -a "$GITHUB_STEP_SUMMARY"
      echo "using asset: $asset" | tee -a "$GITHUB_STEP_SUMMARY"
      gh release download "$tag" --repo ggml-org/llama.cpp --pattern "$asset"
      case "$asset" in *.zip) unzip -q "$asset" ;; *) tar xzf "$asset" ;; esac
      server=$(find "$RUNNER_TEMP/llama" -type f -name llama-server | head -1)
      [ -n "$server" ] || { echo "llama-server not in $asset"; find "$RUNNER_TEMP/llama" | head -50; exit 1; }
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
      python -m pip install --quiet sentence-transformers
      echo "JULIA_MODEL_DIR=$RUNNER_TEMP/Julia-1" >> "$GITHUB_ENV"
      python -c "import torch, transformers; print('torch', torch.__version__, 'transformers', transformers.__version__)" | tee -a "$GITHUB_STEP_SUMMARY"
      ;;
  esac
done
