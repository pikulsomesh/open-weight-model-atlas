# License batch 82 (2026-12-18)

> For each model family below, classify into tiers A-E per 03_license_tiers.md (strict policy: debatable cases take the more conservative tier with a treatment_note). For each, output YAML: family, license_name, tier, conditions (list: mau_cap, attribution, naming_restriction, aup, maas_restriction, region_exclusion, output_use_restriction, copyleft_scope, non_commercial), the verbatim clause (<= 2 sentences) driving each condition, effective use-case verdicts (internal_tool, saas, on_device, finetune_redistribute, api_resale: allowed / conditional / prohibited / unclear), treatment_note, and confidence. Mark anything ambiguous E.

## Family `shenzhi-wang/gemma-2`

- Representative repo: https://huggingface.co/shenzhi-wang/Gemma-2-9B-Chinese-Chat (3,967 downloads)
- Other repos: none
- HF license tags in family: gemma
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `huihui-ai/llama-3.2`

- Representative repo: https://huggingface.co/huihui-ai/Llama-3.2-3B-Instruct-abliterated (3,964 downloads)
- Other repos: none
- HF license tags in family: llama3.2
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

### `LICENSE.txt` (verbatim)
Source: https://huggingface.co/huihui-ai/Llama-3.2-3B-Instruct-abliterated/blob/main/LICENSE.txt

```text
LLAMA 3.2 COMMUNITY LICENSE AGREEMENT
Llama 3.2 Version Release Date: September 25, 2024

“Agreement” means the terms and conditions for use, reproduction, distribution 
and modification of the Llama Materials set forth herein.

“Documentation” means the specifications, manuals and documentation accompanying Llama 3.2
distributed by Meta at https://llama.meta.com/doc/overview.

“Licensee” or “you” means you, or your employer or any other person or entity (if you are 
entering into this Agreement on such person or entity’s behalf), of the age required under
applicable laws, rules or regulations to provide legal consent and that has legal authority
to bind your employer or such other person or entity if you are entering in this Agreement
on their behalf.

“Llama 3.2” means the foundational large language models and software and algorithms, including
machine-learning model code, trained model weights, inference-enabling code, training-enabling code,
fine-tuning enabling code and other elements of the foregoing distributed by Meta at 
https://www.llama.com/llama-downloads.

“Llama Materials” means, collectively, Meta’s proprietary Llama 3.2 and Documentation (and 
any portion thereof) made available under this Agreement.

“Meta” or “we” means Meta Platforms Ireland Limited (if you are located in or, 
if you are an entity, your principal place of business is in the EEA or Switzerland) 
and Meta Platforms, Inc. (if you are located outside of the EEA or Switzerland). 


By clicking “I Accept” below or by using or distributing any portion or element of the Llama Materials,
you agree to be bound by this Agreement.


1. License Rights and Redistribution.

    a. Grant of Rights. You are granted a non-exclusive, worldwide, 
non-transferable and royalty-free limited license under Meta’s intellectual property or other rights 
owned by Meta embodied in the Llama Materials to use, reproduce, distribute, copy, create derivative works 
of, and make modifications to the Llama Materials.  

    b. Redistribution and Use.  

        i. If you distribute or make available the Llama Materials (or any derivative works thereof), 
or a product or service (including another AI model) that contains any of them, you shall (A) provide
a copy of this Agreement with any such Llama Materials; and (B) prominently display “Built with Llama”
on a related website, user interface, blogpost, about page, or product documentation. If you use the
Llama Materials or any outputs or results of the Llama Materials to create, train, fine tune, or
otherwise improve an AI model, which is distributed or made available, you shall also include “Llama”
at the beginning of any such AI model name.

        ii. If you receive Llama Materials, or any derivative works thereof, from a Licensee as part
of an integrated end user product, then Section 2 of this Agreement will not apply to you. 

        iii. You must retain in all copies of the Llama Materials that you distribute the 
following attribution notice within a “Notice” text file distributed as a part of such copies: 
“Llama 3.2 is licensed under the Llama 3.2 Community License, Copyright © Meta Platforms,
Inc. All Rights Reserved.”

        iv. Your use of the Llama Materials must comply with applicable laws and regulations
(including trade compliance laws and regulations) and adhere to the Acceptable Use Policy for
the Llama Materials (available at https://www.llama.com/llama3_2/use-policy), which is hereby 
incorporated by reference into this Agreement.
  
2. Additional Commercial Terms. If, on the Llama 3.2 version release date, the monthly active users
of the products or services made available by or for Licensee, or Licensee’s affiliates, 
is greater than 700 million monthly active users in the preceding calendar month, you must request 
a license from Meta, which Meta may grant to you in its sole discretion, and you are not authorized to
exercise any of the rights under this Agreement unless or until Meta otherwise expressly grants you such rights.

3. Disclaimer of Warranty. UNLESS REQUIRED BY APPLICABLE LAW, THE LLAMA MATERIALS AND ANY OUTPUT AND 
RESULTS THEREFROM ARE PROVIDED ON AN “AS IS” BASIS, WITHOUT WARRANTIES OF ANY KIND, AND META DISCLAIMS
ALL WARRANTIES OF ANY KIND, BOTH EXPRESS AND IMPLIED, INCLUDING, WITHOUT LIMITATION, ANY WARRANTIES
OF TITLE, NON-INFRINGEMENT, MERCHANTABILITY, OR FITNESS FOR A PARTICULAR PURPOSE. YOU ARE SOLELY RESPONSIBLE
FOR DETERMINING THE APPROPRIATENESS OF USING OR REDISTRIBUTING THE LLAMA MATERIALS AND ASSUME ANY RISKS ASSOCIATED
WITH YOUR USE OF THE LLAMA MATERIALS AND ANY OUTPUT AND RESULTS.

4. Limitation of Liability. IN NO EVENT WILL META OR ITS AFFILIATES BE LIABLE UNDER ANY THEORY OF LIABILITY, 
WHETHER IN CONTRACT, TORT, NEGLIGENCE, PRODUCTS LIABILITY, OR OTHERWISE, ARISING OUT OF THIS AGREEMENT, 
FOR ANY LOST PROFITS OR ANY INDIRECT, SPECIAL, CONSEQUENTIAL, INCIDENTAL, EXEMPLARY OR PUNITIVE DAMAGES, EVEN 
IF META OR ITS AFFILIATES HAVE BEEN ADVISED OF THE POSSIBILITY OF ANY OF THE FOREGOING.

5. Intellectual Property.

    a. No trademark licenses are granted under this Agreement, and in connection with the Llama Materials, 
neither Meta nor Licensee may use any name or mark owned by or associated with the other or any of its affiliates, 
except as required for reasonable and customary use in describing and redistributing the Llama Materials or as 
set forth in this Section 5(a). Meta hereby grants you a license to use “Llama” (the “Mark”) solely as required 
to comply with the last sentence of Section 1.b.i. You will comply with Meta’s brand guidelines (currently accessible 
at https://about.meta.com/brand/resources/meta/company-brand/). All goodwill arising out of your use of the Mark 
will inure to the benefit of Meta.

    b. Subject to Meta’s ownership of Llama Materials and derivatives made by or for Meta, with respect to any
    derivative works and modifications of the Llama Materials that are made by you, as between you and Meta,
    you are and will be the owner of such derivative works and modifications.

    c. If you institute litigation or other proceedings against Meta or any entity (including a cross-claim or
    counterclaim in a lawsuit) alleging that the Llama Materials or Llama 3.2 outputs or results, or any portion
    of any of the foregoing, constitutes infringement of intellectual property or other rights owned or licensable
    by you, then any licenses granted to you under this Agreement shall terminate as of the date such litigation or
    claim is filed or instituted. You will indemnify and hold harmless Meta from and against any claim by any third
    party arising out of or related to your use or distribution of the Llama Materials.

6. Term and Termination. The term of this Agreement will commence upon your acceptance of this Agreement or access
to the Llama Materials and will continue in full force and effect until terminated in accordance with the terms
and conditions herein. Meta may terminate this Agreement if you are in breach of any term or condition of this
Agreement. Upon termination of this Agreement, you shall delete and cease use of the Llama Materials. Sections 3,
4 and 7 shall survive the termination of this Agreement. 

7. Governing Law and Jurisdiction. This Agreement will be governed and construed under the laws of the State of 
California without regard to choice of law principles, and the UN Convention on Contracts for the International
Sale of Goods does not apply to this Agreement. The courts of California shall have exclusive jurisdiction of
any dispute arising out of this Agreement. 
```

### `USE_POLICY.md` (verbatim)
Source: https://huggingface.co/huihui-ai/Llama-3.2-3B-Instruct-abliterated/blob/main/USE_POLICY.md

```text
**Llama 3.2** **Acceptable Use Policy**

Meta is committed to promoting safe and fair use of its tools and features, including Llama 3.2. If you access or use Llama 3.2, you agree to this Acceptable Use Policy (“**Policy**”). The most recent copy of this policy can be found at [https://www.llama.com/llama3_2/use-policy](https://www.llama.com/llama3_2/use-policy).

**Prohibited Uses**

We want everyone to use Llama 3.2 safely and responsibly. You agree you will not use, or allow others to use, Llama 3.2 to:



1. Violate the law or others’ rights, including to:
    1. Engage in, promote, generate, contribute to, encourage, plan, incite, or further illegal or unlawful activity or content, such as:
        1. Violence or terrorism
        2. Exploitation or harm to children, including the solicitation, creation, acquisition, or dissemination of child exploitative content or failure to report Child Sexual Abuse Material
        3. Human trafficking, exploitation, and sexual violence
        4. The illegal distribution of information or materials to minors, including obscene materials, or failure to employ legally required age-gating in connection with such information or materials.
        5. Sexual solicitation
        6. Any other criminal activity
    1. Engage in, promote, incite, or facilitate the harassment, abuse, threatening, or bullying of individuals or groups of individuals
    2. Engage in, promote, incite, or facilitate discrimination or other unlawful or harmful conduct in the provision of employment, employment benefits, credit, housing, other economic benefits, or other essential goods and services
    3. Engage in the unauthorized or unlicensed practice of any profession including, but not limited to, financial, legal, medical/health, or related professional practices
    4. Collect, process, disclose, generate, or infer private or sensitive information about individuals, including information about individuals’ identity, health, or demographic information, unless you have obtained the right to do so in accordance with applicable law
    5. Engage in or facilitate any action or generate any content that infringes, misappropriates, or otherwise violates any third-party rights, including the outputs or results of any products or services using the Llama Materials
    6. Create, generate, or facilitate the creation of malicious code, malware, computer viruses or do anything else that could disable, overburden, interfere with or impair the proper working, integrity, operation or appearance of a website or computer system
    7. Engage in any action, or facilitate any action, to intentionally circumvent or remove usage restrictions or other safety measures, or to enable functionality disabled by Meta 
2. Engage in, promote, incite, facilitate, or assist in the planning or development of activities that present a risk of death or bodily harm to individuals, including use of Llama 3.2 related to the following:
    8. Military, warfare, nuclear industries or applications, espionage, use for materials or activities that are subject to the International Traffic Arms Regulations (ITAR) maintained by the United States Department of State or to the U.S. Biological Weapons Anti-Terrorism Act of 1989 or the Chemical Weapons Convention Implementation Act of 1997
    9. Guns and illegal weapons (including weapon development)
    10. Illegal drugs and regulated/controlled substances
    11. Operation of critical infrastructure, transportation technologies, or heavy machinery
    12. Self-harm or harm to others, including suicide, cutting, and eating disorders
    13. Any content intended to incite or promote violence, abuse, or any infliction of bodily harm to an individual
3. Intentionally deceive or mislead others, including use of Llama 3.2 related to the following:
    14. Generating, promoting, or furthering fraud or the creation or promotion of disinformation
    15. Generating, promoting, or furthering defamatory content, including the creation of defamatory statements, images, or other content
    16. Generating, promoting, or further distributing spam
    17. Impersonating another individual without consent, authorization, or legal right
    18. Representing that the use of Llama 3.2 or outputs are human-generated
    19. Generating or facilitating false online engagement, including fake reviews and other means of fake online engagement 
4. Fail to appropriately disclose to end users any known dangers of your AI system
5. Interact with third party tools, models, or software designed to generate unlawful content or engage in unlawful or harmful conduct and/or represent that the outputs of such tools, models, or software are associated with Meta or Llama 3.2

With respect to any multimodal models included in Llama 3.2, the rights granted under Section 1(a) of the Llama 3.2 Community License Agreement are not being granted to you if you are an individual domiciled in, or a company with a principal place of business in, the European Union. This restriction does not apply to end users of a product or service that incorporates any such multimodal models.

Please report any violation of this Policy, software “bug,” or other problems that could lead to a violation of this Policy through one of the following means:



* Reporting issues with the model: [https://github.com/meta-llama/llama-models/issues](https://l.workplace.com/l.php?u=https%3A%2F%2Fgithub.com%2Fmeta-llama%2Fllama-models%2Fissues&h=AT0qV8W9BFT6NwihiOHRuKYQM_UnkzN_NmHMy91OT55gkLpgi4kQupHUl0ssR4dQsIQ8n3tfd0vtkobvsEvt1l4Ic6GXI2EeuHV8N08OG2WnbAmm0FL4ObkazC6G_256vN0lN9DsykCvCqGZ)
* Reporting risky content generated by the model: [developers.facebook.com/llama_output_feedback](http://developers.facebook.com/llama_output_feedback)
* Reporting bugs and security concerns: [facebook.com/whitehat/info](http://facebook.com/whitehat/info)
* Reporting violations of the Acceptable Use Policy or unlicensed uses of Llama 3.2: LlamaUseReport@meta.com

```

## Family `openbmb/minicpm-embedding`

- Representative repo: https://huggingface.co/openbmb/MiniCPM-Embedding (3,955 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `drivendata/pasketti-phonetic`

- Representative repo: https://huggingface.co/drivendata/pasketti-phonetic (3,887 downloads)
- Other repos: none
- HF license tags in family: bigcode-openrail-m
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `mikeyandfriends/pixelwave-flux.1-dev-03`

- Representative repo: https://huggingface.co/mikeyandfriends/PixelWave_FLUX.1-dev_03 (3,865 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: https://huggingface.co/black-forest-labs/FLUX.1-dev/blob/main/LICENSE.md
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `nvidia/nemotron-cascade`

- Representative repo: https://huggingface.co/nvidia/Nemotron-Cascade-14B-Thinking (3,852 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

### Model card: License section (verbatim)

```text
Your use of this model is governed by the [NVIDIA Open Model License](https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/).
```

## Family `inferact/kimi-k3-dspark`

- Representative repo: https://huggingface.co/Inferact/Kimi-K3-DSpark (3,848 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

### `LICENSE` (verbatim)
Source: https://huggingface.co/Inferact/Kimi-K3-DSpark/blob/main/LICENSE

```text
Kimi K3 License

Copyright (c) 2026 Moonshot AI

Permission is hereby granted, free of charge, to any person (the "Licensee")
obtaining a copy of this software — including the model weights, parameters,
configuration files, inference and training code, and associated documentation
(collectively, the "Software") — to deal in the Software without restriction.
This includes, without limitation, the rights to use, copy, modify, merge,
publish, distribute, sublicense, and/or sell copies of the Software; to run,
deploy, fine-tune, or otherwise modify the Software and create derivative works
from it; and to permit persons to whom the Software is furnished to do so, in
each case subject to the following conditions:

1. The above copyright notice and this permission notice shall be included in
all copies or substantial portions of the Software. Licensee's use of the
Software must comply with applicable laws and regulations.

2. "Model as a Service" means giving a third party access to language model
inference or fine-tuning (e.g., via API) in a manner that allows such third
party to exercise meaningful control over the inputs, parameters, or training
data. This does not include (a) end-user products with model capabilities solely
embedded within specific features or harnesses, or (b) mere relaying of requests
to models hosted by others.

If the Licensee or any of its affiliates operates a Model as a Service business,
and the aggregate revenue of the Licensee and its affiliates exceeds 20 million
US dollars (or the equivalent in other currencies) in total over any consecutive
12 months, the Licensee must enter into a separate agreement with Moonshot AI
before using the Software or its derivative works for any commercial purpose. 

3. If the Software (or any derivative works thereof) is used for any of the
Licensee's commercial products or services that have more than 100 million
monthly active users, or more than 20 million US dollars (or equivalent in other
currencies) in monthly revenue, "Kimi K3" must be prominently displayed on the
user interface of such product or service.

4. The requirements set forth in Sections 2 and 3 do not apply to: (a) internal
use of the Software, defined as any use that does not make the Software, its
outputs, or its underlying capabilities available to third parties; or (b) any
use of the Software accessed through Moonshot AI's official products or
certified inference partners.

5. THE SOFTWARE AND ANY OUTPUT AND RESULTS THEREFROM ARE PROVIDED ON AN “AS IS”
BASIS, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT
LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE
AND NONINFRINGEMENT. IN NO EVENT SHALL MOONSHOT AI OR ITS AFFILIATES OR
COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER
IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN
CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.

For any questions regarding this license, please contact <license@moonshot.ai>.
```

## Family `nvidia/nv-reason-ct`

- Representative repo: https://huggingface.co/nvidia/NV-Reason-CT (3,837 downloads)
- Other repos: none
- HF license tags in family: openmdw-1.1
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

### `LICENSE` (verbatim)
Source: https://huggingface.co/nvidia/NV-Reason-CT/blob/main/LICENSE

```text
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

### Model card: License section (verbatim)

```text
Use of this model is governed by the [OpenMDW-1.1 License](https://github.com/OpenMDW/OpenMDW/blob/main/1.1/LICENSE.OpenMDW-1.1).

### Deployment Geography

Global

### Use Case

Radiologists, medical students, and medical researchers would be expected to
use this model for chest and abdominal CT report generation, question
answering, and reviewable AI-generated reasoning analyses in research and
educational settings.

**Important Medical AI Considerations:**
This model is designed for research and educational purposes only and should
not be used for clinical diagnosis or treatment decisions. All outputs should
be reviewed by qualified medical professionals. Generated reasoning is
reviewable model output and is not guaranteed to represent the model's internal
computation. It is intended to support medical education and research, not
replace clinical judgment.
```

## Family `publicprompts/all-in-one-pixel-model`

- Representative repo: https://huggingface.co/PublicPrompts/All-In-One-Pixel-Model (3,825 downloads)
- Other repos: none
- HF license tags in family: creativeml-openrail-m
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `avaturn-live/avtr-1`

- Representative repo: https://huggingface.co/avaturn-live/avtr-1 (3,786 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: LICENSE
- Gated: yes

### `LICENSE` (verbatim)
Source: https://huggingface.co/avaturn-live/avtr-1/blob/main/LICENSE

```text
# **AVTR-1**

## *Community License Agreement*

| Licensor | Goodsize Inc. |
| :---- | :---- |
| **Model** | AVTR-1 |
| **License date** | May 20, 2026 |
| **Repository** | https://github.com/avaturn-live/avtr-1 |
| **Contact** | hello@avaturn.me |

*By using or distributing any portion or element of AVTR-1, you agree to be bound by this Agreement.*

# **1\. Definitions**

**"Agreement"** means the terms and conditions for the license, use, reproduction, and distribution of AVTR-1 and the Complementary Materials, as specified in this document.

**"Control"** means the direct or indirect ownership of more than fifty percent (50%) of the voting securities or other ownership interests, or the power to direct the management and policies of such Entity through voting rights, contract, or otherwise.

**"Data"** means a collection of information and/or content extracted from the dataset used with AVTR-1, including to train, pretrain, or otherwise evaluate AVTR-1. The Data is not licensed under this Agreement.

**"Derivatives of AVTR-1"** means all modifications to AVTR-1, works based on AVTR-1, or any other model which is created or initialized by transfer of patterns of the weights, parameters, activations or output of AVTR-1, to the other model, in order to cause the other model to perform similarly to AVTR-1, including — but not limited to — distillation methods entailing the use of intermediate data representations or methods based on the generation of synthetic data by AVTR-1 for training the other model. For clarity, Derivatives of AVTR-1 include: (i) any fine-tuned or adapted weights, parameters, or checkpoints derived from AVTR-1; (ii) derivative model architectures that incorporate or are based upon AVTR-1's architecture; and (iii) any modified or extended versions of the Complementary Materials. All intellectual property rights in Derivatives of AVTR-1 shall be subject to the terms of this Agreement, and you may not claim exclusive ownership rights in any Derivatives of AVTR-1 that would restrict the rights granted herein.

**"Entity"** means any individual, corporation, partnership, limited liability company, or other legal entity. For purposes of this Agreement, an Entity shall be deemed to include, on an aggregative basis, all subsidiaries, affiliates, and other companies under common Control with such Entity. When determining whether an Entity meets any threshold under this Agreement (including revenue thresholds), all subsidiaries, affiliates, and companies under common Control shall be considered collectively.

**"Harm"** includes but is not limited to physical, mental, psychological, financial and reputational damage, pain, or loss.

**"Licensor or Goodsize Inc."** means the owner that is granting the license under this Agreement. For the purposes of this Agreement, the Licensor is Goodsize Inc.

**"AVTR-1"** means the large language models, text/image/video/audio/3D generation models, and multimodal large language models and their software and algorithms, including trained model weights, parameters (including optimizer states), machine-learning model code, inference-enabling code, training-enabling code, fine-tuning enabling code, accompanying source code, scripts, documentation, tutorials, examples, and all other elements of the foregoing distributed and made publicly available by Goodsize Inc. (including, for example, at https://github.com/avaturn-live/avtr-1) for the AVTR-1 model released on May 20, 2026\. This license is applicable to all AVTR-1 versions released since May 20, 2026, and all future releases of AVTR-1 under this license.

**"Output"** means the results of operating AVTR-1 as embodied in informational content resulting therefrom.

**"you (or your)"** means an individual or legal Entity licensing AVTR-1 in accordance with this Agreement and/or making use of AVTR-1 for whichever purpose and in any field of use, including usage of AVTR-1 in an end-use application — e.g. chatbot, translator, image generator.

# **2\. Grant of License**

Subject to the terms and conditions of this Agreement, you are granted a non-exclusive, worldwide, non-transferable and royalty-free limited license under Licensor's intellectual property or other rights owned by Licensor embodied in AVTR-1 to use, reproduce, prepare, distribute, publicly display, publicly perform, sublicense, copy, create derivative works of, and make modifications to AVTR-1, for any purpose, subject to the restrictions set forth in Attachment A; provided however, that Entities with annual revenues of at least $10,000,000 (the “Commercial Entities”) are required to obtain a paid commercial use license in order to use AVTR-1 and Derivatives of AVTR-1, subject to the terms and provisions of a different license (the “Commercial Use Agreement”), as will be provided by the Licensor. Commercial Entities interested in such a commercial license are required to contact Licensor (https://avaturn.live/model/licensing). Any commercial use of AVTR-1 or Derivatives of AVTR-1 by the Commercial Entities not in accordance with this Agreement and/or the Commercial Use Agreement is strictly prohibited and shall be deemed a material breach of this Agreement. Such material breach will be subject, in addition to any license fees owed to Licensor for the period such Commercial Entity used AVTR-1 (as will be determined by Licensor), to liquidated damages, which will be paid to Licensor immediately upon demand, in an amount equal to double the amount that would otherwise have been paid by you for the relevant period of time. Such amount reflects a reasonable estimation of the losses and administrative costs incurred due to such breach. You agree and understand that this remedy does not limit the Licensor's right to pursue other remedies available at law or equity.

# **3\. Distribution and Redistribution**

You may host for third parties remote access purposes (e.g. software-as-a-service), reproduce and distribute copies of AVTR-1 or Derivatives of AVTR-1 thereof in any medium, with or without modifications, provided that you meet the following conditions:

**(a)** Use-based restrictions as referenced in paragraph 4 and all provisions of Attachment A MUST be included as an enforceable provision by you in any type of legal agreement (e.g. a license) governing the use and/or distribution of AVTR-1 or Derivatives of AVTR-1, and you shall give notice to subsequent users you distribute to, that AVTR-1 or Derivatives of AVTR-1 are subject to paragraph 4 and Attachment A in their entirety, including all use restrictions and acceptable use policies;

**(b)** You must provide any third party recipients of AVTR-1 or Derivatives of AVTR-1 a copy of this Agreement, including all attachments and use policies. Any Derivative of AVTR-1 (as defined in Section 1, including but not limited to fine-tuned weights, modified training code, models trained on Outputs, or any other derivative) must be distributed exclusively under the terms of this Agreement with a complete copy of this license included;

**(c)** You must cause any modified files to carry prominent notices stating that you changed the files;

**(d)** You must retain all copyright, patent, trademark, and attribution notices excluding those notices that do not pertain to any part of AVTR-1, Derivatives of AVTR-1.

You may add your own copyright statement to your modifications and may provide additional or different license terms and conditions — respecting paragraph 3(a) — for use, reproduction, or distribution of your modifications, or for any such Derivatives of AVTR-1 as a whole, provided your use, reproduction, and distribution of AVTR-1 otherwise complies with the conditions stated in this Agreement, and you provide a complete copy of this Agreement with any such use, reproduction and distribution of AVTR-1 and any Derivatives thereof.

# **4\. Use-based Restrictions**

The restrictions set forth in Attachment A are considered Use-based restrictions. Therefore, you cannot use AVTR-1 and the Derivatives of AVTR-1 in violation of the specified restricted uses. You may use AVTR-1 subject to this Agreement, including only for lawful purposes and in accordance with the Agreement. “Use” may include creating any content with, fine-tuning, updating, running, training, evaluating and/or re-parametrizing AVTR-1. You shall require all of your users who use AVTR-1 or a Derivative of AVTR-1 to comply with the terms of this paragraph 4\.

# **5\. The Output You Generate**

Except as set forth herein, Licensor claims no rights in the Output you generate using AVTR-1. You are accountable for input you insert into AVTR-1, the Output you generate and its subsequent uses. No use of the Output can contravene any provision as stated in the Agreement.

# **6\. Updates and Runtime Restrictions**

To the maximum extent permitted by law, Licensor reserves the right to restrict (remotely or otherwise) usage of AVTR-1 in violation of this Agreement, update AVTR-1 through electronic means, or modify the Output of AVTR-1 based on updates. You shall undertake reasonable efforts to use the latest version of AVTR-1. Any use of the non-current version of AVTR-1 is done solely at your risk.

# **7\. Export Controls and Sanctions Compliance**

You acknowledge that AVTR-1, Derivatives of AVTR-1 may be subject to export control laws and regulations, including but not limited to the U.S. Export Administration Regulations and sanctions programs administered by the Office of Foreign Assets Control (OFAC). You represent and warrant that you and any users of AVTR-1 are not (i) located in, organized under the laws of, or ordinarily resident in any country or territory subject to comprehensive sanctions; (ii) identified on any U.S. government restricted party list, including the Specially Designated Nationals and Blocked Persons List; or (iii) otherwise prohibited from receiving AVTR-1 under applicable law. You shall not export, re-export, or transfer AVTR-1, directly or indirectly, in violation of any applicable export control or sanctions laws or regulations. You agree to comply with all applicable trade control laws and shall indemnify and hold Licensor harmless from any claims arising from your failure to comply with such laws.

# **8\. Trademarks and Related**

Nothing in this Agreement permits you to make use of Licensor's trademarks, trade names, logos or to otherwise suggest endorsement or misrepresent the relationship between the parties; and any rights not expressly granted herein are reserved by the Licensor.

# **9\. Disclaimer of Warranty**

Unless required by applicable law or agreed to in writing, Licensor provides AVTR-1 on an “AS IS” BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied, including, without limitation, any warranties or conditions of TITLE, NON-INFRINGEMENT, MERCHANTABILITY, or FITNESS FOR A PARTICULAR PURPOSE. You are solely responsible for determining the appropriateness of using or redistributing AVTR-1 and Derivatives of AVTR-1 and assume any risks associated with your exercise of permissions under this Agreement.

# **10\. Limitation of Liability**

In no event and under no legal theory, whether in tort (including negligence), contract, or otherwise, unless required by applicable law (such as deliberate and grossly negligent acts) or agreed to in writing, shall Licensor be liable to you for damages, including any direct, indirect, special, incidental, or consequential damages of any character arising as a result of this Agreement or out of the use or inability to use AVTR-1 (including but not limited to damages for loss of goodwill, work stoppage, computer failure or malfunction, or any and all other commercial damages or losses), even if Licensor has been advised of the possibility of such damages.

# **11\. Accepting Warranty or Additional Liability**

While redistributing AVTR-1 and Derivatives of AVTR-1, you may, provided you do not violate the terms of this Agreement, choose to offer and charge a fee for, acceptance of support, warranty, indemnity, or other liability obligations. However, in accepting such obligations, you may act only on your own behalf and on your sole responsibility, not on behalf of Licensor, and only if you agree to indemnify, defend, and hold Licensor harmless for any liability incurred by, or claims asserted against Licensor, by reason of your accepting any such warranty or additional liability.

# **12\. Governing Law**

This Agreement and all relations, disputes, claims and other matters arising hereunder (including non-contractual disputes or claims) will be governed exclusively by, and construed exclusively in accordance with, the laws of the State of New York. To the extent permitted by law, choice of laws rules and the United Nations Convention on Contracts for the International Sale of Goods will not apply. For the purposes of adjudicating any action or proceeding to enforce the terms of this Agreement, you hereby irrevocably consent to the exclusive jurisdiction of, and venue in, the federal and state courts located in the County of New York within the State of New York. The prevailing party in any claim or dispute between the parties under this Agreement will be entitled to reimbursement of its reasonable attorneys' fees and costs. You hereby waive the right to a trial by jury, to participate in a class or representative action (including in arbitration), or to combine individual proceedings in court or in arbitration without the consent of all parties.

# **13\. Term and Termination**

This Agreement is effective upon your acceptance and continues until terminated. Licensor may terminate this Agreement immediately upon written notice to you if you breach any provision of this Agreement, including but not limited to violations of the use restrictions in Attachment A or unauthorized commercial use. Upon termination: (a) all rights granted to you under this Agreement will immediately cease; (b) you must immediately cease all use of AVTR-1 and Derivatives of AVTR-1; (c) you must delete or destroy all copies of AVTR-1 and Derivatives of AVTR-1 in your possession or control; and (d) you must notify any third parties to whom you distributed AVTR-1 or Derivatives of AVTR-1 of the termination. Sections 8–13, and Section 15 shall survive termination of this Agreement. Termination does not relieve you of any obligations incurred prior to termination, including payment obligations under Section 2\. In addition, if You commence a lawsuit or other proceedings (including a cross-claim or counterclaim in a lawsuit) against Licensor or any person or entity alleging that AVTR-1 or any Output, or any portion of any of the foregoing, infringe any intellectual property or other right owned or licensable by you, then all licenses granted to you under this Agreement shall terminate as of the date such lawsuit or other proceeding is filed.

# **14\. Disputes and Arbitration**

All disputes arising in connection with this Agreement shall be finally settled by arbitration under the Rules of Arbitration of the International Chamber of Commerce (“ICC Rules”), by one (1) arbitrator appointed in accordance with the ICC Rules. The seat of arbitration shall be New York, NY, USA, and the proceedings shall be conducted in English. The arbitrator shall be empowered to grant any relief that a court could grant. Judgment on the arbitration award may be entered by any court having jurisdiction thereof. Each party waives its right to a trial by jury and to participate in any class or representative action.

# **15\. Severability**

If any provision of this Agreement is held to be invalid, illegal or unenforceable, the remaining provisions shall be unaffected thereby and remain valid as if such provision had not been set forth herein.

*END OF TERMS AND CONDITIONS*

# **Attachment A**

## *Use Restrictions*

When using the Outputs, AVTR-1 and any Derivatives thereof, you will comply with the Acceptable Use Policy. In addition, you agree not to use the Outputs, AVTR-1 or its Derivatives in any of the following ways:

**1\.** In any way that violates any applicable national, federal, state, local or international law or regulation;

**2\.** For the purpose of exploiting, Harming or attempting to exploit or Harm minors in any way;

**3\.** To generate or disseminate false information and/or content with the purpose of Harming others;

**4\.** To generate or disseminate personal identifiable information that can be used to Harm an individual;

**5\.** To generate or disseminate information and/or content (e.g. images, code, posts, articles), and place the information and/or content in any context (e.g. bot generating tweets) without expressly and intelligibly disclaiming that the information and/or content is machine generated;

**6\.** To defame, disparage or otherwise harass others;

**7\.** To impersonate or attempt to impersonate (e.g. deepfakes) others without their consent;

**8\.** For fully automated decision making that adversely impacts an individual's legal rights or otherwise creates or modifies a binding, enforceable obligation;

**9\.** For any use intended to or which has the effect of discriminating against or Harming individuals or groups based on online or offline social behavior or known or predicted personal or personality characteristics;

**10\.** To exploit any of the vulnerabilities of a specific group of persons based on their age, social, physical or mental characteristics, in order to materially distort the behavior of a person pertaining to that group in a manner that causes or is likely to cause that person or another person physical or psychological Harm;

**11\.** For any use intended to or which has the effect of discriminating against individuals or groups based on legally protected characteristics or categories;

**12\.** To provide medical advice and medical results interpretation;

**13\.** To generate or disseminate information for the purpose to be used for administration of justice, law enforcement, immigration or asylum processes, such as predicting an individual will commit fraud/crime commitment (e.g. by text profiling, drawing causal relationships between assertions made in documents, indiscriminate and arbitrarily-targeted use);

**14\.** To generate and/or disseminate malware (including — but not limited to — ransomware) or any other content to be used for the purpose of harming electronic systems;

**15\.** To engage in, promote, incite, or facilitate discrimination or other unlawful or harmful conduct in the provision of employment, employment benefits, credit, housing, or other essential goods and services;

**16\.** To engage in, promote, incite, or facilitate the harassment, abuse, threatening, or bullying of individuals or groups of individuals;

**17\.** For military, warfare, nuclear industries or applications, weapons development, or any use in connection with activities that may cause death, personal injury, or severe physical or environmental damage;

**18\.** For commercial use only: To train, improve, or fine-tune any other machine learning model, artificial intelligence system, or competing model, except for Derivatives of AVTR-1 as expressly permitted under this Agreement;

**19\.** To circumvent, disable, or interfere with any technical limitations, safety features, content filters, or use restrictions implemented in AVTR-1 by Licensor;

**20\.** To use AVTR-1 or Derivatives of AVTR-1 in any product, service, or application that directly competes with Licensor's commercial products or services, or is designed to replace or substitute Licensor's offerings in the market, without obtaining a separate commercial license from Licensor.

*Copyright (c) 2026 Goodsize Inc. License date: May 20, 2026\. Contact: hello@avaturn.me.*
```

### Model card: License section (verbatim)

```text
AVTR-1 model weights and avatar assets are released under the **AVTR-1
Community License** — see [LICENSE](LICENSE). Bundled third-party components
(HuBERT, MODNet, grid_sample plugin) are Apache-2.0 — see
[THIRD-PARTY-NOTICES.md](THIRD-PARTY-NOTICES.md).

### Non-commercial dependency

The pipeline uses InsightFace's pretrained SCRFD detector and 2D106 landmark
model, which are licensed for **non-commercial research use only**. To use
AVTR-1 commercially you must either obtain a commercial license from
InsightFace (deepinsight@gmail.com) or replace these models with
permissively-licensed alternatives (e.g., MediaPipe). A future release will
do this swap.

### Commercial use (once InsightFace is replaced)

The AVTR-1 Community License permits commercial use by entities below
**USD 10,000,000** in annual revenue, subject to Attachment A of the
LICENSE. Entities at or above that threshold require a **Commercial Use
Agreement** (hello@avaturn.me).

The **Avaturn Streamer** (in the GitHub repo's `src/avaturn_live_streamer/`)
is separately licensed under the PolyForm Noncommercial License 1.0.0 and
is not included in this HF repo; commercial use of the Streamer requires a
separate Streamer Commercial License regardless of revenue.

### Acceptable use

Use of AVTR-1 is subject to the Use Restrictions in Attachment A of the
[LICENSE](LICENSE), which prohibit (among other things) generating
non-consensual deepfakes, harassment, harm to minors, and use in fully
automated legal-rights decisions.
```

