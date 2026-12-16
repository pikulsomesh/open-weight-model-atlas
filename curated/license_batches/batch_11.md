# License batch 11 (2026-12-16)

> For each model family below, classify into tiers A-E per 03_license_tiers.md (strict policy: debatable cases take the more conservative tier with a treatment_note). For each, output YAML: family, license_name, tier, conditions (list: mau_cap, attribution, naming_restriction, aup, maas_restriction, region_exclusion, output_use_restriction, copyleft_scope, non_commercial), the verbatim clause (<= 2 sentences) driving each condition, effective use-case verdicts (internal_tool, saas, on_device, finetune_redistribute, api_resale: allowed / conditional / prohibited / unclear), treatment_note, and confidence. Mark anything ambiguous E.

## Family `timm/resnet18.a1-in1k`

- Representative repo: https://huggingface.co/timm/resnet18.a1_in1k (1,820,815 downloads)
- Other repos: none
- HF license tags in family: apache-2.0
- Current atlas tier (pre-audit): A
- Card license_link: https://www.apache.org/licenses/LICENSE-2.0
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `cross-encoder/mmarco-mminilmv2-l12-h384-v1`

- Representative repo: https://huggingface.co/cross-encoder/mmarco-mMiniLMv2-L12-H384-v1 (1,811,761 downloads)
- Other repos: none
- HF license tags in family: apache-2.0
- Current atlas tier (pre-audit): A
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `baai/bge-reranker-large`

- Representative repo: https://huggingface.co/BAAI/bge-reranker-large (1,811,427 downloads)
- Other repos: none
- HF license tags in family: mit
- Current atlas tier (pre-audit): A
- Card license_link: https://opensource.org/license/mit
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

### Model card: License section (verbatim)

```text
FlagEmbedding is licensed under the [MIT License](https://github.com/FlagOpen/FlagEmbedding/blob/master/LICENSE). The released models can be used for commercial purposes free of charge.
```

## Family `openbmb/minicpm5`

- Representative repo: https://huggingface.co/openbmb/MiniCPM5-2B (1,144,372 downloads)
- Other repos: openbmb/MiniCPM5-2B-DSpark, openbmb/MiniCPM5-1B, openbmb/MiniCPM5-15B-A2.5B, openbmb/MiniCPM5-15B-A2.5B-DSpark, openbmb/MiniCPM5-2B-Base, openbmb/MiniCPM5-2B-SFT, openbmb/MiniCPM5-1B-SFT, openbmb/MiniCPM5-1B-Base, openbmb/MiniCPM5-2B-Midtrain, openbmb/MiniCPM5-15B-A2.5B-Base, openbmb/MiniCPM5-15B-A2.5B-SFT
- HF license tags in family: apache-2.0
- Current atlas tier (pre-audit): A
- Card license_link: https://www.apache.org/licenses/LICENSE-2.0
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

### Model card: License section (verbatim)

```text
This repository and MiniCPM model weights are released under the [Apache-2.0](https://github.com/OpenBMB/MiniCPM/blob/main/LICENSE) License.
```

## Family `jhgan/ko-sroberta-multitask`

- Representative repo: https://huggingface.co/jhgan/ko-sroberta-multitask (1,782,215 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: https://huggingface.co/docs/hub/repositories-licenses
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `mit/ast-finetuned-audioset-10-10-0.4593`

- Representative repo: https://huggingface.co/MIT/ast-finetuned-audioset-10-10-0.4593 (1,698,383 downloads)
- Other repos: none
- HF license tags in family: bsd-3-clause
- Current atlas tier (pre-audit): A
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `cross-encoder/ms-marco-minilm-l4-v2`

- Representative repo: https://huggingface.co/cross-encoder/ms-marco-MiniLM-L4-v2 (1,688,709 downloads)
- Other repos: none
- HF license tags in family: apache-2.0
- Current atlas tier (pre-audit): A
- Card license_link: https://www.apache.org/licenses/LICENSE-2.0
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `prism-ml/ternary-bonsai-2.5`

- Representative repo: https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF (1,677,323 downloads)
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

## Family `comfy-org/flux-2-dev`

- Representative repo: https://huggingface.co/Comfy-Org/Flux-2-Dev (1,658,000 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): D
- Card license_link: https://huggingface.co/black-forest-labs/FLUX.2-dev/blob/main/LICENSE.md
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `huggingfacetb/smolvlm2`

- Representative repo: https://huggingface.co/HuggingFaceTB/SmolVLM2-500M-Video-Instruct (1,350,358 downloads)
- Other repos: HuggingFaceTB/SmolVLM2-2.2B-Instruct, HuggingFaceTB/SmolVLM2-256M-Video-Instruct, HuggingFaceTB/SmolVLM2-2.2B-Base
- HF license tags in family: apache-2.0
- Current atlas tier (pre-audit): A
- Card license_link: https://www.apache.org/licenses/LICENSE-2.0
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

### Model card: License section (verbatim)

```text
SmolVLM2 is built upon [SigLIP](https://huggingface.co/google/siglip-base-patch16-512) as image encoder and [SmolLM2](https://huggingface.co/HuggingFaceTB/SmolLM2-360M-Instruct) for text decoder part.

We release the SmolVLM2 checkpoints under the Apache 2.0 license.
```

