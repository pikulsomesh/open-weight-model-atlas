#!/usr/bin/env bash
# One catalog job: measure one model with the backend the plan picked.
# Env (from the workflow matrix): TASK, BACKEND (gguf|hf), MODEL_ID, REPO, PARAMS_B, MACHINE_ID, RUNNER.
set -euo pipefail
HERE=$(cd "$(dirname "$0")" && pwd)
# Batched job: ITEMS = "model_id,repo,params_b;..." (shared TASK/BACKEND/LADDER/DEPTHS come from the
# matrix). Ladder per item: <=4B keeps LADDER, larger uses LADDER9 (breadth9 / large9). A failing model
# never stops the rest of the batch.
if [ -n "${ITEMS:-}" ]; then
  IFS=';' read -ra LIST <<< "$ITEMS"
  BASE_LADDER=${LADDER:-catalog}
  for i in "${!LIST[@]}"; do
    IFS=',' read -r MODEL_ID REPO PARAMS_B <<< "${LIST[$i]}"
    export MODEL_ID REPO PARAMS_B
    if python3 -c "import sys; sys.exit(0 if float('$PARAMS_B') > 4 else 1)"; then
      export LADDER=$([ "$BASE_LADDER" = breadth ] && echo breadth9 || echo large9)
    else
      export LADDER=$BASE_LADDER
    fi
    echo "::group::[$((i+1))/${#LIST[@]}] $TASK $MODEL_ID ($LADDER)"
    ITEMS= bash "$0" || echo "::warning::catalog item failed: $TASK $MODEL_ID"
    rm -rf "$HOME/.cache/huggingface/hub/models--"* 2>/dev/null || true  # 14 GB disk: keep one model at a time
    echo "::endgroup::"
  done
  exit 0
fi
CACHE=${ATLAS_BENCH_CACHE:-$HOME/.cache/atlas-bench}
SLUG=$(echo "$MODEL_ID" | tr '/' '_')
OUT="out/cat_${TASK}_${SLUG}_${RUNNER}${HF_VARIANTS:+_$HF_VARIANTS}.csv"
COMMON=(--machine-id "$MACHINE_ID" --measured-by project --out "$OUT")
MAC=0; [ "$RUNNER" = macos-arm64 ] && MAC=1
python3 -m pip install -q pyyaml huggingface_hub numpy

if [ "$BACKEND" = gguf ]; then
  REF=${LLAMA_REF:-master}
  # 16 GB RAM / 14 GB disk on Linux: cap single files at 11 GB (an 8-9B Q8_0 fits, BF16 does not)
  MAXGB=11; [ $MAC = 1 ] && MAXGB=4.5
  if [ "$TASK" = vlm ]; then
    SKIP_METAL=$((1 - MAC)) bash "$HERE/run_vlm.sh" --repo "$REPO" --model-id "$MODEL_ID" --params-b "$PARAMS_B" \
      --max-file-gb "$MAXGB" "${COMMON[@]}"
    exit 0
  fi
  "$HERE/tools/build_llama.sh" "$REF" "$CACHE/llama-cpu" cpu
  python3 "$HERE/llm_bench.py" --llama-bench "$CACHE/llama-cpu/bin/llama-bench" --backend llama_cpp_cpu \
    --repo "$REPO" --model-id "$MODEL_ID" --params-b "$PARAMS_B" --task "$TASK" --max-file-gb "$MAXGB" \
    --ladder "${LADDER:-catalog}" ${DEPTHS:+--depths "$DEPTHS"} \
    --quality "${COMMON[@]}"
elif [ "${HF_VARIANTS:-}" = GGUF-CONV ]; then
  # "[bench ... hf_variants=GGUF-CONV]": real llama.cpp files converted in the job (embeddings only),
  # to set real 4-bit retention beside the simulated W4-RTN rows. Quality rows only.
  [ "$TASK" = embed ] || { echo "GGUF-CONV is for task embed only; skipping $TASK $MODEL_ID"; exit 0; }
  REF=${LLAMA_REF:-master}
  "$HERE/tools/build_llama.sh" "$REF" "$CACHE/llama-cpu" cpu
  SRC=${LLAMA_SRC:-$CACHE/llama.cpp-src}
  export PIP_EXTRA_INDEX_URL=https://download.pytorch.org/whl/cpu
  python3 -m pip install -q -r "$SRC/requirements/requirements-convert_hf_to_gguf.txt" || \
    python3 -m pip install -q torch transformers sentencepiece protobuf safetensors "$SRC/gguf-py"
  python3 -m pip install -q "$SRC/gguf-py" sentencepiece
  # llama.cpp pins protobuf<5, but recent sentencepiece_model_pb2 files import protobuf.runtime_version (>=5.26)
  python3 -m pip install -q -U "protobuf>=5.29"
  # sentencepiece's bundled sentencepiece_model_pb2 predates protobuf 4: use the pure-Python protobuf backend
  export PROTOCOL_BUFFERS_PYTHON_IMPLEMENTATION=python
  python3 "$HERE/gguf_conv_embed.py" --model-id "$MODEL_ID" --params-b "$PARAMS_B" --llama-src "$SRC" \
    --llama-bin "$CACHE/llama-cpu/bin" "${COMMON[@]}"
else
  # torch and torchvision from the same CPU index: otherwise timm/transformers pull a PyPI torchvision
  # built against another torch, and every vision model fails at import time. PIP_EXTRA_INDEX_URL keeps
  # later installs on the same index.
  export PIP_EXTRA_INDEX_URL=https://download.pytorch.org/whl/cpu
  python3 -m pip install -q torch torchvision
  case "$TASK" in
    embed|rerank) python3 -m pip install -q sentence-transformers einops ;;
    vision) python3 -m pip install -q transformers pillow timm scipy ;;
    asr) python3 -m pip install -q transformers soundfile pyarrow jiwer librosa ;;
    tts|music) python3 -m pip install -q transformers soundfile sentencepiece phonemizer ;;
    image) python3 -m pip install -q diffusers transformers accelerate ;;
    video)
      # Video pipelines (T5/umT5 encoders + denoiser) need more than the 14 GB free disk: drop unused
      # runner toolchains first (~25 GB).
      sudo rm -rf /usr/share/dotnet /usr/local/lib/android /opt/ghc /opt/hostedtoolcache/CodeQL 2>/dev/null || true
      df -h / | tail -1
      python3 -m pip install -q diffusers transformers accelerate sentencepiece protobuf ftfy imageio pillow ;;
  esac
  EXTRA=()
  if [ "$TASK" = asr ]; then
    CLIP=$CACHE/asr_clip_600s.wav; mkdir -p "$CACHE"
    [ -f "$CLIP" ] || python3 "$HERE/prepare_audio.py" "$CLIP"
    QREFS=$(cd "$HERE" && python3 -c "
import yaml; from pathlib import Path; from prepare_audio import prepare_quality_set
q = yaml.safe_load(open('models.yaml'))['asr_quality']
print(prepare_quality_set(Path('$CACHE/asr_quality'), q['repo'], q['revision'], q['config'], q['split'], q['n']))
" 2>/dev/null | tail -1 || true)
    EXTRA+=(--audio "$CLIP"); [ -n "$QREFS" ] && EXTRA+=(--quality-refs "$QREFS")
  fi
  VARIANTS="FP32,INT8-DYNAMIC"; { [ "$TASK" = image ] || [ "$TASK" = video ]; } && VARIANTS="FP32"
  VARIANTS=${HF_VARIANTS:-$VARIANTS}  # "[bench ... split_variants=1]": one variant per job
  python3 "$HERE/hf_bench.py" --task "$TASK" --model-id "$MODEL_ID" --params-b "$PARAMS_B" \
    --variants "$VARIANTS" --quality "${EXTRA[@]}" "${COMMON[@]}"
fi
