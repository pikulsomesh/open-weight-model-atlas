# Changelog

All notable changes to the Open-Weight Model Atlas are recorded here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and the project uses
[Semantic Versioning](https://semver.org/) for releases of the code and data together.

Monthly data refreshes between releases are logged separately in
[`docs/changelog/`](docs/changelog/README.md), one file per refresh.

## [Unreleased]

## [1.0.0] - unreleased

First complete release. Every number below is from the data build on `main` of 2026-12-08
(`site/data/atlas.json`, generated 2026-12-08T02:46:10Z) and the coverage audit of the same
day (`docs/reports/coverage_audit.md`). Each evidence level is counted on its own; the counts
are never summed. The paper uses an earlier frozen snapshot, so its counts differ.

### Coverage

- **24 v1 sub-areas in 8 areas:** text (chat, reasoning, coding, summarization, long
  context), speech (ASR, TTS, speech-to-speech, voice cloning), vision (VQA, visual
  reasoning, OCR and documents, classification and detection, segmentation), image
  generation (text-to-image, editing), video (text-to-video, image-to-video, understanding),
  multimodal generalist, retrieval (embeddings, reranking) and audio (music generation,
  audio understanding). Taxonomy v0.5.0; `text.small_edge` is retired.
- **3,608 edge models** (run on a 4-core CPU with 16 GB RAM; 12,517 records counting
  quantized variants) and **1,068 reference models** that set the open-weight ceiling in
  each sub-area.
- Every v1 sub-area has at least one scored edge model that fits the 16 GB tier.

### Evidence

- PUBLISHED score for 509 edge models (papers, model cards, leaderboards; each record
  names its source).
- MEASURED speed for 1,677 edge models on GitHub-hosted runners, with error bars.
- MEASURED quality for 602 edge models from the atlas's own harnesses: LibriSpeech WER
  (ASR), WER plus UTMOS (TTS), cross-sentence clone WER plus speaker similarity (voice
  cloning), ADE20K and box-prompted COCO mIoU (segmentation), CLIPScore on Parti prompts
  (text-to-image), DINO similarity to MagicBrush targets (editing), CLAP score on MusicCaps
  captions (music), nDCG@10 (embeddings, reranking), and IFEval re-runs plus ARC and HellaSwag accuracy
  (chat).
- MEASURED quantization retention for text models up to 9B (llama.cpp) and simulated 4-bit
  retention for embedders and ASR models.
- Evidence levels: MEASURED, PUBLISHED, PREDICTED (renamed from ESTIMATED; legacy inputs
  are mapped).

### Added

- Data pipeline: Hugging Face catalog ingest, benchmark adapters (including LMArena,
  Open LLM Leaderboard, MTEB, VBench, RULER, LongBench v2, Video-MME, MMAU, VoiceBench,
  OmniBench, BigCodeBench, SWE-bench Verified), model matching with a hand-checked review
  file, classification, speed prediction, normalization against the best open model per
  sub-area, and schema-validated build (schema 0.4.0).
- Compute tiers v0.3.1, from 4 GB single-board computers and 8 GB phones through 16 GB
  laptops and Apple Silicon to datacenter GPUs.
- License audit v0.3.0 of every family with a model that fits 16 GB: tiers A to E with the
  deciding clause quoted, stricter tier plus an asterisk for ambiguous cases. Not legal
  advice.
- Benchmark harnesses: CPU speed (`bench/`), quality (`quality/`), quantization retention
  (`retention/`), IFEval (`ifeval/`), all on GitHub-hosted runners.
- Static site on GitHub Pages: per-sub-area hardware-by-model matrix, plain-language
  license tiers, model-family and hardware filters, shortlist, measured results page,
  "What your device can run" page, and a Try it live demo.
- Hot-swap local router (`router/hotswap/`): one resident planner model, specialists loaded
  on demand within a memory budget, session memory across swaps, and a local API.
- Local kit (`kit/`) for running a device-sized set of atlas models through the router.
- Coverage audit (`make coverage`) with per-sub-area gap queues.
- Monthly refresh workflow that opens a data PR with a changelog entry.
- Resource paper sources and figure generation (`paper/`).

### Known limitations

- 1,931 edge models have no MEASURED speed yet (base checkpoints, no GGUF build,
  architectures the runners do not support, or sub-areas without a runner); see
  `docs/reports/coverage_audit.md`.
- MEASURED quality is absent in some sub-areas (for example VQA, OCR, video and audio
  understanding), where scores are PUBLISHED only.
- Speed is measured on shared GitHub-hosted runners; other hardware tiers use
  PREDICTED speed from a per-family fit.

[Unreleased]: https://github.com/pikulsomesh/open-weight-model-atlas/compare/v1.0.0...HEAD
[1.0.0]: https://github.com/pikulsomesh/open-weight-model-atlas/releases/tag/v1.0.0
