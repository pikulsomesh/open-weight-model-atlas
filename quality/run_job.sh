#!/usr/bin/env bash
# One quality job: install the handler's packages, run the task script, never fail the
# matrix on a model error (the JSON records it). Used by .github/workflows/quality-eval.yml;
# works locally too:  TASK=asr MODEL_ID=openai/whisper-tiny HANDLER=hf_whisper bash quality/run_job.sh
set -uo pipefail
: "${TASK:?}" "${MODEL_ID:?}" "${HANDLER:?}"
VARIANTS=${VARIANTS:-original}; RECORD_IDS=${RECORD_IDS:-}; OPTS=${OPTS:-'{}'}; LIMIT=${LIMIT:-0}
SLUG=${SLUG:-$(echo "$MODEL_ID" | tr '/.' '__')}; OUT=${OUT:-out}; DATA=${DATA:-qdata}
mkdir -p "$OUT"
if [ -n "${APT:-}" ]; then sudo apt-get update -qq && sudo apt-get install -y -qq $APT >/dev/null; fi
python -m pip install -q --upgrade pip
python -m pip install -q torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cpu
python -m pip install -q -r quality/requirements/base.txt
# shellcheck disable=SC2086
[ -n "${PIP:-}" ] && eval python -m pip install -q --extra-index-url https://download.pytorch.org/whl/cpu $PIP
python -m pip freeze > "$OUT/pip_freeze_${TASK}_${SLUG}.txt"
J="$OUT/${TASK}_${SLUG}.json"
case "$TASK" in
  asr)    python -m quality.run_asr --model-id "$MODEL_ID" --handler "$HANDLER" --data "$DATA" --out "$J" \
            --variants "$VARIANTS" --record-ids "$RECORD_IDS" --limit "$LIMIT" \
            $(case "$MODEL_ID" in *.en) echo --english-only;; esac) ;;
  rerank) python -m quality.run_rerank --model-id "$MODEL_ID" --handler "$HANDLER" --data "$DATA" --out "$J" \
            --variants "$VARIANTS" --record-ids "$RECORD_IDS" --limit "$LIMIT" ;;
  tts)    python -m quality.run_tts --model-id "$MODEL_ID" --handler "$HANDLER" --data "$DATA" --out "$J" \
            --record-ids "$RECORD_IDS" --opts "$OPTS" --limit "$LIMIT" --keep-audio "$OUT/audio_${SLUG}" ;;
  seg)    python -m quality.run_seg --model-id "$MODEL_ID" --handler "$HANDLER" --data "$DATA" --out "$J" \
            --variants "$VARIANTS" --record-ids "$RECORD_IDS" --limit "$LIMIT" ;;
  t2i)    python -m quality.run_t2i --model-id "$MODEL_ID" --handler "$HANDLER" --data "$DATA" --out "$J" \
            --record-ids "$RECORD_IDS" --opts "$OPTS" --limit "$LIMIT" --keep-images "$OUT/images_${SLUG}" ;;
  *) echo "unknown task $TASK"; exit 2 ;;
esac
rc=$?
echo "exit code $rc"
[ -f "$J" ] && python - "$J" <<'PY'
import json, sys
d = json.load(open(sys.argv[1]))
for r in d["rows"]:
    print("ROW", r["source_model"], r["metric"], r["value"], json.loads(r["extra"]).get("ci95"))
for e in d["errors"]:
    print("ERR", e["where"], e["error"][:300])
PY
exit 0
