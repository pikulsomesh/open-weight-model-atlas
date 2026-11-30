# 06 · Speed benchmark protocol

**Status:** DRAFT v0.1.0 (2026-11-30). Phase 5. Code: [`bench/`](../../bench), workflow: [`.github/workflows/bench-cpu.yml`](../../.github/workflows/bench-cpu.yml), model list: [`bench/models.yaml`](../../bench/models.yaml).

## 1. Where measurements come from

The repo is public, so **only GitHub-hosted runners** are used (never self-hosted). Runner specs for public repositories, read from GitHub's [GitHub-hosted runners reference](https://docs.github.com/en/actions/reference/runners/github-hosted-runners) on 2026-11-30:

| Machine id | Workflow label | CPU | RAM | SSD | Arch | Atlas tier |
|---|---|---|---|---|---|---|
| `gh_ubuntu_x64_4c` | `ubuntu-24.04` | 4 vCPU | 16 GB | 14 GB | x64 | `cpu_4c_16g` |
| `gh_ubuntu_arm64_4c` | `ubuntu-24.04-arm` | 4 vCPU | 16 GB | 14 GB | arm64 | `cpu_4c_16g` (second data point) |
| `gh_macos_arm64` | `macos-15` | 3 (M1) | 7 GB | 14 GB | arm64 | none (below `apple_16g`; shown as its own data point) |

The same page says standard runners are "free and unlimited on public repositories". It states no job time limit for standard runners; we keep every job under 6 hours anyway (`timeout-minutes` ≤ 340) because that is GitHub's documented per-job limit in its Actions limits page.

Runner pools mix CPU models, so every row records the CPU model, logical/physical cores, RAM, CPU flags and runner image version read **inside the job**, plus a measured memory bandwidth (§4).

The maintainer's Mac mini (Apple M2, 16 GB; machine id `maintainer_mac_mini_m2_16g`, tier `apple_16g`) runs the same harness by hand (`measured_by: project`). Anyone else's results are `measured_by: community` (see [`CONTRIBUTING.md`](../../CONTRIBUTING.md)).

## 2. Constraints

- **Disk (14 GB):** models up to ~8B at ≤8-bit. Each GGUF is deleted right after it is measured. Larger models stay ESTIMATED.
- **RAM:** 16 GB on Linux; 7 GB on macOS arm64, where files over 4.5 GB are skipped (`status=skipped` row).
- **Time:** one job per (model, runner); the full quant ladder of a model runs sequentially inside that job.
- **Triggers:** manual and monthly (3rd of the month, 04:17 UTC). For testing harness changes, pushes to `claude/**` branches run only when the head commit message contains `[bench ...]` (optionally `models=… runners=… tasks=…`). There is no `pull_request` trigger, so forks never run code on project infrastructure.
- **Backend versions:** the plan job pins one llama.cpp and one whisper.cpp commit (current `master` unless overridden) for every job of a run; the commit and build number go into each row. Backends are built from source on the runner with native CPU flags (`GGML_NATIVE=ON`) and never cached across runs, since a binary built on one CPU model can fail on another.

## 3. Tasks and metrics

### 3.1 LLM (llama.cpp `llama-bench`)

| Test | Meaning | Metric |
|---|---|---|
| `pp512` | process a 512-token prompt, empty context | tok/s |
| `tg128` | generate 128 tokens, empty context | tok/s |
| `tg128@d4096` | generate 128 tokens after a 4,096-token context | tok/s (models ≤ ~4B; 7–8B skip it to fit the time budget) |

- Batch size 1, threads = all logical cores (`-t nproc`), default `-b/-ub`, flash attention default.
- llama-bench runs one warm-up pass, then `-r 3` timed repeats; all three samples are stored (`values_raw`), with mean and sample standard deviation.
- **Backends:** `llama_cpp_cpu` (built with Metal off, `-ngl 0`) everywhere; on macOS also `llama_cpp_metal` (`-ngl 99`). Whether a GitHub macOS VM exposes a usable GPU is itself recorded (a failed Metal row is data, not an error to hide).
- **Quant ladders** (`bench/models.yaml`): BF16/F16 (≤ ~4B) → Q8_0 → Q6_K → Q5_K_M → Q4_K_M → Q4_0 → IQ4_XS → Q3_K_M → IQ3_M → IQ3_XXS → Q2_K → IQ2_M → IQ2_XXS → IQ1_M → IQ1_S, as far as the source repo ships them. Missing quants are skipped, not failed.
- **Low-bit wording:** IQ1_S/IQ1_M (~1.6–1.8 bits per weight) are post-training quantizations of ordinary models. They are **not** binary or ternary models and are never labelled so.
- **Ternary (1.58-bit) models**, best-effort, two paths:
  - Microsoft's **bitnet.cpp** runtime with the official BitNet b1.58 2B4T `i2_s` GGUF (backend `bitnet_cpp`, its bundled llama-bench; `tg128@d4096` is not available in that fork).
  - **llama.cpp `TQ2_0` / `TQ1_0`**, quantized in the job from master weights. llama.cpp's converter does not map the 2B4T architecture (it fails on `ffn_sub_norm` tensors, seen in run 46508818975), so this path uses the `1bitLLM/bitnet_b1_58-large` (0.7B) reproduction. The 3B reproduction is ~13 GB in FP32 and does not fit the runner disk next to its converted copy.
  - No natively binary (1-bit) open model has a llama.cpp path today; if one appears it is added here.

### 3.1b Text embeddings (llama.cpp `llama-bench -embd 1`)

`pp512` in embedding mode (tokens embedded per second, one 512-token sequence), same warm-up/repeat rules. Models and quants: `embed:` in `bench/models.yaml` (bge-small-en-v1.5, nomic-embed-text-v1.5, bge-m3, Qwen3-Embedding 0.6B and 4B).

### 3.2 ASR (RTFx, higher is faster)

- Clip: fixed 600 s, 16 kHz mono English read speech, built by `bench/prepare_audio.py` from the LibriSpeech long-form set `distil-whisper/librispeech_long` (CC BY 4.0), tiled to 600 s. The clip's source and SHA-256 go into every row's notes. Speed does not depend on transcript accuracy; WER comes from PUBLISHED leaderboards.
- `RTFx = 600 s / processing seconds`, model loading excluded, greedy decoding (beam 1, best-of 1), language fixed to English, no VAD, CPU only.
- One warm-up on the first 30 s, then 3 timed passes.
- Backends: `whisper_cpp` (`whisper-cli`, GGML weights from `ggerganov/whisper.cpp`) and `faster_whisper` (CTranslate2, `compute_type=int8`).

### 3.3 TTS (RTF, lower is faster)

- Text: fixed 520-character English paragraph, `bench/assets/tts_paragraph.txt` (written for this project, CC BY 4.0 with the data).
- `RTF = synthesis seconds / seconds of audio produced`, model loading excluded, default speaker, speed 1.0, CPU only. One warm-up, 3 timed runs.
- Models: Piper `en_US-lessac-medium`, Piper `en_US-ryan-high`, Kokoro-82M via `kokoro-onnx` (FP32 and INT8 exports).

### 3.4 Not measured on runners

- **Text-to-image** (seconds per 1024² image at fixed steps): SDXL-class models are impractically slow on 4 vCPUs, so image speed is PUBLISHED or community-MEASURED only (`bench/run_image.sh` stays a stub).
- **Video generation:** out of scope for v1 (too heavy); future work.
- **GPU tiers:** no GPU runners are free for public repos; GPU rows come from community CSVs or stay ESTIMATED.

## 4. Memory bandwidth (for calibration)

Each LLM/ASR job compiles `bench/tools/stream_triad.c` (STREAM-style triad, pthreads, 3 × 320 MB arrays, best of 10, counted as 24 bytes per element) and records `mem_bw_gbps`. This fills the `cpu_4c_16g` bandwidth that cloud providers do not publish, and is the denominator for the efficiency fit.

## 5. Estimates calibrated on measurements

`pipeline/estimate_speed.py` fits, per backend, `efficiency = tok_s × file_bytes / (triad_bw × 1e9)` over all MEASURED `tg128` rows (median; leave-one-out MAPE reported), writes `bench/calibration/backend_efficiency.json` and `calibration_points.csv`, and estimates `gen_tok_s = tier_bandwidth × efficiency / weight_bytes` for unmeasured tiers. Estimates are tagged ESTIMATED; prompt processing is never estimated from bandwidth.

Known biases (reported in the paper): GGUF file size overstates bytes read per token for models with large untied input embeddings (only one embedding row is read per token); tier bandwidths for Apple/GPU tiers are vendor peaks, while the triad measures achievable bandwidth on CPUs, so efficiency on those tiers is borrowed until community data arrives.

## 6. Output format

One CSV row per (machine, backend, model variant, test). Columns, in order:

`run_id, date_utc, evidence_level, measured_by, machine_id, tier_id, os, arch, cpu_model, cores_logical, cores_physical, ram_gb, mem_bw_gbps, cpu_flags, accelerator, task, backend, backend_version, threads, n_gpu_layers, model_id, variant_repo, variant_file, quant, file_size_bytes, params_b, test, context_depth, metric, value_mean, value_std, n_repeats, values_raw, status, notes`

- `evidence_level` is always `MEASURED`; `measured_by` is `project` or `community`.
- `status`: `ok`, `failed` (error text in `notes`) or `skipped` (reason in `notes`).
- Workflow runs write `bench/results/<date>_run<run_id>.csv` through a reviewed PR; community files go in `bench/results/community/`.

## 7. Variance and reporting

- Report the mean of 3 timed repeats with the sample standard deviation; keep raw samples.
- Runs on different days land on different physical hosts, so the site shows the median across runs per (machine, variant, test) and the paper reports the coefficient of variation across monthly runs.
- A result with CV > 15% across its 3 repeats is flagged in the summary and re-run next month before it is used for calibration.

## Changelog

- 2026-11-30 · v0.1.0 · First draft with harness, workflow and verified runner specs.
