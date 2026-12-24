# License batch 10 (2026-12-23)

> For each model family below, classify into tiers A-E per 03_license_tiers.md (strict policy: debatable cases take the more conservative tier with a treatment_note). For each, output YAML: family, license_name, tier, conditions (list: mau_cap, attribution, naming_restriction, aup, maas_restriction, region_exclusion, output_use_restriction, copyleft_scope, non_commercial), the verbatim clause (<= 2 sentences) driving each condition, effective use-case verdicts (internal_tool, saas, on_device, finetune_redistribute, api_resale: allowed / conditional / prohibited / unclear), treatment_note, and confidence. Mark anything ambiguous E.

## Family `cross-encoder/mmarco-mminilmv2-l12-h384-v1`

- Representative repo: https://huggingface.co/cross-encoder/mmarco-mMiniLMv2-L12-H384-v1 (2,114,215 downloads)
- Other repos: none
- HF license tags in family: apache-2.0
- Current atlas tier (pre-audit): A
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `sentence-transformers/paraphrase-minilm-l3-v2`

- Representative repo: https://huggingface.co/sentence-transformers/paraphrase-MiniLM-L3-v2 (2,065,515 downloads)
- Other repos: none
- HF license tags in family: apache-2.0
- Current atlas tier (pre-audit): A
- Card license_link: https://www.apache.org/licenses/LICENSE-2.0
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `systran/faster-whisper-large-v3`

- Representative repo: https://huggingface.co/Systran/faster-whisper-large-v3 (2,045,682 downloads)
- Other repos: none
- HF license tags in family: mit
- Current atlas tier (pre-audit): A
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `facebook/musicgen-medium`

- Representative repo: https://huggingface.co/facebook/musicgen-medium (2,030,178 downloads)
- Other repos: none
- HF license tags in family: cc-by-nc-4.0
- Current atlas tier (pre-audit): D
- Card license_link: https://creativecommons.org/licenses/by-nc/4.0/legalcode
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `prism-ml/ternary-bonsai-2.5`

- Representative repo: https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF (2,025,794 downloads)
- Other repos: none
- HF license tags in family: apache-2.0
- Current atlas tier (pre-audit): A
- Card license_link: none
- Gated: no

### `LICENSE`: standard apache-2.0 text, not copied (spot-check that it is unmodified): https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF/blob/main/LICENSE

### `NOTICE.txt` (verbatim)
Source: https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF/blob/main/NOTICE.txt

```text
This software is copyright 2026-present Prism ML, Inc. It is available under the Apache 2.0 license.
If you publicly deploy or redistribute this software, we would appreciate attribution such as: "Created using Bonsai by Prism ML."

This software is built from Qwen3.8-27B, Copyright 2026 Alibaba Cloud, which is available under the Apache 2.0 License: https://huggingface.co/Qwen/Qwen3.8-27B/blob/main/LICENSE
The MTP draft head (blk.64) starts from the Bonsai 2 27B MTP head, which was initialised from Qwen3.8-27B's MTP head using Unsloth's UD-Q4_K_M GGUF conversion (https://huggingface.co/unsloth/Qwen3.8-27B-GGUF, Apache 2.0), and was fine-tuned by Prism ML.

```

### Model card: License section (verbatim)

```text
Released under [Apache 2.0](LICENSE). See [NOTICE.txt](NOTICE.txt) for upstream attribution and the provenance of the draft head included in the MTP variants.
```

## Family `sentence-transformers/paraphrase-mpnet`

- Representative repo: https://huggingface.co/sentence-transformers/paraphrase-mpnet-base-v2 (2,000,614 downloads)
- Other repos: none
- HF license tags in family: apache-2.0
- Current atlas tier (pre-audit): A
- Card license_link: https://www.apache.org/licenses/LICENSE-2.0
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `alibaba-nlp/gte-multilingual-reranker`

- Representative repo: https://huggingface.co/Alibaba-NLP/gte-multilingual-reranker-base (1,991,991 downloads)
- Other repos: none
- HF license tags in family: apache-2.0
- Current atlas tier (pre-audit): A
- Card license_link: https://www.apache.org/licenses/LICENSE-2.0
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `zai-org/glm-ocr`

- Representative repo: https://huggingface.co/zai-org/GLM-OCR (1,975,288 downloads)
- Other repos: none
- HF license tags in family: mit
- Current atlas tier (pre-audit): A
- Card license_link: https://opensource.org/license/mit
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

### Model card: License section (verbatim)

```text
The GLM-OCR model is released under the MIT License.

The complete OCR pipeline integrates [PP-DocLayoutV3](https://huggingface.co/PaddlePaddle/PP-DocLayoutV3) for document layout analysis, which is licensed under the Apache License 2.0. Users should comply with both licenses when using this project.
```

## Family `google/gemma-3`

- Representative repo: https://huggingface.co/google/gemma-3-4b-it (743,442 downloads)
- Other repos: google/gemma-3-12b-pt, google/gemma-3-27b-it, google/gemma-3-12b-it, google/gemma-3-1b-it, google/gemma-3-4b-pt, google/gemma-3-270m, google/gemma-3-270m-it, google/gemma-3-1b-pt, google/gemma-3-27b-pt, google/gemma-3-1b-it-qat-q4_0-unquantized
- HF license tags in family: gemma
- Current atlas tier (pre-audit): B
- Card license_link: https://ai.google.dev/gemma/terms
- Gated: yes

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `cross-encoder/ms-marco-minilm-l4-v2`

- Representative repo: https://huggingface.co/cross-encoder/ms-marco-MiniLM-L4-v2 (1,931,829 downloads)
- Other repos: none
- HF license tags in family: apache-2.0
- Current atlas tier (pre-audit): A
- Card license_link: https://www.apache.org/licenses/LICENSE-2.0
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

