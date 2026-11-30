# Paper outline, evidence map and gate checklist

*Draft 2026-11-30. Target: ICML 2027 main track, contribution type "Datasets, Evaluations and Benchmarks". Abstract Jan 14, paper Jan 22, 2027 (AoE). Go/no-go Jan 8. The owner requires the submission to cover the **full v1 modality set** (text, speech, vision-language, image generation, retrieval), not only text and embeddings.*

**Scope note.** The frozen taxonomy (`docs/project-knowledge/01_taxonomy.md`, decision 5) puts classic vision (classification, detection, segmentation) in v1.1, while project memory lists it under v1. The paper follows the frozen taxonomy: 17 v1 sub-areas in 5 areas (the YAML has 17; the prose doc says 15, see note below). If classic vision should be in the ICML version, the taxonomy needs a changelog entry first. (Owner call.)

**Count note.** `config/taxonomy.yaml` (authoritative) has 17 v1 sub-areas and 8 v1.1 sub-areas; `01_taxonomy.md` says "15 in v1, 10 in v1.1". The paper uses the YAML count via `\AV{subareas.v1}`. The prose doc should be corrected in its changelog.

## Working title

*How Much of the Open-Weight Frontier Fits on Your Hardware? A License- and Quantization-Aware Atlas Across Modalities* (two options in `main.tex`, marked AUTHOR-DECIDE).

## Page budget (8-page body)

| § | Section | Pages | Status |
|---|---|---|---|
| — | Title, abstract | 0.4 | drafted, numbers pending |
| 1 | Introduction + contributions | 0.9 | drafted |
| 2 | Related work | 0.6 | drafted from Phase 2; routing literature missing |
| 3 | Atlas design (taxonomy + coverage table, records/evidence/matrix, license tiers) | 1.4 | drafted |
| 4 | Methods (pipeline, normalization, retention, speed, audit, maintenance) | 1.3 | drafted; matching precision and retention task set TODO |
| 5 | Findings F1–F5 with 5 figures | 2.5 | analyses coded in `figures.py`; results pending |
| 6 | Validity (sensitivity S1–S7, independent signals, license κ, noise) | 0.5 | text drafted; computations TODO |
| 7 | Limitations, conclusion | 0.4 | drafted |
| — | Impact + AI disclosure, refs, appendix | not counted | drafted |

## Claims → evidence → status

| # | Claim in the paper | Evidence needed | Produced by | Status |
|---|---|---|---|---|
| C1 | The atlas covers all 17 v1 sub-areas (12 scored, 5 unscored or proxy) with N models / M variants | `snapshots/atlas-2027-01.json` (v0.9) | data pipeline PR #4 | pipeline in review; no snapshot yet |
| F1 | Share of the open frontier reachable per compute tier (median, min, count ≥ 90) | `cells[]` with feasibility + norm scores for all 15 sub-areas | pipeline (`build.py` cells) | coded (`reach_matrix`) |
| F2 | Cost of a commercial license per sub-area; tier mix per area | `references[]` with both frontiers; `license_tier` for top families | pipeline + license audit thread | coded (`frontier_gap`, `license_mix`) |
| F3 | Quality retention vs bits, compared across 5 areas and by size | MEASURED retention in every area, not just text. Needs a retention measurement set per area (see below) | **gap**: no thread owns non-text retention runs yet | coded (`retention`); data missing |
| F4 | Estimated vs measured speed error per tier | `bench/results/calibration.csv` | speed PRs #6, #7 + `estimate_speed.py` | coded (`speed_calibration`); CSV format proposed in README |
| F5 | Routed small specialists vs one generalist (quality + latency) | `bench/router/results/summary.json` | router thread (branch `claude/project-thread-24028y`) | coded (`router_result`); text-only so far |
| V1 | Rankings stable under S1–S7 | per-metric components for all records | `normalize.py` | TODO in `figures.py` |
| V2 | Scores agree with independent signals | second signal per sub-area | pipeline | TODO |
| V3 | License coding reliability (κ) | double-coded sample | license audit thread | TODO |

### Measurements the full-modality claim depends on (not yet owned by any thread)

F3 is the most novel cross-modal claim, and it is empty outside text unless we measure it. Minimal set that fits free CI runners (CPU, 16 GB, 14 GB disk):

| Area | Model(s) | Variants | Quality task (small, fixed) |
|---|---|---|---|
| Speech (ASR) | whisper small/medium, a distil-whisper | f16, q8_0, q5_0, q4_0 (whisper.cpp) | WER on 200 LibriSpeech test-clean utterances |
| Vision-language | a ≤4B VLM with GGUF (e.g. a SmolVLM/Qwen-VL class model) | f16 → Q2_K | 200 items each of a VQA and an OCR/DocVQA subset |
| Image generation | an SD-class model in stable-diffusion.cpp | f16, q8_0, q4_0 | CLIP score / GenEval subset on 100 prompts |
| Retrieval | bge-small, nomic-embed, Qwen3-Embedding-0.6B (GGUF) | f16 → Q4 | 2–3 small MTEB retrieval tasks |
| Text | 3 sizes (≤1B, 1–4B, 7–8B) | BF16 → IQ1 | GSM8K/IFEval subsets |

The speed harness (PRs #6/#7) already downloads most of these files, so adding a quality pass per variant is the cheapest route.

## Jan 8 go/no-go checklist (owner's bar)

- [ ] v0.9 snapshot built by the pipeline for **all 17 v1 sub-areas (12 scored, 5 unscored or proxy)**
- [ ] License tiers for the top families in every area (curated audit merged)
- [ ] MEASURED quantization retention in all 5 areas (table above)
- [ ] MEASURED speed on ≥ 2 GitHub-hosted runner tiers with repeats and CIs, plus the M2 reference machine
- [ ] One real finding beyond the table, with a CI (F3 or F5)
- [ ] Croissant validated with `mlcroissant`; anonymous HF dataset and code mirror live
- [ ] `AUTHOR_REVIEW.md` has no REWRITE/DECIDE/STORY items left; all VERIFY items checked
- [ ] Body ≤ 8 pages in the ICML 2027 style (CI summary)
