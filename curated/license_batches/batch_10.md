# License batch 10 (2026-12-01)

> For each model family below, classify into tiers A-E per 03_license_tiers.md (strict policy: debatable cases take the more conservative tier with a treatment_note). For each, output YAML: family, license_name, tier, conditions (list: mau_cap, attribution, naming_restriction, aup, maas_restriction, region_exclusion, output_use_restriction, copyleft_scope, non_commercial), the verbatim clause (<= 2 sentences) driving each condition, effective use-case verdicts (internal_tool, saas, on_device, finetune_redistribute, api_resale: allowed / conditional / prohibited / unclear), treatment_note, and confidence. Mark anything ambiguous E.

## Family `alibaba-nlp/gte-large-en-v1.5`

- Representative repo: https://huggingface.co/Alibaba-NLP/gte-large-en-v1.5 (1,835,823 downloads)
- Other repos: none
- HF license tags in family: apache-2.0
- Current atlas tier (pre-audit): A
- Card license_link: https://www.apache.org/licenses/LICENSE-2.0
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `systran/faster-whisper-small.en`

- Representative repo: https://huggingface.co/Systran/faster-whisper-small.en (1,829,622 downloads)
- Other repos: none
- HF license tags in family: mit
- Current atlas tier (pre-audit): A
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `deepseek-ai/deepseek-ocr`

- Representative repo: https://huggingface.co/deepseek-ai/DeepSeek-OCR (1,815,122 downloads)
- Other repos: none
- HF license tags in family: mit
- Current atlas tier (pre-audit): A
- Card license_link: https://opensource.org/license/mit
- Gated: no

### `LICENSE`: standard mit text, not copied (spot-check that it is unmodified): https://huggingface.co/deepseek-ai/DeepSeek-OCR/blob/main/LICENSE

## Family `baai/bge-reranker-large`

- Representative repo: https://huggingface.co/BAAI/bge-reranker-large (1,779,434 downloads)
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

## Family `timm/resnet18.a1-in1k`

- Representative repo: https://huggingface.co/timm/resnet18.a1_in1k (1,775,074 downloads)
- Other repos: none
- HF license tags in family: apache-2.0
- Current atlas tier (pre-audit): A
- Card license_link: https://www.apache.org/licenses/LICENSE-2.0
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `jhgan/ko-sroberta-multitask`

- Representative repo: https://huggingface.co/jhgan/ko-sroberta-multitask (1,724,473 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: https://huggingface.co/docs/hub/repositories-licenses
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `systran/faster-whisper-large-v3`

- Representative repo: https://huggingface.co/Systran/faster-whisper-large-v3 (1,710,587 downloads)
- Other repos: none
- HF license tags in family: mit
- Current atlas tier (pre-audit): A
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `sentence-transformers/paraphrase-minilm-l6-v2`

- Representative repo: https://huggingface.co/sentence-transformers/paraphrase-MiniLM-L6-v2 (1,706,669 downloads)
- Other repos: none
- HF license tags in family: apache-2.0
- Current atlas tier (pre-audit): A
- Card license_link: https://www.apache.org/licenses/LICENSE-2.0
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `kindlingai/glm-5.3-exlr8-k2-k3-k4`

- Representative repo: https://huggingface.co/kindlingai/glm-5.3-exlr8-k2-k3-k4 (1,698,868 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: LICENSE
- Gated: no

### `LICENSE` (verbatim)
Source: https://huggingface.co/kindlingai/glm-5.3-exlr8-k2-k3-k4/blob/main/LICENSE

```text
GLM-5.3 · exlr8 (K2/K3/K4)

These weights are a quantization of Z.ai's GLM-5.3 and remain subject to the
GLM-5.3 License, reproduced in full below as its first condition requires.
Its conditions, including the security review in condition 2, apply to this
quantization as a derivative work.

The parts this quantization adds (the exlr8 v2 packing, manifests and error
tables) are also offered under the Creative Commons Attribution 4.0
International licence (CC BY 4.0):

https://creativecommons.org/licenses/by/4.0/deed.en

Redistribution and modification with attribution are permitted. CC BY 4.0
does not remove or relax any condition of the GLM-5.3 License.

The format's three exllamav3-derived primitives (the mcg trellis codebook,
the 128x128 Hadamard matrix and the tile packing order) come from exllamav3
(https://github.com/turboderp-org/exllamav3) under its MIT licence.

Source of the text below: https://huggingface.co/zai-org/GLM-5.3/blob/main/LICENSE

--------------------------------------------------------------------------------

GLM-5.3 License

Copyright (c) 2026 Z.AI

Permission is hereby granted, free of charge, to any person or entity (the "Licensee") obtaining a copy of this software — including the model weights, parameters, configuration files, inference and training code, and associated documentation (collectively, the "Software") — to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software; to run, deploy, fine-tune, or otherwise modify the Software and create derivative works from it; and to permit persons to whom the Software is furnished to do so, subject to the following conditions:

1. The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software. The Licensee's use of the Software must comply with applicable laws and regulations.

2. "Model as a Service" means giving a third party access to language model inference or fine-tuning (e.g., via API) in a manner that allows such third party to exercise meaningful control over the inputs, parameters, or training data. This does not include (a) end-user products with model capabilities solely embedded within specific features or harnesses, or (b) mere relaying of requests to models hosted by others.
If the Licensee or any of its affiliates operates a Model as a Service business, and the aggregate revenue of the Licensee and its affiliates exceeds 10 billion US dollars (or the equivalent in other currencies) in total over any consecutive 12 months, the Licensee must pass Z.AI's security review before using the Software or its derivative works for any commercial purpose. The scope and method of the security review shall be reasonably determined by Z.AI.

3. THE SOFTWARE AND ANY OUTPUT AND RESULTS THEREFROM ARE PROVIDED ON AN "AS IS" BASIS, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL Z.AI OR ITS AFFILIATES OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.

For any questions regarding this license, please contact glmlicense@z.ai.

-----

版权所有 (c) 2026 Z.AI

特此免费授予任何获得本软件副本的个人或实体（"被许可方"）——包括模型权重、参数、配置文件、推理和训练代码及相关文档（统称"软件"）——不受限制地处理本软件的权利，包括但不限于：使用、复制、修改、合并、发布、分发、再许可和/或销售软件副本；运行、部署、微调或以其他方式修改软件并创建衍生作品；以及允许获得软件的其他人行使上述权利，但须遵守以下条件：

1. 上述版权声明和本许可声明应包含在软件的所有副本或实质性部分中。被许可方对软件的使用必须符合适用法律法规。

2. "模型即服务"指以允许第三方对输入、参数或训练数据行使实质性控制的方式，向第三方提供语言模型推理或微调服务（如通过API）。不包括：(a) 模型能力仅嵌入特定功能或框架中的终端用户产品，或(b) 单纯转发请求至他人托管的模型。
若被许可方或其关联方运营"模型即服务"业务，且被许可方及关联方在任意连续12个月内累计总收入超过100亿美元（或等值其他货币），则被许可方在使用软件或其衍生作品进行任何商业用途之前，须通过Z.AI的安全审查。安全审查的范围和方式由Z.AI合理确定。

3. 软件及其任何输出和结果均按"现状"提供，不附带任何形式的保证，无论是明示还是暗示，包括但不限于适销性、特定用途适用性和不侵权的保证。在任何情况下，Z.AI或其关联方或版权持有人均不对任何索赔、损害或其他责任承担责任，无论该责任是基于合同、侵权或其他方式，因软件或使用软件而产生或与之相关。

如对本许可有任何疑问，请联系 glmlicense@z.ai。

```

## Family `mit/ast-finetuned-audioset-10-10-0.4593`

- Representative repo: https://huggingface.co/MIT/ast-finetuned-audioset-10-10-0.4593 (1,666,884 downloads)
- Other repos: none
- HF license tags in family: bsd-3-clause
- Current atlas tier (pre-audit): A
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

