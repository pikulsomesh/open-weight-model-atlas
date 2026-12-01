#!/usr/bin/env bash
# Ternary (1.58-bit) LLM speed, best-effort. Protocol: docs/project-knowledge/06_speed_protocol.md
#   1. llama.cpp: convert the BF16 master weights to GGUF, quantize to TQ2_0 and TQ1_0, run llama-bench.
#   2. bitnet.cpp: Microsoft's reference runtime with the official i2_s GGUF (its bundled llama-bench).
# Usage: bench/run_ternary.sh --machine-id <id> --out <csv> [--measured-by ...] [--tier-id ...]
# Each half is independent; a failure is written to the CSV as status=failed and the script goes on.
set -uo pipefail
HERE=$(cd "$(dirname "$0")" && pwd)
CACHE=${ATLAS_BENCH_CACHE:-$HOME/.cache/atlas-bench}
REF=${LLAMA_REF:-master}
MODEL=bitnet-b1.58-2b-4t
read -r I2S_REPO I2S_FILE < <(python3 - <<'PY'
import yaml; t = yaml.safe_load(open("bench/models.yaml"))["ternary"][0]
print(t["i2s_repo"], t["i2s_file"])
PY
)
TQ_MODELS=$(python3 -c "import yaml; print(' '.join(f\"{m['id']}={m['repo']}\" for m in yaml.safe_load(open('bench/models.yaml'))['tq_models']))")
python3 -m pip install -q pyyaml huggingface_hub
WORK=$CACHE/ternary; mkdir -p "$WORK"

fail_row() {  # quant backend note
  python3 - "$@" <<'PY'
import sys, argparse; sys.path.insert(0, "bench")
from lib.common import CsvSink, base_row, sysinfo
q, backend, note, label, out, src, tier = sys.argv[1:8]
a = argparse.Namespace(run_id=__import__("os").environ.get("GITHUB_RUN_ID", "local"), measured_by=src,
                       machine_id=label, tier_id=tier or None, accelerator="none")
CsvSink(out).write(base_row(a, sysinfo(), None) | {"task": "llm", "backend": backend, "quant": q,
    "model_id": __import__("os").environ.get("FM", "microsoft/bitnet-b1.58-2B-4T"), "test": "all", "status": "failed", "notes": note})
PY
}
# pick out the args fail_row needs
LABEL=""; OUT=""; SRC="community"; TIER=""
ARGS=("$@")
for ((i=0; i<${#ARGS[@]}; i++)); do
  case "${ARGS[$i]}" in
    --machine-id) LABEL=${ARGS[$((i+1))]};; --out) OUT=${ARGS[$((i+1))]};;
    --measured-by) SRC=${ARGS[$((i+1))]};; --tier-id) TIER=${ARGS[$((i+1))]};;
  esac
done

# ---- 1. llama.cpp TQ2_0 / TQ1_0 ----
if "$HERE/tools/build_llama.sh" "$REF" "$CACHE/llama-cpu" cpu; then
  SRC_DIR=${LLAMA_SRC:-$CACHE/llama.cpp-src}
  python3 -m pip install -q -r "$SRC_DIR/requirements/requirements-convert_hf_to_gguf.txt" \
      --extra-index-url https://download.pytorch.org/whl/cpu || true
  for ENTRY in $TQ_MODELS; do
    ID=${ENTRY%%=*}; REPO=${ENTRY#*=}; export FM=$REPO
    HFDIR=$(python3 -c "from huggingface_hub import snapshot_download; print(snapshot_download('$REPO'))")
    if python3 "$SRC_DIR/convert_hf_to_gguf.py" "$HFDIR" --outtype f16 --outfile "$WORK/$ID-f16.gguf"; then
      for Q in TQ2_0 TQ1_0; do
        if "$CACHE/llama-cpu/bin/llama-quantize" "$WORK/$ID-f16.gguf" "$WORK/$ID-$Q.gguf" "$Q" >/dev/null; then
          python3 "$HERE/llm_bench.py" --llama-bench "$CACHE/llama-cpu/bin/llama-bench" --backend llama_cpp_cpu \
            --model "$ID" --gguf "$WORK/$ID-$Q.gguf" --quants "$Q" --variant-repo "$REPO (quantized in job)" "$@"
        else
          fail_row "$Q" llama_cpp_cpu "llama-quantize $ID to $Q failed" "$LABEL" "$OUT" "$SRC" "$TIER"
        fi
      done
    else
      fail_row TQ2_0 llama_cpp_cpu "convert_hf_to_gguf.py failed on $REPO" "$LABEL" "$OUT" "$SRC" "$TIER"
    fi
    rm -rf "$WORK"/*.gguf "$HFDIR"
  done
else
  fail_row TQ2_0 llama_cpp_cpu "llama.cpp build failed" "$LABEL" "$OUT" "$SRC" "$TIER"
fi

# ---- 2. bitnet.cpp i2_s ----
export FM=microsoft/bitnet-b1.58-2B-4T
BN=$WORK/BitNet
(
  set -e
  [ -d "$BN/.git" ] || git clone --recursive --depth 1 https://github.com/microsoft/BitNet "$BN"
  cd "$BN"
  python3 -m pip install -q -r requirements.txt --extra-index-url https://download.pytorch.org/whl/cpu
  mkdir -p models/BitNet-b1.58-2B-4T
  python3 -c "from huggingface_hub import hf_hub_download as d; d('$I2S_REPO', '$I2S_FILE', local_dir='models/BitNet-b1.58-2B-4T')"
  if command -v clang-18 >/dev/null; then export CC=clang-18 CXX=clang++-18; fi
  # Known build break with recent clang (const-correctness in ggml-bitnet-mad.cpp); harmless if already fixed.
  sed -i.bak 's/^\([[:space:]]*\)int8_t \* y_col = /\1const int8_t * y_col = /' src/ggml-bitnet-mad.cpp 2>/dev/null || true
  python3 setup_env.py -md models/BitNet-b1.58-2B-4T -q i2_s || { tail -60 logs/compile.log 2>/dev/null; exit 1; }
) && [ -x "$BN/build/bin/llama-bench" ] && \
  python3 "$HERE/llm_bench.py" --llama-bench "$BN/build/bin/llama-bench" --backend bitnet_cpp \
    --model "$MODEL" --gguf "$BN/models/BitNet-b1.58-2B-4T/$I2S_FILE" --quants I2_S --variant-repo "$I2S_REPO" --depths 0 "$@" \
  || fail_row I2_S bitnet_cpp "bitnet.cpp build or run failed (see job log)" "$LABEL" "$OUT" "$SRC" "$TIER"
exit 0
