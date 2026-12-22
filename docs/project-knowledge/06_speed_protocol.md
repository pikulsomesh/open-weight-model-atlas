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

## 1b. What gets measured: the catalog sweep (edge scope)

The atlas measures open-weight models **≤ 4B parameters** (the Phase 1 small/edge line); larger models appear only as PUBLISHED-score ceilings.

- **Selection rule:** `bench/catalog.json`, exported by the data pipeline: base records with `params_total ≤ 4e9`, ranked by Hugging Face downloads within each sub-area, capped per area (≈90 text, 40 embeddings, 40 classification/detection, 25 ASR, 25 VQA, 20 segmentation, 15 rerankers, 15 TTS, 10 text-to-image).
- **One job per model.** Every model runs on the x64 runner (`cpu_4c_16g`); the top 5 per sub-area by downloads also run on arm64 Linux and the M1 macOS VM.
- **Backend per sub-area** (`bench/catalog_matrix.py`): text, embeddings, rerankers and VLMs with a GGUF build go through llama.cpp, using the quant ladder BF16 → IQ1_M. Other models use the original checkpoint on PyTorch CPU (`bench/hf_bench.py`: sentence-transformers, transformers, diffusers), at FP32 and torch dynamic INT8.
- **Edge scope extended to ≤ 9B (2026-12-01):** the expanded catalog (≈3,100 models, `catalog_ref=claude/edge-16gb` until it merges) is measured in two passes. The **breadth pass** (`[bench tasks=catalog runners=linux-x64 extra_top=0 breadth=1 batch=8]`) runs every supported model once on x64: llama.cpp at Q4_K_M and Q8_0 (≤4B) or Q4_K_M only (4–9B), context depth 0, 8 models of one task per job so the build and runner start-up are paid once. The **depth pass** then runs the full ladders and the arm64/macOS points for the top models per sub-area. PyTorch models whose FP32 weights exceed 11 GB (> 2.75B params) get a `skipped` row with the reason.
- **Job length:** PyTorch ASR models run the 600 s clip plus 200-utterance WER at FP32 and INT8, so 8 per job overran GitHub's 5-hour limit (23 of the breadth pass's ASR batches, run 46633767028). ASR therefore runs 2 models per job (`areas=speech.asr batch=2`).
- Models with no runnable build (e.g. text/VQA models without GGUF) are listed in the plan log as unsupported, never silently dropped.
- Curated extras in `bench/models.yaml` cover runtimes the catalog does not carry: whisper.cpp and faster-whisper, Piper and Kokoro, stable-diffusion.cpp, ONNX Runtime vision, and the ternary BitNet models.
- **Hub rate limits:** jobs share one token, so every Hub call backs off on HTTP 429 and repo listings are cached per job.

## 2. Constraints

- **Disk (14 GB):** models up to ~8B at ≤8-bit. Each GGUF is deleted right after it is measured. Larger models stay PREDICTED.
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

### 3.4 Rerankers

Cross-encoders through llama-bench in embedding mode: `pp512` = one 512-token query+document pair per batch (tokens/s; pairs/s = tokens/s ÷ 512). Models: `rerank:` in `bench/models.yaml`.

### 3.5 Vision-language models (llama.cpp `llama-mtmd-cli`)

- One fixed 896×672 PNG made by `bench/tools/make_test_image.py` (deterministic shapes and text), prompt "Describe this image in detail.", 128 generated tokens with EOS ignored, temperature 0, context 4096.
- From llama.cpp's own timings: `image_encode_896x672` (s, vision encoder), `prompt_with_image` (tok/s, text + image tokens), `tg128` (tok/s) and `end_to_end_896x672_tg128` (s = encode + prompt + generation; model load excluded).
- One warm-up run, then 3 timed runs, each a fresh process. CPU everywhere, Metal as well on macOS.

### 3.6 Classic vision (ONNX Runtime)

- Batch 1, random input at the model's native size (224, 512 or 800 px; speed does not depend on pixel content), intra-op threads = all logical cores.
- 10 warm-up inferences, then 3 blocks of 20 timed inferences, one images/s sample per block. FP32 and dynamic-INT8 exports of each model (`vision:` in `bench/models.yaml`): classification (ResNet-50, MobileNetV2, ViT-B/16), detection (DETR-R50, YOLOS-tiny), segmentation (SegFormer-B0).

### 3.7 Text-to-image (stable-diffusion.cpp)

- Fixed prompt, seed 42, `euler_a`; cfg 1.0 for turbo models, 7.0 for SD 1.5. Metric: seconds per image from the CLI's own generation timer (model load excluded).
- Weight types `f16`, `q8_0`, `q4_0` (converted at load time) form the quant ladder.
- SD-Turbo at 512² (1 and 4 steps), SDXL-Turbo at 512² and 1024² (1 step, Linux only: the 7 GB macOS VM is skipped above 512²), SD 1.5 at 512² (20 steps).
- **Not measured on runners:** FLUX/SD3-class models and 20–50-step SDXL base at 1024². They need more memory and hours per image on 4 vCPUs; they stay PUBLISHED or community-MEASURED.

### 3.8 Text-to-video and image-to-video (diffusers, reduced protocol)

- Catalog models of `video.t2v` and `video.i2v` (`bench/hf_bench.py --task video`, x64 runner only). Fixed prompt and seed 42; image-to-video models get a fixed 256×256 synthetic gradient image.
- **Reduced protocol:** 256×256, 17 frames, 4 denoising steps, the pipeline's default scheduler and guidance. Metric `s_per_video` (test `256x256x17f_4step`) and `s_per_step`; one warm-up call at 2 steps, then 3 timed repeats. Model load and prompt encoding are excluded (encoding time is logged in `notes`). These are not the models' native settings (typically 480p or more, 49–121 frames, 30–50 steps); the site and paper label the numbers with this protocol and never extrapolate them to full clips.
- **Staged loading:** encoders (`text_encoder*`, e.g. T5-XXL / umT5-XXL) load first, encode the prompt once and are freed; then the denoiser and VAE load. Each stage runs in FP32 when its FP32 weights fit 10 GB, else BF16 (row `quant` = the denoiser's precision). Pipelines without `encode_prompt` (e.g. Stable Video Diffusion) load in one stage. The runner's unused toolchains are deleted first to free disk.
- Models that fail at this resolution or frame count, or exceed the job limit, are listed with the error; they keep PUBLISHED scores and PREDICTED memory only.

### 3.9 Not measured on runners

- **GPU tiers:** no GPU runners are free for public repos, so GPU rows come from community CSVs or stay PREDICTED.
- **Summarization** uses the text-LLM speed rows (same models), so it has no separate benchmark.

### 3.10 Quality rows measured alongside speed (quant retention)

So that quality retained per quant is MEASURED for non-text modalities too, some jobs add one quality row per variant (`metric` names the score; these rows are never used as speed):

- **ASR:** WER (%) on the first 200 LibriSpeech test-clean utterances (CC BY 4.0), same greedy settings, lowercase/no-punctuation normalisation, for every whisper.cpp quant file (F16, Q8_0, Q5_x) and faster-whisper compute type (FP32, INT8).
- **Embeddings:** nDCG@10 on a SciFact subset (all test queries; relevant docs plus seeded random distractors to 1,000 docs; docs cut to 1,200 characters), via `llama-embedding` with the model's own pooling, for models ≤ 0.7B.
- Text-LLM retention (perplexity/KLD and task accuracy per GGUF quant) is measured by the data pipeline (`curated/quant_retention.csv`) on the same repos and quant labels as `bench/models.yaml`.
- Retention = variant score ÷ F16/BF16 score of the same model (for WER, the inverse ratio of error rates is reported as well).

## 4. Memory bandwidth (for calibration)

Each LLM/ASR job compiles `bench/tools/stream_triad.c` (STREAM-style triad, pthreads, 3 × 320 MB arrays, best of 10, counted as 24 bytes per element) and records `mem_bw_gbps`. This fills the `cpu_4c_16g` bandwidth that cloud providers do not publish, and is the denominator for the efficiency fit.

## 5. Estimates calibrated on measurements

**Since 2026-12-22 the site's predictions come from `pipeline/speed_model.py`** (method, ranges and held-out errors: `04_compute_tiers.md`, Speed estimation). The fit below is kept as the paper's description of the CPU runs and is no longer used for predictions.

`pipeline/estimate_speed.py` fits, per backend, `efficiency = tok_s × file_bytes / (triad_bw × 1e9)` over all MEASURED `tg128` rows (median; leave-one-out MAPE reported), writes `bench/calibration/backend_efficiency.json` and `calibration_points.csv`, and estimates `gen_tok_s = tier_bandwidth × efficiency / weight_bytes` for unmeasured tiers. Estimates are tagged PREDICTED; prompt processing is never estimated from bandwidth.

**Fit used (v0.2.2, 2026-12-01):** one efficiency per (backend, machine, quant family), where the families are 16-bit (BF16/F16), k-quant (Q2_K to Q8_0, IQ3/IQ4) and low-bit (IQ1/IQ2, ternary). A single efficiency per backend gave a leave-one-model-out MAPE of 108% on 301 llama.cpp points. The arm64 triad (≈111 GB/s) overstates what 4 threads achieve during decoding, and 16-bit and low-bit weights are compute-bound on these CPUs. The per-family fit gives a MAPE of 31.3% and a median absolute error of 18.9%. That is the same order as the 17–27% spread between x64 hosts, so estimates carry about ±20–30%. `cpu_4c_16g` uses the measured x64 triad median, 36.2 GB/s (93 jobs).

Known biases (reported in the paper): GGUF file size overstates bytes read per token for models with large untied input embeddings (only one embedding row is read per token); tier bandwidths for Apple/GPU tiers are vendor peaks, while the triad measures achievable bandwidth on CPUs, so efficiency on those tiers is borrowed until community data arrives.

## 6. Output format

One CSV row per (machine, backend, model variant, test). Columns, in order:

`run_id, date_utc, evidence_level, measured_by, machine_id, tier_id, os, arch, cpu_model, cores_logical, cores_physical, ram_gb, mem_bw_gbps, cpu_flags, accelerator, task, backend, backend_version, threads, n_gpu_layers, model_id, variant_repo, variant_file, quant, file_size_bytes, params_b, test, context_depth, metric, value_mean, value_std, n_repeats, values_raw, status, notes`

- `evidence_level` is always `MEASURED`; `measured_by` is `project` or `community`.
- `status`: `ok`, `failed` (error text in `notes`) or `skipped` (reason in `notes`).
- Workflow runs write `bench/results/<date>_run<run_id>.csv` through a reviewed PR; speeds from other people's computers are kept apart in `data/user_speeds/` ([speed test](../../speedtest/README.md)).

## 7. Variance and reporting

- Report the mean of 3 timed repeats with the sample standard deviation; keep raw samples.
- Runs on different days land on different physical hosts, so the site shows the median across runs per (machine, variant, test) and the paper reports the coefficient of variation across monthly runs.
- The `ubuntu-24.04` x64 label is not one machine. In run 46513033521 (2026-11-30) the 4-vCPU jobs landed on four CPU SKUs: AMD EPYC 7763, EPYC 9V45, EPYC 9V74 and Intel Xeon 6975P-C, with STREAM triad between 32.7 and 49.7 GB/s. The same Q4_K_M 1B-class model can differ by more than 1.5x across SKUs, while the 3 in-job repeats vary by about 1%. So every row keeps `cpu_model` and `mem_bw_gbps`, and the error bar for the x64 tier is the spread across hosts, not the in-job std. The arm64 label was homogeneous in the same run (Neoverse-N2, 105.8 to 116.4 GB/s).
- Replica run 46553878408 (2026-12-01; 6 fresh x64 runners each for Llama-3.2-1B-Instruct and Qwen3-1.7B, Q4_K_M and Q8_0) landed on five CPU types (EPYC 7763, 9V45, 9V74, Xeon 6975P-C, Xeon Platinum). The between-host coefficient of variation of tg128 was 16.8% to 27.4% (Qwen3-1.7B Q4_K_M: 17.9 to 38.6 tok/s). The paper therefore reports x64 speeds as a mean with this between-host spread, not the in-job std (`bench/results/2026-12-01_run46553878408_x64-replicas.csv`).
- To measure that spread, `[bench models=<id> runners=linux-x64 replicas=N quants=Q4_K_M,Q8_0]` runs the same job on N fresh runners (column `run_id` is shared; `cpu_model` tells the hosts apart). `skip_run=<run_id>` drops catalog jobs that already succeeded in that run (for relaunching a cancelled sweep). `catalog_ref=<branch>` makes the plan job read `bench/catalog.json` from another branch instead of the checked-in copy.
- macOS runners are virtual machines (`Apple M1 (Virtual)`). In that run, Metal through the VM's paravirtual GPU generated tokens a median 5.9x slower than the CPU backend (47 model x quant pairs, range 0.8x to 18x) and was mixed for prompt processing (57 pairs, CPU/Metal ratio 0.6 to 2.9), so `llama_cpp_metal` rows from `gh_macos_arm64` are kept but never stand in for a real Apple GPU; the `apple_16g` tier uses the maintainer's Mac mini.
- A result with CV > 15% across its 3 repeats is flagged in the summary and re-run next month before it is used for calibration.

## Changelog

- 2026-11-30 · v0.1.0 · First draft with harness, workflow and verified runner specs.
- 2026-11-30 · v0.2.0 · Full v1 modality set: rerankers, VLMs, classic vision, text-to-image added.
- 2026-12-01 · v0.2.1 · Variance: x64 runner pool mixes CPU SKUs, `replicas=` option, Metal-in-VM caveat; catalog waves (`areas=`, `offset=`, `min_b=`, `max_b=`). faster-whisper decodes audio with soundfile (PyAV <15 no longer has wheels on PyPI), `asr_backends=` filter. Breadth pass: `breadth=1`, `batch=N`, FP32 size guard.
- 2026-12-01 · v0.2.2 · Calibration per machine and quant family; measured x64 triad bandwidth in `config/compute_tiers.yaml`.
- 2026-12-06 · v0.3.0 · Text-to-video and image-to-video (§3.8): diffusers, staged loading, reduced 256×256 / 17-frame / 4-step protocol.
- 2026-12-22 · v0.3.1 · PyTorch rows: `FP32` now converts the weights to FP32 and `notes` records the loaded dtype. Before this, transformers ≥ 5 loaded each checkpoint in its stored dtype, so checkpoints stored in FP16/BF16 were timed in half precision under the label `FP32` (INT8 rows are not affected). In the same-run comparison on x64 hosts without AMX, FP32/INT8 speed was 0.11 (median, 14 pairs) for FP16 checkpoints against 0.57 (367 pairs) for FP32 checkpoints. New diagnosis variant `AS-STORED` (`hf_variants=FP32,AS-STORED` times both in one job); the pipeline ignores it.
