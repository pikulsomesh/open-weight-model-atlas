# License batch 107 (2026-12-01)

> For each model family below, classify into tiers A-E per 03_license_tiers.md (strict policy: debatable cases take the more conservative tier with a treatment_note). For each, output YAML: family, license_name, tier, conditions (list: mau_cap, attribution, naming_restriction, aup, maas_restriction, region_exclusion, output_use_restriction, copyleft_scope, non_commercial), the verbatim clause (<= 2 sentences) driving each condition, effective use-case verdicts (internal_tool, saas, on_device, finetune_redistribute, api_resale: allowed / conditional / prohibited / unclear), treatment_note, and confidence. Mark anything ambiguous E.

## Family `jadechoghari/openmusic`

- Representative repo: https://huggingface.co/jadechoghari/openmusic (160 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `nekochu/stable-audio-open-1.0-music`

- Representative repo: https://huggingface.co/Nekochu/stable-audio-open-1.0-Music (150 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `yaolily/timechat-captioner-grpo`

- Representative repo: https://huggingface.co/yaolily/TimeChat-Captioner-GRPO-7B (145 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `speakleash/bielik-splade`

- Representative repo: https://huggingface.co/speakleash/Bielik-SPLADE-82M-v1.0 (88 downloads)
- Other repos: speakleash/Bielik-SPLADE-50M-v1.0
- HF license tags in family: gemma
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

### `NOTICE` (verbatim)
Source: https://huggingface.co/speakleash/Bielik-SPLADE-82M-v1.0/blob/main/NOTICE

```text
Gemma is provided under and subject to the Gemma Terms of Use found at gemma.ai/resources/terms

```

### Model card: License section (verbatim)

```text
**License: Gemma Terms of Use.** Part of the training signal comes from models built on Google's
Gemma 2:
- **The teacher.** One of the two teachers, `OPI-PIB/PolDense-400M`, is distributed under the Gemma license. It
  was distilled from `BAAI/bge-multilingual-gemma2`. This model was trained to match that teacher's scores.
- **The training data.** The positive passages of several training sets were filtered by the scores of
  `BAAI/bge-reranker-v2.5-gemma2-lightweight`, and the same reranker scored the hard negatives and the mined
  positives of round 1 (see [Data mining for round 1](#data-mining-for-round-1)).

We therefore treat this model as a Gemma Model Derivative:
- it is distributed under the [Gemma Terms of Use](https://ai.google.dev/gemma/terms);
- its use is subject to the [Gemma Prohibited Use Policy](https://ai.google.dev/gemma/prohibited_use_policy);
- the repository contains a `NOTICE` file: "Gemma is provided under and subject to the Gemma Terms of Use found
  at gemma.ai/resources/terms".

This repository contains the `NOTICE` file and copies of the Gemma Terms of Use (`GEMMA_TERMS_OF_USE.md`) and of the Gemma Prohibited Use Policy (`GEMMA_PROHIBITED_USE_POLICY.md`), retrieved 2026-11-24.

The base model `sdadas/polish-splade` is licensed under Apache-2.0.
```

## Family `2121-8/japanese-parler-tts-mini-bate`

- Representative repo: https://huggingface.co/2121-8/japanese-parler-tts-mini-bate (128 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `google/codegemma-1.1`

- Representative repo: https://huggingface.co/google/codegemma-1.1-2b (119 downloads)
- Other repos: none
- HF license tags in family: gemma
- Current atlas tier (pre-audit): E
- Card license_link: https://ai.google.dev/gemma/terms
- Gated: yes

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `matthijs/mms-tts-eng`

- Representative repo: https://huggingface.co/Matthijs/mms-tts-eng (115 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `ihp-lab/qwen2-audio-pclm`

- Representative repo: https://huggingface.co/IHP-Lab/Qwen2-Audio_PCLM_DPO (106 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: LICENSE
- Gated: no

### `LICENSE` (verbatim)
Source: https://huggingface.co/IHP-Lab/Qwen2-Audio_PCLM_DPO/blob/main/LICENSE

```text
USC Research License

This software is Copyright © 2026 The University of Southern California.
All Rights Reserved.

Permission to use, copy, modify, and distribute this software and its
documentation for educational, research and non-profit purposes, without fee,
and without a written agreement is hereby granted, provided that the above
copyright notice, this paragraph and the following three paragraphs appear in
all copies.

Permission to make commercial use of this software may be obtained by
contacting:

    USC Stevens Center for Innovation
    University of Southern California
    1150 S. Olive Street, Suite 2300
    Los Angeles, CA 90115, USA
    Email: accounting@stevens.usc.edu

This software program and documentation are copyrighted by The University of
Southern California. The software program and documentation are supplied "as
is", without any accompanying services from USC. USC does not warrant that the
operation of the program will be uninterrupted or error-free. The end-user
understands that the program was developed for research purposes and is
advised not to rely exclusively on the program for any reason.

IN NO EVENT SHALL THE UNIVERSITY OF SOUTHERN CALIFORNIA BE LIABLE TO ANY PARTY
FOR DIRECT, INDIRECT, SPECIAL, INCIDENTAL, OR CONSEQUENTIAL DAMAGES, INCLUDING
LOST PROFITS, ARISING OUT OF THE USE OF THIS SOFTWARE AND ITS DOCUMENTATION,
EVEN IF THE UNIVERSITY OF SOUTHERN CALIFORNIA HAS BEEN ADVISED OF THE
POSSIBILITY OF SUCH DAMAGE. THE UNIVERSITY OF SOUTHERN CALIFORNIA SPECIFICALLY
DISCLAIMS ANY WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED
WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE. THE
SOFTWARE PROVIDED HEREUNDER IS ON AN "AS IS" BASIS, AND THE UNIVERSITY OF
SOUTHERN CALIFORNIA HAS NO OBLIGATIONS TO PROVIDE MAINTENANCE, SUPPORT,
UPDATES, ENHANCEMENTS, OR MODIFICATIONS.
```

### Model card: License section (verbatim)

```text
USC Research License (research / non-profit only). See [`LICENSE`](LICENSE).

The base model (`Qwen/Qwen2-Audio-7B-Instruct`) carries its own Tongyi Qianwen license terms,
which continue to apply to the inherited weights.
```

## Family `vita-mllm/vita-1.5`

- Representative repo: https://huggingface.co/VITA-MLLM/VITA-1.5 (103 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `abacusai/dracarys`

- Representative repo: https://huggingface.co/abacusai/Dracarys-72B-Instruct (99 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: https://huggingface.co/Qwen/Qwen2-72B-Instruct/blob/main/LICENSE
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

