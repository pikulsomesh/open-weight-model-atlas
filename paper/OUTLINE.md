# Paper outline, evidence map and gate checklist

*Draft 2026-11-30. Target: ICML 2027 main track, contribution type "Datasets, Evaluations and Benchmarks". Abstract Jan 14, paper Jan 22, 2027 (AoE). Go/no-go Jan 8. The owner requires the submission to cover the **full v1 modality set** (text, speech, vision-language, image generation, retrieval), not only text and embeddings.*

**Scope note.** Classic vision (classification, detection, segmentation) moves to v1 in taxonomy v0.2.1 (data-pipeline PR #4), because the owner wants the ICML snapshot to cover all modalities. The paper reads every count from `config/taxonomy.yaml`, so it follows whichever version is on main; on main today (v0.2.0) that is 17 v1 sub-areas; taxonomy v0.3.0 (data-pipeline PR #12) makes it 18 (classic vision in, `text.small_edge` retired because the whole atlas is edge).

**Count note.** `config/taxonomy.yaml` (authoritative) has 17 v1 sub-areas and 8 v1.1 sub-areas; `01_taxonomy.md` says "15 in v1, 10 in v1.1". The paper uses the YAML count via `\AV{subareas.v1}`. The prose doc should be corrected in its changelog.

## Edge reframing (owner decision, 2026-11-30)

The paper is an atlas of **open-weight models for edge hardware**: the edge is defined by hardware (owner, 2026-12-01): **every model that runs on a 4-core CPU with 16 GB RAM**, i.e. up to ~9B parameters at 4 bits. ≤4B models get the full quantization ladder; 4–9B models get the quants that fit; larger models enter only through published scores and define the frontier. Coverage is reported per evidence level, never as one "evaluated" count: cataloged, PUBLISHED-scored, MEASURED speed, MEASURED quality (`edge.models*` numbers). Headline: how close the best model that runs on the 16 GB host (and the best ≤4B and ≤1B) comes to the open frontier per sub-area (`fig_edge`), plus the small-specialists-vs-generalist test. A model-size histogram per area (`fig_sizes`) shows coverage. The gap versus Artificial Analysis, whichllm, llmfit, LMArena, Open LLM Leaderboard, MTEB, Open ASR and the Intel low-bit leaderboard is answered on page 1 (Table `tab:gap`).

### Compute plan for ~300 measured models on GitHub-hosted runners

| Item | Plan |
|---|---|
| Unit of work | one job = one model: download → quant ladder (original + Q8_0, Q4_K_M, Q2_K-class, plus IQ1/ternary where they exist) → speed (3 repeats) → small fixed quality set per variant → delete files |
| Time per job | target ≤ 60 min for ≤4B (quality sets sized so that holds: ~200 items text/VQA/OCR, 200 utterances ASR, 2–3 small MTEB tasks, 100 prompts image) |
| Parallelism | GitHub allows 20 concurrent jobs per account on the free plan, shared by **all** workflows, so other threads' runs compete. 300 jobs ÷ 20 ≈ 15 waves ≈ 15 h wall clock if the queue is otherwise empty |
| Scheduling | a planner job emits a matrix of ≤ 256 entries per workflow run (GitHub's matrix limit), so two runs by area: text + vision, then speech + image + retrieval; `max-parallel: 18` leaves 2 slots for other CI; run overnight |
| Limits | 6 h per job, 14 GB disk, 16 GB RAM: all ≤4B models fit at 16-bit except a few 4B VLM/image pipelines, which start at 8-bit |
| Output | MEASURED rows to `bench/results/` with machine spec and backend commit; failures kept as rows |

Owners: speed thread (harness, quality passes per modality), data-pipeline thread (model list ≤4B per sub-area from the hub + benchmark sources).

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
| C1 | The atlas covers all 18 v1 sub-areas (taxonomy v0.3.0) with N models / M variants | `snapshots/atlas-2027-01.json` (v0.9) | data pipeline PR #4 | pipeline in review; no snapshot yet |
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

- [ ] v0.9 snapshot built by the pipeline for **all 18 v1 sub-areas (taxonomy v0.3.0)**
- [ ] License tiers for the top families in every area (curated audit merged)
- [ ] MEASURED quantization retention in all 5 areas (table above)
- [ ] MEASURED speed on ≥ 2 GitHub-hosted runner tiers with repeats and CIs, plus the M2 reference machine
- [ ] One real finding beyond the table, with a CI (F3 or F5)
- [ ] Croissant validated with `mlcroissant`; anonymous HF dataset and code mirror live
- [ ] `AUTHOR_REVIEW.md` has no REWRITE/DECIDE/STORY items left; all VERIFY items checked
- [ ] Body ≤ 8 pages in the ICML 2027 style (CI summary)
