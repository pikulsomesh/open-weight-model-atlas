# 02 · Record schema

**Status:** v0.4.0 (edge by hardware, 2026-12-01; v0.3.0 edge scope 2026-11-30; v0.2.0 signed off 2026-11-30). Frozen: later changes go through the changelog below. Machine-readable twin: [`config/atlas.schema.json`](../../config/atlas.schema.json) (JSON Schema draft 2020-12). A fictitious example lives in [`tests/fixtures/example_atlas.json`](../../tests/fixtures/example_atlas.json) and is validated by `make validate`.

## Unit of record

**One record = one model × one quantization variant.** The original weights (e.g. bf16 safetensors) are a record with `quant_method: none`; each quantized repackage (a GGUF file, an AWQ repo, an MLX repo) is another record pointing back at the same `model_id`. Base and instruct checkpoints are different models, not variants.

`id` = `<model_id>::<quant_slug>`, e.g. `org/model::bf16`, `org/model::gguf-q4_k_m`, `org/model::awq-w4`.

## File layout

The repository holds it compressed, as `site/data/atlas.json.gz`; `make unpack` writes the plain file.

`site/data/atlas.json` = `{schema_version, atlas_version, generated_at, references[], records[], cells[]}`.

- `references[]` stores the reference model per sub-area × metric × **frontier** (`overall` = best open-weight model of any license tier; `commercial` = best A/B-tier model) at build time, so a reader can see what every normalized score is relative to, and the monthly diff can flag reference changes.
- `records[]` holds one entry per model × quant variant (below).
- `cells[]` is the **compute × model matrix** derived from the records (see "Matrix cells").

## Evidence levels

| Level | Meaning | Examples |
|---|---|---|
| `MEASURED` | We ran it with the `bench/` harness (`measured_by: project`). Speeds sent in by other people are USER-REPORTED and are not atlas entries (`speedtest/README.md`). Requires `hardware` and `backend` for speed. | tok/s on a GitHub-hosted runner |
| `PUBLISHED` | Taken from a paper, model card, leaderboard or provider metadata (incl. HF API fields such as safetensors param counts and file sizes). | Open ASR Leaderboard WER; HF file size |
| `PREDICTED` | Computed by us from other quantities. | bandwidth-based tok/s; retention from `curated/quant_retention.csv`; `min_mem_gb` |

Rules: every score and speed entry carries its own `evidence_level`. Scalar fields that do not describe themselves carry one in the `evidence{}` map. A derived value (e.g. `norm_score`) takes the **weakest** level among its inputs, ordered PREDICTED < PUBLISHED < MEASURED. Levels are never averaged or merged silently.

## Fields

| Field | Type | Req. | Allowed values / notes | Evidence |
|---|---|---|---|---|
| `id` | string | ✓ | `<model_id>::<quant_slug>` | — |
| `model_id` | string | ✓ | HF repo id of the original weights | — |
| `variant_repo_id` | string | ✓ | HF repo hosting this variant (= `model_id` for the original) | — |
| `variant_file` | string\|null | | file inside the repo when one repo holds many quants (GGUF) | — |
| `family` | string | ✓ | family slug shared with the license audit, e.g. `llama-3.1` | — |
| `base_model` | string\|null | ✓ | HF id of the pretrained base; null for a base model | — |
| `area` | enum | ✓ | `text, speech, vision, image_generation, video, multimodal, retrieval, audio` | — |
| `sub_area` | string | ✓ | primary sub-area id from `taxonomy.yaml` | — |
| `secondary_sub_areas` | string[] | | other sub-areas the model is scored in | — |
| `release_date` | date\|null | | first public release of the weights | `evidence` |
| `params_total` | number\|null | ✓ | parameter count (not billions). If the repo publishes none, PREDICTED as weight-file bytes / 2 (fp16), noted in `notes` | `evidence` |
| `role` | enum | ✓ | `edge` = benchmarked set (`params_total <= 4e9`, taxonomy `edge.max_params`); `reference` = larger model kept as a PUBLISHED-score ceiling only (no variants, speed or cells) | (derived) |
| `size_band` | enum\|null |  | `lt1b`, `1-2b`, `2-4b` for edge records; null for reference | (derived) |
| `params_active` | number\|null | ✓ | active params per token; = total for dense | `evidence` |
| `quant_method` | enum | ✓ | `none, gguf, awq, gptq, mlx, exl2, bnb, fp8, hqq, ternary, binary, other` | — |
| `native_low_bit` | bool | | true if trained at low bit width (e.g. ternary), not quantized afterwards | — |
| `quant_type` | string\|null | | e.g. `Q4_K_M`, `IQ2_XS`, `w4a16` | — |
| `quant_bits` | number | ✓ | nominal bits per weight; 16 for bf16/fp16 | — |
| `bits_per_weight` | number\|null | | effective bpw incl. scales, from file size | — |
| `format` | enum | ✓ | `safetensors, gguf, mlx, onnx, pytorch_bin, other` | — |
| `disk_gb` | number\|null | ✓ | sum of weight files, GB = 10⁹ bytes | `evidence` |
| `min_mem_gb` | number\|null | ✓ | see "Memory definition" below | `evidence` |
| `context_length` | int\|null | | max advertised context, text only | `evidence` |
| `license_id` | string | ✓ | SPDX id, HF license tag, or `LicenseRef-<slug>` | — |
| `license_tier` | enum | ✓ | `A–E` per `03_license_tiers.md` | `evidence` |
| `license_conditions` | enum[] | ✓ | `mau_cap, attribution, naming_restriction, aup, maas_restriction, region_exclusion, output_use_restriction, copyleft_scope, non_commercial` | — |
| `license_use_cases` | object | ✓ | `internal_tool, saas, on_device, finetune_redistribute, api_resale` → `allowed \| conditional \| prohibited \| unclear` | — |
| `license_decision` | enum | ✓ | `curated` (human audit, always wins) · `rule` (license_rules.yaml) · `default_e` | — |
| `license_treatment_note` | string\|null | | set when the strict policy decided an edge case; shown as an asterisk on the tier | — |
| `gated_access` | bool\|null | | download requires accepting terms or sharing contact details | — |
| `raw_scores` | object | ✓ | metric id → `{metric, value, unit, higher_is_better, evidence_level, measured_by, settings, source, as_of}`; scores from the atlas's own quality harness also carry `ci95` ([low, high], 95% bootstrap interval in the unit of `value`) and `n` (test items) | per entry |
| `norm_score` | object | ✓ | sub-area id → `{value 0–100\|null, value_commercial 0–100\|null, evidence_level, coverage 0–1, method, components{}, proxy_of}` | per entry |
| `quality_retained_pct` | object\|null | ✓ | `{value, evidence_level, vs, metric, source}`; null for originals | per entry |
| `speed` | object | ✓ | compute tier id → `{value, metric, evidence_level, measured_by, machine_id, backend, context_tokens, hardware, source}`; `machine_id` names a reference machine in `compute_tiers.yaml` | per entry |
| `speed_unit` | enum\|null | ✓ | `gen_tok_s, pp_tok_s, rtfx, rtf, s_per_image, s_per_video` | — |
| `compute_fit` | object | ✓ | compute tier id → `fits \| tight \| no \| unknown` | derived |
| `evidence` | object | ✓ | field name → evidence level (for the scalar fields marked above) | — |
| `sources` | object[] | ✓ | `{id: S1.., url, title, kind, accessed, redistributable}`; every `source` ref must resolve here | — |
| `last_checked` | date | ✓ | last time a human or the pipeline re-verified the record | — |
| `notes` | string\|null | | free text | — |

## Memory definition (`min_mem_gb`)

| Area | Definition (batch 1) |
|---|---|
| Text, VLM | weights + KV cache at **4,096 tokens** + runtime overhead. For VLMs add the vision encoder. |
| Speech (ASR/TTS) | weights + runtime overhead for a 30 s chunk |
| Image generation | all pipeline components resident (text encoder(s), denoiser, VAE) at 1024×1024 |
| Embeddings / rerankers | weights + activations at 512 tokens |

KV-cache size depends on architecture (layers, KV heads, head dim) and cache precision, and runtime overhead depends on backend. Both formulas are set in Phase 3 and are tagged `PREDICTED`; the overhead constant is calibrated against MEASURED runs in Phase 5.

## Matrix cells (`cells[]`)

The atlas's main view, per sub-area, is a matrix: **rows = compute tiers** (with their cores, RAM/VRAM and the machine numbers were measured on), **columns = models**, and each **cell** answers "can I run this model on this hardware, and how good and fast is it there?". Because a full-precision model on a big machine can beat a quantized one on a small machine, each cell picks the best variant *for that tier*.

| Field | Type | Notes |
|---|---|---|
| `sub_area`, `model_id`, `compute_tier` | key | one cell per triple |
| `feasibility` | `fits \| tight \| no \| unknown` | best fit among the model's variants on this tier |
| `best_variant_id` | string\|null | record chosen by the cell rule (`04_compute_tiers.md`); null if nothing fits |
| `score_variant_id` | string\|null | record whose score `norm_score` is, present only when it is not `best_variant_id`: the PUBLISHED or MEASURED score belongs to another file (usually the original weights) |
| `quant_label` | string\|null | e.g. `bf16`, `Q4_K_M`, `ternary 1.58-bit` |
| `norm_score`, `norm_score_commercial` | number\|null | the chosen variant's scores vs the overall and commercial frontiers |
| `speed` | speed entry\|null | the chosen variant's speed on this tier, with evidence level and machine |
| `run` | `{backend, command}`\|null | how to run it, from `run_recipes` in `compute_tiers.yaml` |
| `alternatives` | string[] | other feasible variants, best first |
| `evidence_level` | level\|null | weakest of the cell's score and speed |

Since 2026-12-22 the build leaves out an empty optional field, which saves about 4 MB: **a missing cell field means null** (for `alternatives`, an empty list). The three key fields, `feasibility`, `best_variant_id` and `evidence_level` are always present. Read the others with a default (`cell.get("speed")` in Python, `cell.speed ?? null` in JavaScript). Snapshots frozen before that date write the nulls out.

## Validation rules beyond JSON Schema (in `pipeline/validate.py`)

Build fails on: missing license tier; any norm score > 100; any speed entry without evidence level (schema-enforced); duplicate `id`; a `source` reference that does not resolve to `sources[]`; a `speed` entry for a tier whose `compute_fit` is `no`; `norm_score` missing the record's own `sub_area`; `sub_area` not in `taxonomy.yaml`; a `machine_id` not in `compute_tiers.yaml`; a cell whose chosen variant belongs to another model or does not fit the tier; a cell marked `no`/`unknown` that still names a variant; duplicate cells.

## Deviations from the plan's field list (accepted 2026-11-30)

1. **`norm_score` is a map keyed by sub-area**, not a single number, because one model can be scored in several sub-areas (e.g. a coder model in chat and coding).
2. **Added fields:** `model_id`/`variant_repo_id`/`variant_file` (split of "ids"), `secondary_sub_areas`, `quant_type`, `bits_per_weight`, `context_length`, `release_date`, `license_use_cases` (needed for the site's lock icon), `license_decision`, `compute_fit`, `measured_by`, `settings`, top-level `references[]`.
3. **Added license condition `non_commercial`** to the plan's eight, so tier D has an explicit flag.
4. **HF API metadata counts as PUBLISHED.** The plan has three evidence levels; provider-declared metadata (param counts, file sizes) is filed under PUBLISHED rather than adding a fourth level.
5. **Speed unit is per record**, but each speed entry can override `metric` (e.g. prompt-processing vs generation tok/s).

## Changelog

- 2026-11-30 · v0.1.0 · First draft.
- 2026-11-30 · v0.2.0 · Owner sign-off. Added `cells[]` (compute × model matrix), `references[].frontier`, `norm_score.value_commercial`, `speed.machine_id`, `ternary`/`binary` quant methods, `native_low_bit`, `license_treatment_note`, `gated_access`.
- 2026-11-30 · v0.3.0 · Edge scope: `role` (required) and `size_band` on records; `edge` added to `references[].frontier`; `torch_dynamic` quant method (PyTorch dynamic INT8 at load time, record id suffix `::torch-int8-dynamic`); edge compute tier ids added, large tiers retired but kept in the enum; `schema_version` 0.3.0.
- 2026-11-30 · v0.3.0 (cont.) · `references[].reference_scope` (`open_sota` | `measured_edge`); benchmark rows whose `extra.record_id` names a variant (e.g. `::torch-int8-dynamic`) attach to that variant as its own score.
- 2026-12-01 · v0.4.0 · Edge defined by hardware (taxonomy v0.4.0): `size_band` gains `4-10b`; `role: edge` now means "runs on the 4-core / 16 GB CPU tier" (≤ 4B with every variant, 4–10B with only the variants that fit; the original record of a 4–10B model stays as the model's root record even when it does not fit itself). `schema_version` 0.4.0. `extra.record_id` `<model_id>::original` on measured rows names the original-weights record. Records may now carry the promoted v1 sub-areas `video.understanding`, `multimodal.generalist`, `audio.music_gen`, `audio.understanding`.
- 2026-12-01 · v0.4.0 (cont.) · `speed` entries may carry `std` and `n_repeats` (error bars for MEASURED rows from the speed harness).
- 2026-12-04 · v0.4.0 (cont.) · Speed units `images_s` (classic vision), `texts_s` (embeddings) and `pairs_s` (rerankers), as emitted by the speed harness, added to `speed_unit` and `speed[].metric`.
- 2026-12-22 · v0.4.0 (cont.) · `speed` entries may carry `low`, `high` (likely range of a PREDICTED value) and `basis` (a short code; sentences in `speed_basis` of meta.json); cells marked `no` may carry `no_reason` (`memory`, `format`, `low_bit_only`).
