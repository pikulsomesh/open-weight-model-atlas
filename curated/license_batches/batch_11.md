# License batch 11 (2027-01-02)

> For each model family below, classify into tiers A-E per 03_license_tiers.md (strict policy: debatable cases take the more conservative tier with a treatment_note). For each, output YAML: family, license_name, tier, conditions (list: mau_cap, attribution, naming_restriction, aup, maas_restriction, region_exclusion, output_use_restriction, copyleft_scope, non_commercial), the verbatim clause (<= 2 sentences) driving each condition, effective use-case verdicts (internal_tool, saas, on_device, finetune_redistribute, api_resale: allowed / conditional / prohibited / unclear), treatment_note, and confidence. Mark anything ambiguous E.

## Family `deepseek-ai/deepseek-ocr`

- Representative repo: https://huggingface.co/deepseek-ai/DeepSeek-OCR (1,869,008 downloads)
- Other repos: none
- HF license tags in family: mit
- Current atlas tier (pre-audit): A
- Card license_link: https://opensource.org/license/mit
- Gated: no

### `LICENSE`: standard mit text, not copied (spot-check that it is unmodified): https://huggingface.co/deepseek-ai/DeepSeek-OCR/blob/main/LICENSE

## Family `comfy-org/ace-step-1.5`

- Representative repo: https://huggingface.co/Comfy-Org/ACE-Step-1.5 (1,833,865 downloads)
- Other repos: none
- HF license tags in family: apache-2.0
- Current atlas tier (pre-audit): A
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `mistralai/voxtral-mini`

- Representative repo: https://huggingface.co/mistralai/Voxtral-Mini-4B-Realtime-2602 (1,597,856 downloads)
- Other repos: mistralai/Voxtral-Mini-3B-2507, mistralai/Voxtral-Mini-4B-Realtime-Arabic
- HF license tags in family: (none), apache-2.0
- Current atlas tier (pre-audit): A
- Card license_link: https://www.apache.org/licenses/LICENSE-2.0
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

### Model card: License section (verbatim)

```text
This model is licensed under the [Apache 2.0 License](https://www.apache.org/licenses/LICENSE-2.0.txt).

*You must not use this model in a manner that infringes, misappropriates, or otherwise violates any third party’s rights, including intellectual property rights.*
```

## Family `google/gemma-3`

- Representative repo: https://huggingface.co/google/gemma-3-4b-it (619,981 downloads)
- Other repos: google/gemma-3-12b-pt, google/gemma-3-27b-it, google/gemma-3-1b-it, google/gemma-3-12b-it, google/gemma-3-4b-pt, google/gemma-3-270m, google/gemma-3-270m-it, google/gemma-3-1b-pt, google/gemma-3-27b-pt, google/gemma-3-1b-it-qat-q4_0-unquantized
- HF license tags in family: gemma
- Current atlas tier (pre-audit): B
- Card license_link: https://ai.google.dev/gemma/terms
- Gated: yes

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `mixedbread-ai/mxbai-embed-large-v1`

- Representative repo: https://huggingface.co/mixedbread-ai/mxbai-embed-large-v1 (1,716,026 downloads)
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

## Family `mattmdjaga/segformer-b2-clothes`

- Representative repo: https://huggingface.co/mattmdjaga/segformer_b2_clothes (1,621,298 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): D
- Card license_link: https://github.com/NVlabs/SegFormer/blob/master/LICENSE
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

### Model card: License section (verbatim)

```text
The license for this model can be found [here](https://github.com/NVlabs/SegFormer/blob/master/LICENSE).
```

## Family `openbmb/voxcpm2`

- Representative repo: https://huggingface.co/openbmb/VoxCPM2 (1,608,479 downloads)
- Other repos: none
- HF license tags in family: apache-2.0
- Current atlas tier (pre-audit): A
- Card license_link: https://www.apache.org/licenses/LICENSE-2.0
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

### Model card: License section (verbatim)

```text
Released under the [Apache-2.0](https://www.apache.org/licenses/LICENSE-2.0) license, free for commercial use. For production deployments, we recommend thorough testing and safety evaluation tailored to your use case.
```

## Family `zai-org/glm-5.3-flash`

- Representative repo: https://huggingface.co/zai-org/GLM-5.3-Flash (1,493,845 downloads)
- Other repos: zai-org/GLM-5.3-Flash-BF16
- HF license tags in family: mit
- Current atlas tier (pre-audit): A
- Card license_link: https://opensource.org/license/mit
- Gated: no

### `LICENSE`: standard mit text, not copied (spot-check that it is unmodified): https://huggingface.co/zai-org/GLM-5.3-Flash/blob/main/LICENSE

## Family `prism-ml/ternary-bonsai-2.5`

- Representative repo: https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF (1,450,109 downloads)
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

## Family `bvra/megadescriptor-t-224`

- Representative repo: https://huggingface.co/BVRA/MegaDescriptor-T-224 (1,448,046 downloads)
- Other repos: none
- HF license tags in family: cc-by-nc-4.0
- Current atlas tier (pre-audit): D
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

