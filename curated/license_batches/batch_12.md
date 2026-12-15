# License batch 12 (2026-12-15)

> For each model family below, classify into tiers A-E per 03_license_tiers.md (strict policy: debatable cases take the more conservative tier with a treatment_note). For each, output YAML: family, license_name, tier, conditions (list: mau_cap, attribution, naming_restriction, aup, maas_restriction, region_exclusion, output_use_restriction, copyleft_scope, non_commercial), the verbatim clause (<= 2 sentences) driving each condition, effective use-case verdicts (internal_tool, saas, on_device, finetune_redistribute, api_resale: allowed / conditional / prohibited / unclear), treatment_note, and confidence. Mark anything ambiguous E.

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

## Family `eleutherai/pythia`

- Representative repo: https://huggingface.co/EleutherAI/pythia-70m-deduped (599,422 downloads)
- Other repos: EleutherAI/pythia-14m, EleutherAI/pythia-160m, EleutherAI/pythia-410m, EleutherAI/pythia-1.4b, EleutherAI/pythia-160m-deduped, EleutherAI/pythia-1b, EleutherAI/pythia-410m-deduped, EleutherAI/pythia-2.8b, EleutherAI/pythia-6.9b, EleutherAI/pythia-14m-deduped, EleutherAI/pythia-1.4b-deduped
- HF license tags in family: apache-2.0
- Current atlas tier (pre-audit): A
- Card license_link: https://www.apache.org/licenses/LICENSE-2.0
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `intfloat/e5-small-v2`

- Representative repo: https://huggingface.co/intfloat/e5-small-v2 (1,579,381 downloads)
- Other repos: none
- HF license tags in family: mit
- Current atlas tier (pre-audit): A
- Card license_link: https://opensource.org/license/mit
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `timm/resnet50.a1-in1k`

- Representative repo: https://huggingface.co/timm/resnet50.a1_in1k (1,579,377 downloads)
- Other repos: none
- HF license tags in family: apache-2.0
- Current atlas tier (pre-audit): A
- Card license_link: https://www.apache.org/licenses/LICENSE-2.0
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `deepseek-ai/deepseek-r1-distill-qwen`

- Representative repo: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-32B (721,769 downloads)
- Other repos: deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B, deepseek-ai/DeepSeek-R1-Distill-Qwen-7B, deepseek-ai/DeepSeek-R1-Distill-Qwen-14B
- HF license tags in family: mit
- Current atlas tier (pre-audit): A
- Card license_link: https://opensource.org/license/mit
- Gated: no

### `LICENSE`: standard mit text, not copied (spot-check that it is unmodified): https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-32B/blob/main/LICENSE

## Family `baai/bge-small-zh-v1.5`

- Representative repo: https://huggingface.co/BAAI/bge-small-zh-v1.5 (1,542,208 downloads)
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

## Family `bvra/megadescriptor-t-224`

- Representative repo: https://huggingface.co/BVRA/MegaDescriptor-T-224 (1,497,442 downloads)
- Other repos: none
- HF license tags in family: cc-by-nc-4.0
- Current atlas tier (pre-audit): D
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

