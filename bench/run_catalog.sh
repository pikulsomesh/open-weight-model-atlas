#!/usr/bin/env bash
# One catalog job: measure one model with the backend the plan picked.
# Env (from the workflow matrix): TASK, BACKEND (gguf|hf), MODEL_ID, REPO, PARAMS_B, MACHINE_ID, RUNNER.
set -euo pipefail
HERE=$(cd "$(dirname "$0")" && pwd)
CACHE=${ATLAS_BENCH_CACHE:-$HOME/.cache/atlas-bench}
SLUG=$(echo "$MODEL_ID" | tr '/' '_')
OUT="out/cat_${TASK}_${SLUG}_${RUNNER}.csv"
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
    --ladder "${LADDER:-catalog}" \
    --quality "${COMMON[@]}"
else
  python3 -m pip install -q --extra-index-url https://download.pytorch.org/whl/cpu torch
  case "$TASK" in
    embed|rerank) python3 -m pip install -q sentence-transformers einops ;;
    vision) python3 -m pip install -q transformers pillow timm ;;
    asr) python3 -m pip install -q transformers soundfile pyarrow jiwer librosa ;;
    tts|music) python3 -m pip install -q transformers soundfile sentencepiece phonemizer ;;
    image) python3 -m pip install -q diffusers transformers accelerate ;;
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
  VARIANTS="FP32,INT8-DYNAMIC"; [ "$TASK" = image ] && VARIANTS="FP32"
  python3 "$HERE/hf_bench.py" --task "$TASK" --model-id "$MODEL_ID" --params-b "$PARAMS_B" \
    --variants "$VARIANTS" --quality "${EXTRA[@]}" "${COMMON[@]}"
fi
