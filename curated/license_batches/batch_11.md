# License batch 11 (2026-12-15)

> For each model family below, classify into tiers A-E per 03_license_tiers.md (strict policy: debatable cases take the more conservative tier with a treatment_note). For each, output YAML: family, license_name, tier, conditions (list: mau_cap, attribution, naming_restriction, aup, maas_restriction, region_exclusion, output_use_restriction, copyleft_scope, non_commercial), the verbatim clause (<= 2 sentences) driving each condition, effective use-case verdicts (internal_tool, saas, on_device, finetune_redistribute, api_resale: allowed / conditional / prohibited / unclear), treatment_note, and confidence. Mark anything ambiguous E.

## Family `google/gemma-3`

- Representative repo: https://huggingface.co/google/gemma-3-4b-it (908,585 downloads)
- Other repos: google/gemma-3-12b-it, google/gemma-3-27b-it, google/gemma-3-1b-it, google/gemma-3-4b-pt, google/gemma-3-270m, google/gemma-3-270m-it, google/gemma-3-1b-pt, google/gemma-3-1b-it-qat-q4_0-unquantized
- HF license tags in family: gemma
- Current atlas tier (pre-audit): B
- Card license_link: https://ai.google.dev/gemma/terms
- Gated: yes

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `sentence-transformers/paraphrase-minilm-l3-v2`

- Representative repo: https://huggingface.co/sentence-transformers/paraphrase-MiniLM-L3-v2 (1,858,282 downloads)
- Other repos: none
- HF license tags in family: apache-2.0
- Current atlas tier (pre-audit): A
- Card license_link: https://www.apache.org/licenses/LICENSE-2.0
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `mixedbread-ai/mxbai-embed-large-v1`

- Representative repo: https://huggingface.co/mixedbread-ai/mxbai-embed-large-v1 (1,825,955 downloads)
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

## Family `ista-daslab/deepseek-v4.1-flash-1017-gsq-rco`

- Representative repo: https://huggingface.co/ISTA-DASLab/DeepSeek-V4.1-Flash-1017-GSQ-RCO-GGUF (1,769,729 downloads)
- Other repos: none
- HF license tags in family: mit
- Current atlas tier (pre-audit): A
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

### Model card: License section (verbatim)

```text
These quantized weights inherit the license of the base model (**DeepSeek-V4.1-Flash-1017**, MIT). The GSQ-RCO tooling is released by the Deep Algorithms and Systems Lab under its repository license.

<div align="center">
<sub>Built with <b>GSQ</b> and <b>RCO</b> at the <a href="https://github.com/IST-DASLab">Deep Algorithms and Systems Lab</a> &middot; Institute of Science and Technology Austria</sub>
</div>
```

## Family `mit/ast-finetuned-audioset-10-10-0.4593`

- Representative repo: https://huggingface.co/MIT/ast-finetuned-audioset-10-10-0.4593 (1,698,383 downloads)
- Other repos: none
- HF license tags in family: bsd-3-clause
- Current atlas tier (pre-audit): A
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

