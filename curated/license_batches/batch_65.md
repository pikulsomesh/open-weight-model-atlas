# License batch 65 (2026-12-15)

> For each model family below, classify into tiers A-E per 03_license_tiers.md (strict policy: debatable cases take the more conservative tier with a treatment_note). For each, output YAML: family, license_name, tier, conditions (list: mau_cap, attribution, naming_restriction, aup, maas_restriction, region_exclusion, output_use_restriction, copyleft_scope, non_commercial), the verbatim clause (<= 2 sentences) driving each condition, effective use-case verdicts (internal_tool, saas, on_device, finetune_redistribute, api_resale: allowed / conditional / prohibited / unclear), treatment_note, and confidence. Mark anything ambiguous E.

## Family `kyutai/personaplex-rl-seamless`

- Representative repo: https://huggingface.co/kyutai/personaplex-rl-seamless (9,152 downloads)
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

## Family `jondurbin/bagel`

- Representative repo: https://huggingface.co/jondurbin/bagel-8b-v1.0 (9,118 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: https://huggingface.co/meta-llama/Meta-Llama-3-8B/blob/main/LICENSE
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `l0wgear/manga-ocr-2025-onnx`

- Representative repo: https://huggingface.co/l0wgear/manga-ocr-2025-onnx (9,034 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `mlabonne/meta-llama-3.1`

- Representative repo: https://huggingface.co/mlabonne/Meta-Llama-3.1-8B-Instruct-abliterated (8,990 downloads)
- Other repos: none
- HF license tags in family: llama3.1
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `sg161222/realvisxl-v3.0`

- Representative repo: https://huggingface.co/SG161222/RealVisXL_V3.0 (8,906 downloads)
- Other repos: none
- HF license tags in family: openrail++
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `keremberke/yolov5m-license-plate`

- Representative repo: https://huggingface.co/keremberke/yolov5m-license-plate (8,792 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `ebanlee/kobart-summary-v3`

- Representative repo: https://huggingface.co/EbanLee/kobart-summary-v3 (8,783 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `facebook/sapiens2-matting`

- Representative repo: https://huggingface.co/facebook/sapiens2-matting-1b (8,782 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: https://github.com/facebookresearch/sapiens2/blob/main/LICENSE.md
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

### Model card: License section (verbatim)

```text
Released under the [Sapiens2 License](https://github.com/facebookresearch/sapiens2/blob/main/LICENSE.md).
```

## Family `baselabs/bison-1`

- Representative repo: https://huggingface.co/baselabs/bison-1 (8,764 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: LICENSE
- Gated: no

### `LICENSE` (verbatim)
Source: https://huggingface.co/baselabs/bison-1/blob/main/LICENSE

```text
This repository contains a modified version of a third-party model.
- Baseten's modifications are licensed under the MIT License below.
- The underlying base model is licensed under the Apache License,
  Version 2.0 (https://www.apache.org/licenses/LICENSE-2.0). Your use of the
  model is also subject to that license. See NOTICE for attribution.

MIT License

Copyright (c) 2026 Baseten Labs, Inc.

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.

```

### `NOTICE` (verbatim)
Source: https://huggingface.co/baselabs/bison-1/blob/main/NOTICE

```text
bison-1
Copyright (c) 2026 Baseten Labs, Inc.

The model weights in this repository are a modified version of Gemma 4 31B IT
(https://huggingface.co/google/gemma-4-31B-it), made available by Google LLC
under the Apache License, Version 2.0. Baseten modified the weights by further
training. The Apache License, Version 2.0 is available at
https://www.apache.org/licenses/LICENSE-2.0. Baseten's modifications are
licensed under the MIT License (see LICENSE). Gemma is a trademark of Google
LLC; this model is not affiliated with or endorsed by Google.

```

### Model card: License section (verbatim)

```text
bison-1 is fine-tuned by Baseten from [Gemma 4 31B IT](https://huggingface.co/google/gemma-4-31B-it), which is licensed under the [Apache License 2.0](https://www.apache.org/licenses/LICENSE-2.0). Baseten's modifications are released under the MIT License. Use of the model is subject to both licenses; see [LICENSE](LICENSE) and [NOTICE](NOTICE).
```

## Family `languagebind/video-llava`

- Representative repo: https://huggingface.co/LanguageBind/Video-LLaVA-7B-hf (8,746 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

