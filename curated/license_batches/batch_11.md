# License batch 11 (2026-12-26)

> For each model family below, classify into tiers A-E per 03_license_tiers.md (strict policy: debatable cases take the more conservative tier with a treatment_note). For each, output YAML: family, license_name, tier, conditions (list: mau_cap, attribution, naming_restriction, aup, maas_restriction, region_exclusion, output_use_restriction, copyleft_scope, non_commercial), the verbatim clause (<= 2 sentences) driving each condition, effective use-case verdicts (internal_tool, saas, on_device, finetune_redistribute, api_resale: allowed / conditional / prohibited / unclear), treatment_note, and confidence. Mark anything ambiguous E.

## Family `openbmb/minicpm5`

- Representative repo: https://huggingface.co/openbmb/MiniCPM5-2B (1,372,955 downloads)
- Other repos: openbmb/MiniCPM5-1B, openbmb/MiniCPM5-15B-A2.5B, openbmb/MiniCPM5-2B-Base, openbmb/MiniCPM5-2B-SFT, openbmb/MiniCPM5-1B-SFT, openbmb/MiniCPM5-15B-A2.5B-Base, openbmb/MiniCPM5-15B-A2.5B-Midtrain, openbmb/MiniCPM5-15B-A2.5B-SFT, openbmb/MiniCPM5-1B-Base, openbmb/MiniCPM5-2B-Midtrain, openbmb/MiniCPM5-15B-A2.5B-LiteRT
- HF license tags in family: apache-2.0
- Current atlas tier (pre-audit): A
- Card license_link: https://www.apache.org/licenses/LICENSE-2.0
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

### Model card: License section (verbatim)

```text
This repository and MiniCPM model weights are released under the [Apache-2.0](https://github.com/OpenBMB/MiniCPM/blob/main/LICENSE) License.
```

## Family `google/gemma-3`

- Representative repo: https://huggingface.co/google/gemma-3-4b-it (692,781 downloads)
- Other repos: google/gemma-3-12b-pt, google/gemma-3-27b-it, google/gemma-3-12b-it, google/gemma-3-1b-it, google/gemma-3-4b-pt, google/gemma-3-270m, google/gemma-3-270m-it, google/gemma-3-1b-pt, google/gemma-3-27b-pt, google/gemma-3-1b-it-qat-q4_0-unquantized
- HF license tags in family: gemma
- Current atlas tier (pre-audit): B
- Card license_link: https://ai.google.dev/gemma/terms
- Gated: yes

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `comfy-org/flux-2-dev`

- Representative repo: https://huggingface.co/Comfy-Org/Flux-2-Dev (1,842,795 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): D
- Card license_link: https://huggingface.co/black-forest-labs/FLUX.2-dev/blob/main/LICENSE.md
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `prism-ml/ternary-bonsai-2.5`

- Representative repo: https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF (1,815,481 downloads)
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

## Family `mixedbread-ai/mxbai-embed-large-v1`

- Representative repo: https://huggingface.co/mixedbread-ai/mxbai-embed-large-v1 (1,731,178 downloads)
- Other repos: none
- HF license tags in family: apache-2.0
- Current atlas tier (pre-audit): A
- Card license_link: https://www.apache.org/licenses/LICENSE-2.0
- Gated: no

### `LICENSE`: standard apache-2.0 text, not copied (spot-check that it is unmodified): https://huggingface.co/mixedbread-ai/mxbai-embed-large-v1/blob/main/LICENSE

### Model card: License section (verbatim)

```text
Apache 2.0
```

## Family `google/embeddinggemma`

- Representative repo: https://huggingface.co/google/embeddinggemma-300m (1,665,029 downloads)
- Other repos: google/embeddinggemma-300m-qat-q8_0-unquantized
- HF license tags in family: gemma
- Current atlas tier (pre-audit): B
- Card license_link: https://ai.google.dev/gemma/terms
- Gated: yes

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `sc117/qwen4`

- Representative repo: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Basalt (1,642,745 downloads)
- Other repos: none
- HF license tags in family: apache-2.0
- Current atlas tier (pre-audit): A
- Card license_link: LICENSE
- Gated: no

### `LICENSE`: standard apache-2.0 text, not copied (spot-check that it is unmodified): https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Basalt/blob/main/LICENSE

## Family `comfy-org/ace-step-1.5`

- Representative repo: https://huggingface.co/Comfy-Org/ACE-Step-1.5 (1,638,307 downloads)
- Other repos: none
- HF license tags in family: apache-2.0
- Current atlas tier (pre-audit): A
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `timm/resnet18.a1-in1k`

- Representative repo: https://huggingface.co/timm/resnet18.a1_in1k (1,628,845 downloads)
- Other repos: none
- HF license tags in family: apache-2.0
- Current atlas tier (pre-audit): A
- Card license_link: https://www.apache.org/licenses/LICENSE-2.0
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `zai-org/glm-ocr`

- Representative repo: https://huggingface.co/zai-org/GLM-OCR (1,627,414 downloads)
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

