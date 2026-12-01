# License audit report (Phase 4, draft v0.1.0)

**Status:** v0.2.0 adds the edge re-rank (2026-11-30); v0.3.0 extends it to families that fit 16 GB RAM (2026-12-01). First pass, made by Claude, not yet reviewed by the owner. Every tier needs the owner's sign-off before the site shows it as "curated".
**Not legal advice.** Tiers summarize our reading of each license text and quote the clause behind each decision. Anyone deploying a model must read the license themselves and get legal advice for their situation.

<!-- AUTHOR-VERIFY: all counts below come from curated/license_audit.yaml (generated 2026-11-30) and data/license_raw/run_meta.json. Re-run `python tools/build_license_audit.py` and recount after edits. -->

## What was done

1. **Evidence (PUBLISHED).** `tools/license_fetch.py` ran on a GitHub-hosted runner (`.github/workflows/license-fetch.yml`, run of 2026-11-30 21:53 UTC). It took the top 400 Hub models by 30-day downloads for each of 25 pipeline tags in the v1 areas plus classic vision (9,145 models after removing test fixtures). Each model was grouped into a family using the same `family_of()` rule as the pipeline. Quantized and format-converted copies count toward their parent's family. Families were then selected in three ways: the top 15 per area (6 areas), then filled to 150 by overall downloads, plus 23 explicit includes from `curated/license_audit/includes.yaml` (Julia-1, BitNet b1.58, SmolLM3, Kokoro and others). For up to 4 official repos per family it saved the card license fields, the README license section and every LICENSE / USE_POLICY / NOTICE file in the repo root. `tools/license_urls.py` fetched 15 canonical license pages that the dev sandbox cannot reach (Gemma terms, NVIDIA licenses, Krea PDF and others). Llama and SPDX texts come from GitHub.
2. **Classification.** One entry per license text in `curated/license_audit/licenses.yaml` (45 licenses), and one entry per family in `curated/license_audit/families.yaml`. The tier follows the decision procedure in `docs/project-knowledge/03_license_tiers.md` under the strict policy: a debatable case gets the stricter tier and a `treatment_note`, shown as an asterisk on the site.
3. **Checks.** `tools/build_license_audit.py` generates `curated/license_audit.yaml`, the file `pipeline/classify.py` reads. It fails if any quoted clause is missing from the stored license text (after whitespace and quote normalization), if a clause runs longer than two sentences, or if a tier disagrees with the conditions without a treatment note. CI runs it in `.github/workflows/license-audit-check.yml`.

## Results

166 families plus 10 size-specific entries for families whose license changes with model size (Qwen2.5, Qwen2.5-Coder, Qwen2.5-VL, FLUX.2 [klein]).

| Area | A | B | C | D | E |
|---|---|---|---|---|---|
| Text | 28 | 5 | 0 | 2 | 0 |
| Vision (VLM + classic) | 35 | 3 | 2 | 0 | 2 |
| Retrieval (embeddings, rerankers) | 34 | 1 | 1 | 2 | 2 |
| Speech | 23 | 4 | 0 | 4 | 1 |
| Image generation | 4 | 7 | 0 | 6 | 0 |
| **All** | **124** | **20** | **3** | **14** | **5** |

<!-- AUTHOR-VERIFY: weighted by 30-day downloads of the 166 families (1.45B downloads), A = 88.4 %, B = 5.9 %, D = 2.7 %, E = 2.6 %, C = 0.3 %. -->

Condition counts across all 176 entries: attribution 144, acceptable-use 18, non-commercial 18, naming/"built with" 9, revenue or MAU cap 7, output-use restriction 7, model-as-a-service restriction 3, territory exclusion 3, copyleft 3. Fourteen entries are gated on the Hub.

Confidence: 58 high (license file read and quoted), 111 medium (decided from the HF license tag because the repo root has no license file, or a text detail is still open), 7 low (tier E).

## Findings worth a closer look

<!-- AUTHOR-DECIDE: which of these become the paper's "one real finding" on licensing? Option 1: image generation is the only area where most top families are not tier A (4 of 17). Option 2: the HF license tag is not enough; 27 of 166 families are tagged only "other" or not at all, and reading the text moved them to B, C, D or E. -->

- **Image generation is the restrictive area.** Of the 17 image-generation families, only 4 are tier A (FLUX.1 [schnell], FLUX.2 [klein] 4B, Qwen-Image, Z-Image-Turbo). The rest are non-commercial (FLUX [dev] family, Qwen-Image-2.1 under the Qwen Research License) or capped by revenue (Stability Community, Krea 2 at US$1M; MiniMax at US$1M or no hosting). Every other area is at least 65 % tier A.
- **Territory exclusions.** The MiniMax-H3 and MiniMax-H3-Image community licenses grant no rights in the EU, the UK, South Korea or the USA. Llama 3.2 Vision and Llama 4 give EU-based companies no rights to the multimodal models.
- **Tags hide the terms.** 27 families are tagged only `other` or not at all. Examples: `facebook/opt` (tag `other`, text is the OPT-175B non-commercial research license; opt-125m alone gets millions of downloads as a test model), `k2-fsa/OmniVoice` (no tag; the card says the weights are CC-BY-NC), and `microsoft/wavlm-large` (no tag; the card links to a CC-BY-SA-3.0 license).
- **Licenses are changing.** Gemma 4 is Apache-2.0, while Gemma 2, Gemma 3, Gemma 3n and EmbeddingGemma stay on the Gemma Terms of Use. Qwen3.8-Flash-Next uses a new Qwen Community License 1.0 that needs a separate license for model-as-a-service and "AI Work Assistant" businesses. GLM-5.3 adds a security review for MaaS operators with more than US$10B revenue.
- **Size matters within a family.** In Qwen2.5 the 3B model is research-only and 72B uses a separate Qwen license, while 0.5B to 32B are Apache-2.0. In FLUX.2 [klein], 4B is Apache-2.0 and 9B is non-commercial.

## Open questions (tier E)

| Family | Question |
|---|---|
| openai/clip-vit, openai/clip-vit-large-patch14 | No license on the Hub repos. The GitHub repo is MIT, but it does not say that this covers the weights. Expected A. |
| sentence-transformers/multi-qa-mpnet, jhgan/ko-sroberta-multitask | No license tag, file or card statement. |
| ai-coustics/quail-voice-focus | Runs only through the vendor SDK under a separate agreement. Is it open-weight at all? |
| sentence-transformers/multi-qa-minilm-l6-cos-v1 | No license tag, file or card statement. Expected A. |
| fremycompany/biolord-2023 | Weights MIT per the author, but use needs UMLS and SNOMED CT licences. Is that a condition on the model or only on the data? |
| facebook/mask2former-swin-large-ade-semantic, microsoft/trocr | GitHub code is MIT (and one TrOCR repo is tagged MIT), but nothing says it covers the checkpoints. Expected A. |
| eustlb/higgs-audio-v2-tokenizer | Mirror of the official Boson AI repo, whose license was not fetched. |
| redis/langcache-embed-v1, sentence-transformers/msmarco-bert, mesolitica/llama2-embedding, vovanphuc/sup-simcse-vietnamese-phobert, conservationxlabs/miewid-msv3 | No license tag, file or card statement. |

## Edge-case treatments (asterisk notes)

CC-BY-4.0 is treated as B\* (NVIDIA Parakeet, pyannote community-1). OpenRAIL-M and RAIL++-M are B\* (SD 1.5, SDXL). The SAM License is C\* because derivatives may only be shared under the same license. FLUX Kommunity is D\*: it is non-commercial except that organizations under US$5M revenue may generate Outputs commercially. GLM-5.3 and Kimi K2 are B\* even though their conditions only bind very large operators. The NVIDIA Open Model License is B\* because of the Trustworthy AI terms.

## Edge focus (v0.2.0)

After the owner chose to focus the measured atlas on models of 4B parameters or fewer, `tools/license_fetch.py` gained `--edge-max-params` (default 4e9). It records each repo's parameter count, from safetensors metadata (PUBLISHED) or else the size token in the repo name. Selection now ranks only families with at least one member at or below 4B. The second run (2026-11-30 22:51 UTC) added 47 families: mostly rerankers, small embedders, SD 1.x/SDXL-class image models, ASR and classic vision. Older entries outside this selection stay in the file with `edge_member: null`, at lower priority.

<!-- AUTHOR-VERIFY: counts from curated/license_audit.yaml, entries with edge_member: true (155 families). -->

| Area (edge families, ≤4B member) | A | B | C | D | E |
|---|---|---|---|---|---|
| Text | 16 | 3 | 0 | 1 | 1 |
| Vision (VLM + classic) | 41 | 2 | 1 | 0 | 1 |
| Retrieval | 45 | 1 | 0 | 3 | 3 |
| Speech | 17 | 4 | 0 | 2 | 0 |
| Image generation | 2 | 11 | 1 | 0 | 0 |
| **All (155)** | **121** | **21** | **2** | **6** | **5** |

Image generation stays the outlier at the edge too. Small image models are mostly SD 1.x and SDXL derivatives under OpenRAIL-M or RAIL++-M (B\*), or under the Stability Community License (B, US$1M revenue cap). A third fetch resolved NoobAI-XL (Fair AI Public License 1.0-SD, copyleft with a network clause, C\*), HunyuanDiT (Tencent Hunyuan Community License: 100M MAU cap, output-use restriction, AUP; this version has no territory exclusion, B) and the Qwen2.5-72B license (100M MAU cap and "Built with Qwen", B). BLOOMZ (BLOOM RAIL 1.0) stays E because its text could not be fetched. SDXL-Turbo's Hub tag (`sai-nc-community`) disagrees with its LICENSE.md, which is the Community License; the atlas follows the text.

## Fits-16 GB extension (v0.3.0)

The atlas scope now covers everything that runs on a 4-core CPU with 16 GB RAM, which at 4-bit means models up to about 9B parameters. `tools/license_fetch.py` defaults to `--edge-max-params 9.5e9` and `--top 250`, and records a second flag, `fits_16gb_member`, next to `edge_member` (≤4B). The run of 2026-12-01 (`.github/workflows/license-fetch.yml`, run 46550786491) selected 273 families, 97 of them new. Two more size-specific entries split licenses inside a family: Qwen2.5-Omni 3B is research-only while 7B is Apache-2.0, and Gradium Phonon 31M-en is Apache-2.0 while the other Phonon models are CC-BY-NC-4.0.

<!-- AUTHOR-VERIFY: counts from curated/license_audit.yaml (v0.3.0, 322 entries), families with fits_16gb_member: true (263, size-specific entries excluded). -->

| Area (families with a ≤9.5B member) | A | B | C | D | E |
|---|---|---|---|---|---|
| Text | 25 | 9 | 0 | 3 | 0 |
| Vision (VLM + classic) | 64 | 9 | 1 | 2 | 3 |
| Retrieval | 69 | 1 | 0 | 4 | 10 |
| Speech | 30 | 8 | 0 | 5 | 0 |
| Image generation | 4 | 12 | 1 | 3 | 0 |
| **All (263)** | **192** | **39** | **2** | **17** | **13** |

<!-- AUTHOR-VERIFY: weighted by 30-day downloads of these 263 families, A = 90.3 %, B = 5.2 %, D = 2.6 %, E = 1.7 %, C = 0.2 %. Confidence: 57 high, 193 medium, 13 low. 17 families are gated on the Hub. -->

Six new license texts were read and quoted, and one known text now covers more families:

- **BigScience RAIL 1.0** (BLOOM, BLOOMZ). The text is in the `bloom-560m` repo, which resolves the BLOOMZ open question: B\*, the same treatment as OpenRAIL-M.
- **Tencent Hunyuan Community License, HunyuanOCR version.** Unlike the HunyuanDiT version, it excludes the EU, the UK and South Korea (B\*). The same license name can carry different territory terms, so the atlas keys each Tencent license by its text.
- **EXAONE AI Model License 1.1 - NC** (EXAONE 3.5, 7.8B). Research only, and outputs may not be used to improve other models (D).
- **MiniMax-Music3 Community License.** Free to use, with a US$20M yearly revenue threshold, a "MiniMax-Music3" UI notice and an acceptable-use policy (B). It has no territory exclusion, unlike MiniMax-H3.
- **Health AI Developer Foundations Terms** (MedGemma). Use restrictions passed on downstream, a ban on uses that would make Google a medical-device "manufacturer", and a Notice file (B).
- **NVIDIA Source Code License for SegFormer.** The model card links to it, and it limits use to research or evaluation (D). `nvidia/segformer-b0-finetuned-ade-512-512` is tagged only `other` on the Hub.
- **Modified AI Pubs Open RAIL-M** now also covers Chandra OCR 2 and Surya OCR 2.5. Both are tagged `openrail` on the Hub, which hides the US$5M funding or revenue limit (B\*).

FLUX.3 [klein] uses the FLUX Kommunity License (D\*). The 4–9B families added here (Llama 3 8B, LLaVA-1.5 7B, Nemotron Nano 9B, Qwen2.5-Omni 7B, EXAONE 3.5) are the first in the audit that need 4-bit quantization to fit the 16 GB target.

## Limitations

- 111 tier-A decisions in the first pass and most of the 193 medium-confidence entries in the fits-16 GB set rest on the HF license tag because the repo root has no license file. A wrong tag would carry over. Spot-check a sample before v1.
- Up to 4 repos per family were checked. Other sizes in the same family can carry different terms (see Qwen2.5).
- Use-case verdicts are the audit's reading of the text. Section 2 of the FLUX Kommunity License and the AGPL network clause need legal review.
- Model-card prose was used only when no license file or tag existed (OmniVoice, WavLM).

## Not curated on purpose

`timm/vit` has a different license per checkpoint (Apache-2.0, MIT and CC-BY-NC-4.0), so the per-repo tag rules in `config/license_rules.yaml` apply. Community fine-tunes (`davidau/qwen3.8`, `remsky/kokoro-inno-clone-tuner`) inherit their parent's license under the inheritance rule.

## Owner decisions

- 2026-12-01: the owner approved four asterisk treatments: SAM License → C\*, FLUX Kommunity License → D\*, NVIDIA Open Model License → B\*, Fair AI Public License 1.0-SD → C\*. The affected family entries carry `reviewed_by: owner`.
