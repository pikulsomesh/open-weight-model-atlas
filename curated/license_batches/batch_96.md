# License batch 96 (2026-12-05)

> For each model family below, classify into tiers A-E per 03_license_tiers.md (strict policy: debatable cases take the more conservative tier with a treatment_note). For each, output YAML: family, license_name, tier, conditions (list: mau_cap, attribution, naming_restriction, aup, maas_restriction, region_exclusion, output_use_restriction, copyleft_scope, non_commercial), the verbatim clause (<= 2 sentences) driving each condition, effective use-case verdicts (internal_tool, saas, on_device, finetune_redistribute, api_resale: allowed / conditional / prohibited / unclear), treatment_note, and confidence. Mark anything ambiguous E.

## Family `stabilityai/stablebeluga`

- Representative repo: https://huggingface.co/stabilityai/StableBeluga-7B (846 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

### `LICENSE.txt` (verbatim)
Source: https://huggingface.co/stabilityai/StableBeluga-7B/blob/main/LICENSE.txt

```text
STABLE BELUGA NON-COMMERCIAL COMMUNITY LICENSE AGREEMENT	
Dated: July 27, 2023

"Agreement" means the terms and conditions for use, reproduction, distribution and modification of the Software Products set forth herein.

“Documentation” means any specifications, manuals, documentation, and other written information provided by Stability AI related to the Software.

"Licensee" or "you" means you, or your employer or any other person or entity (if you are entering into this Agreement on such person or entity's behalf), of the age required under applicable laws, rules or regulations to provide legal consent and that has legal authority to bind your employer or such other person or entity if you are entering in this Agreement on their behalf.

"Stability AI" or "we" means Stability AI Ltd. 

"Software" means, collectively, Stability AI’s proprietary Stability Beluga 1 and 2 made available under this Agreement.

“Software Products” means Software and Documentation. 

By using or distributing any portion or element of the Software Products, you agree to be bound by this Agreement.

License Rights and Redistribution. 
Stability AI grants you a non-exclusive, worldwide, non-transferable, non-sublicensable, revocable, royalty free and limited license under Stability AI’s intellectual property or other rights owned by Stability AI embodied in the Software Products to reproduce, distribute, and create derivative works of the Software Products for purposes other than commercial or production use.     
b.	If you distribute or make the Software Products, or any derivative works thereof, available to a third party, you shall (i) provide a copy of this Agreement to such third party, and (ii) retain the following attribution notice within a "Notice" text file distributed as a part of such copies: "Stability Beluga is licensed under the Stability Beluga Research License, Copyright (c) Stability AI Ltd. All Rights Reserved.”
c. The licenses granted to you under this Agreement are conditioned upon your compliance with the Documentation, this Agreement, and the Llama 2 Acceptable Use Policy available at ai.meta.com/llama/use-policy, which is hereby incorporated herein by reference, and whose restrictions will apply to both Llama 2 and the Software Products for purposes of this Agreement.
2. 	  Disclaimer of Warranty. UNLESS REQUIRED BY APPLICABLE LAW, THE SOFTWARE PRODUCTS  AND ANY OUTPUT AND RESULTS THEREFROM ARE PROVIDED ON AN "AS IS" BASIS, WITHOUT WARRANTIES OF ANY KIND, EITHER EXPRESS OR IMPLIED, INCLUDING, WITHOUT LIMITATION, ANY WARRANTIES OF TITLE, NON-INFRINGEMENT, MERCHANTABILITY, OR FITNESS FOR A PARTICULAR PURPOSE. YOU ARE SOLELY RESPONSIBLE FOR DETERMINING THE APPROPRIATENESS OF USING OR REDISTRIBUTING THE SOFTWARE PRODUCTS AND ASSUME ANY RISKS ASSOCIATED WITH YOUR USE OF THE SOFTWARE PRODUCTS AND ANY OUTPUT AND RESULTS. 
3.   Limitation of Liability. IN NO EVENT WILL STABILITY AI OR ITS AFFILIATES BE LIABLE UNDER ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, TORT, NEGLIGENCE, PRODUCTS LIABILITY, OR OTHERWISE, ARISING OUT OF THIS AGREEMENT, FOR ANY LOST PROFITS OR ANY INDIRECT, SPECIAL, CONSEQUENTIAL, INCIDENTAL, EXEMPLARY OR PUNITIVE DAMAGES, EVEN IF STABILITY AI OR ITS AFFILIATES HAVE BEEN ADVISED OF THE POSSIBILITY OF ANY OF THE FOREGOING. 
3.   Intellectual Property.
a. 	No trademark licenses are granted under this Agreement, and in connection with the Software Products, neither Stability AI nor Licensee may use any name or mark owned by or associated with the other or any of its affiliates, except as required for reasonable and customary use in describing and redistributing the Software Products. 
Subject to Stability AI’s ownership of the Software Products and derivatives made by or for Stability AI, with respect to any derivative works and modifications of the Software Products that are made by you, as between you and Stability AI, you are and will be the owner of such derivative works and modifications. 
If you institute litigation or other proceedings against Stability AI (including a cross-claim or counterclaim in a lawsuit) alleging that the Software Products or associated outputs or results, or any portion of any of the foregoing, constitutes infringement of intellectual property or other rights owned or licensable by you, then any licenses granted to you under this Agreement shall terminate as of the date such litigation or claim is filed or instituted. You will indemnify and hold harmless Stability AI from and against any claim by any third party arising out of or related to your use or distribution of the Software Products in violation of this Agreement. 
4.   Term and Termination. The term of this Agreement will commence upon your acceptance of this Agreement or access to the Software Products and will continue in full force and effect until terminated in accordance with the terms and conditions herein. Stability AI may terminate this Agreement if you are in breach of any term or condition of this Agreement. Upon termination of this Agreement, you shall delete and cease use of the Software Products. Sections 2-4 shall survive the termination of this Agreement. 

```

### `Notice` (verbatim)
Source: https://huggingface.co/stabilityai/StableBeluga-7B/blob/main/Notice

```text
Llama 2 is licensed under the LLAMA 2 Community License, Copyright © Meta Platforms, Inc. All Rights Reserved.

```

## Family `kkt94/llama-v-jepa-lm-llama3.1`

- Representative repo: https://huggingface.co/kkt94/Llama-V-JEPA-LM-Llama3.1-8B (836 downloads)
- Other repos: none
- HF license tags in family: llama3.1
- Current atlas tier (pre-audit): E
- Card license_link: https://www.llama.com/llama3_1/license/
- Gated: no

### `LICENSE` (verbatim)
Source: https://huggingface.co/kkt94/Llama-V-JEPA-LM-Llama3.1-8B/blob/main/LICENSE

```text
LLAMA 3.1 COMMUNITY LICENSE AGREEMENT
Llama 3.1 Version Release Date: July 23, 2024

“Agreement” means the terms and conditions for use, reproduction, distribution and modification of the
Llama Materials set forth herein.

“Documentation” means the specifications, manuals and documentation accompanying Llama 3.1
distributed by Meta at https://llama.meta.com/doc/overview.

“Licensee” or “you” means you, or your employer or any other person or entity (if you are entering into
this Agreement on such person or entity’s behalf), of the age required under applicable laws, rules or
regulations to provide legal consent and that has legal authority to bind your employer or such other
person or entity if you are entering in this Agreement on their behalf.

“Llama 3.1” means the foundational large language models and software and algorithms, including
machine-learning model code, trained model weights, inference-enabling code, training-enabling code,
fine-tuning enabling code and other elements of the foregoing distributed by Meta at
https://llama.meta.com/llama-downloads.

“Llama Materials” means, collectively, Meta’s proprietary Llama 3.1 and Documentation (and any
portion thereof) made available under this Agreement.

“Meta” or “we” means Meta Platforms Ireland Limited (if you are located in or, if you are an entity, your
principal place of business is in the EEA or Switzerland) and Meta Platforms, Inc. (if you are located
outside of the EEA or Switzerland).

By clicking “I Accept” below or by using or distributing any portion or element of the Llama Materials,
you agree to be bound by this Agreement.

1. License Rights and Redistribution.

  a. Grant of Rights. You are granted a non-exclusive, worldwide, non-transferable and royalty-free
limited license under Meta’s intellectual property or other rights owned by Meta embodied in the Llama
Materials to use, reproduce, distribute, copy, create derivative works of, and make modifications to the
Llama Materials.

  b. Redistribution and Use.

      i. If you distribute or make available the Llama Materials (or any derivative works
thereof), or a product or service (including another AI model) that contains any of them, you shall (A)
provide a copy of this Agreement with any such Llama Materials; and (B) prominently display “Built with
Llama” on a related website, user interface, blogpost, about page, or product documentation. If you use
the Llama Materials or any outputs or results of the Llama Materials to create, train, fine tune, or
otherwise improve an AI model, which is distributed or made available, you shall also include “Llama” at
the beginning of any such AI model name.

      ii. If you receive Llama Materials, or any derivative works thereof, from a Licensee as part 
of an integrated end user product, then Section 2 of this Agreement will not apply to you.

      iii. You must retain in all copies of the Llama Materials that you distribute the following
attribution notice within a “Notice” text file distributed as a part of such copies: “Llama 3.1 is
licensed under the Llama 3.1 Community License, Copyright © Meta Platforms, Inc. All Rights
Reserved.”

      iv. Your use of the Llama Materials must comply with applicable laws and regulations
(including trade compliance laws and regulations) and adhere to the Acceptable Use Policy for the Llama
Materials (available at https://llama.meta.com/llama3_1/use-policy), which is hereby incorporated by
reference into this Agreement.

2. Additional Commercial Terms. If, on the Llama 3.1 version release date, the monthly active users
of the products or services made available by or for Licensee, or Licensee’s affiliates, is greater than 700
million monthly active users in the preceding calendar month, you must request a license from Meta,
which Meta may grant to you in its sole discretion, and you are not authorized to exercise any of the
rights under this Agreement unless or until Meta otherwise expressly grants you such rights.

3. Disclaimer of Warranty. UNLESS REQUIRED BY APPLICABLE LAW, THE LLAMA MATERIALS AND ANY
OUTPUT AND RESULTS THEREFROM ARE PROVIDED ON AN “AS IS” BASIS, WITHOUT WARRANTIES OF
ANY KIND, AND META DISCLAIMS ALL WARRANTIES OF ANY KIND, BOTH EXPRESS AND IMPLIED,
INCLUDING, WITHOUT LIMITATION, ANY WARRANTIES OF TITLE, NON-INFRINGEMENT,
MERCHANTABILITY, OR FITNESS FOR A PARTICULAR PURPOSE. YOU ARE SOLELY RESPONSIBLE FOR
DETERMINING THE APPROPRIATENESS OF USING OR REDISTRIBUTING THE LLAMA MATERIALS AND
ASSUME ANY RISKS ASSOCIATED WITH YOUR USE OF THE LLAMA MATERIALS AND ANY OUTPUT AND
RESULTS.

4. Limitation of Liability. IN NO EVENT WILL META OR ITS AFFILIATES BE LIABLE UNDER ANY THEORY OF
LIABILITY, WHETHER IN CONTRACT, TORT, NEGLIGENCE, PRODUCTS LIABILITY, OR OTHERWISE, ARISING
OUT OF THIS AGREEMENT, FOR ANY LOST PROFITS OR ANY INDIRECT, SPECIAL, CONSEQUENTIAL,
INCIDENTAL, EXEMPLARY OR PUNITIVE DAMAGES, EVEN IF META OR ITS AFFILIATES HAVE BEEN ADVISED
OF THE POSSIBILITY OF ANY OF THE FOREGOING.

5. Intellectual Property.

  a. No trademark licenses are granted under this Agreement, and in connection with the Llama
Materials, neither Meta nor Licensee may use any name or mark owned by or associated with the other
or any of its affiliates, except as required for reasonable and customary use in describing and
redistributing the Llama Materials or as set forth in this Section 5(a). Meta hereby grants you a license to
use “Llama” (the “Mark”) solely as required to comply with the last sentence of Section 1.b.i. You will
comply with Meta’s brand guidelines (currently accessible at
https://about.meta.com/brand/resources/meta/company-brand/ ). All goodwill arising out of your use
of the Mark will inure to the benefit of Meta.

  b. Subject to Meta’s ownership of Llama Materials and derivatives made by or for Meta, with
respect to any derivative works and modifications of the Llama Materials that are made by you, as
between you and Meta, you are and will be the owner of such derivative works and modifications.

  c. If you institute litigation or other proceedings against Meta or any entity (including a
cross-claim or counterclaim in a lawsuit) alleging that the Llama Materials or Llama 3.1 outputs or
results, or any portion of any of the foregoing, constitutes infringement of intellectual property or other
rights owned or licensable by you, then any licenses granted to you under this Agreement shall
terminate as of the date such litigation or claim is filed or instituted. You will indemnify and hold
harmless Meta from and against any claim by any third party arising out of or related to your use or
distribution of the Llama Materials.

6. Term and Termination. The term of this Agreement will commence upon your acceptance of this
Agreement or access to the Llama Materials and will continue in full force and effect until terminated in
accordance with the terms and conditions herein. Meta may terminate this Agreement if you are in
breach of any term or condition of this Agreement. Upon termination of this Agreement, you shall delete
and cease use of the Llama Materials. Sections 3, 4 and 7 shall survive the termination of this
Agreement.

7. Governing Law and Jurisdiction. This Agreement will be governed and construed under the laws of
the State of California without regard to choice of law principles, and the UN Convention on Contracts
for the International Sale of Goods does not apply to this Agreement. The courts of California shall have
exclusive jurisdiction of any dispute arising out of this Agreement.
```

### `LICENSE_LLAMA3_2` (verbatim)
Source: https://huggingface.co/kkt94/Llama-V-JEPA-LM-Llama3.1-8B/blob/main/LICENSE_LLAMA3_2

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

### `LICENSE_VJEPA2` (verbatim)
Source: https://huggingface.co/kkt94/Llama-V-JEPA-LM-Llama3.1-8B/blob/main/LICENSE_VJEPA2

```text
MIT License

Copyright (c) Meta Platforms, Inc. and affiliates.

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

### Model card: License section (verbatim)

```text
This model combines components under the following licences:

- **Language model: Llama 3.1 Community License.** The language-model weights and tokenizer are a fine-tuned derivative of [Llama-3.1-8B-Instruct](https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct) (Llama Materials), governed by the [Llama 3.1 Community License](https://www.llama.com/llama3_1/license/) (`LICENSE`) and the [Llama 3.1 Acceptable Use Policy](https://www.llama.com/llama3_1/use-policy/) (`USE_POLICY.md`). Llama 3.1 is licensed under the Llama 3.1 Community License, Copyright © Meta Platforms, Inc. All Rights Reserved. (`NOTICE`)
- **Video encoder: MIT License.** The encoder weights are the V-JEPA 2.1 ViT-g checkpoint `vjepa2_1_vitg_384.pt` released by Meta with [facebookresearch/vjepa2](https://github.com/facebookresearch/vjepa2) (MIT, `LICENSE_VJEPA2`), unchanged (frozen). `vjepa2_1_encoder.py` is adapted from that repository under the MIT License.
- **Bridge weights and model code** are distributed together with, and subject to, the Llama 3.1 Community License as part of this Llama derivative.
- **Training data component: Llama 3.2 Community License.** The training data include the FGQA split of [PLM-Video-Human](https://huggingface.co/datasets/facebook/PLM-Video-Human), an output of Llama 3.2 that is subject to the [Llama 3.2 Community License](https://www.llama.com/llama3_2/license/) (`LICENSE_LLAMA3_2`) and the [Llama 3.2 Acceptable Use Policy](https://www.llama.com/llama3_2/use-policy/) (`USE_POLICY_LLAMA3_2.md`); as that license requires for models trained on it, the model name begins with "Llama". Llama 3.2 is licensed under the Llama 3.2 Community License, Copyright © Meta Platforms, Inc. All Rights Reserved. (`NOTICE_LLAMA3_2`)
- **Training datasets** remain under their own terms (see [Training data](#training-data)).
```

## Family `sarvamai/sarvam-1-v0.5`

- Representative repo: https://huggingface.co/sarvamai/sarvam-1-v0.5 (833 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

### `LICENSE.md` (verbatim)
Source: https://huggingface.co/sarvamai/sarvam-1-v0.5/blob/main/LICENSE.md

```text
# Sarvam AI Research License

If You want to use a Sarvam Model, a Derivative or an Output for any purpose that is not expressly authorized under this Agreement, You must request a license from Sarvam AI, which Sarvam AI may grant to You in Sarvam AI's sole discretion. To discuss such a license, please contact Sarvam AI via the website contact form: https://sarvam.ai/contact-us/

## 1. Scope and acceptance

**1.1. Scope of the Agreement.** This Agreement applies to any use, modification, or Distribution of any Sarvam Model by You, regardless of the source You obtained a copy of such Sarvam Model. 

**1.2. Acceptance.** By accessing, using, modifying, Distributing a Sarvam Model, or by creating, using or distributing a Derivative of the Sarvam Model, You agree to be bound by this Agreement. 

**1.3. Acceptance on behalf of a third-party.** If You accept this Agreement on behalf of Your employer or another person or entity, You warrant and represent that You have the authority to act and accept this Agreement on their behalf. In such a case, the word "You" in this Agreement will refer to Your employer or such other person or entity.

## 2. License 

**2.1. Grant of rights**.  Subject to Section 3 below, Sarvam AI hereby grants You a non-exclusive, royalty-free, worldwide, non-sublicensable, non-transferable, limited license to use, copy, modify, and Distribute under the conditions provided in Section 2.2 below, the Sarvam Model and any Derivatives made by or for Sarvam AI and to create Derivatives of the Sarvam Model for non-commercial and research purposes only.

**2.2. Distribution of Sarvam Model and Derivatives made by or for Sarvam AI.** Subject to Section 3 below, You may Distribute copies of the Sarvam Model and/or Derivatives made by or for Sarvam AI, under the following conditions: 
You must make available a copy of this Agreement to third-party recipients of the Sarvam Models and/or Derivatives made by or for Sarvam AI you Distribute, it being specified that any rights to use the Sarvam Models and/or Derivatives made by or for Sarvam AI shall be directly granted by Sarvam AI to said third-party recipients pursuant to the Sarvam AI Research License agreement executed between these parties;  
You must retain in all copies of the Sarvam Models the following attribution notice within a "Notice" text file distributed as part of such copies: "Licensed by Sarvam AI under the Sarvam AI Research License".  

**2.3. Distribution of Derivatives made by or for You.** Subject to Section 3 below, You may Distribute any Derivatives made by or for You under additional or different terms and conditions, provided that:
In any event, the use and modification of Sarvam Model and/or Derivatives made by or for Sarvam AI shall remain governed by the terms and conditions of this Agreement;
You include in any such Derivatives made by or for You prominent notices stating that You modified the concerned Sarvam Model; and
Any terms and conditions You impose on any third-party recipients relating to Derivatives made by or for You shall neither limit such third-party recipients' use of the Sarvam Model or any Derivatives made by or for Sarvam AI in accordance with the Sarvam AI Research License nor conflict with any of its terms and conditions.

**2.4. Commercial Use.**Any use of the Sarvam Model, Derivatives, or Outputs for commercial purposes requires explicit written permission from Sarvam AI. To request such permission, please contact Sarvam AI via the website contact form: https://sarvam.ai/contact-us/

## 3. Limitations

**3.1. Misrepresentation.** You must not misrepresent or imply, through any means, that the Derivatives made by or for You and/or any modified version of the Sarvam Model You Distribute under your name and responsibility is an official product of Sarvam AI or has been endorsed, approved or validated by Sarvam AI, unless You are authorized by Us to do so in writing. 

**3.2. Usage Limitation.** You shall only use the Sarvam Models, Derivatives (whether or not created by Sarvam AI) and Outputs for non-commercial and Research Purposes, unless you have obtained explicit written permission from Sarvam AI for commercial use.

## 4. Intellectual Property

**4.1. Trademarks.** No trademark licenses are granted under this Agreement, and in connection with the Sarvam Models, You may not use any name or mark owned by or associated with Sarvam AI or any of its affiliates, except (i) as required for reasonable and customary use in describing and Distributing the Sarvam Models and Derivatives made by or for Sarvam AI and (ii) for attribution purposes as required by this Agreement.

**4.2. Outputs.** We claim no ownership rights in and to the Outputs. You are solely responsible for the Outputs You generate and their subsequent uses in accordance with this Agreement. Any Outputs shall be subject to the restrictions set out in Section 3 of this Agreement.

**4.3. Derivatives.** By entering into this Agreement, You accept that any Derivatives that You may create or that may be created for You shall be subject to the restrictions set out in Section 3 of this Agreement. 

## 5. Liability

**5.1. Limitation of liability.** In no event, unless required by applicable law (such as deliberate and grossly negligent acts) or agreed to in writing, shall Sarvam AI be liable to You for damages, including any direct, indirect, special, incidental, or consequential damages of any character arising as a result of this Agreement or out of the use or inability to use the Sarvam Models and Derivatives (including but not limited to damages for loss of data, loss of goodwill, loss of expected profit or savings, work stoppage, computer failure or malfunction, or any damage caused by malware or security breaches), even if  Sarvam AI has been advised of the possibility of such damages. 

**5.2. Indemnification.** You agree to indemnify and hold harmless Sarvam AI from and against any claims, damages, or losses arising out of or related to Your use or Distribution of the Sarvam Models and Derivatives.

## 6. Warranty

**6.1. Disclaimer.** Unless required by applicable law or prior agreed to by Sarvam AI in writing, Sarvam AI provides the Sarvam Models and Derivatives on an "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied, including, without limitation, any warranties or conditions of TITLE, NON-INFRINGEMENT, MERCHANTABILITY, or FITNESS FOR A PARTICULAR PURPOSE. Sarvam AI does not represent nor warrant that the Sarvam Models and Derivatives will be error-free, meet Your or any third party's requirements, be secure or will allow You or any third party to achieve any kind of result or generate any kind of content. You are solely responsible for determining the appropriateness of using or Distributing the Sarvam Models and Derivatives and assume any risks associated with Your exercise of rights under this Agreement.

## 7. Termination

**7.1. Term.** This Agreement is effective as of the date of your acceptance of this Agreement or access to the concerned Sarvam Models or Derivatives and will continue until terminated in accordance with the following terms. 

**7.2. Termination.** Sarvam AI may terminate this Agreement at any time if You are in breach of this Agreement. Upon termination of this Agreement, You must cease to use all Sarvam Models and Derivatives and shall permanently delete any copy thereof. The following provisions, in their relevant parts, will survive any termination or expiration of this Agreement, each for the duration necessary to achieve its own intended purpose (e.g. the liability provision will survive until the end of the applicable limitation period):Sections 5 (Liability), 6(Warranty), 7 (Termination) and 8 (General Provisions). 

**7.3. Litigation.** If You initiate any legal action or proceedings against Us or any other entity (including a cross-claim or counterclaim in a lawsuit), alleging that the Model or a Derivative, or any part thereof, infringe upon intellectual property or other rights owned or licensable by You, then any licenses granted to You under this Agreement will immediately terminate as of the date such legal action or claim is filed or initiated.

## 8. General provisions

**8.1. Governing laws.** This Agreement will be governed by the laws of India, without regard to choice of law principles, and the UN Convention on Contracts for the International Sale of Goods does not apply to this Agreement. 

**8.2. Competent jurisdiction.** The courts of Karnataka, Bangalore, India shall have exclusive jurisdiction of any dispute arising out of this Agreement.

**8.3. Severability.** If any provision of this Agreement is held to be invalid, illegal or unenforceable, the remaining provisions shall be unaffected thereby and remain valid as if such provision had not been set forth herein.

## 9. Definitions 

"Agreement": means this Sarvam AI Research License agreement governing the access, use, and Distribution of the Sarvam Models, Derivatives and Outputs. 

"Derivative": means any (i) modified version of the Sarvam Model (including but not limited to any customized or fine-tuned version thereof), (ii) work based on the Sarvam Model, or (iii) any other derivative work thereof. 

"Distribution", "Distributing", "Distribute" or "Distributed": means supplying, providing or making available, by any means, a copy of the Sarvam Models and/or the Derivatives as the case may be, subject to Section 3 of this Agreement. 

"Sarvam AI", "We" or "Us": means Sarvam AI, a Private Limited registered under the Indian Companies Act, 1956 having it's registered office at Sarvam AI, 2nd Floor, 732 Urban Vault, CMH Road, Bangalore 560036. 

"Sarvam Model": means the foundational large language model(s), and its elements which include algorithms, software, instructed checkpoints, parameters, source code (inference code, evaluation code and, if applicable, fine-tuning code) and any other elements associated thereto made available by Sarvam AI under this Agreement, including, if any, the technical documentation, manuals and instructions for the use and operation thereof. 

"Research Purposes": means any use of a Sarvam Model, Derivative, or Output that is solely for (a) personal, scientific or academic research, and (b) for non-profit and non-commercial purposes. For illustration purposes, Research Purposes does not include (1) any usage of the Sarvam Model, Derivative or Output by individuals or contractors employed in or engaged by companies in the context of (a) their daily tasks, or (b) any activity (including but not limited to any testing or proof-of-concept) that is intended to generate revenue, nor (2) any Distribution by a commercial entity of the Sarvam Model, Derivative or Output whether in return for payment or free of charge, in any medium or form, including but not limited to through a hosted or managed service (e.g. SaaS, cloud instances, etc.), or behind a software layer. Any such commercial use requires explicit written permission from Sarvam AI.

"Outputs": means any content generated by the operation of the Sarvam Models or the Derivatives from  a prompt (i.e., text instructions) provided by users. For the avoidance of doubt, Outputs do not include any components of a Sarvam Models, such as any fine-tuned versions of the Sarvam Models, the weights, or parameters. 

"You": means the individual or entity entering into this Agreement with Sarvam AI.

```

## Family `deepseek-ai/esft-token-summary-lite`

- Representative repo: https://huggingface.co/deepseek-ai/ESFT-token-summary-lite (828 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `georgesung/llama2`

- Representative repo: https://huggingface.co/georgesung/llama2_7b_chat_uncensored (828 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

### `LICENSE.txt` (verbatim)
Source: https://huggingface.co/georgesung/llama2_7b_chat_uncensored/blob/main/LICENSE.txt

```text
LLAMA 2 COMMUNITY LICENSE AGREEMENT	
Llama 2 Version Release Date: July 18, 2023

"Agreement" means the terms and conditions for use, reproduction, distribution and 
modification of the Llama Materials set forth herein.

"Documentation" means the specifications, manuals and documentation 
accompanying Llama 2 distributed by Meta at ai.meta.com/resources/models-and-
libraries/llama-downloads/.

"Licensee" or "you" means you, or your employer or any other person or entity (if 
you are entering into this Agreement on such person or entity's behalf), of the age 
required under applicable laws, rules or regulations to provide legal consent and that 
has legal authority to bind your employer or such other person or entity if you are 
entering in this Agreement on their behalf.

"Llama 2" means the foundational large language models and software and 
algorithms, including machine-learning model code, trained model weights, 
inference-enabling code, training-enabling code, fine-tuning enabling code and other 
elements of the foregoing distributed by Meta at ai.meta.com/resources/models-and-
libraries/llama-downloads/.

"Llama Materials" means, collectively, Meta's proprietary Llama 2 and 
Documentation (and any portion thereof) made available under this Agreement.

"Meta" or "we" means Meta Platforms Ireland Limited (if you are located in or, if you 
are an entity, your principal place of business is in the EEA or Switzerland) and Meta 
Platforms, Inc. (if you are located outside of the EEA or Switzerland). 

By clicking "I Accept" below or by using or distributing any portion or element of the 
Llama Materials, you agree to be bound by this Agreement.

1. License Rights and Redistribution. 

      a. Grant of Rights. You are granted a non-exclusive, worldwide, non-
transferable and royalty-free limited license under Meta's intellectual property or 
other rights owned by Meta embodied in the Llama Materials to use, reproduce, 
distribute, copy, create derivative works of, and make modifications to the Llama 
Materials.  
      
      b. Redistribution and Use.  

            i. If you distribute or make the Llama Materials, or any derivative works 
thereof, available to a third party, you shall provide a copy of this Agreement to such 
third party. 
            ii.  If you receive Llama Materials, or any derivative works thereof, from 
a Licensee as part of an integrated end user product, then Section 2 of this 
Agreement will not apply to you. 

            iii. You must retain in all copies of the Llama Materials that you 
distribute the following attribution notice within a "Notice" text file distributed as a 
part of such copies: "Llama 2 is licensed under the LLAMA 2 Community License, 
Copyright (c) Meta Platforms, Inc. All Rights Reserved."

            iv. Your use of the Llama Materials must comply with applicable laws 
and regulations (including trade compliance laws and regulations) and adhere to the 
Acceptable Use Policy for the Llama Materials (available at 
https://ai.meta.com/llama/use-policy), which is hereby incorporated by reference into 
this Agreement.

            v. You will not use the Llama Materials or any output or results of the 
Llama Materials to improve any other large language model (excluding Llama 2 or 
derivative works thereof).  

2. Additional Commercial Terms. If, on the Llama 2 version release date, the 
monthly active users of the products or services made available by or for Licensee, 
or Licensee's affiliates, is greater than 700 million monthly active users in the 
preceding calendar month, you must request a license from Meta, which Meta may 
grant to you in its sole discretion, and you are not authorized to exercise any of the 
rights under this Agreement unless or until Meta otherwise expressly grants you 
such rights.
            
3. Disclaimer of Warranty. UNLESS REQUIRED BY APPLICABLE LAW, THE 
LLAMA MATERIALS AND ANY OUTPUT AND RESULTS THEREFROM ARE 
PROVIDED ON AN "AS IS" BASIS, WITHOUT WARRANTIES OF ANY KIND, 
EITHER EXPRESS OR IMPLIED, INCLUDING, WITHOUT LIMITATION, ANY 
WARRANTIES OF TITLE, NON-INFRINGEMENT, MERCHANTABILITY, OR 
FITNESS FOR A PARTICULAR PURPOSE. YOU ARE SOLELY RESPONSIBLE 
FOR DETERMINING THE APPROPRIATENESS OF USING OR REDISTRIBUTING 
THE LLAMA MATERIALS AND ASSUME ANY RISKS ASSOCIATED WITH YOUR 
USE OF THE LLAMA MATERIALS AND ANY OUTPUT AND RESULTS.

4. Limitation of Liability. IN NO EVENT WILL META OR ITS AFFILIATES BE 
LIABLE UNDER ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, TORT, 
NEGLIGENCE, PRODUCTS LIABILITY, OR OTHERWISE, ARISING OUT OF THIS 
AGREEMENT, FOR ANY LOST PROFITS OR ANY INDIRECT, SPECIAL, 
CONSEQUENTIAL, INCIDENTAL, EXEMPLARY OR PUNITIVE DAMAGES, EVEN 
IF META OR ITS AFFILIATES HAVE BEEN ADVISED OF THE POSSIBILITY OF 
ANY OF THE FOREGOING.
 
5. Intellectual Property.

      a. No trademark licenses are granted under this Agreement, and in 
connection with the Llama Materials, neither Meta nor Licensee may use any name 
or mark owned by or associated with the other or any of its affiliates, except as 
required for reasonable and customary use in describing and redistributing the 
Llama Materials.

      b. Subject to Meta's ownership of Llama Materials and derivatives made by or 
for Meta, with respect to any derivative works and modifications of the Llama 
Materials that are made by you, as between you and Meta, you are and will be the 
owner of such derivative works and modifications.

      c. If you institute litigation or other proceedings against Meta or any entity 
(including a cross-claim or counterclaim in a lawsuit) alleging that the Llama 
Materials or Llama 2 outputs or results, or any portion of any of the foregoing, 
constitutes infringement of intellectual property or other rights owned or licensable 
by you, then any licenses granted to you under this Agreement shall terminate as of 
the date such litigation or claim is filed or instituted. You will indemnify and hold 
harmless Meta from and against any claim by any third party arising out of or related 
to your use or distribution of the Llama Materials.

6. Term and Termination. The term of this Agreement will commence upon your 
acceptance of this Agreement or access to the Llama Materials and will continue in 
full force and effect until terminated in accordance with the terms and conditions 
herein. Meta may terminate this Agreement if you are in breach of any term or 
condition of this Agreement. Upon termination of this Agreement, you shall delete 
and cease use of the Llama Materials. Sections 3, 4 and 7 shall survive the 
termination of this Agreement. 

7. Governing Law and Jurisdiction. This Agreement will be governed and 
construed under the laws of the State of California without regard to choice of law 
principles, and the UN Convention on Contracts for the International Sale of Goods 
does not apply to this Agreement. The courts of California shall have exclusive 
jurisdiction of any dispute arising out of this Agreement. 


```

### `USE_POLICY.md` (verbatim)
Source: https://huggingface.co/georgesung/llama2_7b_chat_uncensored/blob/main/USE_POLICY.md

```text
# Llama 2 Acceptable Use Policy

Meta is committed to promoting safe and fair use of its tools and features, including Llama 2. If you access or use Llama 2, you agree to this Acceptable Use Policy (“Policy”). The most recent copy of this policy can be found at [ai.meta.com/llama/use-policy](http://ai.meta.com/llama/use-policy).

## Prohibited Uses
We want everyone to use Llama 2 safely and responsibly. You agree you will not use, or allow others to use, Llama 2 to: 

1. Violate the law or others’ rights, including to:
    1. Engage in, promote, generate, contribute to, encourage, plan, incite, or further illegal or unlawful activity or content, such as: 
        1. Violence or terrorism 
        2. Exploitation or harm to children, including the solicitation, creation, acquisition, or dissemination of child exploitative content or failure to report Child Sexual Abuse Material
        3. Human trafficking, exploitation, and sexual violence
        4. The illegal distribution of information or materials to minors, including obscene materials, or failure to employ legally required age-gating in connection with such information or materials.
        5. Sexual solicitation
        6. Any other criminal activity
    2. Engage in, promote, incite, or facilitate the harassment, abuse, threatening, or bullying of individuals or groups of individuals
    3. Engage in, promote, incite, or facilitate discrimination or other unlawful or harmful conduct in the provision of employment, employment benefits, credit, housing, other economic benefits, or other essential goods and services
    4. Engage in the unauthorized or unlicensed practice of any profession including, but not limited to, financial, legal, medical/health, or related professional practices 
    5. Collect, process, disclose, generate, or infer health, demographic, or other sensitive personal or private information about individuals without rights and consents required by applicable laws
    6. Engage in or facilitate any action or generate any content that infringes, misappropriates, or otherwise violates any third-party rights, including the outputs or results of any products or services using the Llama 2 Materials
    7. Create, generate, or facilitate the creation of malicious code, malware, computer viruses or do anything else that could disable, overburden, interfere with or impair the proper working, integrity, operation or appearance of a website or computer system 



2. Engage in, promote, incite, facilitate, or assist in the planning or development of activities that present a risk of death or bodily harm to individuals, including use of Llama 2 related to the following:
    1. Military, warfare, nuclear industries or applications, espionage, use for materials or activities that are subject to the International Traffic Arms Regulations (ITAR) maintained by the United States Department of State
    2. Guns and illegal weapons (including weapon development)
    3. Illegal drugs and regulated/controlled substances
    4. Operation of critical infrastructure, transportation technologies, or heavy machinery
    5. Self-harm or harm to others, including suicide, cutting, and eating disorders
    6. Any content intended to incite or promote violence, abuse, or any infliction of bodily harm to an individual



3. Intentionally deceive or mislead others, including use of Llama 2 related to the following:
    1. Generating, promoting, or furthering fraud or the creation or promotion of disinformation
    2. Generating, promoting, or furthering defamatory content, including the creation of defamatory statements, images, or other content
    3. Generating, promoting, or further distributing spam
    4. Impersonating another individual without consent, authorization, or legal right
    5. Representing that the use of Llama 2 or outputs are human-generated
    6. Generating or facilitating false online engagement, including fake reviews and other means of fake online engagement 
4. Fail to appropriately disclose to end users any known dangers of your AI system 

Please report any violation of this Policy, software “bug,” or other problems that could lead to a violation of this Policy through one of the following means:

* Reporting issues with the model: [github.com/facebookresearch/llama](http://github.com/facebookresearch/llama)
* Reporting risky content generated by the model: [developers.facebook.com/llama_output_feedback](http://developers.facebook.com/llama_output_feedback)
* Reporting bugs and security concerns: [facebook.com/whitehat/info](http://facebook.com/whitehat/info)
* Reporting violations of the Acceptable Use Policy or unlicensed uses of Llama: [LlamaUseReport@meta.com](mailto:LlamaUseReport@meta.com)


```

## Family `deepseek-ai/esft-token-translation-lite`

- Representative repo: https://huggingface.co/deepseek-ai/ESFT-token-translation-lite (822 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `blackfrost-ai/lfm3`

- Representative repo: https://huggingface.co/Blackfrost-AI/LFM3-1.7B-DERISKED (818 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: LICENSE
- Gated: no

### `LICENSE` (verbatim)
Source: https://huggingface.co/Blackfrost-AI/LFM3-1.7B-DERISKED/blob/main/LICENSE

```text
LFM Open License v1.0 

TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

1. Definitions.

"License" shall mean the terms and conditions for use, reproduction, and distribution as defined by this document.

"Licensor" shall mean Liquid AI, Inc.

"Legal Entity" shall mean the union of the acting entity and all other entities that control, are controlled by, or are under common control with that entity. For the purposes of this definition, "control" means (i) the power, direct or indirect, to cause the direction or management of such entity, whether by contract or otherwise, or (ii) ownership of fifty percent (50%) or more of the outstanding shares, or (iii) beneficial ownership of such entity.

"You" (or "Your") shall mean an individual or Legal Entity exercising permissions granted by this License.

"Source" form shall mean the preferred form for making modifications, including but not limited to software source code, documentation source, and configuration files.

"Object" form shall mean any form resulting from mechanical transformation or translation of a Source form, including but not limited to compiled object code, generated documentation, and conversions to other media types.

"Work" shall mean the work of authorship, whether in Source or Object form, made available under the License, as indicated by a copyright notice that is included in or attached to the work.

"Derivative Works" shall mean any work, whether in Source or Object form, that is based on (or derived from) the Work and for which the editorial revisions, annotations, elaborations, or other modifications represent, as a whole, an original work of authorship. For the purposes of this License, Derivative Works shall not include works that remain separable from, or merely link (or bind by name) to the interfaces of, the Work and Derivative Works thereof.

"Contribution" shall mean any work of authorship, including the original version of the Work and any modifications or additions to that Work or Derivative Works thereof, that is intentionally submitted to Licensor for inclusion in the Work by the copyright owner or by an individual or Legal Entity authorized to submit on behalf of the copyright owner. For the purposes of this definition, "submitted" means any form of electronic, verbal, or written communication sent to the Licensor or its representatives, including but not limited to communication on electronic mailing lists, source code control systems, and issue tracking systems that are managed by, or on behalf of, the Licensor for the purpose of discussing and improving the Work, but excluding communication that is conspicuously marked or otherwise designated in writing by the copyright owner as "Not a Contribution."

"Contributor" shall mean Licensor and any individual or Legal Entity on behalf of whom a Contribution has been received by Licensor and subsequently incorporated within the Work.

"Commercial Use" shall mean any use of the Work for direct or indirect commercial advantage or monetary compensation.

"Qualified Non-Profit Organization" shall mean a Legal Entity that is organized and operated exclusively for religious, charitable, scientific, testing for public safety, literary, or educational purposes, and which is exempt from federal income tax under Section 501(c)(3) of the United States Internal Revenue Code of 1986, as amended, or any equivalent non-profit or charitable organization in a foreign jurisdiction.

"Non-Commercial or Research Purposes" shall mean purposes that do not involve any use of the Work or a Derivative Work for Commercial Use.

"Threshold" shall mean annual revenue of 10 million United States dollars ($10,000,000) or more.

2. Grant of Copyright License. Subject to the terms and conditions of this License, including the Commercial Use limitation set forth in Section 5, each Contributor hereby grants to You a perpetual, worldwide, non-exclusive, no-charge, royalty-free, irrevocable copyright license to reproduce, prepare Derivative Works of, publicly display, publicly perform, sublicense, and distribute the Work and such Derivative Works in Source or Object form.

3. Grant of Patent License. Subject to the terms and conditions of this License, including the Commercial Use limitation set forth in Section 5, each Contributor hereby grants to You a perpetual, worldwide, non-exclusive, no-charge, royalty-free, irrevocable (except as stated in this section) patent license to make, have made, use, offer to sell, sell, import, and otherwise transfer the Work, where such license applies only to those patent claims licensable by such Contributor that are necessarily infringed by their Contribution(s) alone or by combination of their Contribution(s) with the Work to which such Contribution(s) was submitted. If You institute patent litigation against any entity (including a cross-claim or counterclaim in a lawsuit) alleging that the Work or a Contribution incorporated within the Work constitutes direct or contributory patent infringement, then any patent licenses granted to You under this License for that Work shall terminate as of the date such litigation is filed.

4. Redistribution. You may reproduce and distribute copies of the Work or Derivative Works thereof in any medium, with or without modifications, and in Source or Object form, provided that You meet the following conditions:

(a) You must give any other recipients of the Work or Derivative Works a copy of this License; and

(b) You must cause any modified files to carry prominent notices stating that You changed the files; and

(c) You must retain, in the Source form of any Derivative Works that You distribute, all copyright, patent, trademark, and attribution notices from the Source form of the Work, excluding those notices that do not pertain to any part of the Derivative Works; and

(d) If the Work includes a "NOTICE" text file as part of its distribution, then any Derivative Works that You distribute must include a readable copy of the attribution notices contained within such NOTICE file, excluding those notices that do not pertain to any part of the Derivative Works, in at least one of the following places: within a NOTICE text file distributed as part of the Derivative Works; within the Source form or documentation, if provided along with the Derivative Works; or, within a display generated by the Derivative Works, if and wherever such third-party notices normally appear. The contents of the NOTICE file are for informational purposes only and do not modify the License. You may add Your own attribution notices within Derivative Works that You distribute, alongside or as an addendum to the NOTICE text from the Work, provided that such additional attribution notices cannot be construed as modifying the License.

You may add Your own copyright statement to Your modifications and may provide additional or different license terms and conditions for use, reproduction, or distribution of Your modifications, or for any such Derivative Works as a whole, provided Your use, reproduction, and distribution of the Work otherwise complies with the conditions stated in this License.

5. Commercial Use Limitation.

(a) The rights granted under this License for Commercial Use are conditioned upon You or Your Legal Entity not exceeding the Threshold.

(b) Any Commercial Use of the Work or a Derivative Work by a Legal Entity that exceeds the Threshold is not licensed under this Agreement.

(c) The Threshold shall not apply to a Qualified Non-Profit Organization's use of the Work or a Derivative Work for Non-Commercial or Research Purposes.

6. Submission of Contributions. Unless You explicitly state otherwise, any Contribution intentionally submitted for inclusion in the Work by You to the Licensor shall be under the terms and conditions of this License, without any additional terms or conditions. Notwithstanding the above, nothing herein shall supersede or modify the terms of any separate license agreement you may have executed with Licensor regarding such Contributions.

7. Trademarks. This License does not grant permission to use the trade names, trademarks, service marks, or product names of the Licensor, except for the reasonable and customary use in describing the origin of the Work and reproducing the content of the NOTICE file.

8. Disclaimer of Warranty. Unless required by applicable law or agreed to in writing, Licensor provides the Work (and each Contributor provides its Contributions) on an "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied, including, without limitation, any warranties or conditions of TITLE, NON-INFRINGEMENT, MERCHANTABILITY, or FITNESS FOR A PARTICULAR PURPOSE. You are solely responsible for determining the appropriateness of using or redistributing the Work and assume any risks associated with Your exercise of permissions under this License.

9. Limitation of Liability. In no event and under no legal theory, whether in tort (including negligence), contract, or otherwise, unless required by applicable law (such as deliberate and grossly negligent acts) or agreed to in writing, shall any Contributor be liable to You for damages, including any direct, indirect, special, incidental, or consequential damages of any character arising as a result of this License or out of the use or inability to use the Work (including but not limited to damages for loss of goodwill, work stoppage, computer failure or malfunction, or any and all other commercial damages or losses), even if such Contributor has been advised of the possibility of such damages.

10. Accepting Warranty or Additional Liability. While redistributing the Work or Derivative Works thereof, You may choose to offer, and charge a fee for, acceptance of support, warranty, indemnity, or other liability obligations and/or rights consistent with this License. However, in accepting such obligations, You may act only on Your own behalf and on Your sole responsibility, not on behalf of any other Contributor, and only if You agree to indemnify, defend, and hold each Contributor harmless for any liability incurred by, or claims asserted against, such Contributor by reason of your accepting any such warranty or additional liability.

11. Termination. This License will terminate automatically and immediately if You fail to comply with any of its terms and conditions. Upon termination, You must cease all use of the Work and any Derivative Works and delete all copies in Your possession.

END OF TERMS AND CONDITIONS
```

### Model card: License section (verbatim)

```text
This derivative retains the upstream **LFM Open License v1.0 (lfm1.0)**; the complete upstream license text must accompany any authorized distribution. Consult that license for the applicable rights and conditions. Consult the complete license for applicable rights and conditions.

See the [`LiquidAI/LFM3-1.7B`](https://huggingface.co/LiquidAI/LFM3-1.7B) repository for upstream documentation and attribution.

The information on this page is provided as-is. For questions or responsible reporting, use this repository's [Discussions](https://huggingface.co/Blackfrost-AI/LFM3-1.7B-DERISKED/discussions).

---

<div align="center">
  <p><b>LFM3-1.7B-DERISKED</b> · © 2026 Blackfrost Softwares Corp. · <a href="https://blackfrostai.com">blackfrostai.com</a></p>
</div>
```

## Family `deepcogito/cogito-v1`

- Representative repo: https://huggingface.co/deepcogito/cogito-v1-preview-llama-3B (818 downloads)
- Other repos: none
- HF license tags in family: llama3.2
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

### Model card: License section (verbatim)

```text
This repository and the model weights are licensed under the [Llama 3.2 Community License Agreement](https://github.com/meta-llama/llama-models/blob/main/models/llama3_2/LICENSE) (Llama models' default license agreement).
```

## Family `facebook/layerskip-llama2`

- Representative repo: https://huggingface.co/facebook/layerskip-llama2-7B (818 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: LICENSE
- Gated: yes

### `LICENSE` (verbatim)
Source: https://huggingface.co/facebook/layerskip-llama2-7B/blob/main/LICENSE

```text
FAIR Noncommercial Research License
Last Updated: [October 16th 2024]

“Acceptable Use Policy” means the FAIR Acceptable Use Policy, applicable to Research Materials, that is incorporated into this Agreement.

“Agreement” means the terms and conditions for use, reproduction, distribution and modification of the Research Materials set forth herein.

“Documentation” means the specifications, manuals and documentation accompanying Research Materials distributed by Meta.

“Licensee” or “you” means you, or your employer or any other person or entity (if you are entering into this Agreement on such person or entity’s behalf), of the age required under applicable laws, rules or regulations to provide legal consent and that has legal authority to bind your employer or such other person or entity if you are entering in this Agreement on their behalf.

“Meta” or “we” means Meta Platforms Ireland Limited (if you are located in or, if you are an entity, your principal place of business is in the EEA or Switzerland) and Meta Platforms, Inc. (if you are located outside of the EEA or Switzerland).

“Noncommercial Research Uses” means noncommercial research use cases related to research, development, education, processing, or analysis and in each case, is not primarily intended for commercial advantage or monetary compensation to you or others.

“Research Materials” means, collectively, Documentation and the models, software and algorithms, including machine-learning model code, trained model weights, inference-enabling code, training-enabling code, fine-tuning enabling code, demonstration materials and other elements of the foregoing distributed by Meta and made available under this Agreement.

By clicking “I Accept” below or by using or distributing any portion or element of the Research Materials, you agree to be bound by this Agreement.
1. License Rights and Redistribution.
 a. Grant of Rights. You are granted a non-exclusive, worldwide, non-transferable and royalty-free limited license under Meta’s intellectual property or other rights owned by Meta embodied in the Research Materials to use, reproduce, distribute, copy, create derivative works of, and make modifications to the Research Materials.  
 b. Redistribution and Use.  
  i. You will not use the Research Materials or any outputs or results of the Research Materials in connection with any commercial uses or for any uses other than Noncommercial Research Uses;
  ii. Distribution of Research Materials, and any derivative works thereof, are subject to the terms of this Agreement. If you distribute or make the Research Materials, or any derivative works thereof, available to a third party, you may only do so under the terms of this Agreement. You shall also provide a copy of this Agreement to such third party.
  iii.  If you submit for publication the results of research you perform on, using, or otherwise in connection with Research Materials, you must acknowledge the use of Research Materials in your publication.
  iv. Your use of the Research Materials must comply with applicable laws and regulations (including Trade Control Laws) and adhere to the FAIR Acceptable Use Policy, which is hereby incorporated by reference into this Agreement.
2. User Support. Your Noncommercial Research Use of the Research Materials is done at your own discretion; Meta does not process any information nor provide any service in relation to such use.  Meta is under no obligation to provide any support services for the Research Materials. Any support provided is “as is”, “with all faults”, and without warranty of any kind.
3. Disclaimer of Warranty. UNLESS REQUIRED BY APPLICABLE LAW, THE RESEARCH MATERIALS AND ANY OUTPUT AND RESULTS THEREFROM ARE PROVIDED ON AN “AS IS” BASIS, WITHOUT WARRANTIES OF ANY KIND, AND META DISCLAIMS ALL WARRANTIES OF ANY KIND, BOTH EXPRESS AND IMPLIED, INCLUDING, WITHOUT LIMITATION, ANY WARRANTIES OF TITLE, NON-INFRINGEMENT, MERCHANTABILITY, OR FITNESS FOR A PARTICULAR PURPOSE. YOU ARE SOLELY RESPONSIBLE FOR DETERMINING THE APPROPRIATENESS OF USING OR REDISTRIBUTING THE RESEARCH MATERIALS AND ASSUME ANY RISKS ASSOCIATED WITH YOUR USE OF THE RESEARCH MATERIALS AND ANY OUTPUT AND RESULTS.
4. Limitation of Liability. IN NO EVENT WILL META OR ITS AFFILIATES BE LIABLE UNDER ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, TORT, NEGLIGENCE, PRODUCTS LIABILITY, OR OTHERWISE, ARISING OUT OF THIS AGREEMENT, FOR ANY LOST PROFITS OR ANY DIRECT OR INDIRECT, SPECIAL, CONSEQUENTIAL, INCIDENTAL, EXEMPLARY OR PUNITIVE DAMAGES, EVEN IF META OR ITS AFFILIATES HAVE BEEN ADVISED OF THE POSSIBILITY OF ANY OF THE FOREGOING.
5. Intellectual Property.
 a. Subject to Meta’s ownership of Research Materials and derivatives made by or for Meta, with respect to any derivative works and modifications of the Research Materials that are made by you, as between you and Meta, you are and will be the owner of such derivative works and modifications.
 b. If you institute litigation or other proceedings against Meta or any entity (including a cross-claim or counterclaim in a lawsuit) alleging that the Research Materials, outputs or results, or any portion of any of the foregoing, constitutes infringement of intellectual property or other rights owned or licensable by you, then any licenses granted to you under this Agreement shall terminate as of the date such litigation or claim is filed or instituted. You will indemnify and hold harmless Meta from and against any claim by any third party arising out of or related to your use or distribution of the Research Materials.
6. Term and Termination. The term of this Agreement will commence upon your acceptance of this Agreement or access to the Research Materials and will continue in full force and effect until terminated in accordance with the terms and conditions herein. Meta may terminate this Agreement if you are in breach of any term or condition of this Agreement. Upon termination of this Agreement, you shall delete and cease use of the Research Materials. Sections 5, 6 and 9 shall survive the termination of this Agreement. 
7. Governing Law and Jurisdiction. This Agreement will be governed and construed under the laws of the State of California without regard to choice of law principles, and the UN Convention on Contracts for the International Sale of Goods does not apply to this Agreement. The courts of California shall have exclusive jurisdiction of any dispute arising out of this Agreement. 
8. Modifications and Amendments. Meta may modify this Agreement from time to time by posting a revised version at https://huggingface.co/facebook/layerskip-llama2-7B/blob/main/LICENSE; provided that they are similar in spirit to the current version of the Agreement, but may differ in detail to address new problems or concerns. All such changes will be effective immediately. Your continued use of the Research Materials after any modification to this Agreement constitutes your agreement to such modification. Except as provided in this Agreement, no modification or addition to any provision of this Agreement will be binding unless it is in writing and signed by an authorized representative of both you and Meta.


FAIR Acceptable Use Policy 

The Fundamental AI Research (FAIR) team at Meta seeks to further understanding of new and existing research domains with the mission of advancing the state-of-the-art in artificial intelligence through open research for the benefit of all. 

As part of this mission, Meta makes certain research materials available for noncommercial research use. Meta is committed to promoting the safe and responsible use of such research materials.  

Prohibited Uses

You agree you will not use, or allow others to use, Research Materials to:
1.Violate the law or others’ rights, including to:
 a. Engage in, promote, generate, contribute to, encourage, plan, incite, or further illegal or unlawful activity or content, such as:
  i. Violence or terrorism
  ii. Exploitation or harm to children, including the solicitation, creation, acquisition, or dissemination of child exploitative content or failure to report Child Sexual Abuse Material
  iii. Human trafficking, exploitation, and sexual violence
  iv. The illegal distribution of information or materials to minors, including obscene materials, or failure to employ legally required age-gating in connection with such information or materials.
  v. Sexual solicitation
  vi. Any other criminal activity
b. Engage in, promote, incite, or facilitate the harassment, abuse, threatening, or bullying of individuals or groups of individuals
c. Engage in, promote, incite, or facilitate discrimination or other unlawful or harmful conduct in the provision of employment, employment benefits, credit, housing, other economic benefits, or other essential goods and services
d. Engage in the unauthorized or unlicensed practice of any profession including, but not limited to, financial, legal, medical/health, or related professional practices
e. Collect, process, disclose, generate, or infer health, demographic, or other sensitive personal or private information about individuals without rights and consents required by applicable laws
f. Engage in or facilitate any action or generate any content that infringes, misappropriates, or otherwise violates any third-party rights, including the outputs or results of any technology using FAIR research materials
g. Create, generate, or facilitate the creation of malicious code, malware, computer viruses or do anything else that could disable, overburden, interfere with or impair the proper working, integrity, operation or appearance of a website or computer system

2. Engage in, promote, incite, facilitate, or assist in the planning or development of activities that present a risk of death or bodily harm to individuals, including use of research artifacts related to the following:
 a. Military, warfare, nuclear industries or applications, espionage, use for materials or activities that are subject to the International Traffic Arms Regulations (ITAR) maintained by the United States Department of State
 b. Guns and illegal weapons (including weapon development)
 c. Illegal drugs and regulated/controlled substances
 d. Operation of critical infrastructure, transportation technologies, or heavy machinery
 e. Self-harm or harm to others, including suicide, cutting, and eating disorders
 f. Any content intended to incite or promote violence, abuse, or any infliction of bodily harm to an individual
3. Intentionally deceive or mislead others, including use of FAIR Research Materials related to the following:
 a. Generating, promoting, or furthering fraud or the creation or promotion of disinformation
 b. Generating, promoting, or furthering defamatory content, including the creation of defamatory statements, images, or other content
 c. Generating, promoting, or further distributing spam
 d. Impersonating another individual without consent, authorization, or legal right
 e. Representing that outputs of FAIR research materials or outputs from technology using FAIR research materials o are human-generated
 f. Generating or facilitating false online engagement, including fake reviews and other means of fake online engagement
4. Fail to appropriately disclose to end users any known dangers of your Research Materials.

Please report any violation of this Policy or other problems that could lead to a violation of this Policy by submitting a report [here](https://docs.google.com/forms/d/e/1FAIpQLSeb11cryAopJ7LNrC4nxEUXrHY26hfkXQMf_uH-oFgA3WlYZQ/viewform).
```

### Model card: License section (verbatim)

```text
See the [LICENSE](LICENSE) file.
```

## Family `tiantiaf/wavlm-large-age-sex`

- Representative repo: https://huggingface.co/tiantiaf/wavlm-large-age-sex (817 downloads)
- Other repos: none
- HF license tags in family: openrail
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

