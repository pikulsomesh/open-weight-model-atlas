# License batch 41 (2026-12-04)

> For each model family below, classify into tiers A-E per 03_license_tiers.md (strict policy: debatable cases take the more conservative tier with a treatment_note). For each, output YAML: family, license_name, tier, conditions (list: mau_cap, attribution, naming_restriction, aup, maas_restriction, region_exclusion, output_use_restriction, copyleft_scope, non_commercial), the verbatim clause (<= 2 sentences) driving each condition, effective use-case verdicts (internal_tool, saas, on_device, finetune_redistribute, api_resale: allowed / conditional / prohibited / unclear), treatment_note, and confidence. Mark anything ambiguous E.

## Family `nvidia/segformer-b5-finetuned-cityscapes-1024-1024`

- Representative repo: https://huggingface.co/nvidia/segformer-b5-finetuned-cityscapes-1024-1024 (26,605 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

### Model card: License section (verbatim)

```text
The license for this model can be found [here](https://github.com/NVlabs/SegFormer/blob/master/LICENSE).
```

## Family `mihuai/turkish-stt`

- Representative repo: https://huggingface.co/mihuai/turkish-stt-66m-v2 (26,314 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: LICENSE
- Gated: no

### `LICENSE` (verbatim)
Source: https://huggingface.co/mihuai/turkish-stt-66m-v2/blob/main/LICENSE

```text
mihu Community License
Version 1.0

These terms govern all use of the turkish-stt and turkish-stt-66m-v2 materials released by mihu
("mihu", "Licensor"). By downloading, accessing, or otherwise using the Materials, you
("Licensee") accept and agree to be bound by this License.

1. DEFINITIONS
   1.1 "Materials" — the turkish-stt and turkish-stt-66m-v2 model weights, model card, and any
       accompanying code, documentation, or related artifacts released under this License.
   1.2 "Outputs" — anything produced by running the Materials.
   1.3 "Derivative" — any work created from, adapted from, or built upon the Materials.
   1.4 "Annual Revenue" — the combined worldwide gross revenue of Licensee together with
       its affiliates over the preceding twelve months.

2. COMMUNITY GRANT
   Provided Licensee's Annual Revenue stays below USD 500,000, and subject to every term
   below, Licensor grants Licensee a worldwide, non-exclusive, non-transferable,
   royalty-free, no-cost right to use, reproduce, and make Derivatives of the Materials.
   This covers, without limitation:
     (a) research and academic work;
     (b) personal and other non-commercial use;
     (c) commercial use within the revenue limit above, once any commercial-use
         registration that Licensor requires has been completed.

3. ABOVE THE THRESHOLD
   Once Licensee's Annual Revenue reaches USD 500,000 or more, no use is permitted under
   the Community Grant. Licensee must first secure a separate commercial agreement from
   mihu. Write to support@mihu.ai to arrange terms.

4. ATTRIBUTION
   Licensee shall (a) keep this License intact, together with any copyright or attribution
   notices, in a "NOTICE" file shipped alongside the Materials or any Derivative, and
   (b) show "Powered by mihu" clearly in any product, service, interface, or documentation
   that builds on the Materials or their Outputs.

5. RESTRICTIONS
   Licensee shall not:
     (a) use the Materials or Outputs to train, build, or refine any competing speech,
         foundational, or general-purpose AI model;
     (b) strip, hide, or modify any attribution or proprietary notice;
     (c) use the mihu name, logo, or marks beyond the attribution required in Section 4
         (no trademark rights are granted here);
     (d) use the Materials unlawfully or contrary to any Acceptable Use Policy that
         Licensor may publish;
     (e) sublicense, sell, or redistribute the Materials except where this License
         expressly allows it.

6. OWNERSHIP
   Between the parties, Licensor keeps all right, title, and interest in the Materials.
   Licensee holds the Derivatives it lawfully makes and the Outputs it generates, always
   subject to Licensor's rights in the underlying Materials. Nothing beyond the rights
   stated here is granted, by implication or otherwise.

7. NO WARRANTY
   THE MATERIALS ARE SUPPLIED "AS IS", WITH NO WARRANTY OF ANY KIND, WHETHER EXPRESS OR
   IMPLIED, INCLUDING ANY IMPLIED WARRANTY OF MERCHANTABILITY, FITNESS FOR A PARTICULAR
   PURPOSE, OR NON-INFRINGEMENT.

8. LIMITATION OF LIABILITY
   TO THE FULLEST EXTENT THE LAW ALLOWS, LICENSOR IS NOT LIABLE FOR ANY INDIRECT,
   INCIDENTAL, SPECIAL, CONSEQUENTIAL, OR EXEMPLARY DAMAGES CONNECTED TO THE MATERIALS OR
   THIS LICENSE.

9. TERMINATION
   This License ends automatically if (a) Licensee's Annual Revenue reaches or passes
   USD 500,000 without a commercial agreement in place, (b) Licensee breaches any term, or
   (c) Licensee brings litigation or a patent claim against Licensor over the Materials.
   On termination, Licensee must stop all use and delete every copy of the Materials. To
   keep using them, arrange a commercial agreement via support@mihu.ai.

10. GENERAL
   This License is the complete agreement covering the Materials. It is governed by the
   laws of Licensor's principal place of business, disregarding conflict-of-law rules.

© mihu. All rights reserved.

turkish-stt, turkish-stt-66m-v2 and the mihu Community License are provided by Hunters AI, operating
under the mihu brand. "mihu" is a trademark of Hunters AI.

```

### Model card: License section (verbatim)

```text
**mihu Community License** — see [`LICENSE`](LICENSE) for full terms.

---
```

## Family `nvidia/segformer-b1-finetuned-ade-512-512`

- Representative repo: https://huggingface.co/nvidia/segformer-b1-finetuned-ade-512-512 (26,271 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `huggingfacetb/smolvlm`

- Representative repo: https://huggingface.co/HuggingFaceTB/SmolVLM-Instruct (16,962 downloads)
- Other repos: HuggingFaceTB/SmolVLM-256M-Base, HuggingFaceTB/SmolVLM-500M-Base, HuggingFaceTB/SmolVLM-Base, HuggingFaceTB/SmolVLM-Instruct-DPO
- HF license tags in family: (none), apache-2.0
- Current atlas tier (pre-audit): A, E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

### Model card: License section (verbatim)

```text
SmolVLM is built upon [the shape-optimized SigLIP](https://huggingface.co/google/siglip-so400m-patch14-384) as image encoder and [SmolLM2](https://huggingface.co/HuggingFaceTB/SmolLM2-1.7B-Instruct) for text decoder part.

We release the SmolVLM checkpoints under the Apache 2.0 license.
```

## Family `funaudiollm/sensevoicesmall`

- Representative repo: https://huggingface.co/FunAudioLLM/SenseVoiceSmall (25,433 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: https://github.com/modelscope/FunASR/blob/main/MODEL_LICENSE
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `nvidia/locateanything`

- Representative repo: https://huggingface.co/nvidia/LocateAnything-3B (25,383 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: https://huggingface.co/nvidia/LocateAnything-3B/blob/main/LICENSE
- Gated: no

### `LICENSE` (verbatim)
Source: https://huggingface.co/nvidia/LocateAnything-3B/blob/main/LICENSE

```text
                                   NVIDIA License

1. Definitions

“Licensor” means any person or entity that distributes its Work.

“Work” means (a) the original work of authorship made available under this license, 
which may include software, documentation, or other files, and (b) any additions to or 
derivative works  thereof  that are made available under this license.

The terms “reproduce,” “reproduction,” “derivative works,” and “distribution” have the 
meaning as provided under U.S. copyright law; provided, however, that for the purposes 
of this license, derivative works shall not include works that remain separable from, or 
merely link (or bind by name) to the interfaces of, the Work.

Works are “made available” under this license by including in or with the Work either 
(a) a copyright notice referencing the applicability of this license to the Work, or 
(b) a copy of this license.

2. License Grant

2.1 Copyright Grant. Subject to the terms and conditions of this license, each Licensor 
grants to you a perpetual, worldwide, non-exclusive, royalty-free, copyright license to 
use, reproduce, prepare derivative works of, publicly display, publicly perform, 
sublicense and distribute its Work and any resulting derivative works in any form.

3. Limitations

3.1 Redistribution. You may reproduce or distribute the Work only if (a) you do so under 
this license, (b) you include a complete copy of this license with your distribution, 
and (c) you retain without modification any copyright, patent, trademark, or attribution 
notices that are present in the Work.

3.2 Derivative Works. You may specify that additional or different terms apply to the 
use, reproduction, and distribution of your derivative works of the Work (“Your Terms”) 
only if (a) Your Terms provide that the use limitation in Section 3.3 applies to your 
derivative works, and (b) you identify the specific derivative works that are subject 
to Your Terms. Notwithstanding Your Terms, this license (including the redistribution 
requirements in Section 3.1) will continue to apply to the Work itself.

3.3 Use Limitation. The Work and any derivative works thereof only may be used or 
intended for use non-commercially. Notwithstanding the foregoing, NVIDIA Corporation 
and its affiliates may use the Work and any derivative works commercially. As used 
herein, “non-commercially” means for research or evaluation purposes only.

3.4 Patent Claims. If you bring or threaten to bring a patent claim against any 
Licensor (including any claim, cross-claim or counterclaim in a lawsuit) to enforce any 
patents that you allege are infringed by any Work, then your rights under this license 
from such Licensor (including the grant in Section 2.1) will terminate immediately.

3.5 Trademarks. This license does not grant any rights to use any Licensor’s or its 
affiliates’ names, logos, or trademarks, except as necessary to reproduce the notices 
described in this license.

3.6 Termination. If you violate any term of this license, then your rights under this 
license (including the grant in Section 2.1) will terminate immediately.

4. Disclaimer of Warranty.

THE WORK IS PROVIDED “AS IS” WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, EITHER 
EXPRESS OR IMPLIED, INCLUDING WARRANTIES OR CONDITIONS OF MERCHANTABILITY, FITNESS FOR 
A PARTICULAR PURPOSE, TITLE OR NON-INFRINGEMENT. YOU BEAR THE RISK OF UNDERTAKING ANY 
ACTIVITIES UNDER THIS LICENSE. 

5. Limitation of Liability.

EXCEPT AS PROHIBITED BY APPLICABLE LAW, IN NO EVENT AND UNDER NO LEGAL THEORY, WHETHER 
IN TORT (INCLUDING NEGLIGENCE), CONTRACT, OR OTHERWISE SHALL ANY LICENSOR BE LIABLE TO 
YOU FOR DAMAGES, INCLUDING ANY DIRECT, INDIRECT, SPECIAL, INCIDENTAL, OR CONSEQUENTIAL 
DAMAGES ARISING OUT OF OR RELATED TO THIS LICENSE, THE USE OR INABILITY TO USE THE WORK 
(INCLUDING BUT NOT LIMITED TO LOSS OF GOODWILL, BUSINESS INTERRUPTION, LOST PROFITS OR 
DATA, COMPUTER FAILURE OR MALFUNCTION, OR ANY OTHER DAMAGES OR LOSSES), EVEN IF THE 
LICENSOR HAS BEEN ADVISED OF THE POSSIBILITY OF SUCH DAMAGES.


```

### Model card: License section (verbatim)

```text
This model is released under the [NVIDIA License](https://huggingface.co/nvidia/LocateAnything-3B/blob/main/LICENSE) for non-commercial use, which permits use, reproduction, and modification for **academic and non-profit research purposes only**. Commercial use is **not permitted**, except by NVIDIA and its affiliates. Redistribution must retain the license and all applicable copyright and attribution notices. The model is provided **“as is” without warranty of any kind**, and users assume all associated risks.

This model is built using components from third-party models with their respective licenses:
- Language model: [Qwen2.5-3B-Instruct](https://huggingface.co/Qwen/Qwen2.5-3B-Instruct) (Qwen Research License)
- Vision encoder: [MoonViT-SO-400M](https://huggingface.co/moonshotai/MoonViT-SO-400M) (MIT License)

Models are improved using Qwen.
```

## Family `lykon/anylora`

- Representative repo: https://huggingface.co/Lykon/AnyLoRA (25,027 downloads)
- Other repos: none
- HF license tags in family: creativeml-openrail-m
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `ricecake/krea-2-anime-tuned-turbo`

- Representative repo: https://huggingface.co/ricecake/Krea-2-Anime-tuned-Turbo (24,639 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: https://cdn.jsdelivr.net/gh/krea-ai/krea-2@db3984fbc6e13b34c0064990fc2d95ac64d00058/assets/hf_samples/LICENSE.pdf
- Gated: yes

### `LICENSE.pdf`: NOT FETCHED (gated or missing; set HF_TOKEN and accept the terms)
Link: https://huggingface.co/ricecake/Krea-2-Anime-tuned-Turbo/blob/main/LICENSE.pdf

### `NOTICE`: NOT FETCHED (gated or missing; set HF_TOKEN and accept the terms)
Link: https://huggingface.co/ricecake/Krea-2-Anime-tuned-Turbo/blob/main/NOTICE

### Model card: License section (verbatim)

```text
- Distributed under the [Krea 2 Community License Agreement](https://cdn.jsdelivr.net/gh/krea-ai/krea-2@db3984fbc6e13b34c0064990fc2d95ac64d00058/assets/hf_samples/LICENSE.pdf) (`LICENSE.pdf`; see `NOTICE`). This model is a modified derivative of the Krea Model and is neither an official Krea product nor endorsed by Krea.
- If you deploy this model, the license requires implementing content filters (§4.2), complying with the [Acceptable Use Policy](https://www.krea.ai/krea-2-use-policy), and disclosing AI-generated outputs where applicable (§4.3).
```

## Family `nvidia/nemotron-3.5-rerank`

- Representative repo: https://huggingface.co/nvidia/Nemotron-3.5-Rerank-8B-BF16 (18,815 downloads)
- Other repos: nvidia/Nemotron-3.5-Rerank-1B-BF16
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: https://openmdw.ai/license/1-1/
- Gated: no

### `LICENSE` (verbatim)
Source: https://huggingface.co/nvidia/Nemotron-3.5-Rerank-8B-BF16/blob/main/LICENSE

```text
All binary model files and source code files are licensed under the OpenMDW-1.1 License.

------------
Copyright (c) 2026 NVIDIA CORPORATION & AFFILIATES. All rights reserved.


OpenMDW License Agreement, version 1.1 (OpenMDW-1.1)

By exercising rights granted to you under this agreement, you accept and agree
to its terms.

As used in this agreement, "Model Materials" means the materials provided to
you under this agreement, consisting of: (1) one or more machine learning
models (including architecture and parameters); and (2) all related artifacts
(including associated data, documentation and software) that are provided to
you hereunder.

Subject to your compliance with this agreement, permission is hereby granted,
free of charge, to deal in the Model Materials without restriction, including
under all copyright, patent, database, and trade secret rights included or
embodied therein.

If you distribute any portion of the Model Materials, you shall retain in your
distribution (1) a copy of this agreement, and (2) all copyright notices and
other notices of origin included in the Model Materials that are applicable to
your distribution.

If you file, maintain, or voluntarily participate in a lawsuit against any
person or entity asserting that the Model Materials directly or indirectly
infringe any patent or copyright, then all rights and grants made to you
hereunder are terminated, unless that lawsuit was in response to a
corresponding lawsuit first brought against you.

This agreement does not impose any restrictions or obligations with respect to
any use, modification, or sharing of any outputs generated by using the Model
Materials.

THE MODEL MATERIALS ARE PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS
OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE, TITLE, NONINFRINGEMENT, ACCURACY, OR THE
ABSENCE OF LATENT OR OTHER DEFECTS OR ERRORS, WHETHER OR NOT DISCOVERABLE, ALL
TO THE GREATEST EXTENT PERMISSIBLE UNDER APPLICABLE LAW.

YOU ARE SOLELY RESPONSIBLE FOR (1) CLEARING RIGHTS OF OTHER PERSONS THAT MAY
APPLY TO THE MODEL MATERIALS OR ANY USE THEREOF, INCLUDING WITHOUT LIMITATION
ANY PERSON'S COPYRIGHTS OR OTHER RIGHTS INCLUDED OR EMBODIED IN THE MODEL
MATERIALS; (2) OBTAINING ANY NECESSARY CONSENTS, PERMISSIONS OR OTHER RIGHTS
REQUIRED FOR ANY USE OF THE MODEL MATERIALS; OR (3) PERFORMING ANY DUE
DILIGENCE OR UNDERTAKING ANY OTHER INVESTIGATIONS INTO THE MODEL MATERIALS OR
ANYTHING INCORPORATED OR EMBODIED THEREIN.

IN NO EVENT SHALL THE PROVIDERS OF THE MODEL MATERIALS BE LIABLE FOR ANY CLAIM,
DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR
OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE MODEL MATERIALS, THE
USE THEREOF OR OTHER DEALINGS THEREIN.
```

### `NOTICE` (verbatim)
Source: https://huggingface.co/nvidia/Nemotron-3.5-Rerank-8B-BF16/blob/main/NOTICE

```text
mistralai/Ministral-3-8B-Instruct-2512-BF16 is licensed under the Apache-2.0 License.

- You must cause any modified files to carry prominent notices stating that You changed the files.
- You must retain, in the Source form of any Derivative Works that You distribute, all copyright, patent, trademark, and attribution notices from the Source form of the Work, excluding those notices that do not pertain to any part of the Derivative Works.
- If the Work includes a "NOTICE" text file as part of its distribution, then any Derivative Works that You distribute must include a readable copy of the attribution notices contained within such NOTICE file, excluding those notices that do not pertain to any part of the Derivative Works, in at least one of the following places: within a NOTICE text file distributed as part of the Derivative Works; within the Source form or documentation, if provided along with the Derivative Works; or, within a display generated by the Derivative Works, if and wherever such third-party notices normally appear. The contents of the NOTICE file are for informational purposes only and do not modify the License. You may add Your own attribution notices within Derivative Works that You distribute, alongside or as an addendum to the NOTICE text from the Work, provided that such additional attribution notices cannot be construed as modifying the License.
```

### Model card: License section (verbatim)

```text
**Governing Download Terms:** Use of the model is governed by the [OpenMDW License Agreement, version 1.1 (OpenMDW-1.1)](https://openmdw.ai/license/1-1/). <br>
**Additional Information:** The [Ministral-3-8B-Instruct-2512-BF16](https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16) base model is governed by the [Apache License, Version 2.0](https://www.apache.org/licenses/LICENSE-2.0.txt).
```

## Family `xenova/llama2.c-stories15m`

- Representative repo: https://huggingface.co/Xenova/llama2.c-stories15M (24,072 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

