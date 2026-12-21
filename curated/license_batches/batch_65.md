# License batch 65 (2026-12-21)

> For each model family below, classify into tiers A-E per 03_license_tiers.md (strict policy: debatable cases take the more conservative tier with a treatment_note). For each, output YAML: family, license_name, tier, conditions (list: mau_cap, attribution, naming_restriction, aup, maas_restriction, region_exclusion, output_use_restriction, copyleft_scope, non_commercial), the verbatim clause (<= 2 sentences) driving each condition, effective use-case verdicts (internal_tool, saas, on_device, finetune_redistribute, api_resale: allowed / conditional / prohibited / unclear), treatment_note, and confidence. Mark anything ambiguous E.

## Family `migtissera/llama-3`

- Representative repo: https://huggingface.co/migtissera/Llama-3-8B-Synthia-v3.5 (9,151 downloads)
- Other repos: none
- HF license tags in family: llama3
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `kyutai/personaplex-rl-seamless`

- Representative repo: https://huggingface.co/kyutai/personaplex-rl-seamless (9,143 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: yes

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

### Model card: License section (verbatim)

```text
This model's weights have the following lineage, each layer carrying its own license:
 
| Model | Weights | License |
|---|---|---|
| Moshi | [kyutai/moshiko-pytorch-bf16](https://huggingface.co/kyutai/moshiko-pytorch-bf16) | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) |
| PersonaPlex | [nvidia/personaplex-7b-v1](https://huggingface.co/nvidia/personaplex-7b-v1) delta from Moshi | [NVIDIA Open Model License](https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/) |
| This model | [kyutai/personaplex-rl-seamless]() delta from PersonaPlex | [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/) |
 
For practical purposes, we distribute the final merged weights directly. Users must comply with **both** the CC BY-NC 4.0 license and the NVIDIA Open Model License. Please refer to each license for the full terms and conditions.
```

## Family `ath-maas/ovis1.6-llama3.2`

- Representative repo: https://huggingface.co/ATH-MaaS/Ovis1.6-Llama3.2-3B (9,102 downloads)
- Other repos: none
- HF license tags in family: apache-2.0
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

### `NOTICE` (verbatim)
Source: https://huggingface.co/ATH-MaaS/Ovis1.6-Llama3.2-3B/blob/main/NOTICE

```text
Copyright (C) 2024 AIDC-AI
Licensed under the Apache License, Version 2.0 (the "License");
you may not use this file except in compliance with the License.
You may obtain a copy of the License at
    http://www.apache.org/licenses/LICENSE-2.0
Unless required by applicable law or agreed to in writing, software
distributed under the License is distributed on an "AS IS" BASIS,
WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
See the License for the specific language governing permissions and
limitations under the License.

This model was trained based the following models:
1. Llama 3.2 (https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct), license:(https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct/blob/main/LICENSE.txt). Built with Llama. Llama 3.2 is licensed under the Llama 3.2 Community License, Copyright © Meta Platforms, Inc. All Rights Reserved. Any access or use of Llama 3.2 shall be subject to [Llama 3.2 Acceptable Use Policy](https://www.llama.com/llama3_2/use-policy/).
2. Siglip (https://huggingface.co/google/siglip-so400m-patch14-384), license:(https://huggingface.co/datasets/choosealicense/licenses/blob/main/markdown/apache-2.0.md, SPDX-License-identifier: Apache-2.0)
```

### Model card: License section (verbatim)

```text
This project is licensed under the [Apache License, Version 2.0](https://www.apache.org/licenses/LICENSE-2.0.txt) (SPDX-License-Identifier: Apache-2.0).
```

## Family `jondurbin/bagel`

- Representative repo: https://huggingface.co/jondurbin/bagel-8b-v1.0 (9,100 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: https://huggingface.co/meta-llama/Meta-Llama-3-8B/blob/main/LICENSE
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `sg161222/realvisxl-v3.0`

- Representative repo: https://huggingface.co/SG161222/RealVisXL_V3.0 (9,094 downloads)
- Other repos: none
- HF license tags in family: openrail++
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `soul-ailab/soulx-flashhead-1`

- Representative repo: https://huggingface.co/Soul-AILab/SoulX-FlashHead-1_3B (9,068 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `google/translategemma`

- Representative repo: https://huggingface.co/google/translategemma-4b-it (8,999 downloads)
- Other repos: none
- HF license tags in family: gemma
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: yes

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `microsoft/trocr-small-stage1`

- Representative repo: https://huggingface.co/microsoft/trocr-small-stage1 (8,893 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `keremberke/yolov5m-license-plate`

- Representative repo: https://huggingface.co/keremberke/yolov5m-license-plate (8,853 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `mlabonne/meta-llama-3.1`

- Representative repo: https://huggingface.co/mlabonne/Meta-Llama-3.1-8B-Instruct-abliterated (8,674 downloads)
- Other repos: none
- HF license tags in family: llama3.1
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

