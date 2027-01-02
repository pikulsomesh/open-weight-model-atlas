# License batch 80 (2027-01-02)

> For each model family below, classify into tiers A-E per 03_license_tiers.md (strict policy: debatable cases take the more conservative tier with a treatment_note). For each, output YAML: family, license_name, tier, conditions (list: mau_cap, attribution, naming_restriction, aup, maas_restriction, region_exclusion, output_use_restriction, copyleft_scope, non_commercial), the verbatim clause (<= 2 sentences) driving each condition, effective use-case verdicts (internal_tool, saas, on_device, finetune_redistribute, api_resale: allowed / conditional / prohibited / unclear), treatment_note, and confidence. Mark anything ambiguous E.

## Family `inclusionai/groovamusic`

- Representative repo: https://huggingface.co/inclusionAI/GroovaMusic (231 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: https://huggingface.co/inclusionAI/GroovaMusic/blob/main/LICENSE.txt
- Gated: no

### `LICENSE.txt` (verbatim)
Source: https://huggingface.co/inclusionAI/GroovaMusic/blob/main/LICENSE.txt

```text
============================================================================
GROOVAMUSIC ACADEMIC RESEARCH LICENSE
============================================================================

Copyright (c) 2026 Ant Group. All rights reserved.

Ant Group makes GroovaMusic available solely for non-commercial academic
research. Commercial use and production deployment of the Materials defined
in this Agreement are prohibited.

1. Scope
--------

"Materials" means the GroovaMusic Producer model weights, configuration files,
tokenizer files, inference documentation, and other files that Ant Group
makes available under this Agreement, but only to the extent that Ant Group
has the right to license them.

The Materials include original contributions by Ant Group to third-party works
only to the extent that those contributions may be separately licensed under
this Agreement. Third-party content is excluded as described in Section 5.

"You" means the individual or entity exercising rights under this Agreement.

2. Permission for non-commercial academic research
--------------------------------------------------

Subject to this Agreement, Ant Group grants you a worldwide, non-exclusive,
royalty-free license to use, reproduce, modify, and distribute the Materials,
in original or modified form, solely for non-commercial academic research.

Permitted research includes experiments, evaluation, comparison of systems,
and reproduction or verification of published findings. You may publish your
research methods and findings. Any Model Derivative remains subject to this
Agreement.

3. Prohibited uses
------------------

You must not:

(a) use the Materials or Model Derivatives for any commercial purpose,
    including selling, renting, licensing, offering paid access, or using
    them to develop, improve, test, or operate a product or service for
    commercial advantage;

(b) use the Materials or Model Derivatives in production, including a live
    service or routine operational workflow, whether or not a fee is charged;

(c) provide the Materials or Model Derivatives through a self-serve API,
    hosted inference endpoint, website, application, SDK, or other service
    whose purpose is to generate music or audio for others; or

(d) use the Materials, Model Derivatives, or Outputs to train, distill,
    fine-tune, or otherwise improve another artificial intelligence model,
    except for modifications that remain Model Derivatives of GroovaMusic.
    Training a model solely to detect AI-generated audio, verify provenance
    signals, or prevent spoofing is permitted.

These restrictions apply to original and modified copies. A research objective
does not authorize concurrent commercial or production use.

4. Redistribution
-----------------

You may share the Materials and Model Derivatives only for the purposes
allowed by Section 2 and subject to Section 3. You must include this license,
the copyright notice above, and all applicable third-party notices with every
copy or substantial portion that you distribute.

You must mark modified files with prominent notices stating that you changed
them. You may not sublicense the Materials or grant broader rights in them.

5. Third-party rights
---------------------

Third-party software, model weights, datasets, and other content remain
subject to the terms of their respective rights holders. This Agreement does
not grant rights in third-party content or limit rights granted under its
applicable license. You are responsible for obtaining any permissions required
for your use of third-party content.

Relevant upstream components include:

- BigVGAN and HiFi-GAN, MIT License
  https://github.com/NVIDIA/BigVGAN
  https://github.com/jik876/hifi-gan
- Snake, MIT License
  https://github.com/EdwardDixon/snake
- alias-free-torch, Apache License 2.0
  https://github.com/junjun3518/alias-free-torch
- julius, MIT License
  https://github.com/adefossez/julius
- VoxCPM, Apache License 2.0
  https://github.com/OpenBMB/VoxCPM
- Qwen2 and Transformers, Apache License 2.0
  https://github.com/QwenLM/Qwen2
  https://github.com/huggingface/transformers

The upstream licenses apply to their respective components. A reference or
link does not confer permission to copy, use, or redistribute third-party
music, lyrics, recordings, datasets, or model weights.

6. Reservation of rights
------------------------

Ant Group reserves all rights in the Materials that it does not expressly
grant under this Agreement. Nothing in this Agreement restricts any use
permitted by applicable law without permission from Ant Group.

7. Disclaimer of warranties
---------------------------

TO THE FULLEST EXTENT PERMITTED BY APPLICABLE LAW, THE MATERIALS ARE PROVIDED
"AS IS", WITHOUT WARRANTIES OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING
WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE, AND
NON-INFRINGEMENT.

8. Limitation of liability
--------------------------

TO THE FULLEST EXTENT PERMITTED BY APPLICABLE LAW, ANT GROUP AND THE AUTHORS
AND COPYRIGHT HOLDERS OF THE MATERIALS SHALL NOT BE LIABLE FOR ANY CLAIM,
DAMAGES, OR OTHER LIABILITY ARISING OUT OF OR IN CONNECTION WITH THE MATERIALS
OR THEIR USE, WHETHER IN CONTRACT, TORT, OR OTHERWISE.


```

### Model card: License section (verbatim)

```text
This model is released under the [GroovaMusic Academic Research License](./LICENSE.txt). Commercial use and production deployment are prohibited. Third-party components retain their respective upstream licenses.
```

## Family `openmoss-team/videogym-ltx-2.3`

- Representative repo: https://huggingface.co/OpenMOSS-Team/VideoGym-LTX-2.3 (222 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: https://huggingface.co/Lightricks/LTX-2.3/blob/main/LICENSE
- Gated: no

### `LICENSE` (verbatim)
Source: https://huggingface.co/OpenMOSS-Team/VideoGym-LTX-2.3/blob/main/LICENSE

```text

```

## Family `bananamind/bananamind-2.5-pro`

- Representative repo: https://huggingface.co/BananaMind/BananaMind-2.5-Pro (221 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: LICENSE
- Gated: no

### `LICENSE` (verbatim)
Source: https://huggingface.co/BananaMind/BananaMind-2.5-Pro/blob/main/LICENSE

```text
BananaMind Community License 1.0

Copyright (c) 2026 Banaxi-Tech
Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the “Software”), to deal
in the Software without restriction except as stated in Section 1 below,
including without limitation the rights to use, copy, modify, merge, publish,
distribute, sublicense, and/or sell copies of the Software, and to permit
persons to whom the Software is furnished to do so, subject to the following
conditions:

Section 1 — Commercial License Requirement.
If the Software (or any derivative work thereof) is used in a commercial
product or service that has more than 200,000 monthly active users, or more
than 500,000 US dollars (or the equivalent in other currencies) in monthly
revenue, you shall contact banaxitech@gmail.com and purchase a commercial
license from Banaxi-Tech. The permissions granted above terminate with respect
to that product or service if a commercial license is not obtained within 30
days of first exceeding either threshold.

Section 2 — Attribution.
The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED “AS IS”, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.

```

### Model card: License section (verbatim)

```text
This repository is released under the [BananaMind Community License 1.0](LICENSE). Commercial products or services exceeding either threshold in Section 1 require a separate commercial license from Banaxi-Tech.

The distillation teacher, [HuggingFaceTB/SmolLM2-360M](https://huggingface.co/HuggingFaceTB/SmolLM2-360M), is published under Apache 2.0. BananaMind-2.5-Pro retains the BananaMind student architecture and checkpoint license; teacher attribution and the exact teacher revision are recorded above.
```

## Family `skywork/skywork-o1-open-llama-3.1`

- Representative repo: https://huggingface.co/Skywork/Skywork-o1-Open-Llama-3.1-8B (221 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

### Model card: License section (verbatim)

```text
The community usage of Skywork models require Skywork Community License. The Skywork models support commercial use. If you plan to use the Skywork models or its derivatives for commercial purposes, you must abide by terms and conditions within Skywork Community License.
```

## Family `jahirrrr/klyra`

- Representative repo: https://huggingface.co/Jahirrrr/Klyra-350M-NPC (220 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `zhengmh/taro`

- Representative repo: https://huggingface.co/zhengmh/TaRO-8B (214 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `fastvideo/fastvideo-fasth3-trim-8-step`

- Representative repo: https://huggingface.co/FastVideo/FastVideo-FastH3-Trim-8-Step (209 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `bigscience/sgpt-bloom-7b1-msmarco`

- Representative repo: https://huggingface.co/bigscience/sgpt-bloom-7b1-msmarco (205 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `searchium-ai/clip4clip-webvid150k`

- Representative repo: https://huggingface.co/Searchium-ai/clip4clip-webvid150k (204 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `deepfile/embedder-100p`

- Representative repo: https://huggingface.co/deepfile/embedder-100p (197 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

