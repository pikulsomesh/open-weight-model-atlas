# 11 · Related work: reading notes, coverage matrix

**Status:** DRAFT v0.1.0 (2026-11-30). Phase 2 of the plan. Companion files:
[`10_related_work.csv`](10_related_work.csv) (every swept paper with a label),
[`../../curated/lit_triage.csv`](../../curated/lit_triage.csv) (the hand triage),
[`../../paper/related_work_draft.md`](../../paper/related_work_draft.md) (the section draft).

## How this list was built

1. **Sweep** (`pipeline/ingest_openalex.py`, run by `.github/workflows/lit-sweep.yml` on a GitHub-hosted runner, 2026-11-30 20:52 UTC, second run). 51 queries in 8 themes (`config/lit_queries.yaml`), each pulled twice from OpenAlex (top 50 by relevance, top 50 by citations, `publication_year >= 2023`); 27 seed papers (`config/seed_papers.yaml`) expanded one hop (top 60 citing works, plus their references); arXiv gap-fill for the last 6 months; Semantic Scholar TLDRs for 981 of the most-cited records (shared public pool, no key). Result: 7,999 raw records, **4,800 unique** after de-duplication (`data/lit/run_meta.json`). All 27 seeds resolved; one resolved to the journal version of the same work (2404.14047 → *An empirical study of LLaMA3 quantization*, Visual Intelligence 2024), see `data/lit/seed_resolution.csv`.
2. **Triage** (`pipeline/triage_lit.py`). 68 papers were triaged by hand after reading at least the abstract (`triage_method = manual`). The other 4,732 carry a **keyword-heuristic** label that is only a reading queue, not a judgement (`triage_method = heuristic`). Hand counts: 32 CORE, 10 METHOD, 26 CONTEXT.
3. **Reading.** `read_depth = FULL` means the paper body or the tool's own page was read; `ABSTRACT` means the OpenAlex/arXiv abstract (and sometimes the landing page) only. Anything below that is not taken from a page we read is marked **UNVERIFIED**.

**Known gaps of the sweep.** (a) Song et al. 2025 (arXiv 2505.15030), a close prior study, was not retrieved by the first run; it was added by hand and as a seed, and the second run picked it up. (b) Tools and leaderboards without a paper (Artificial Analysis, whichllm, llmfit, Intel low-bit leaderboard, Open LLM Leaderboard) are not in OpenAlex; they are covered from their own pages in the "Prior tools" section. (c) Many 2026 hits are unreviewed Zenodo deposits; none is in the top 40.

---

## Prior tools and leaderboards (not papers; read from their own pages)

| Resource | What it is (as read) | Read |
|---|---|---|
| **Artificial Analysis** (artificialanalysis.ai/methodology, …/performance-benchmarking v3.0.0 of 2026-11-03, …/intelligence-benchmarking, Intelligence Index v5.0.2) | Commercial benchmarking of proprietary *and* open-weight models across LLM, speech (STT/TTS/S2S), image, video and music. Intelligence Index = 4 categories × 25 %, nine evals, "primarily text-based, English". Speed is measured on hosted **API endpoints** (Cloud Run, us-central1, every 6 h, 5-day average), explicitly "not intended to represent the maximum possible performance on any particular hardware platform". Quantization is listed as a known limitation (moving toward disclosure; an endpoint accuracy index covers a select set of open models). Reuse terms: not read, **UNVERIFIED**. | FULL |
| **AA Openness Index** (…/methodology/openness-index; launch article 2025-12-01) | Rubric 0–3 on weights access, weights licence, pre/post-training data access and licence, methodology disclosure and licence; raw max 18, scaled to 0–100. No model reached full score at launch; OLMo led at 89. Scores openness, not commercial-use rights, and not hardware. | FULL |
| **whichllm** (github.com/Andyyyy64/whichllm, MIT) | CLI that detects GPU/RAM/bandwidth, computes memory = weights + per-layer KV cache from `config.json` + buffers, estimates bandwidth-bound speed calibrated on 379 llama.cpp GPU runs and 255 LocalScore CPU results, and ranks text LLMs (plus a vision profile) by Artificial Analysis + LiveBench scores normalized and averaged. Index rebuilt daily on GitHub Actions. Per-quant quality loss and licence filtering: not stated on its page. **The closest tool to our compute dimension.** | FULL |
| **llmfit** (PyPI 1.1.21, 2026-11-23; github.com/AlexsJones/llmfit, MIT, Rust) | Hardware detection plus fit/speed/quality/context scoring for LLMs; GGUF/AWQ/GPTQ/EXL2 "dynamic quantization selection"; community `bench --share` results replace estimates. Quality source, per-quant loss, licence: not stated. | FULL (partly summarized) |
| **Intel Low-bit Quantized Open LLM Leaderboard** (Intel article, last modified 2024-07-31; HF Space `Intel/low_bit_open_llm_leaderboard`, apache-2.0) | Compares AutoRound, GPTQ, AWQ, BitsAndBytes and GGUF quantized text LLMs (mainly int4) on 10 lm-eval tasks, ranked by average. No speed, no licence. Whether it is still maintained could not be verified (**UNVERIFIED**). | FULL |
| **Open LLM Leaderboard v1** (HF docs archive page) | 6 lm-eval-harness tasks on 8×H100; archived June 2024, replaced by v2. The v2 normalization page was not read (**UNVERIFIED**); v2's own retirement status is not confirmed here (**UNVERIFIED**). | FULL |
| **open-weight-models** (github.com/xigh/open-weight-models, README read 2026-12-01, "Last updated: October 2026", CC-BY 4.0; flagged by the owner) | Hand-curated list of open-weight models chosen to decide what a local Rust inference engine (herbert-rs) should support. Selection: commercially exploitable licence with no geographic restriction (EU ok), Q4 memory ≤ 128 GB (extended tier ≤ 256 GB), released after April 2024. Tables per category (generalists, code, reasoning, a "Compact / Edge" table of about 15 models, long context, alternative architectures, theorem provers, GUI/search/tool agents, vision/multimodal) list active/total params, an estimated "VRAM Q4" figure, context, licence and **published** key scores copied from model cards. A licence table marks commercial use, EU use, patent grant and OSI status; a "How to choose" table maps memory budgets (< 4 GB edge, 16 GB laptop, 24 GB, 48 GB, 80 GB, 256 GB) to model names. `tools/hf_roots.py` scans followed labs on HF for root models (drops fine-tunes/quants/merges, flags undeclared fine-tunes) into `ROOTS.md` as a candidate pool; entry into the list is manual. **Not covered:** speech, image generation, embeddings/rerankers, classic vision; any measured speed or measured quality; per-quantization quality loss (Q4 size only); a common normalized score or frontier reference; licence tiers beyond commercial yes/no/conditional (non-commercial models are excluded, not graded). **Closest to us on the hardware-by-memory + licence framing for text LLMs; it is a curated reading list, not a dataset or measurement.** | FULL (README) |
| **LMArena / Arena leaderboard policy** (arena.ai/blog/policy, updated 2026-09-01) | Lists "publicly available" models (open weights, public API or public service); deprecates models; releases "a fraction of the data"; pipelines open-sourced as Arena-Rank. No licence tiers stated. | FULL |

---

## Top 40, ranked (read these first)

Format: rank · short cite · venue · link · read depth · atlas dimensions. Then what it does, the numbers that matter, and how the atlas uses or differs from it.

**1 · Open ASR Leaderboard (Srivastav et al., 2025/2026)** · Interspeech 2026 (OpenAlex) · [arXiv 2510.06961](https://arxiv.org/abs/2510.06961) · FULL (v4) · modality, normalization, refresh
86 systems from 26 organizations on 12 datasets; English short-form, multilingual (de/fr/it/es/pt) and English long-form tracks. Metrics are WER after Whisper-style normalization and RTFx on one A100-80GB (batch 64). Conformer encoders with transformer decoders win on WER; CTC/TDT decoders win on RTFx. Closed systems lead the multilingual and long-form tracks.
*Use:* primary `speech.asr` source. *Gap:* one GPU, no quantization, no licence tiers, open and closed mixed. (v4's title drops "Open", presumably for anonymous review.)

**2 · Kurt 2026, "Which Quantization Should I Use?"** · arXiv · [2601.14277](https://arxiv.org/abs/2601.14277) · FULL · quantization, compute
Llama-3.1-8B-Instruct in 13 llama.cpp formats (legacy Q4_0–Q8_0, K-quants Q3_K_S–Q6_K) on one dual-Xeon 8488C host, scored on GSM8K, HellaSwag, IFEval, MMLU and TruthfulQA, plus WikiText-2 perplexity and CPU pp512/tg128. F16 average 69.47; Q5_0 is best at 69.92 with 65 % smaller files; Q3_K_S is worst at 65.49. Perplexity alone does not predict task loss.
*Use:* GGUF retention points for one 8B model. *Gap:* one model, one host, text only, a one-off.

**3 · Song et al. 2025, "A Systematic Evaluation of On-Device LLMs"** · arXiv · [2505.15030](https://arxiv.org/abs/2505.15030) · FULL (v5; partly summarized) · quantization, compute
11 LLMs from 0.5B to 14B (Qwen2.5, Qwen3, Llama 3) at fp16 and 7 GGUF levels (q2_k–q8_0) on a 16 GB i7-1360P laptop and an EPYC testbed, measuring accuracy, throughput, power, peak RSS and energy. The knee is near 3.5 effective bits per weight; small models lose more (Qwen2.5-1.5B GSM8K 52.77 at q4_k vs 60.80 at fp16).
*Use:* retention-vs-bits by size; laptop tier points. *Gap:* text only, static.

**4 · Li et al. 2024, "Evaluating Quantized LLMs"** · ICML 2024 · [2402.18158](https://arxiv.org/abs/2402.18158) · ABSTRACT · quantization
PTQ of weights, activations and KV cache across 11 families from 125M to 180B parameters, on basic NLP, emergent ability, trustworthiness, dialogue and long-context tasks.
*Use:* the canonical broad quantization evaluation to position against. *Gap:* GPU, text, static, no deployment view.

**5 · Mekala et al. 2025, "Does quantization affect long-context tasks?"** · EMNLP 2025 · [doi](https://doi.org/10.18653/v1/2025.emnlp-main.479) · ABSTRACT · quantization
5 methods (FP8, GPTQ-int8, AWQ-int4, GPTQ-int4, BNB-nf4) on 5 models, 9.7K examples. 8-bit averages about a 0.8 % drop; 4-bit drops reach 59 % on long inputs, and are worse outside English. Effects depend on model × method × task.
*Use:* argues retention must be stored per sub-area (text.long_context separately), not as one global factor.

**6 · Lee et al. 2025, "Exploring the Trade-Offs … From Edge to Giant"** · IJCAI 2025 · [doi](https://doi.org/10.24963/ijcai.2025/902) · ABSTRACT (+landing page) · quantization, compute
1B–405B instruct models, 4 methods, 13 datasets. Quantized larger models usually beat smaller FP16 models; small models drop sharply at 4-bit while 70B-scale models are stable; FP8 is the most robust; AWQ beats GPTQ for weight-only.
*Use:* direct support for the per-tier matrix (a quantized big model can beat an unquantized small one on the same hardware).

**7 · Singh et al. 2026, "Saying, Not Knowing"** · arXiv · [2610.04403](https://arxiv.org/abs/2610.04403) · FULL (partly summarized) · quantization
27 published GGUF artifacts from 13 families (0.35B–14B) down to Q2_K. Sub-2B models lose 20–67 % on definitions at Q2; robustness appears from about 3B; Q4_K_M is clean for all models of 1B or more; parameter count predicts robustness (ρ = 0.72) and perplexity does not.
*Use:* size-dependent retention for the ≤4B `text.small_edge` view; caution against perplexity-only retention.

**8 · Javat & Kazakov 2026, "Silicon Showdown"** · arXiv · [2605.00519](https://arxiv.org/abs/2605.00519) · FULL · compute, quantization
Consumer NVIDIA (RTX 5090 down to laptop 3050) against Apple M1–M3 Ultra: throughput, TTFT and tokens per joule, with no quality scores. Shows offload cliffs: Llama-3.3-70B on an RTX 5090 runs at 46.5 tok/s at IQ3_XXS fully on GPU but 2.3 tok/s at Q4_K_M with 25 % CPU offload. The paper has internal inconsistencies (text vs Table 5).
*Use:* PUBLISHED speed points per tier; "feasible" must account for offload.

**9 · Yang et al. 2026, "Inference Energy Efficiency of Open-Weight LLMs"** · arXiv · [2610.14389](https://doi.org/10.48550/arxiv.2610.14389) · ABSTRACT · compute, quantization
86 open-weight checkpoints × 7 benchmarks × 6 platforms, from a consumer GPU to 8-GPU servers. FP8 cuts energy by about a quarter with little score change; changing hardware rescales energy without reordering models.
*Use:* closest "capability × hardware" grid for open models; energy is out of v1 scope but worth a column later.

**10 · Qiu et al. 2026, "GGUF-Metadata Prediction of llama.cpp Throughput"** · arXiv · [2609.14864](https://doi.org/10.48550/arxiv.2609.14864) · ABSTRACT · METHOD for compute
Roofline-shaped predictors fitted on reference models: an active-parameter decode model gets 11.6–36 % MAPE across three hosts (M4 Max ×2, RTX 5080), versus about 50 % when total parameters are charged.
*Use:* `estimate_speed.py` should charge active, not total, parameters for MoE and report error bands per host class.

**11 · Chiang et al. 2024, Chatbot Arena** · ICML 2024 · [2403.04132](https://arxiv.org/abs/2403.04132) · ABSTRACT · normalization, refresh
Crowdsourced pairwise votes (240K+ at writing) ranked with Bradley–Terry-style statistics; crowd votes agree with experts.
*Use:* `text.chat` metric. *Caveat:* see #12.

**12 · Singh et al. 2025, "The Leaderboard Illusion"** · NeurIPS 2025 · [doi](https://doi.org/10.52202/085713-2620) · ABSTRACT · normalization, licence
Undisclosed private testing and selective score disclosure bias Arena (27 private Llama-4 variants); proprietary models are sampled more often, and open-weight models are removed more often.
*Use:* a threat-to-validity we must state whenever an Arena score feeds a normalized score.

**13 · Enevoldsen et al. 2025, MMTEB** · ICLR 2025 · [2502.13595](https://arxiv.org/abs/2502.13595) · ABSTRACT · modality, normalization
500+ tasks in 250+ languages. Correlation-based downsampling keeps rankings "at a fraction of the computational cost". The best public model is multilingual-e5-large-instruct (560M).
*Use:* `embeddings` source.

**14 · Chung et al. 2025, "Maintaining MTEB"** · arXiv · [2506.21182](https://doi.org/10.48550/arxiv.2506.21182) · ABSTRACT · METHOD for refresh
CI that validates dataset integrity and results, plus a process for community contributions.
*Use:* template for the monthly refresh and contribution checks.

**15 · White et al. 2024, Model Openness Framework** · arXiv · [2403.13784](https://arxiv.org/abs/2403.13784) · FULL (v4; partly summarized) · licence
Three classes (Open Model, Open Tooling, Open Science) with acceptable licences per component; argues that weights are data and fit open-data licences. Cites 64.67 % of HF models as unlicensed (secondary figure).
*Use / differs:* MOF grades completeness; our tiers A–E grade what a deployer may legally do.

**16 · Liesenfeld & Dingemanse 2024, "Rethinking open source generative AI"** · FAccT 2024 · [doi](https://doi.org/10.1145/3630106.3659005) · FULL (partly summarized) · licence
14 openness dimensions (open/partial/closed) over 40 text and 6 text-to-image generators. Many "open source" models are open-weight at best; licence-only tests mislead.
*Use:* justifies calling our scope "open-weight", not "open source".

**17 · Stalnaker et al., HF documentation/supply chain/licensing** · TOSEM 2026 · [2502.04484](https://arxiv.org/abs/2502.04484) · FULL (partly summarized) · licence
760,460 HF models; 24 % of 274,104 parent/child pairs carry a different licence from their parent.
*Use:* quantized repackages need their own licence check, not inheritance from the base model.

**18 · Jewitt et al. 2025, "License Drift"** · arXiv · [2509.09873](https://arxiv.org/abs/2509.09873) · FULL · licence
1.63M HF models traced to GitHub; 35.5 % of model→repo transitions drop restrictive clauses. Their rule engine (LicenseRec, about 200 clauses) resolves 86.4 % of conflicts.
*Use:* model for encoding `license_rules.yaml` as explicit clause rules.

**19 · Jewitt et al. 2026, "Permissive-Washing"** · KDD 2026 · [2602.08816](https://arxiv.org/abs/2602.08816) · FULL (partly summarized) · licence
95.8 % of models labelled MIT/Apache/BSD lack the required licence text; 3.2 % are fully compliant.
*Use:* supports quoting the clause instead of trusting the HF licence tag.

**20 · HELM, "Holistic Evaluation of Language Models"** · arXiv [2211.09110](https://arxiv.org/abs/2211.09110) · ABSTRACT · normalization, refresh
A "living benchmark … continuously updated with new scenarios, metrics, and models". OpenAlex merged this record with a 2023 *Annals of the NYAS* entry (first author listed as Bommasani), which looks like a mis-merge; venue and author order **UNVERIFIED**, cite the arXiv version.
*Use:* precedent for a living evaluation resource.

**21 · White et al. 2025, LiveBench** · ICLR 2025 · [2406.19314](https://arxiv.org/abs/2406.19314) · ABSTRACT · normalization, refresh
Frequently updated questions with objective ground truth to limit contamination.

**22 · Duan et al., VLMEvalKit / OpenVLM Leaderboard** · ACM MM 2024 · [2407.11691](https://arxiv.org/abs/2407.11691) · FULL (abstract, v5 2026-07-06) · modality, normalization
450+ model configurations and 330+ benchmarks; "actively maintained".
*Use:* `vision_language` source. *Gap:* no licence, quantization or hardware.

**23 · Patodiya et al. 2026, "Broken on Arrival"** · arXiv · [2609.05881](https://doi.org/10.48550/arxiv.2609.05881) · ABSTRACT · quantization
Of 305 official Ollama GGUF tags for code models, 7 (2.3 %) are non-functional; all are low-bit quantizations of ≤4B models. An importance matrix moves Qwen2.5-Coder-3B from 0 to 76–113/164 HumanEval+ tasks.
*Use:* retention is per artifact, not per format; record the exact file and recipe in each cell.

**24 · Jung et al. 2026, "Who Defines 'Best'?"** · FAccT 2026 · [doi](https://doi.org/10.1145/3805689.3812353) · ABSTRACT · METHOD for normalization
LMArena rankings change across prompt slices; a probe interface lets users weight slices.
*Use:* supports exposing weights and per-metric views on the site instead of one blended number.

**25 · Bafail & Miski 2026, multi-criteria ranking of open ASR** · Scientific Reports · [doi](https://doi.org/10.1038/s41598-026-78831-5) · ABSTRACT (+landing page) · licence, compute, normalization
Ranks 69 **licence-eligible** open ASR configurations from the July 2026 Open ASR Leaderboard by WER, RTFx and size (fuzzy AHP + TOPSIS); the winner changes with the weighting scenario.
*Use / differs:* the only work found that combines a licence filter, speed and quality, but for one modality, one snapshot and with no hardware tiers. Its sensitivity to weights is a warning for our normalization.

**26 · Neuhof et al. 2026, "Rank Intervals for Leaderboards"** · arXiv · [2606.08679](https://doi.org/10.48550/arxiv.2606.08679) · ABSTRACT · METHOD for normalization
Task-level rank confidence intervals and leaderboard-level conformal prediction intervals.
*Use:* candidate uncertainty bands on normalized scores.

**27 · Li et al. 2025, PalmBench** · ICLR 2025 · [2410.05315](https://arxiv.org/abs/2410.05315) · ABSTRACT · quantization, compute
Compressed LLMs (weights and activations) on several mobile platforms: quality, latency, memory, power, harmful output.

**28 · Murthy et al. 2024, MobileAIBench** · arXiv · [2406.10290](https://arxiv.org/abs/2406.10290) · ABSTRACT · quantization, compute, modality
LLMs and LMMs at several quantization levels on real phones, with an iOS app for latency and utilization.

**29 · Zhao et al. 2025, PTQ benchmark** · arXiv · [2502.13178](https://arxiv.org/abs/2502.13178) · ABSTRACT · quantization
Taxonomy of PTQ methods and a unified benchmark across 7B–70B, MoE, Mamba and two VLMs.

**30 · Jin et al. 2024, quantization strategies** · ACL Findings 2024 · [2402.16775](https://arxiv.org/abs/2402.16775) · ABSTRACT · quantization
Evaluates quantized LLMs on knowledge, capacity, alignment and efficiency.

**31 · Huang et al. 2024, LLaMA3 quantization (LLMs to MLLMs)** · Visual Intelligence 2024 · [2404.14047](https://arxiv.org/abs/2404.14047) · ABSTRACT · quantization, modality
LLaMA3 and a LLaVA-style MLLM quantized from 1 to 8 bits.

**32 · Ma et al. 2024, BitNet b1.58** · arXiv · [2402.17764](https://arxiv.org/abs/2402.17764) · ABSTRACT · quantization
Every weight ternary; defines the ternary column.

**33 · BitNet b1.58 2B4T technical report** · arXiv 2025 · [2504.12285](https://arxiv.org/abs/2504.12285) · ABSTRACT · quantization, compute
First open native 1.58-bit model at 2B parameters (4T tokens). A real ternary atlas entry.

**34 · bitnet.cpp** · ACL 2025 · [doi](https://doi.org/10.18653/v1/2025.acl-long.457) · ABSTRACT · METHOD for compute
CPU inference system for ternary LLMs; the "how to run" path for ternary cells.

**35 · Chae et al. 2026, model cards insufficient for open-weight governance** · ICML 2026 (position) · [2608.18086](https://arxiv.org/abs/2608.18086) · ABSTRACT · licence
500 HF model cards; governance needs cards, acceptable-use policies and licences together; standard OSI licences fit open-weight models poorly.

**36 · Contractor et al. 2022, Behavioral Use Licensing** · FAccT 2022 · [2011.03116](https://arxiv.org/abs/2011.03116) · ABSTRACT · licence
Background for RAIL-style use restrictions (our tiers with use clauses).

**37 · Abstreiter et al. 2026, on-device LM inference trade-offs** · ACM TECS 2026 · [doi](https://doi.org/10.1145/3788870) · ABSTRACT · compute, quantization
Memory, speed and energy of generative LMs on CPU and GPU edge boards.

**38 · Lee et al. 2024, VHELM** · NeurIPS 2024 · [doi](https://doi.org/10.52202/079017-4464) · ABSTRACT · modality, normalization
HELM extended to VLMs (first author per OpenAlex metadata).

**39 · Chen et al. 2025, Edge-ASR** · arXiv · [2507.07877](https://arxiv.org/abs/2507.07877) · ABSTRACT · quantization, modality
Low-bit quantization of ASR models for edge devices; quantization evidence outside text. Pair with *Quantizing Whisper* (LREC 2026) and the Whisper quantization analysis (arXiv 2503.09905).

**40 · Reddi et al. 2020, MLPerf Inference** · ISCA 2020 · [1911.02549](https://arxiv.org/abs/1911.02549) · ABSTRACT · METHOD for compute
Rules for comparable inference measurement across very different systems.
*Use:* template for the measured-speed protocol on GitHub-hosted runners.

The remaining 28 hand-triaged papers (one line each) are in `curated/lit_triage.csv`.

---

## Coverage matrix: closest prior work vs the atlas

✓ = covered, ◐ = partial, ✗ = not covered, ? = could not verify from what we read.
Columns: **Modalities** (of the atlas's v1 areas), **Licence** (commercial-use tiers from quoted clauses), **Local compute** (consumer/edge hardware tiers, measured or estimated), **Quant.** (quality retained per quantization level), **Norm. score** (scores relative to a reference, comparable within an area), **Refresh** (maintained on a schedule).

| Work | Modalities | Licence | Local compute | Quant. | Norm. score | Refresh |
|---|---|---|---|---|---|---|
| Artificial Analysis | ✓ text, speech, image, video, music | ◐ open-weight flag; openness index scores licence openness, not use tiers | ✗ hosted APIs only | ◐ "known limitation"; select open models | ◐ composite index, not vs best open | ✓ perf every 6 h |
| whichllm | ◐ text (+vision profile) | ✗ not stated | ✓ memory + bandwidth estimate, calibrated | ◐ picks a quant to fit; loss not stated | ✓ AA + LiveBench normalized | ✓ daily index |
| llmfit | ◐ text | ✗ not stated | ✓ hardware detection, community benches | ◐ format selection; loss not stated | ? quality source not stated | ◐ per release |
| Open ASR Leaderboard | ◐ speech only | ✗ open and closed mixed | ◐ RTFx on one A100 | ✗ | ✗ raw average WER | ✓ continuous, PRs |
| Intel low-bit leaderboard | ◐ text | ✗ | ✗ | ✓ int4 methods | ✗ raw average | ? |
| Open LLM Leaderboard (v1/v2) | ◐ text | ? | ✗ | ? | ? v2 normalization not read | ✗ archived |
| LMArena | ◐ text (others not checked) | ◐ "publicly available" incl. open weights; no tiers | ✗ | ✗ | ◐ BT scores, relative | ✓ continuous |
| MTEB / MMTEB | ◐ embeddings | ✗ | ✗ (eval cost only) | ✗ | ◐ task averages | ✓ CI + community |
| VLMEvalKit / OpenVLM | ◐ VLM | ✗ | ✗ | ✗ | ? | ✓ maintained |
| HELM (+VHELM, AHELM) | ◐ text, VLM, audio-LM | ✗ | ? | ✗ | ? | ✓ living |
| Kurt 2026 (GGUF) | ◐ text, 1 model | ✗ | ◐ 1 CPU host | ✓ 13 GGUF levels | ✗ | ✗ |
| Song et al. 2025 | ◐ text | ✗ | ◐ laptop + testbed | ✓ 7 GGUF levels | ✗ | ✗ |
| Lee et al. 2025 (IJCAI) | ◐ text | ✗ | ✗ | ✓ 4 methods, 1B–405B | ✗ | ✗ |
| Yang et al. 2026 (energy) | ◐ text, open-weight only | ✗ | ✓ 6 platforms | ◐ FP8 | ✗ Pareto analysis | ✗ |
| Bafail & Miski 2026 | ◐ speech | ✓ licence-eligible filter | ◐ RTFx, size | ✗ | ✓ MCDM ranking | ✗ one snapshot |
| MOF / Liesenfeld & Dingemanse / AA Openness | ✓ (as licence frameworks) | ◐ openness, not deployer use rights | ✗ | ✗ | ◐ openness score | ◐ |
| **This atlas (planned)** | ✓ text, speech, image gen, VLM, embeddings, rerankers | ✓ tiers A–E, clause quoted, strict on ambiguity | ✓ tiers from edge to workstation; MEASURED on GitHub runners + a reference Mac, PREDICTED elsewhere | ✓ per level incl. 2-bit and ternary, per sub-area | ✓ vs best open model per sub-area | ✓ monthly, versioned |

**Reading of the matrix.** Every row covers at most three of the six columns fully. Leaderboards cover quality and refresh in one modality; hardware-fit tools cover local compute for text LLMs but not licences or quantization loss; quantization studies are one-off text evaluations on one or two machines; licence work does not touch performance. The one paper that combines a licence filter with speed and quality (Bafail & Miski 2026) is a single-modality snapshot. No row combines licence tiers × local compute × quantization retention across modalities, which is the atlas's claimed contribution.

---

## Routing among models (added 2026-12-05, read at abstract depth from arXiv)

| Key | Work | What it claims (abstract) | Read depth |
|---|---|---|---|
| `ong2024routellm` | Ong et al., RouteLLM: Learning to Route LLMs with Preference Data (arXiv 2406.18665, 2024) | Lightweight routers trained on human preference data choose between a strong and a weak LLM per query; cost falls by over 2x in some cases without lower response quality, and routers transfer when the models change. | abstract |
| `ding2024hybrid` | Ding et al., Hybrid LLM: Cost-Efficient and Quality-Aware Query Routing (ICLR 2024, arXiv 2404.14618) | A router sends each query to a small or a large model from predicted difficulty and a tunable quality target; up to 40% fewer large-model calls without lower quality. | abstract |
| `chen2023frugalgpt` | Chen, Zaharia, Zou, FrugalGPT (arXiv 2305.05176, 2023) | An LLM cascade over API models of different prices reaches top-model accuracy at much lower cost. | abstract |

All three route between general models of different sizes or prices; the atlas case study routes among small task specialists under a memory budget.

**Added 2026-12-06 (paper round 2, reviewer request; bibliographic details checked by web search, contents not read in full):** MELTing point (Laskaridis et al., MobiCom 2024, arXiv 2403.12844), on-device LLM evaluation on phones and boards; MLPerf Mobile (Janapa Reddi et al., MLSys 2022, arXiv 2012.02328); AI Benchmark (Ignatov et al., ICCVW 2019, arXiv 1910.06663); LocalScore (Mozilla Builders, 2025, localscore.ai), crowd-sourced local LLM speed; LLM-Perf Leaderboard (Hugging Face optimum-benchmark). None joins speed with frontier-relative quality or license.
