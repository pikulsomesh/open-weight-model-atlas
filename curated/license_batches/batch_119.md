# License batch 119 (2026-12-16)

> For each model family below, classify into tiers A-E per 03_license_tiers.md (strict policy: debatable cases take the more conservative tier with a treatment_note). For each, output YAML: family, license_name, tier, conditions (list: mau_cap, attribution, naming_restriction, aup, maas_restriction, region_exclusion, output_use_restriction, copyleft_scope, non_commercial), the verbatim clause (<= 2 sentences) driving each condition, effective use-case verdicts (internal_tool, saas, on_device, finetune_redistribute, api_resale: allowed / conditional / prohibited / unclear), treatment_note, and confidence. Mark anything ambiguous E.

## Family `riffusion/riffusion-model-v1`

- Representative repo: https://huggingface.co/riffusion/riffusion-model-v1 (636 downloads)
- Other repos: none
- HF license tags in family: creativeml-openrail-m
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `oyildirim/cyberstrike-offsec`

- Representative repo: https://huggingface.co/oyildirim/CyberStrike-OffSec-35B (630 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `adit-jain/soccana`

- Representative repo: https://huggingface.co/Adit-jain/soccana (626 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `crumb/bloom`

- Representative repo: https://huggingface.co/crumb/bloom-560m-RLHF-SD2-prompter-aesthetic (611 downloads)
- Other repos: none
- HF license tags in family: bigscience-bloom-rail-1.0
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `nvidia/opencodereasoning-nemotron-1.1`

- Representative repo: https://huggingface.co/nvidia/OpenCodeReasoning-Nemotron-1.1-32B (605 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

### `LICENSE` (verbatim)
Source: https://huggingface.co/nvidia/OpenCodeReasoning-Nemotron-1.1-32B/blob/main/LICENSE

```text
/*
 * SPDX-FileCopyrightText: Copyright (c) 2025 NVIDIA CORPORATION & AFFILIATES. All rights reserved.
 * SPDX-License-Identifier: Apache-2.0
 *
 * Licensed under the Apache License, Version 2.0 (the "License");
 * you may not use this file except in compliance with the License.
 * You may obtain a copy of the License at
 *
 * http://www.apache.org/licenses/LICENSE-2.0
 *
 * Unless required by applicable law or agreed to in writing, software
 * distributed under the License is distributed on an "AS IS" BASIS,
 * WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
 * See the License for the specific language governing permissions and
 * limitations under the License.
 */
```

### Model card: License section (verbatim)

```text
GOVERNING TERMS: Use of this model is governed by the [NVIDIA Open Model License Agreement](https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/). Additional Information: [Apache License Version 2.0](https://huggingface.co/Qwen/Qwen2.5-32B/blob/main/LICENSE).
```

## Family `opengvlab/internvl2-llama3`

- Representative repo: https://huggingface.co/OpenGVLab/InternVL2-Llama3-76B (587 downloads)
- Other repos: none
- HF license tags in family: llama3
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

### Model card: License section (verbatim)

```text
This project is released under the MIT License. This project uses the pre-trained Hermes-2-Theta-Llama-3-70B as a component, which is licensed under the Llama 3 Community License.
```

## Family `erayyapagci/balbal-v2-manas`

- Representative repo: https://huggingface.co/erayyapagci/balbal-v2-manas (584 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: LICENSE
- Gated: no

### `LICENSE` (verbatim)
Source: https://huggingface.co/erayyapagci/balbal-v2-manas/blob/main/LICENSE

```text
balbal Community License 1.1

Copyright (c) 2026 Eray Yapağcı

This license covers the balbal-v2-manas model: its weights, tokenizer, language
model and configuration files (together, the "Model"). The inference and
training code at https://github.com/erayyap/balbal is licensed separately
under the Apache License 2.0 and is not covered by this license.

In short: anyone may use the Model for research and other non-commercial
purposes. Small businesses may also use it commercially, including to build
and sell speech products, as long as those products show "Powered by
balbal". Commercial use by larger or investor-funded companies needs a
separate license. This summary is for convenience; the terms below govern.


1. Definitions

"You" means the individual or organization using the Model, together with
its Affiliates.

"Affiliate" means any entity that controls, is controlled by, or is under
common control with You.

"Derivative" means any modified version of the Model, including fine-tuned,
quantized, pruned, merged or converted versions, and any model trained or
distilled from the Model's weights.

"Commercial Use" means any use intended for, or directed toward, commercial
advantage or monetary compensation.

"Speech Product" means any product, service, API, platform, software or
device, offered or provided to others, of which speech recognition,
transcription, captioning, voice agents or other voice AI is a substantial
part.


2. Non-commercial use

You may use, copy, modify and run the Model and Derivatives for any
non-commercial purpose, including research, evaluation, education and
personal projects, and you may share the Model and Derivatives under
Section 5.


3. Small business commercial use

You may also make Commercial Use of the Model and Derivatives, free of
charge, if all of the following are true:

  (a) Revenue: Your total gross revenue in the previous 12 months was less
      than US$1,000,000 (or the equivalent in other currencies);

  (b) Size: fewer than 25 people work for You, counting employees and
      contractors; and

  (c) Funding: You have raised less than US$250,000 in total from outside
      investors, including equity, SAFEs, convertible notes and similar
      instruments. Government grants and ordinary bank loans do not count.

This includes using the Model to run Your own business, for example to
transcribe, answer or talk with Your own customers, and building, offering
and selling a Speech Product to others, such as a transcription app, a
speech recognition API or a voice assistant, subject to Section 6.


4. Uses outside this license

This license grants rights only for the uses in Sections 2 and 3; any other
use of the Model or a Derivative is outside its scope. In particular,
Commercial Use by anyone who does not meet all the conditions in Section 3,
including offering a Speech Product, requires a separate license from the
copyright holder.

If You stop meeting the conditions in Section 3, You have 60 days to end
the Commercial Use or obtain a separate license.


5. Sharing

You may redistribute the Model and Derivatives only under this license. You
must:

  (a) include a copy of this license;

  (b) keep this notice: "balbal-v2-manas by Eray Yapağcı, licensed under the
      balbal Community License 1.1"; and

  (c) state that You modified the Model, if You did.

The encoder was initialized from NVIDIA's stt_en_fastconformer_ctc_large
(CC BY 4.0, https://huggingface.co/nvidia/stt_en_fastconformer_ctc_large).
Keep this notice as well.


6. Attribution

If You use the Model or a Derivative in a product, service or publication,
give reasonable credit, for example "Speech recognition by balbal-v2-manas
(Eray Yapağcı)", in Your documentation, about page or credits.

If You offer a Speech Product that uses the Model or a Derivative, You must
also show the notice "Powered by balbal", linked to
https://github.com/erayyap/balbal where links are possible:

  (a) in a visible place on the product's website or app, such as its main
      page, footer, pricing page or about page; and

  (b) in its API or developer documentation, if it has any.


7. Termination

Your rights under this license end automatically if You break it. They are
reinstated if You fix the breach within 30 days after You become aware of
it, unless the copyright holder has notified You in writing that this is
not the first time.


8. No warranty and limitation of liability

THE MODEL IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR
PURPOSE AND NON-INFRINGEMENT. IN NO EVENT SHALL THE COPYRIGHT HOLDER BE
LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY ARISING FROM, OUT OF OR IN
CONNECTION WITH THE MODEL OR ITS USE.


9. Earlier versions

Copies of the Model obtained under the Creative Commons
Attribution-NonCommercial 4.0 International license before the balbal
Community License was published may continue to be used under those terms.
Copies obtained under the balbal Community License 1.0 may be used under
that version or, at Your option, under this one.

```

### Model card: License section (verbatim)

```text
The weights, tokenizer and language model in this repository are released under the **balbal Community License 1.1** (see `LICENSE`):

- **Free for research and any non-commercial use**, including fine-tuning and sharing adapted versions.
- **Free for small businesses' commercial use**: under US$1M revenue in the last 12 months, fewer than 25 people and under US$250k
  raised from outside investors. This includes running your own business (for example on your own customer calls) and building and
  selling speech products on balbal-v2-manas, such as a transcription app, a speech recognition API or a voice assistant, as long
  as the product shows **"Powered by balbal"** (linked to [github.com/erayyap/balbal](https://github.com/erayyap/balbal)) on its
  website or app and in its API docs.
- **Larger companies:** commercial use above these limits needs a separate license.

The code in [github.com/erayyap/balbal](https://github.com/erayyap/balbal) is licensed separately under Apache 2.0.

The encoder was initialized from NVIDIA's [stt_en_fastconformer_ctc_large](https://huggingface.co/nvidia/stt_en_fastconformer_ctc_large)
(CC BY 4.0).
```

## Family `tencentarc/arc-hunyuan-video`

- Representative repo: https://huggingface.co/TencentARC/ARC-Hunyuan-Video-7B (577 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

### `LICENSE` (verbatim)
Source: https://huggingface.co/TencentARC/ARC-Hunyuan-Video-7B/blob/main/LICENSE

```text
Tencent is pleased to support the open source community by making ARC-Hunyuan-Video-7B available.

Copyright (C) 2025 Tencent. All rights reserved. 

ARC-Hunyuan-Video-7B is licensed under the License Terms of ARC-Hunyuan-Video-7B. 

For avoidance of doubts, ARC-Hunyuan-Video-7B refers to the parameters and the weights made publicly available by Tencent in accordance with ARC-Hunyuan-Video-7B in this repository.

License Terms of ARC-Hunyuan-Video-7B:
--------------------------------------------------------------------
Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the "Software"), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:

- You agree to use the ARC-Hunyuan-Video-7B only for academic purposes, and refrain from using it for any commercial or production purposes under any circumstances.

- The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.

```

## Family `freedomintelligence/openpangu-embedded`

- Representative repo: https://huggingface.co/FreedomIntelligence/openPangu-Embedded-1B (564 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: https://ai.gitcode.com/ascend-tribe/openpangu-embedded-1b-model/blob/main/LICENSE
- Gated: no

### `LICENSE` (verbatim)
Source: https://huggingface.co/FreedomIntelligence/openPangu-Embedded-1B/blob/main/LICENSE

```text
OPENPANGU MODEL LICENSE AGREEMENT VERSION 1.0

This OPENPANGU MODEL LICENSE AGREEMENT VERSION 1.0 (the "Agreement") is a legal agreement between You and Huawei Technologies Co., Ltd. ("Huawei", "We" or "Us"), and it governs Your reproducing, use, modification, and distribution of openPangu as made available by Huawei under this Agreement. 

By using, reproducing, modifying, distributing, performing or displaying any portion or element of openPangu, or otherwise accepting the terms of this Agreement, You agree to be bound by this Agreement.

1.	Definitions. 
1.1.	“openPangu” or “Model” means openPangu large language models and software, including trained model weights, parameters (including optimizer states), accompanying source code and scripts released under this Agreement. 
1.2.	“Derivative Model” means all (1) modifications to the Model, (2) works based on the Model, and (3) any other derivative works of the Model. For clarity, information or content results from operating or otherwise using the Model is not a Derivative Model. 
1.3.	“You” or “Your” means an individual or Legal Entity exercising permissions granted by this Agreement and/or using the Model for any purpose.
1.4.	“Third Party” or “Third Parties” means individuals or legal entities that are not under common control with Us or You.

2.	License Grant. Subject to Your full compliance with the terms and conditions of this Agreement, We hereby grant to You a perpetual, worldwide, non-exclusive, non-transferable, no-charge, royalty-free license (except as stated in Section 3) to use, reproduce, modify, and distribute the Model. 

3.	Conditions for License Grant. You represent and warrant that You will not, access, download, install, run, deploy, integrate, modify, or otherwise use the Model, directly or indirectly, within the European Union.


4.	Redistribution. 
4.1.	If You distribute the Model or Derivative Model, You shall retain in Your distribution (1) a copy of this agreement, and (2) all copyright notices and other notices of origin included in the Model that are applicable to Your distribution.
4.2.	Further, if You distribute or make available to Third Parties a product or service (including another AI model) based on the Model, You are required to (1) display the acknowledgement “Powered by openPangu” and (2) include a trademark notice “openPangu is a trademark of Huawei Technologies Co., Ltd.” on related webpages, user manuals, product documentations or other advertising materials mentioning features of the Model.
4.3.	You may add Your own copyright statement to Your modifications and may provide additional or different license terms and conditions for use, reproduction, or distribution of Your modifications, or for Derivative Model made by You as a whole, provided Your use, reproduction, and distribution of the Model otherwise complies with the terms and conditions of this Agreement.

5.	Ownership. We do not claim ownership to any information or content generated using the Model or Derivative Model that are made by You. You are solely responsible for evaluating the accuracy and appropriateness of such information or content for Your use case.

6.	Trademarks. This License does not grant permission to use the trade names, trademarks, service marks, or product names of Huawei, except as required for complying with Section 4.2.

7.	Indemnity. You will indemnify and hold harmless Huawei from and against any claim by any third party arising out of or related to Your use or distribution of the Model or Derivative Model made by You (e.g. a violation against Section 3). For avoidance of doubt, “third party” in this clause include supervisory authorities.

8.	THE MODEL IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE, TITLE, NONINFRINGEMENT, ACCURACY, OR THE ABSENCE OF LATENT OR OTHER DEFECTS OR ERRORS, WHETHER OR NOT DISCOVERABLE, ALL TO THE GREATEST EXTENT PERMISSIBLE UNDER APPLICABLE LAW.

9.	IN NO EVENT SHALL WE BE LIABLE TO YOU FOR ANY DAMAGES, INCLUDING, BUT NOT LIMITED TO ANY DIRECT, OR INDIRECT, SPECIAL OR CONSEQUENTIAL DAMAGES ARISING FROM YOUR USE OR INABILITY TO USE THE MODEL, IN WHOLE OR IN PART, NO MATTER HOW IT’S CAUSED OR THE LEGAL THEORY IT IS BASED ON, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGES.


END OF THE TERMS AND CONDITIONS

```

## Family `keremberke/yolov8m-protective-equipment-detection`

- Representative repo: https://huggingface.co/keremberke/yolov8m-protective-equipment-detection (561 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

