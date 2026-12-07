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
REPOS="$EXTRA_REPOS"; case "$MODEL_ID" in _*) ;; *) REPOS="$MODEL_ID $REPOS" ;; esac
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
            $(case "$MODEL_ID" in *.en) echo --english-only;; esac) ;;
  rerank) python -m quality.run_rerank --model-id "$MODEL_ID" --handler "$HANDLER" --data "$DATA" --out "$J" \
            --variants "$VARIANTS" --record-ids "$RECORD_IDS" --limit "$LIMIT" $( [ "$TASK" = rerank ] && echo --opts "$OPTS" ) ;;
  tts)    python -m quality.run_tts --model-id "$MODEL_ID" --handler "$HANDLER" --data "$DATA" --out "$J" \
            --record-ids "$RECORD_IDS" --opts "$OPTS" --limit "$LIMIT" --keep-audio "$OUT/audio_${SLUG}" \
            --item-shard "${ITEM_SHARD:-}" ;;
  clone)  python -m quality.run_tts --mode clone --model-id "$MODEL_ID" --handler "$HANDLER" --data "$DATA" --out "$J" \
            --record-ids "$RECORD_IDS" --opts "$OPTS" --limit "$LIMIT" --item-shard "${ITEM_SHARD:-}" ;;
  music)  python -m quality.run_music --model-id "$MODEL_ID" --handler "$HANDLER" --data "$DATA" --out "$J" \
            --record-ids "$RECORD_IDS" --opts "$OPTS" --limit "$LIMIT" ;;
  edit)   python -m quality.run_edit --model-id "$MODEL_ID" --handler "$HANDLER" --data "$DATA" --out "$J" \
            --record-ids "$RECORD_IDS" --opts "$OPTS" --limit "$LIMIT" --keep-images "$OUT/images_${SLUG}" ;;
  seg)    python -m quality.run_seg --model-id "$MODEL_ID" --handler "$HANDLER" --data "$DATA" --out "$J" \
            --variants "$VARIANTS" --record-ids "$RECORD_IDS" --limit "$LIMIT" $( [ "$TASK" = rerank ] && echo --opts "$OPTS" ) ;;
  t2i)    python -m quality.run_t2i --model-id "$MODEL_ID" --handler "$HANDLER" --data "$DATA" --out "$J" \
            --record-ids "$RECORD_IDS" --opts "$OPTS" --limit "$LIMIT" --keep-images "$OUT/images_${SLUG}" ;;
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
