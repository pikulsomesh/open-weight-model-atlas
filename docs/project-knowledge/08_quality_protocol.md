# 08 · Measured quality protocol

**Status:** DRAFT v0.1.0 (2026-11-30). Code: [`quality/`](../../quality), workflow: [`.github/workflows/quality-eval.yml`](../../.github/workflows/quality-eval.yml), model list: [`quality/models.yaml`](../../quality/models.yaml).

## 1. Why the atlas measures quality itself

Public leaderboards give normalized scores for text, embeddings, VLMs and ImageNet classification. For five v1 sub-areas they do not cover small open models in a form we can use:

| Sub-area | What is missing |
|---|---|
| `speech.asr` | The Open ASR Leaderboard's per-model results dataset is not public; few sub-1B models are listed. |
| `speech.tts` | TTS Arena has no export and covers few open models. |
| `retrieval.reranking` | MTEB reranking results exist for some models, but most small rerankers are absent or self-reported. |
| `vision.segmentation` | No maintained leaderboard spans semantic and promptable segmenters. |
| `imagegen.t2i` | Arena scores exist only for large models; GenEval numbers are self-reported. |

So we run small, standard, reproducible evaluations on GitHub-hosted runners (4 vCPU, 16 GB, x64; see [06_speed_protocol.md](06_speed_protocol.md) §1). Every result is **MEASURED** evidence, carries its sample size and a 95% bootstrap confidence interval, and links to the Actions run that produced it.

## 2. Common rules

- **Models.** The `bench/catalog.json` list (top edge models ≤4B by Hugging Face downloads per sub-area). Models a protocol cannot score are listed under `excluded` in `quality/models.yaml` with the reason, so gaps stay visible.
- **One job per model.** All variants of a model run sequentially in its job. At most 8 jobs run at once, leaving room for the speed sweep within the account's 20 concurrent jobs.
- **Fixed inputs.** A `prepare` job builds each evaluation subset once per run from the dataset's official download location, seeded and order-independent (sorted ids, then `random.Random(seed).sample`). Every eval job reads the same files; their SHA-256 hashes are in the subset's `manifest.json`.
- **Precision.** Original weights are evaluated in fp32 on CPU (bf16/fp16 checkpoints are upcast). Where the catalog has a `<model_id>::torch-int8-dynamic` record, the same job also scores PyTorch dynamic INT8 (`nn.Linear` layers), and the row names that record in `extra.record_id`. This gives MEASURED quantization retention outside text.
- **Uncertainty.** 95% percentile bootstrap over items (utterances, sentences, queries, images, instances or prompts), 1,000 resamples, seed 0. Corpus-level statistics (WER, mIoU) are recomputed on each resample, not averaged per item.
- **Failures.** A model that fails to load or run produces no row; the error is kept in the job JSON and in the run summary. A single failed TTS sentence counts as all deletions (WER) and MOS 1.0, so failures cannot improve a score.
- **Anchors.** Non-model reference points (the BM25 first stage for reranking, the human recordings for TTS) are written to `data/measured/quality/anchors/` and are never atlas rows.
- **Smoke runs.** A run with `limit>0` scores only the first N items. Its settings string carries `;limit=N`, and its rows are never committed.

## 3. Protocols

The settings string of a row is its canonical string (below) plus `;<precision>` and, for text-to-image, the sampler settings. The pipeline normalizes a row only when its settings start with the canonical string ([05_normalization.md](05_normalization.md)).

### 3.1 ASR: `librispeech_clean_wer` (lower is better)

- **Data:** LibriSpeech test-clean ([OpenSLR 12](https://www.openslr.org/12), CC BY 4.0), 500 utterances sampled with seed 0 from 2,620.
- **Decoding:** greedy (beam 1), English, no language model, no VAD, 30 s chunking for the few longer utterances. Whisper via `transformers` (multilingual checkpoints get `language=en, task=transcribe`); CTranslate2 conversions via `faster-whisper` (`float32`); wav2vec2 CTC via `transformers`; Qwen3-ASR via its `qwen-asr` package.
- **Metric:** corpus WER = Σ edits / Σ reference words after the Whisper English text normalizer on both sides (the Open ASR Leaderboard convention).
- **Canonical:** `librispeech_test_clean;n=500;seed=0;greedy;whisper_en_norm`
- **Not scored:** monolingual non-English wav2vec2 checkpoints, a diarization pipeline, a forced aligner and a phoneme recognizer (planned for v1.1: FLEURS WER per language).

### 3.2 TTS: `tts_intel_wer` (lower is better) and `tts_utmos` (higher is better)

- **Sentences:** 100 LibriSpeech test-clean transcripts of 6–20 words (seed 1). Their original recordings are the **human anchor**, scored by the same judges.
- **Input text:** each transcript in ordinary sentence case with a final period (`a great saint saint francis xavier` becomes `A great saint saint francis xavier.`). LibriSpeech stores transcripts in upper case without punctuation, and character-level models (F5-TTS, E2-TTS, Parler-TTS, Bark, Dia) read that as shouting or letter strings: in the 2026-12-04 smoke run F5-TTS and Parler-TTS-large scored 99–100% WER on the upper-case text. Rows from this protocol carry `;input=sentence_case` in `settings`; the first TTS run (2026-12-02) fed upper case and is superseded.
- **Long-running models:** a model too slow for one 6-hour job (`item_shards: n` in `models.yaml`) is split into n jobs that each synthesize every n-th sentence. `quality/merge.py` joins a complete set of shards in the original sentence order, so value and bootstrap CI are identical to a single job; an incomplete set writes no row.
- **Voice:** each model's default English voice, named in `models.yaml`. Zero-shot cloning models get one fixed 6–12 s LibriSpeech reference clip from a speaker outside the sentence set, with its transcript.
- **Intelligibility:** corpus WER of a fixed ASR judge, `openai/whisper-large-v3-turbo` (fp32, greedy, English), on the 16 kHz synthesis, against the input text, with the Whisper English normalizer.
- **Naturalness proxy:** mean predicted MOS from UTMOS22-strong ([SpeechMOS](https://github.com/tarepan/SpeechMOS) v1.2.0) at 16 kHz.
- **Canonical:** `librispeech_tc_sentences;n=100;seed=1;judge=whisper-large-v3-turbo;greedy;whisper_en_norm` and `librispeech_tc_sentences;n=100;seed=1;utmos22_strong;16k`
- **Caveat:** a predicted MOS is not a listening test. UTMOS was trained on English read speech and may misjudge expressive or non-English-accented voices. We report it as a proxy and pair it with intelligibility.

### 3.3 Reranking: `rerank_ndcg10` (higher is better)

- **Data:** BEIR SciFact (300 test queries) and NFCorpus (323 test queries) from the [BEIR distribution](https://github.com/beir-cellar/beir). SciFact is CC BY-NC 2.0 and NFCorpus is for research use; both are used for evaluation only and never redistributed.
- **Candidates:** BM25 top-30 per query from `bm25s` (Lucene-style k1 = 1.5, b = 0.75, English stemmer and stop words), computed once in the prepare job. Every reranker reorders the same 30 documents.
- **Scoring:** "title text" documents, truncated at 512 tokens by each model's tokenizer. Cross-encoders via `sentence-transformers`; Qwen3-Reranker with the yes/no prompt from its model card; listwise and LLM-based rerankers through their published packages.
- **Metric:** nDCG@10 in the `trec_eval` convention (linear gain, log2 discount, ideal ranking from all relevance judgments, so BM25 recall caps the score). Suite value = unweighted mean of the two datasets. The bootstrap resamples queries within each dataset.
- **Anchor:** BM25 order without reranking.
- **Canonical:** `beir_scifact+nfcorpus;bm25s_top30;ndcg@10;maxlen512`

### 3.4 Segmentation: `ade20k_miou` and `coco_box_miou` (higher is better)

Semantic and promptable segmenters do different jobs, so each gets the benchmark it was built for. Taxonomy weights are 0.5 each, and coverage 0.5 is enough for a score, so a model with one of the two is still scored.

- **`ade20k_miou`**, for models trained on ADE20K-150: 500 validation images (seed 0) of [ADEChallengeData2016](http://sceneparsing.csail.mit.edu/), single scale, the model processor's default resize, logits resized to the original size. mIoU over the 150 classes, with label 0 ("other") ignored and intersections and unions summed over images. Canonical: `ade20k_val;n=500;seed=0;single_scale;processor_default`. This is lower than the multi-scale, sliding-window numbers in papers. It is comparable across the models measured here, but not with paper numbers.
- **`coco_box_miou`**, for promptable models (SAM, SAM-HQ, SlimSAM, SAM 2 and 2.1): 500 non-crowd COCO val2017 instances of at least 32×32 px (seed 0; annotations CC BY 4.0). The ground-truth box is the prompt, the output is a single mask, and the metric is mean mask IoU against the ground-truth polygon mask. Canonical: `coco_val2017_instances;n=500;seed=0;gt_box_prompt;single_mask`.
- **Not scored in v1:** SAM 3 (gated repository), background-removal and salient-object models (they need a matting benchmark), clothes and face parsers, COCO instance and Mapillary panoptic heads, and text-prompted CLIPSeg.

### 3.5 Text-to-image: `clipscore_parti` (higher is better)

- **Prompts:** 32 PartiPrompts ([P2](https://github.com/google-research/parti), Apache-2.0) of at least 5 words, stratified over the 12 categories by round robin (seed 0). Each prompt has a fixed generator seed.
- **Generation:** `diffusers` `AutoPipelineForText2Image`, fp32 CPU, the model's native resolution capped at 768 px (512 px for SD 1.x; SDXL-class models run at 768 px, below their 1024 px native size, because 1024 px at fp32 on 4 vCPU takes about 15 minutes per image and would not fit the 6-hour job limit), DPM-Solver++ multistep, 15 steps, guidance 7.5. Distilled few-step models use their model-card settings (sdxl-turbo: 4 steps, guidance 0, 512 px), which are recorded in the settings string. The safety checker stays as shipped, and flagged images are counted in `extra`.
- **Metric:** CLIPScore = 100 × max(cos(image, text), 0) with `openai/clip-vit-large-patch14` (the torchmetrics convention), mean over prompts.
- **Canonical:** `partiprompts;n=32;seed=0;clipscore_vitl14`
- **Caveat:** CLIPScore measures prompt alignment, not aesthetics, and saturates for strong models. With n = 32 the confidence intervals are wide; read differences smaller than the interval as ties.

### 3.6 Voice cloning: `clone_wer` (lower is better) and `speaker_sim` (higher is better)

- **Items:** 40 LibriSpeech test-clean sentences of 6-20 words (seeded order, seed 2), each paired with a 3-8 s prompt: the first (sorted) other utterance of the same speaker. This is the cross-sentence setup of the VALL-E and F5-TTS LibriSpeech test-clean evaluations, at a smaller n.
- **Synthesis:** each zero-shot cloning model speaks the sentence (sentence case) given the prompt audio and its transcript, with the handler settings of §3.2.
- **Metrics:** `clone_wer` = corpus WER of the §3.2 ASR judge on the cloned speech. `speaker_sim` = mean cosine similarity between x-vectors (`microsoft/wavlm-base-plus-sv`) of the cloned speech and of the prompt, both at 16 kHz; a failed synthesis scores 0. The human anchor scores the speaker's real recording of each sentence against the same prompt.
- **Canonical:** `librispeech_tc_cross_sentence;n=40;seed=2;judge=whisper-large-v3-turbo;greedy;whisper_en_norm` and `librispeech_tc_cross_sentence;n=40;seed=2;wavlm-base-plus-sv;cosine_to_prompt;16k`
- **Caveat:** published cloning papers use WavLM-large SV embeddings, so absolute SIM values are not comparable with theirs; the reference is the best measured edge model.

### 3.7 Text-to-music: `clap_musiccaps` (higher is better)

- **Prompts:** 32 MusicCaps captions (CC BY-SA 4.0, AudioSet eval split, 8-60 words, seed 0), one 10 s clip each with a fixed seed.
- **Generation:** MusicGen via `transformers` (sampling, top-k 250, guidance 3.0); Stable Audio Open via `diffusers` with the model card's steps and guidance (recorded in settings). CPU fp32.
- **Metric:** CLAP score = 100 × max(cos(audio, text), 0) with `laion/clap-htsat-unfused` at 48 kHz, mean over captions; a failed clip scores 0.
- **Sanity check:** each job logs a caption-retrieval check over its clips (mean matching cosine, mean non-matching cosine, R@1) in `extra.clap_check`; a row is withheld unless matching beats non-matching by at least 0.01 and R@1 beats chance. The first scorer, `laion/larger_clap_music`, failed this check under both transformers 4.57 and 5 (runs 47730903715 and 47776979114): its audio embeddings collapse (mean audio-audio cosine 0.99, text-text 0.9998), so every caption scored about 0.006. A 4-clip diagnostic (run 47805733577) gave R@1 1.0 for `laion/clap-htsat-unfused` (matching 0.45 vs 0.13) and 0.75 for `laion/larger_clap_general`, so the score uses `clap-htsat-unfused`. Those runs were discarded.
- **Canonical:** `musiccaps_eval_captions;n=32;seed=0;10s;clap_htsat_unfused`
- **Withheld (2026-12-07):** `musicgen-melody` failed the check (matching 0.187 vs non-matching 0.199, R@1 0.03). `stable-audio-open-small` has no diffusers weights and is not run. `stable-audio-open-1.0` needs about 24 min per clip at 100 steps on CPU and hit the 5 h job limit after 12 clips (run 47820914136); it is not scored in v1.
- **Caveat:** CLAP measures caption match, not audio quality. FAD needs a reference audio set (MusicCaps audio lives on YouTube), so FAD stays a PUBLISHED-only metric.

### 3.8 Image editing: `magicbrush_dino` (higher is better)

- **Items:** 32 first-turn edits from the MagicBrush dev split (CC BY 4.0, seed 0): source photo, instruction, human-made target.
- **Generation:** 512 px, fixed seed per item. InstructPix2Pix: Euler-ancestral, 20 steps, guidance 7.5, image guidance 1.5. Other editors: the model card's steps and guidance, recorded in settings.
- **Metric:** cosine similarity of DINO ViT-S/16 CLS embeddings of the edited image and the target (the MagicBrush "DINO" metric), mean over items; a failed edit scores 0. The "copy the source" baseline is reported as an anchor. MagicBrush edits are local, so the unedited source is already close to the target: in the full run (47756859666) copy-source scored 0.910, above FLUX.2 klein 4B (0.877, run 47817765330) and InstructPix2Pix (0.761). DINO-to-target therefore rewards preserving the source as much as making the edit; it ranks editors but does not show on its own that an edit was made, and the paper must say so next to any editing score.
- **Canonical:** `magicbrush_dev_turn1;n=32;seed=0;512px;dino_vits16_to_target`

### 3.9 Larger models as quantized files

On most metrics above, only models of up to about 9B had scores, so "best measured" could not say how far small models are from larger ones. Larger models now run under the same items, prompts and metric code as quantized files (`quality/gguf.py`):

- **Rerankers** (`gguf_qwen_reranker`): llama-server `/rerank`. The file's built-in prompt must equal the PyTorch handler's prompt, or the file is refused. Documents are cut so the whole prompt stays within 512 tokens. The 0.6B model runs through the same path as a check against PyTorch.
- **Speech recognition** (`gguf_audio`): llama-server with the audio projector, greedy, one fixed instruction per model.
- **Text-to-image and editing** (`sdcpp`): stable-diffusion.cpp at the model card's steps and guidance. An added few-step adapter is named in the precision tag (`+lightning4`).

The score belongs to the file that ran. Rows carry `extra.weights_quant`, the repository, file name, revision and size of every weight file, and a `gguf-<quant>` precision tag. `pipeline/normalize.py` keeps such a value as a raw score but never uses it as the original weights' normalized score or as a reference. A low-bit file is likely to score below its original, so it does not show the larger model's full quality.

Models too slow for one job use `item_shards: n` in `quality/models.yaml`. `quality/merge.py` joins a complete set of shards into the value and interval one job would give, and writes nothing for an incomplete set.

## 4. Output format

`quality/merge.py` writes the pipeline's long benchmark format (`pipeline/ingest_benchmarks.py` `COLS`) to `data/measured/quality/<task>_<date>_run<id>.csv`, where data-build ingests it as the `atlas_measured` source:

| Column | Value |
|---|---|
| `source` | `atlas_measured` |
| `source_model`, `match_hint` | original Hugging Face repo id (as in `bench/catalog.json`) |
| `metric`, `value`, `unit`, `higher_is_better` | as in §3 (WER as a fraction) |
| `settings` | canonical string + `;fp32` or `;int8dyn` (+ sampler settings for T2I) |
| `as_of`, `url`, `evidence_level` | run date, Actions run URL, `MEASURED` |
| `extra` | JSON: `n`, `ci95`, `record_id`, `precision`, `machine_id`, `measured_by`, handler, timings |

Per-item scores (for paired tests, for example INT8 against fp32 on the same utterances) go to `data/measured/quality/items/*.jsonl.gz`.

## 5. Normalization caveat

These metrics are measured only on edge models. The best measured edge model therefore sets the reference, and the score means "% of the best measured edge model", not "% of open SOTA". The pipeline marks such references `reference_scope: measured_edge`, and the site and paper must say so wherever these scores appear.

## 6. Running it

```bash
# all tasks, all models (manual dispatch on main, or a push to a claude/** branch with):
git commit -m "... [quality]"
# a subset, smoke-sized:
git commit -m "... [quality tasks=asr,rerank models=whisper-tiny,bge-reranker-base limit=8]"
# locally (any OS with Python 3.12):
python -m quality.prepare asr --out qdata
TASK=asr MODEL_ID=openai/whisper-tiny HANDLER=hf_whisper bash quality/run_job.sh
```

## Changelog

- 0.1.0 (2026-11-30): first draft. Five sub-areas, seven metrics, INT8-dynamic variants.
- 0.1.1 (2026-12-01): scope to 9B (fits 4 vCPU / 16 GB); catalog auto-expansion; several models per job for cheap tasks; T2I 15 steps and a 768 px cap after the smoke run measured ~4 min per 512 px image.
- 2026-12-06: §3.6 voice cloning (task `clone`, `run_tts.py --mode clone`).
- 2026-12-06: §3.7 text-to-music CLAP score (task `music`) and §3.8 image editing DINO similarity (task `edit`).
- 2026-12-22: §3.9 larger models as quantized files (rerank, asr, t2i, edit); item shards for those four tasks.
