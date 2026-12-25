# 04 · Compute tiers

**Status:** v0.3.1 (`cpu_4c_16g` defines the edge set, 2026-12-01; edge rows added 2026-11-30 after the owner's edge-scope decision; v0.2.0 signed off 2026-11-30). The definitions are frozen, and later changes go through the changelog below. Hardware numbers marked UNVERIFIED or TO_MEASURE still need a source or a run. Machine-readable twin: [`config/compute_tiers.yaml`](../../config/compute_tiers.yaml).

## The matrix these tiers feed

For every sub-area the atlas shows a **compute × model matrix**:

- **Rows = compute tiers**, each with its full spec (CPU cores, RAM, GPU and VRAM, unified or not, memory bandwidth) and the **reference machine** its MEASURED numbers came from.
- **Columns = models.**
- **Each cell** answers: *can this model run on this hardware, which variant should I use, how good is it there, how fast is it, and how do I run it?* It shows feasibility (fits / tight / no), the chosen variant's quantization (bf16, 8-bit, 4-bit, … down to binary or ternary), its normalized score against both the overall and the commercial (A+B) frontier, speed with evidence level, and a run recipe.

Cells are chosen **per tier**, because the best option changes with the hardware. A full-precision model on an 80 GB GPU can beat the same model's 2-bit quant on a 16 GB laptop, and the matrix should show both.

### Cell rule

For model *M*, sub-area *S* and tier *T*:

1. Candidates are *M*'s variants with `compute_fit[T]` = `fits` or `tight`.
2. Pick the file. Where GGUF files exist: `Q4_K_M`, else the smallest file named 4-bit or higher (`Q8_0` first for `text.reasoning` when it fits); a file named 1- to 3-bit only when nothing larger runs; *fits* before *tight*. Without GGUF files: the highest `norm_score[S]`, ties by stronger evidence level, then higher speed on *T*, then more bits. The cell shows the best MEASURED or PUBLISHED score of any file that runs on *T*, else the picked file's PREDICTED one, and `score_variant_id` names that file when it is not the picked one. (Until 2026-12-22 the highest score picked the file for every model.)
3. If no variant fits, the cell is `no` (shown hatched). If fit can't be determined, it is `unknown`.
4. Every other feasible variant is listed in `alternatives`, so a reader can pick a faster or smaller option.
5. `run` comes from `run_recipes` (tier class × format) in the YAML.

## Status labels for numbers

- **UNVERIFIED**: vendor figure, source page cited, not yet re-read against it. It must be confirmed, with an access date, before v1.
- **DERIVED**: arithmetic from stated inputs (formula shown).
- **ASSUMPTION**: our modelling choice; reported in the paper.
- **TO_MEASURE**: measured in Phase 5; null until then.

## Tiers (matrix rows)

| Tier id | CPU cores | RAM | GPU / VRAM | Unified | Representative hardware | Peak bandwidth (GB/s) | Status | Reference machine (MEASURED) |
|---|---|---|---|---|---|---|---|---|
| `sbc_4g` | 4 | 4 GB | — | no | Raspberry Pi 5, 4 GB (4× Cortex-A76) | 17.1 | DERIVED (4 B × 4267 MT/s; inputs UNVERIFIED, [Raspberry Pi](https://www.raspberrypi.com/products/raspberry-pi-5/)) | community |
| `sbc_8g` | 4 | 8 GB | — | no | Raspberry Pi 5, 8 GB | 17.1 | DERIVED (as above) | community |
| `phone_8g` | 8 | 8 GB | mobile GPU/NPU (unused by the fit rule) | yes | Flagship Android, LPDDR5X (Snapdragon 8 Gen 3 class) | 68.3 | DERIVED (8 B × 8533 MT/s; inputs UNVERIFIED) | community |
| `jetson_8g` | 6 | 8 GB | Ampere, 1024 CUDA cores | yes | NVIDIA Jetson Orin Nano 8 GB | 68 (102 in Super mode) | UNVERIFIED ([NVIDIA](https://developer.nvidia.com/embedded/jetson-modules)) | community |
| `cpu_4c_8g` | 4 | 8 GB | — | no | Entry laptop, dual-channel DDR4-3200 | 51.2 | DERIVED (2 × 8 B × 3200 MT/s) | community |
| `apple_8g` | 8 | 8 GB | Apple M1 GPU | yes | MacBook Air M1, 8 GB | 68.25 | UNVERIFIED | community |
| `cpu_4c_16g` | 4 | 16 GB | — | no | GitHub-hosted Linux runner | — | TO_MEASURE | `gh_ubuntu_x64_4c` |
| ~~`cpu_16c_32g`~~ (retired) | 8–16 | 32 GB | — | no | Desktop, dual-channel DDR5-5600 | 89.6 | DERIVED (2 × 8 B × 5600 MT/s) | community |
| `apple_16g` | 8 | 16 GB | Apple M2 GPU | yes | **Mac mini, Apple M2, 16 GB** | 100 | UNVERIFIED | `maintainer_mac_mini_m2_16g` |
| ~~`apple_32g`~~ (retired) | — | 32 GB | Apple GPU | yes | M4 Pro | 273 | UNVERIFIED ([Apple](https://www.apple.com/newsroom/2024/10/apple-introduces-m4-pro-and-m4-max/)) | community |
| ~~`apple_64g`~~ (retired) | — | 64 GB | Apple GPU | yes | M4 Max (64 GB configuration) | 546 | UNVERIFIED ([Apple](https://www.apple.com/newsroom/2024/10/apple-introduces-m4-pro-and-m4-max/)) | community |
| `gpu_8g` | — | — | RTX 4060, 8 GB | no | RTX 4060 | 272 | UNVERIFIED ([NVIDIA](https://www.nvidia.com/en-us/geforce/news/rtx-40-series-vram-video-memory-explained/)) | community |
| `gpu_16g` | — | — | RTX 4060 Ti, 16 GB | no | RTX 4060 Ti 16GB | 288 | UNVERIFIED ([NVIDIA](https://www.nvidia.com/en-us/geforce/news/rtx-40-series-vram-video-memory-explained/)) | community |
| ~~`gpu_24g`~~ (retired) | — | — | RTX 4090, 24 GB | no | RTX 4090 | 1008 | UNVERIFIED ([NVIDIA](https://www.nvidia.com/en-us/geforce/graphics-cards/40-series/rtx-4090/)) | community |
| ~~`dc_80g`~~ (retired) | — | — | H100 SXM, 80 GB | no | H100 SXM 80GB | 3350 | UNVERIFIED ([NVIDIA](https://www.nvidia.com/en-us/data-center/h100/)) | community |
| ~~`node_8x80g`~~ (retired) | — | — | 8 × H100 SXM, 640 GB | no | 8 × H100 SXM, NVLink | 26,800 aggregate | DERIVED (8 × per-GPU) | community |

The `apple_16g` row uses the maintainer's M2 Mac mini, so that tier can carry MEASURED numbers from a real machine. A newer base M4 has more bandwidth (120 GB/s, UNVERIFIED), which makes M2 a conservative row. At 4-bit, 7B-class models are expected to fit in 16 GB, and the matrix will show this for each model.

Since v0.3.0 the atlas covers models ≤ 4B parameters, so tiers above 16 GB add nothing: a 4B model in BF16 needs about 8 GB plus KV cache. Those tiers are **retired** (`status: retired` in the YAML): their ids stay valid for older snapshots, but builds emit no cells for them and speed estimation skips them. New tier classes and their v1 fit assumptions (all ASSUMPTION, `config/pipeline.yaml`): `sbc` (RAM − 1 GB), `mobile` (50 % of RAM for one foreground app; GGUF and ONNX only, since safetensors need a conversion step on phones), `jetson` (unified memory − 1.5 GB; CUDA quant methods allowed).

## Reference machines

| Machine id | What | CPU | RAM | Accelerator | Spec status |
|---|---|---|---|---|---|
| `gh_ubuntu_x64_4c` | GitHub-hosted standard Linux runner, `ubuntu-24.04` (public repo) | x86-64, 4 vCPU (model logged per run) | 16 GB | — | VERIFIED 2026-11-30 ([docs](https://docs.github.com/en/actions/reference/runners/github-hosted-runners)) |
| `gh_ubuntu_arm64_4c` | GitHub-hosted arm64 Linux runner, `ubuntu-24.04-arm` (public repo) | arm64, 4 vCPU (model logged per run) | 16 GB | — | VERIFIED 2026-11-30 ([docs](https://docs.github.com/en/actions/reference/runners/github-hosted-runners)) |
| `gh_macos_arm64` | GitHub-hosted arm64 macOS runner, `macos-15` | Apple M1, 3 vCPU (VM) | 7 GB | Apple GPU (availability in the VM recorded per run) | VERIFIED 2026-11-30 ([docs](https://docs.github.com/en/actions/reference/runners/github-hosted-runners)) |
| `maintainer_mac_mini_m2_16g` | Maintainer's Mac mini | Apple M2, 8-core (4P + 4E) | 16 GB unified | M2 10-core GPU | UNVERIFIED (confirm with `system_profiler`) |

Every MEASURED speed entry names its `machine_id` and logs the actual CPU model, core count, OS and backend version. Speeds people send from their own computers are USER-REPORTED and kept apart (`speedtest/README.md`).

**Why the CPU-tier bandwidth is not filled in:** cloud VMs don't publish memory channel count or DIMM speed. The bench job measures it with a STREAM-style triad instead. A laptop-style figure (dual-channel DDR4-3200 = 51.2 GB/s, DERIVED) is kept for comparison only.

## Memory fit

- `usable_mem_gb` = memory available to the model. CPU: RAM minus an OS/runtime reserve. Apple: macOS limits how much unified memory the GPU can wire by default (the exact default is UNVERIFIED and must be sourced). GPU: VRAM minus driver/context overhead. The reserves are set as ASSUMPTIONS in Phase 3 and calibrated on the reference machines.
- Fit verdict (ASSUMPTION): **fits** if `min_mem_gb ≤ 0.9 × usable_mem_gb`; **tight** if `≤ usable_mem_gb`; **no** otherwise. No CPU/GPU offloading in v1.
- `min_mem_gb` is defined at 4k context for text (see `02_schema.md`); long-context use needs more.

**Phone formats.** Phones run converted files, not safetensors. A model counts on `phone_8g` when it has a GGUF file, or when its Hub tags say the repository also holds ONNX, Core ML, LiteRT/TFLite or ExecuTorch files (`phone_file_tags` in `config/pipeline.yaml`). A model that is small enough but has no such file is `no` with `no_reason: format`.

**Check against measured peaks.** 36 GGUF files were loaded on GitHub servers at 4,096 tokens (`docs/reports/memcheck_run48671868182.csv`). As recorded, 16 of 36 peaks were above `min_mem_gb`. The tool, `llama-bench -d`, keeps a second copy of the KV cache that normal use does not have (the peaks grow by 2.05 GB per GB of KV cache, and a local test shows the same). With that copy subtracted (DERIVED, not re-measured), the median peak is 79% of `min_mem_gb` and 3 of 36 are above it, by at most 0.67 GB. All three are 8B Q8_0 files on a server CPU with AMX, which llama.cpp repacks into a larger layout. The rule is therefore unchanged. A task manager can show up to twice the file size, because it also counts the file cache, which the system can take back.

## How to run (run recipes)

`run_recipes` in the YAML map (tier class × format) to a backend and a command template, e.g. GGUF on CPU → llama.cpp; MLX on Apple → mlx-lm; GGUF on Apple → llama.cpp (Metal); safetensors on datacenter GPUs → vLLM. Ternary/binary variants run through llama.cpp's ternary types or bitnet.cpp where the model supports it (support per model UNVERIFIED). Templates are illustrative; exact flags and pinned versions come with the Phase 5 protocol.

## Speed estimation (PREDICTED rows)

Batch-1 text generation is limited by memory bandwidth:

```
gen_tok_s ≈ bandwidth_gbps × efficiency / GB read per token
```

- **GB read per token** is the file size times the share of the parameters a token uses. The share is 1 for ordinary models and active ÷ total parameters for mixture-of-experts (MoE) models. An MoE model with an unknown active share gets no prediction: the whole-file figure is about 3× too slow.
- **Efficiency** comes from `pipeline/speed_model.py`, which writes `bench/calibration/speed_model.json`. CPU tiers use our own runs on GitHub's x64 servers, one value per quantization class. All other tiers use published speeds (`bench/calibration/published_device_speeds.csv`, every row with its source), one value per device class.
- **Every prediction carries a range** (`low`, `high`) and a `basis` code, whose sentence is in `speed_basis` of `site/data/meta.json`. On CPU tiers the range is the middle 80% of held-out errors. Elsewhere it runs from the lowest to the highest published point, never tighter than ±20%.

Error on data left out of the fit (refit of 2026-12-22):

| Device class | Data behind it | Left out | Median error | Worst or 90th percentile |
|---|---|---|---|---|
| CPU | 918 runs, GitHub x64 servers (MEASURED) | model lineage | 17.2% | 42.6% (p90); the 80% range covers 80.8% of runs |
| Apple | 12 speeds, 6 chips, one 7B model (PUBLISHED) | chip | 3.6% | 8.0% |
| NVIDIA GPU | 10 speeds, 10 cards, one 7B model (PUBLISHED) | card | 3.7% | 11.0% |
| Raspberry Pi 5 | 11 speeds, 9 models (PUBLISHED) | model | 10.4% | 24.5% |
| Phone | 4 speeds, one 16 GB flagship (PUBLISHED) | model | 1.7% | 16.5% |
| Jetson Orin Nano | 7 speeds, 7 models (PUBLISHED) | model | 29.3% | 63.3% |

Most of the CPU error is GitHub's mix of server CPUs: when the CPU model is known, the held-out median error is 5.5–7.2%.

Limits:

- The Mac and GPU speeds cover one 7B model. Files under 3 GB get no GPU prediction, and their low bound is halved on Macs.
- One phone was tested, and phones slow down when hot. The phone range is widened by hand to half and 1.5 times the value (ASSUMPTION).
- CPU efficiency was fitted on measured bandwidth. For a CPU tier whose bandwidth is theoretical, that bandwidth is multiplied by 0.81, the sustained share Arm measured on a Pi 5 (ASSUMPTION that laptops are alike).
- NVIDIA bandwidths in the published file are nominal card figures; those not in the tier file are UNVERIFIED.
- Prompt processing is limited by compute, not bandwidth, so it is never predicted. Speech and image speeds are MEASURED or PUBLISHED only.

**Withheld speeds.** Some runs labelled FP32 most likely used the checkpoint's own 16-bit weights. This is inferred from how the checkpoint is stored, because those runs did not log the loaded precision. Those runs are listed in `bench/half_precision_runs.csv` and left out of the site and of every fit until they are re-measured. Models whose loaded precision was never recorded are listed in `bench/unlogged_precision_models.csv`; their speeds stay, with a `basis` note, until a run that logs the precision replaces them. The December 2026 re-runs (51114811764 and 51574366930) covered 106 of the 117 mislabelled models and 181 of the 238 unlogged ones.

## Still open (numbers, not definitions)

1. OS/driver memory reserves per class, and a source for the macOS GPU wired-memory default.
2. Representative chips for the community tiers. As drafted they are the newest common part; a min–max band could be shown instead.
3. AMD/Intel GPUs and unified-memory PCs are left to community data in v1.

## Changelog

- 2026-11-30 · v0.1.0 · First draft. All vendor figures UNVERIFIED.
- 2026-11-30 · v0.2.1 · Phase 5: GitHub runner specs verified against GitHub docs (accessed 2026-11-30); added reference machine `gh_ubuntu_arm64_4c` as a second `cpu_4c_16g` data point; speech/embedding run recipes added. Benchmark flags live in `06_speed_protocol.md`.
- 2026-11-30 · v0.2.0 · Owner sign-off. Tiers are now the rows of a per-sub-area compute × model matrix, with a cell rule (best feasible variant per tier). Added per-tier specs (cores, RAM, VRAM, unified memory), reference machines (incl. the maintainer's M2 Mac mini, which now represents `apple_16g`), and run recipes. Binary/ternary variants supported.
- 2026-11-30 · v0.3.0 · Owner decision (edge atlas, models ≤ 4B): added `sbc_4g`, `sbc_8g`, `phone_8g`, `jetson_8g`, `cpu_4c_8g`, `apple_8g` and classes `sbc`, `mobile`, `jetson`; retired `cpu_16c_32g`, `apple_32g`, `apple_64g`, `gpu_24g`, `dc_80g`, `node_8x80g` (kept in the YAML and schema enum with `status: retired`). Vendor figures UNVERIFIED until re-read.
- 2026-12-01 · v0.3.1 · Owner decision (taxonomy v0.4.0): `cpu_4c_16g` is the tier that defines the edge set (`edge.fit_tiers`). A 4–10B model is edge only through variants that are `fits` on it: min_mem_gb at 4k context ≤ 0.9 × usable memory, with usable = 16 GB minus the 4 GB CPU reserve (ASSUMPTION in `config/pipeline.yaml`), so ≤ 10.8 GB. No tier added or removed.
- 2026-12-22 · v0.3.2 · Speed predictions carry a low–high range, count only the weights an MoE model reads per token, and use published speeds for Macs, GPUs, Pi 5, phones and Jetson. Held-out errors, phone file formats and the memory check documented. No tier or fit threshold changed.
