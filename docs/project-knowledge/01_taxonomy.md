# 01 · Taxonomy of task areas

**Status:** v0.5.2 (published score sources added 2026-12-21 and 12-22; v0.5.0 text-to-video and image-to-video in v1, owner decision 2026-12-06; v0.4.0 edge by hardware, owner decision 2026-12-01; v0.3.0 edge scope 2026-11-30; v0.2.0 signed off 2026-11-30). Frozen: later changes go through the changelog below. Benchmark sources remain UNVERIFIED until Phase 3. Machine-readable twin: [`config/taxonomy.yaml`](../../config/taxonomy.yaml). If the two disagree, the YAML is authoritative and this file must be regenerated.

## Purpose

Every atlas record is placed in exactly one primary **sub-area** (plus optional secondary sub-areas), and is scored only against other open-weight models in the same sub-area. This file fixes the list of sub-areas, what belongs in each, which Hugging Face `pipeline_tag` values feed it, and which 1–2 metrics define quality there.

## Scope

- **Edge atlas (v0.4.0: defined by hardware).** The benchmarked set is every open-weight model in a v1 sub-area that runs on a 4-core CPU with 16 GB RAM (the `cpu_4c_16g` tier, `edge.fit_tiers` in the YAML). Models with `params_total <= 4e9` (`edge.full_ladder_max_params`) keep their full quant ladder, in three size bands: tiny (< 1B), small (1–2B), edge (2–4B). Models from 4B to 10B (`edge.max_params`; about 9B is the practical limit at 4-bit) form a fourth band, mid (4-10B), and keep **only** the quantized variants whose estimated memory at 4k context fits that tier; if none fits, the model becomes a reference ceiling. These records have `role: edge`. Larger models are kept only as **reference ceilings** (`role: reference`): published scores, no quantized variants, no speed, no matrix cells. They still enter the overall reference, so an edge model's score reads as a percentage of the best open-weight model of any size. Each sub-area also has an `edge` reference (best edge model). When a repo publishes no parameter count, it is PREDICTED from the weight files (2 bytes per parameter), which errs toward `reference`.
- **v1** (first release): text, speech, image generation, vision-language models (VQA, visual reasoning, OCR/document), embeddings and rerankers.
- **v1** also covers video (text-to-video, image-to-video, video understanding), audio and multimodal generalists (promoted 2026-12-01 and 2026-12-06). Classic vision moved to v1 on 2026-11-30. No sub-area is left in v1.1.

## Rules

1. **Primary metrics are quality only.** Speed figures that leaderboards publish (e.g. ASR RTFx) go in the record's `speed` block, never in quality.
2. **Instruct vs base vs quantized repackage are different records.** Base checkpoints are not scored in chat-style sub-areas.
3. **One sub-area, one reference.** A model's score in a sub-area is relative to the best open-weight model in that same sub-area (see `05_normalization.md`). Scores are not comparable across sub-areas.
4. **Retired sub-areas** keep their id and row (scope `retired`) so old snapshots resolve, but are not built. `text.small_edge` was retired in v0.3.0: the whole atlas is now size-bounded.
5. **Benchmark gaps are shown, not papered over.** A sub-area with `benchmark_gap: true` is listed on the site with an "unscored" or "proxy" badge.
6. **Sources are UNVERIFIED** in this draft. Each benchmark URL, metric definition and reuse licence is confirmed in `config/sources.yaml` during Phase 3. HF pipeline tag names are checked against `https://huggingface.co/api/tasks` at the same time.

## Sub-areas

25 sub-areas in 8 areas: 24 in v1, 0 in v1.1, 1 retired. `pipeline/validate.py` checks these counts and every row's scope against `config/taxonomy.yaml`. ↑ = higher is better, ↓ = lower is better.

### Text (`text`, scope v1)

| Sub-area | Scope | Definition / inclusion | HF pipeline_tag(s) | Primary metric(s) | Benchmark source(s) | Gap |
|---|---|---|---|---|---|---|
| **Chat and instruction following**<br>`text.chat` | v1 | General-purpose assistant dialogue and instruction following in natural language. *Include:* Instruction-tuned or chat-tuned text-generation models. Base (non-instruct) checkpoints are separate records and are not scored here. | `text-generation` | LMArena text arena score (↑)<br>IFEval accuracy (↑) | [LMArena text leaderboard](https://lmarena.ai/leaderboard)<br>[Open LLM Leaderboard v2 (archived](https://huggingface.co/datasets/open-llm-leaderboard/contents) | no |
| **Reasoning (math and science)**<br>`text.reasoning` | v1 | Multi-step quantitative and scientific problem solving. *Include:* Text-generation models with published results on at least one primary metric. | `text-generation` | GPQA Diamond accuracy (↑)<br>AIME (most recent year available) accuracy (↑) | Model cards / technical reports (PUBLISHED)<br>[Artificial Analysis Data API](https://artificialanalysis.ai/documentation)<br>[Epoch AI benchmarking data](https://epoch.ai/data) | no |
| **Coding**<br>`text.coding` | v1 | Code generation and repository-level software engineering. *Include:* Text-generation models (general or code-specialized) with results on a primary metric. | `text-generation` | LiveCodeBench pass@1 (↑)<br>SWE-bench Verified resolved rate (↑) | [LiveCodeBench leaderboard](https://livecodebench.github.io/leaderboard.html)<br>[SWE-bench leaderboard](https://www.swebench.com/) | no |
| **Summarization**<br>`text.summarization` | v1 | Condensing a source document into a faithful, shorter text. *Include:* Text-generation or text2text-generation/summarization models. | `text-generation`, `summarization`, `text2text-generation` | proxy of `text.chat` | none | **YES** |
| **Long context**<br>`text.long_context` | v1 | Retrieval and reasoning over inputs of 32k tokens or more. *Include:* Text-generation models with an advertised context window of at least 32k tokens and a published long-context result. | `text-generation` | RULER average accuracy at 128k (↑)<br>LongBench v2 accuracy (↑) | [RULER](https://github.com/NVIDIA/RULER)<br>[LongBench v2](https://longbench2.github.io/) | no |
| **Small / edge text models**<br>`text.small_edge` | retired | Retired in v0.3.0 (every text record is now edge; use the `edge` reference). Was: a size-bounded view of text.chat, params_total <= 4e9. | `text-generation` | LMArena text arena score (↑)<br>IFEval accuracy (↑) | same as text.chat | no |

### Speech (`speech`, scope v1)

| Sub-area | Scope | Definition / inclusion | HF pipeline_tag(s) | Primary metric(s) | Benchmark source(s) | Gap |
|---|---|---|---|---|---|---|
| **Automatic speech recognition**<br>`speech.asr` | v1 | Transcribing spoken audio to text. *Include:* Models tagged automatic-speech-recognition, including multitask speech models evaluated on ASR. v1 scores English only. | `automatic-speech-recognition` | Open ASR Leaderboard mean WER (↓)<br>LibriSpeech test-clean WER, MEASURED (↓) | [Open ASR Leaderboard](https://github.com/huggingface/open_asr_leaderboard) | no |
| **Text-to-speech**<br>`speech.tts` | v1 | Generating natural speech from text in a fixed or preset voice. *Include:* Models tagged text-to-speech. | `text-to-speech` | Intelligibility WER, MEASURED (↓)<br>UTMOS predicted MOS, MEASURED (↑) | [TTS Arena (Hugging Face Space; link out](https://huggingface.co/spaces/TTS-AGI/TTS-Arena) | **YES** |
| **Speech-to-speech (spoken dialogue)**<br>`speech.s2s` | v1 | End-to-end models that take speech in and return speech out (spoken assistants, speech translation). *Include:* Models whose model card documents speech input and speech output in one model. | `audio-to-audio`, `any-to-any` | none | none | **YES** |
| **Voice cloning (zero-shot TTS)**<br>`speech.voice_cloning` | v1 | Speaking arbitrary text in the voice of a short reference recording. *Include:* TTS models that document zero-shot speaker adaptation from reference audio. | `text-to-speech` | Speaker similarity (cosine of speaker embeddings) (↑)<br>Intelligibility WER of cloned speech (↓) | [Seed-TTS-eval protocol (published numbers in papers)](https://github.com/BytedanceSpeech/seed-tts-eval) | **YES** |

### Vision understanding (`vision`, scope v1)

| Sub-area | Scope | Definition / inclusion | HF pipeline_tag(s) | Primary metric(s) | Benchmark source(s) | Gap |
|---|---|---|---|---|---|---|
| **Vision-language models (general VQA)**<br>`vision.vqa` | v1 | Answering open or multiple-choice questions about images. *Include:* Models taking image + text input and producing text. | `image-text-to-text`, `visual-question-answering` | MMMU (val) accuracy (↑)<br>OpenVLM Leaderboard average (↑) | [MMMU](https://mmmu-benchmark.github.io/)<br>[OpenCompass OpenVLM Leaderboard](https://huggingface.co/spaces/opencompass/open_vlm_leaderboard) | no |
| **Visual reasoning**<br>`vision.reasoning` | v1 | Mathematical and diagrammatic reasoning over images. *Include:* Same models as vision.vqa with a published result. | `image-text-to-text` | MathVista (testmini) accuracy (↑) | [MathVista](https://mathvista.github.io/) | no |
| **OCR and document understanding**<br>`vision.ocr_document` | v1 | Reading text in images and answering questions about documents, charts and forms. *Include:* VLMs and dedicated OCR/document models with a published result. | `image-text-to-text`, `image-to-text`, `document-question-answering` | OCRBench score (↑)<br>OmniDocBench overall (↑) | [OCRBench](https://github.com/Yuliang-Liu/MultimodalOCR)<br>[OmniDocBench](https://github.com/opendatalab/OmniDocBench) | no |
| **Image classification and object detection**<br>`vision.classification_detection` | v1 | Assigning labels to images or localizing objects with boxes. *Include:* Models tagged image-classification, object-detection or zero-shot-object-detection. | `image-classification`, `object-detection`, `zero-shot-object-detection` | ImageNet-1k top-1 accuracy (↑)<br>COCO box mAP (↑) | [timm results](https://github.com/huggingface/pytorch-image-models/tree/main/results)<br>[Roboflow leaderboard](https://leaderboard.roboflow.com/) | no |
| **Segmentation**<br>`vision.segmentation` | v1 | Pixel-level masks (semantic, instance, promptable). *Include:* Models tagged image-segmentation or mask-generation. | `image-segmentation`, `mask-generation` | ADE20K mIoU (↑)<br>Box-prompted COCO mask mIoU, MEASURED (↑) | Model cards / papers (PUBLISHED) | **YES** |

### Image generation (`image_generation`, scope v1)

| Sub-area | Scope | Definition / inclusion | HF pipeline_tag(s) | Primary metric(s) | Benchmark source(s) | Gap |
|---|---|---|---|---|---|---|
| **Text-to-image**<br>`imagegen.t2i` | v1 | Generating an image from a text prompt. *Include:* Models tagged text-to-image. | `text-to-image` | Text-to-image arena score (↑)<br>CLIPScore on PartiPrompts, MEASURED (↑) | [Artificial Analysis text-to-image arena (link out)](https://artificialanalysis.ai/text-to-image)<br>[LMArena text-to-image](https://lmarena.ai/leaderboard)<br>[GenEval](https://github.com/djghosh13/geneval) | no |
| **Image editing**<br>`imagegen.editing` | v1 | Modifying an input image according to a text instruction. *Include:* Models tagged image-to-image that document instruction-based editing. | `image-to-image` | Image-edit arena score (↑) | [LMArena image edit (link out)](https://lmarena.ai/leaderboard) | **YES** |

### Video (`video`, scope v1)

| Sub-area | Scope | Definition / inclusion | HF pipeline_tag(s) | Primary metric(s) | Benchmark source(s) | Gap |
|---|---|---|---|---|---|---|
| **Text-to-video**<br>`video.t2v` | v1 | Generating a video clip from a text prompt. *Include:* Models tagged text-to-video. | `text-to-video` | VBench total score (↑) | [VBench leaderboard](https://huggingface.co/spaces/Vchitect/VBench_Leaderboard) ([VBench](https://github.com/Vchitect/VBench)) | no |
| **Image-to-video**<br>`video.i2v` | v1 | Animating an input image into a video clip. *Include:* Models tagged image-to-video. | `image-to-video` | VBench-I2V total score (↑) | [VBench leaderboard, I2V tab](https://huggingface.co/spaces/Vchitect/VBench_Leaderboard) ([VBench](https://github.com/Vchitect/VBench)) | no |
| **Video understanding**<br>`video.understanding` | v1 | Answering questions about video content. *Include:* Models taking video (+ text) input and producing text. | `video-text-to-text` | Video-MME accuracy (without subtitles) (↑) | [Video-MME](https://video-mme.github.io/) | no |

### Multimodal generalists (`multimodal`, scope v1)

| Sub-area | Scope | Definition / inclusion | HF pipeline_tag(s) | Primary metric(s) | Benchmark source(s) | Gap |
|---|---|---|---|---|---|---|
| **Any-to-any generalists**<br>`multimodal.generalist` | v1 | Single models covering several input and output modalities. *Include:* Models tagged any-to-any, or whose card documents at least two non-text output or input modalities. | `any-to-any` | none | none | **YES** |

### Retrieval (`retrieval`, scope v1)

| Sub-area | Scope | Definition / inclusion | HF pipeline_tag(s) | Primary metric(s) | Benchmark source(s) | Gap |
|---|---|---|---|---|---|---|
| **Text embeddings**<br>`retrieval.embeddings` | v1 | Encoding text into vectors for search, clustering and similarity. *Include:* Models tagged feature-extraction or sentence-similarity that produce sentence-level embeddings. | `feature-extraction`, `sentence-similarity` | MTEB mean task score (fixed benchmark version) (↑) | [MTEB results repository](https://github.com/embeddings-benchmark/results) | no |
| **Rerankers**<br>`retrieval.reranking` | v1 | Scoring query-document pairs to reorder retrieval candidates. *Include:* Cross-encoder or LLM-based rerankers with a published reranking result. | `text-ranking`, `text-classification` | nDCG@10 on a fixed reranking suite, measured (↑)<br>mean nDCG@10 over 8 BEIR sets, published (↑) | [MTEB reranking tasks](https://github.com/embeddings-benchmark/results) | no |

### Audio (non-speech) (`audio`, scope v1)

| Sub-area | Scope | Definition / inclusion | HF pipeline_tag(s) | Primary metric(s) | Benchmark source(s) | Gap |
|---|---|---|---|---|---|---|
| **Music generation**<br>`audio.music_gen` | v1 | Generating music or general audio from text. *Include:* Models tagged text-to-audio that generate music. | `text-to-audio` | Frechet Audio Distance on a fixed set (↓) | none | **YES** |
| **Audio understanding**<br>`audio.understanding` | v1 | Answering questions about or classifying non-speech and mixed audio. *Include:* Models tagged audio-text-to-text or audio-classification. | `audio-text-to-text`, `audio-classification` | MMAU accuracy (↑) | [MMAU](https://sakshi113.github.io/mmau_homepage/) | no |


## Sub-areas flagged as benchmark gaps

| Sub-area | Problem | Proposal for v1 |
|---|---|---|
| `text.summarization` | No maintained, contamination-limited open leaderboard for LLM summarization identified (UNVERIFIED). | **Decided:** in v1 as a filter inheriting the `text.chat` score with a "proxy" badge. |
| `speech.tts` | Arena coverage of open models is thin; reuse terms unknown. | Arena score where present; consider our own MEASURED intelligibility-WER + MOS-predictor run. |
| `speech.s2s` | No credible maintained benchmark identified. | List models, unscored. |
| `speech.voice_cloning` | Only self-reported numbers under differing protocols. | Show PUBLISHED numbers with protocol noted; no normalized score unless protocols match. |
| `imagegen.editing` | Few open models on arenas; objective benchmarks are young. | Arena score where present; revisit in Phase 3. |
| `vision.segmentation` (v1) | Promptable segmenters not comparable on ADE20K. | Revisit in a later release. |
| `multimodal.generalist` (v1) | No single benchmark. | No own score; scored in each component sub-area. |
| `audio.music_gen` (v1) | No maintained leaderboard; FAD self-reported with different embeddings. | Listed with memory fit and speed; quality is a gap until a measured protocol exists. |

## Decisions (owner sign-off, 2026-11-30)

1. **Edge threshold:** since v0.4.0 a hardware bound, not a parameter cut: a model is edge if it runs on the 4-core / 16 GB CPU tier. Up to 4B every variant is kept; from 4B to 10B only the variants that fit. The `apple_16g` tier (reference machine: an M2 Mac mini, 16 GB) shows the same fit on Apple silicon.
2. **Rerankers:** in v1.
3. **Summarization:** in v1 as a proxy of `text.chat` with a visible badge.
4. **Chat metrics:** arena score + IFEval.
5. **Classic vision** (classification, detection, segmentation): v1 (changed from v1.1 on 2026-11-30, see changelog).
6. **ASR:** English-only in v1 (single source: Open ASR Leaderboard).

## Changelog

- 2026-11-30 · v0.1.0 · First draft.
- 2026-11-30 · v0.2.0 · Owner sign-off: small/edge ≤4B, rerankers v1, summarization proxy (`proxy_of` added to YAML), classic vision v1.1.
- 2026-11-30 · v0.2.1 · Owner decision: the ICML snapshot covers all modalities, so classic vision (`vision.classification_detection`, `vision.segmentation`) moves to v1. ImageNet top-1 is normalized from timm's uniform results file.
- 2026-11-30 · v0.3.0 · Owner decision: edge atlas. Benchmarked set = models ≤ 4B params (`edge` block: max_params, size bands lt1b / 1-2b / 2-4b); larger models become reference ceilings (published scores only). `text.small_edge` retired (scope `retired`). New `edge` reference frontier. Fixed the stale header count (was "15 in v1, 10 in v1.1" in 9 areas; correct: 18 v1, 6 v1.1, 1 retired, 8 areas) and added a validate check so doc and YAML cannot drift.
- 2026-11-30 · v0.3.0 (cont.) · Measured metrics for sub-areas no public leaderboard covers at edge size (protocols in the quality-eval workflow; canonical settings frozen after the first run): `librispeech_clean_wer` (ASR, with `open_asr_wer`), `tts_intel_wer` + `tts_utmos` (TTS; replaces `tts_arena`), `coco_box_miou` (segmentation, with `ade20k_miou`), `clipscore_parti` (t2i; replaces `geneval`). References built only from measured edge models are flagged `reference_scope: measured_edge`.
- 2026-12-01 · v0.4.0 · Owner decision: edge is defined by hardware (everything that runs on a 4-core / 16 GB CPU, up to about 9B at 4-bit). `edge.max_params` 1e10, `edge.full_ladder_max_params` 4e9, `edge.fit_tiers` [cpu_4c_16g]; new size band `4-10b` whose models keep only the variants that fit (none fitting → reference ceiling). Promoted to v1: `video.understanding`, `multimodal.generalist`, `audio.music_gen`, `audio.understanding` (areas video, multimodal and audio now mixed v1/v1.1). Counts: 22 v1, 2 v1.1, 1 retired. Coverage is reported separately per evidence level (cataloged / PUBLISHED score / MEASURED speed / MEASURED quality).
- 2026-12-06 · v0.4.1 · Owner goal: every v1 sub-area has at least one scored edge model. Sources added for the metrics already defined: RULER README table (`ruler_128k`) and the LongBench v2 leaderboard (`longbench_v2`) for `text.long_context`, the Video-MME leaderboard (`videomme`), and the MMAU v1.5 leaderboard (`mmau`, test-split average). `text.coding` swaps LiveCodeBench for `bigcodebench_complete` (BigCodeBench, Complete split, greedy pass@1; weights 0.5 / 0.5 with SWE-bench Verified; at most 2 primary metrics), because the public LiveCodeBench file and SWE-bench Verified list no edge-sized model. A canonical PUBLISHED or MEASURED score on another v1 sub-area's primary metric now makes any model (not only text models) a member of that sub-area; quantized variants follow their original.
- 2026-12-06 · v0.4.1 (cont.) · MEASURED metrics for sub-areas with no edge-sized leaderboard entries: `speech.voice_cloning` keeps `speaker_sim` and `clone_wer` (now measured, cross-sentence LibriSpeech protocol); `audio.music_gen` adds `clap_musiccaps` (weight 0.5 beside `fad`); `imagegen.editing` adds `magicbrush_dino` (weight 0.5 beside `edit_arena`). Protocols in 08_quality_protocol.md §3.6-3.8.
- 2026-12-06 · v0.4.1 (cont.) · Owner decision: `speech.s2s` is scored by the VoiceBench overall score (`voicebench`, PUBLISHED leaderboard); codecs, vocoders and enhancers under audio-to-audio stay listed, unscored.
- 2026-12-06 · v0.4.1 (cont.) · Owner decision: `multimodal.generalist` is scored by OmniBench accuracy with image + audio input (`omnibench`, PUBLISHED leaderboard).
- 2026-12-06 · v0.5.0 · Owner decision: the first public release is complete, with no v1.1 items. Promoted to v1: `video.t2v`, `video.i2v` (VBench and VBench-I2V totals from the VBench leaderboard). `text.small_edge` stays retired. Counts: 24 v1, 0 v1.1, 1 retired.
- 2026-12-21 · v0.5.1 · Published sources for two thin tasks. `vision.ocr_document`: `omnidocbench` (OmniDocBench overall, PUBLISHED, Apache-2.0 repository) replaces `docvqa_anls` as the second metric; DocVQA had only self-reported card values and never scored a model, so no existing score changes through it. `vision.classification_detection`: `coco_box_map` gets its first comparable source, the Roboflow leaderboard (COCO val2017, one harness, MIT); self-reported COCO values stay raw.
- 2026-12-22 · v0.5.2 · `beir8_ndcg10` (one published reranker comparison, including models above the 16 GB limit) is shown as context and not scored: only two models have both it and `rerank_ndcg10`, and in a trial build models with both ranked below similar models that had only one. `open_asr_wer` now has a source: the public table of the Open ASR Leaderboard.
