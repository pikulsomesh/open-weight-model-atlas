# 04 · Compute tiers

**Status:** DRAFT v0.1.0 (2026-11-30), not frozen. Machine-readable twin: [`config/compute_tiers.yaml`](../../config/compute_tiers.yaml).

## Purpose

A compute tier is a named hardware class a reader can recognise ("I have a 16 GB MacBook"). For each record × tier the atlas shows (a) whether it fits in memory and (b) speed, MEASURED where we or the community ran it and ESTIMATED otherwise.

## Status labels for numbers

Hardware numbers in this draft are **not yet verified**. Each carries one of:

- **UNVERIFIED**: vendor figure, source page cited, not yet re-read against it. Must be confirmed with an access date before freeze.
- **DERIVED**: arithmetic from stated inputs (formula shown).
- **ASSUMPTION**: our modelling choice; needs sign-off and is reported in the paper.
- **TO_MEASURE**: measured in Phase 5; null until then.

## Tiers

| Tier id | Tier | Memory | Representative hardware | Peak bandwidth (GB/s) | Status | Measured in v1? |
|---|---|---|---|---|---|---|
| `cpu_4c_16g` | 4-core CPU | 16 GB RAM | GitHub-hosted standard Linux runner (public repos) | — (to measure) | TO_MEASURE | Yes (GitHub-hosted runner) |
| `cpu_16c_32g` | 8–16-core CPU | 32 GB RAM | Desktop, dual-channel DDR5-5600 | 89.6 | DERIVED (2 × 8 B × 5600 MT/s) | No |
| `apple_16g` | Apple Silicon | 16 GB unified | M4 (base) | 120 | UNVERIFIED | Small data point (arm64 macOS runner, specs to verify) |
| `apple_32g` | Apple Silicon | 32 GB unified | M4 Pro | 273 | UNVERIFIED ([Apple newsroom](https://www.apple.com/newsroom/2024/10/apple-introduces-m4-pro-and-m4-max/)) | No |
| `apple_64g` | Apple Silicon | 64 GB unified | M4 Max (64 GB configuration) | 546 | UNVERIFIED ([Apple newsroom](https://www.apple.com/newsroom/2024/10/apple-introduces-m4-pro-and-m4-max/)) | No |
| `gpu_8g` | Consumer GPU | 8 GB VRAM | RTX 4060 | 272 | UNVERIFIED ([NVIDIA](https://www.nvidia.com/en-us/geforce/news/rtx-40-series-vram-video-memory-explained/)) | No |
| `gpu_16g` | Consumer GPU | 16 GB VRAM | RTX 4060 Ti 16GB | 288 | UNVERIFIED ([NVIDIA](https://www.nvidia.com/en-us/geforce/news/rtx-40-series-vram-video-memory-explained/)) | No |
| `gpu_24g` | Consumer GPU | 24 GB VRAM | RTX 4090 | 1008 | UNVERIFIED ([NVIDIA](https://www.nvidia.com/en-us/geforce/graphics-cards/40-series/rtx-4090/)) | No |
| `dc_80g` | Datacenter GPU | 80 GB HBM | H100 SXM 80GB | 3350 | UNVERIFIED ([NVIDIA](https://www.nvidia.com/en-us/data-center/h100/)) | No |
| `node_8x80g` | 8-GPU node | 8 × 80 GB | 8 × H100 SXM, NVLink | 26,800 aggregate | DERIVED (8 × per-GPU) | No |

Runner spec claim ("4 vCPU, 16 GB RAM, ~14 GB SSD for public repos") is UNVERIFIED; source to check: [GitHub-hosted runners reference](https://docs.github.com/en/actions/reference/runners/github-hosted-runners). The bench job also logs `lscpu` and free disk on every run.

**Why the CPU-tier bandwidth is not filled in:** cloud VMs don't publish memory channel count or DIMM speed, and a laptop-style figure (dual-channel DDR4-3200 = 51.2 GB/s, DERIVED) may be far off. We measure it with a STREAM-style triad in the bench job rather than assume.

## Memory fit

- `usable_mem_gb` = memory available to the model. CPU: RAM minus an OS/runtime reserve. Apple: macOS limits how much unified memory the GPU can wire by default (the exact default is UNVERIFIED and must be sourced). GPU: VRAM minus driver/context overhead. **All reserves are ASSUMPTIONS still to be set** (open question 1).
- Fit verdict (ASSUMPTION): **fits** if `min_mem_gb ≤ 0.9 × usable_mem_gb`; **tight** if `≤ usable_mem_gb`; **no** otherwise. No CPU/GPU offloading in v1.
- `min_mem_gb` is defined at 4k context for text (see `02_schema.md`); long-context use needs more.

## Speed estimation (ESTIMATED rows)

For batch-1 LLM decoding, which is memory-bandwidth-bound:

```
gen_tok_s ≈ bandwidth_gbps × efficiency[backend] / (params_active × bits_per_weight / 8 / 1e9)
```

- `efficiency[backend]` is **null until calibrated** against MEASURED runs (Phase 5) or cited published measurements; `estimate_speed.py` emits no estimate while it is null. No fudge factor is guessed.
- Prompt processing (`pp_tok_s`) is compute-bound and is not estimated from bandwidth; it is MEASURED or PUBLISHED only.
- For the 8-GPU node, add a tensor-parallel scaling factor (TO_MEASURE / literature).
- ASR, TTS and image generation use PUBLISHED RTF / per-step timings or MEASURED runs; no bandwidth model.
- The paper reports estimated-vs-measured error on the 4-core tier (calibration plot).

## Open questions for sign-off

1. **OS/driver reserves** for `usable_mem_gb` per class (and a source for the macOS GPU wired-memory default).
2. **Representative chip choice.** Bandwidth varies a lot inside one memory size: older Apple base chips are lower than M4; 16 GB consumer GPUs range from ~288 to well above (e.g. newer cards). Options: newest common part (as drafted), most common part (needs a source such as the Steam Hardware Survey), or show a min–max band.
3. **AMD / Intel GPUs and Strix-Halo-class unified-memory PCs** are not represented. Add a tier or leave for community data?
4. **Is a 4-bit 70B on `gpu_24g` "no"?** Yes under the no-offload rule. Offloading would change the story for many readers; v1.1?

## Changelog

- 2026-11-30 · v0.1.0 · First draft. All vendor figures UNVERIFIED.
