#!/usr/bin/env bash
# One quality job: install the handler's packages, run the task script, never fail the
# matrix on a model error (the JSON records it). Used by .github/workflows/quality-eval.yml;
# works locally too:  TASK=asr MODEL_ID=openai/whisper-tiny HANDLER=hf_whisper bash quality/run_job.sh
set -uo pipefail
: "${TASK:?}" "${MODEL_ID:?}" "${HANDLER:?}"
VARIANTS=${VARIANTS:-original}; RECORD_IDS=${RECORD_IDS:-}; OPTS=${OPTS:-'{}'}; LIMIT=${LIMIT:-0}
SLUG=${SLUG:-$(echo "$MODEL_ID" | tr '/.' '__')}; OUT=${OUT:-out}; DATA=${DATA:-qdata}
mkdir -p "$OUT"
case "$TASK" in tts|clone) APT="${APT:-} ffmpeg" ;; esac
if [ -n "${APT:-}" ]; then sudo apt-get update -qq && sudo apt-get install -y -qq $APT >/dev/null; fi
python -m pip install -q --upgrade pip
python -m pip install -q torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cpu
python -m pip install -q -r quality/requirements/base.txt
# shellcheck disable=SC2086
[ -n "${PIP:-}" ] && eval python -m pip install -q --extra-index-url https://download.pytorch.org/whl/cpu $PIP
# packages whose pinned requirements cannot build on Python 3.12 (their real deps are in PIP)
[ -n "${PIP_NODEPS:-}" ] && eval python -m pip install -q --no-deps $PIP_NODEPS
python -m pip freeze > "$OUT/pip_freeze_${TASK}_${SLUG%%|*}.txt"
# Quantized-file backends (quality/gguf.py): built natively on this runner at a pinned commit.
LLAMA_REF=${LLAMA_REF:-8fc9d4a59cb34042b2dcd8ed89fc00b50dad55a3}; SD_REF=${SD_REF:-b76a6c3a84194cfbfd3cc36c368a825c40129e48}
case "$HANDLER" in
  gguf_*)
    git clone -q --filter=blob:none https://github.com/ggml-org/llama.cpp /tmp/llama.cpp && git -C /tmp/llama.cpp checkout -q "$LLAMA_REF"
    cmake -S /tmp/llama.cpp -B /tmp/llama-build -DCMAKE_BUILD_TYPE=Release -DGGML_NATIVE=ON -DLLAMA_CURL=OFF -DLLAMA_BUILD_TESTS=OFF >/dev/null
    cmake --build /tmp/llama-build --target llama-server -j "$(nproc)" >/tmp/llama-build.log 2>&1 || tail -40 /tmp/llama-build.log
    export LLAMA_SERVER=/tmp/llama-build/bin/llama-server LLAMA_SRC=/tmp/llama.cpp; echo "llama.cpp $LLAMA_REF" ;;
  sdcpp)
    SD_OUT=$(bash bench/tools/build_sd.sh "$SD_REF" /tmp/sd-build) && export SD_CLI=$(echo "$SD_OUT" | tail -1); echo "$SD_OUT" ;;
esac
case "$HANDLER" in gguf_*|sdcpp)
  # models near the 16 GB limit: swap turns a memory spike into paging instead of a lost runner
  sudo fallocate -l 12G /mnt/atlas.swap && sudo chmod 600 /mnt/atlas.swap && sudo mkswap -q /mnt/atlas.swap && sudo swapon /mnt/atlas.swap || true
  (while sleep 60; do free -m | awk 'NR==2{u=$3} NR==3{s=$3} END{print "mem used MB", u, "swap MB", s}'; df -m / | awk 'NR==2{print "disk free MB", $4}'; done) &
  MEMLOG=$!; trap 'kill $MEMLOG 2>/dev/null' EXIT ;;
esac
prefetch_one() {
# Prefetch every repo the job needs (model + fixed judges), then go offline.
case "$TASK" in
  tts) EXTRA_REPOS="openai/whisper-large-v3-turbo ${PREFETCH:-}" ;;
  clone) EXTRA_REPOS="openai/whisper-large-v3-turbo microsoft/wavlm-base-plus-sv ${PREFETCH:-}" ;;
  music) export CLAP_ALT="${CLAP_ALT:-}" ;;&   # CLAP_ALT=laion/larger_clap_general etc.: smoke-only scorer comparison
  music) EXTRA_REPOS="laion/clap-htsat-unfused ${CLAP_ALT//,/ } ${PREFETCH:-}" ;;
  edit)  EXTRA_REPOS="facebook/dino-vits16 ${PREFETCH:-}" ;;
  t2i) EXTRA_REPOS="openai/clip-vit-large-patch14 ${PREFETCH:-}" ;;
  *)   EXTRA_REPOS="${PREFETCH:-}" ;;
esac
REPOS="$EXTRA_REPOS"; case "$MODEL_ID:$HANDLER" in _*|*:gguf_*|*:sdcpp) ;; *) REPOS="$MODEL_ID $REPOS" ;; esac
# Handlers that pull repos at runtime by other names stay online.
if [ -n "${REPOS// /}" ] && python -m quality.prefetch $REPOS && [ "${STAY_ONLINE:-0}" != 1 ]; then
  export HF_HUB_OFFLINE=1 TRANSFORMERS_OFFLINE=1
fi
}
run_one() {
J="$OUT/${TASK}_${SLUG}.json"
case "$TASK" in
  asr)    python -m quality.run_asr --model-id "$MODEL_ID" --handler "$HANDLER" --data "$DATA" --out "$J" \
            --variants "$VARIANTS" --record-ids "$RECORD_IDS" --limit "$LIMIT" \
            --opts "$OPTS" --item-shard "${ITEM_SHARD:-}" \
            $(case "$MODEL_ID" in *.en) echo --english-only;; esac) ;;
  rerank) python -m quality.run_rerank --model-id "$MODEL_ID" --handler "$HANDLER" --data "$DATA" --out "$J" \
            --variants "$VARIANTS" --record-ids "$RECORD_IDS" --limit "$LIMIT" --opts "$OPTS" --item-shard "${ITEM_SHARD:-}" ;;
  tts)    python -m quality.run_tts --model-id "$MODEL_ID" --handler "$HANDLER" --data "$DATA" --out "$J" \
            --record-ids "$RECORD_IDS" --opts "$OPTS" --limit "$LIMIT" --keep-audio "$OUT/audio_${SLUG}" \
            --item-shard "${ITEM_SHARD:-}" ;;
  clone)  python -m quality.run_tts --mode clone --model-id "$MODEL_ID" --handler "$HANDLER" --data "$DATA" --out "$J" \
            --record-ids "$RECORD_IDS" --opts "$OPTS" --limit "$LIMIT" --item-shard "${ITEM_SHARD:-}" ;;
  music)  python -m quality.run_music --model-id "$MODEL_ID" --handler "$HANDLER" --data "$DATA" --out "$J" \
            --record-ids "$RECORD_IDS" --opts "$OPTS" --limit "$LIMIT" ;;
  edit)   python -m quality.run_edit --model-id "$MODEL_ID" --handler "$HANDLER" --data "$DATA" --out "$J" \
            --record-ids "$RECORD_IDS" --opts "$OPTS" --limit "$LIMIT" --keep-images "$OUT/images_${SLUG}" \
            --item-shard "${ITEM_SHARD:-}" ;;
  seg)    python -m quality.run_seg --model-id "$MODEL_ID" --handler "$HANDLER" --data "$DATA" --out "$J" \
            --variants "$VARIANTS" --record-ids "$RECORD_IDS" --limit "$LIMIT" ;;
  t2i)    python -m quality.run_t2i --model-id "$MODEL_ID" --handler "$HANDLER" --data "$DATA" --out "$J" \
            --record-ids "$RECORD_IDS" --opts "$OPTS" --limit "$LIMIT" --keep-images "$OUT/images_${SLUG}" \
            --item-shard "${ITEM_SHARD:-}" ;;
  *) echo "unknown task $TASK"; exit 2 ;;
esac
rc=$?
echo "exit code $rc ($MODEL_ID)"
[ -f "$J" ] && python - "$J" <<'PY'
import json, sys
d = json.load(open(sys.argv[1]))
for r in d["rows"]:
    print("ROW", r["source_model"], r["metric"], r["value"], json.loads(r["extra"]).get("ci95"))
for e in d["errors"]:
    print("ERR", e["where"], e["error"][:300])
PY
}

# A batched job carries '|'-separated per-model lists (quality/plan.py batch()).
IFS='|' read -ra _IDS <<< "$SLUG"; IFS='|' read -ra _MIDS <<< "$MODEL_ID"; IFS='|' read -ra _HS <<< "$HANDLER"
IFS='|' read -ra _VS <<< "$VARIANTS"; IFS='|' read -ra _RS <<< "$RECORD_IDS"; IFS='|' read -ra _OS <<< "$OPTS"
IFS='|' read -ra _PS <<< "${PREFETCH_LIST:-}"
for i in "${!_MIDS[@]}"; do
  SLUG=${_IDS[$i]}; MODEL_ID=${_MIDS[$i]}; HANDLER=${_HS[$i]}; VARIANTS=${_VS[$i]:-original}
  RECORD_IDS=${_RS[$i]:-}; OPTS=${_OS[$i]:-'{}'}; PREFETCH=${_PS[$i]:-}
  unset HF_HUB_OFFLINE TRANSFORMERS_OFFLINE
  echo "::group::$TASK $MODEL_ID"
  prefetch_one  # per model: a batched job used to pass the whole "a|b|c" list to the Hub
  run_one
  echo "::endgroup::"
  # free the HF cache between models so a batch fits the 14 GB disk
  [ "${#_MIDS[@]}" -gt 1 ] && rm -rf ~/.cache/huggingface/hub/models--* 2>/dev/null
done
exit 0
