# License batch 79 (2026-12-07)

> For each model family below, classify into tiers A-E per 03_license_tiers.md (strict policy: debatable cases take the more conservative tier with a treatment_note). For each, output YAML: family, license_name, tier, conditions (list: mau_cap, attribution, naming_restriction, aup, maas_restriction, region_exclusion, output_use_restriction, copyleft_scope, non_commercial), the verbatim clause (<= 2 sentences) driving each condition, effective use-case verdicts (internal_tool, saas, on_device, finetune_redistribute, api_resale: allowed / conditional / prohibited / unclear), treatment_note, and confidence. Mark anything ambiguous E.

<<<<<<< HEAD
## Family `moonshine-ai/moonshine-tiny-ko`

- Representative repo: https://huggingface.co/moonshine-ai/moonshine-tiny-ko (3,299 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

### `LICENSE.txt` (verbatim)
Source: https://huggingface.co/moonshine-ai/moonshine-tiny-ko/blob/main/LICENSE.txt

```text
 MOONSHINE AI COMMUNITY LICENSE AGREEMENT 
 
 Last Updated: June 15th, 2025


I. INTRODUCTION

This Agreement applies to any individual person or entity ("You", "Your" or
"Licensee") that uses or distributes any portion or element of the Moonshine AI
Materials or Derivative Works thereof for any Research & Non-Commercial or
Commercial purpose. Capitalized terms not otherwise defined herein are defined
in Section V below.


This Agreement is intended to allow research, non-commercial, and limited
commercial uses of the Models free of charge. In order to ensure that certain
limited commercial uses of the Models continue to be allowed, this Agreement
preserves free access to the Models for people or organizations generating
annual revenue of less than US $1,000,000 (or local currency equivalent). 


By clicking "I Accept" or by using or distributing or using any portion or
element of the Moonshine Materials or Derivative Works, You agree that You have
read, understood and are bound by the terms of this Agreement. If You are acting
on behalf of a company, organization or other entity, then "You" includes you
and that entity, and You agree that You: (i) are an authorized representative of
such entity with the authority to bind such entity to this Agreement, and (ii)
You agree to the terms of this Agreement on that entity's behalf. 

II. RESEARCH & NON-COMMERCIAL USE LICENSE

Subject to the terms of this Agreement, Moonshine AI grants You a non-exclusive,
worldwide, non-transferable, non-sublicensable, revocable and royalty-free
limited license under Moonshine AI's intellectual property or other rights owned
by Moonshine AI embodied in the Moonshine AI Materials to use, reproduce,
distribute, and create Derivative Works of, and make modifications to, the
Moonshine AI Materials for any Research or Non-Commercial Purpose. "Research
Purpose" means academic or scientific advancement, and in each case, is not
primarily intended for commercial advantage or monetary compensation to You or
others. "Non-Commercial Purpose" means any purpose other than a Research Purpose
that is not primarily intended for commercial advantage or monetary compensation
to You or others, such as personal use (i.e., hobbyist) or evaluation and
testing. 

III. COMMERCIAL USE LICENSE

Subject to the terms of this Agreement (including the remainder of this Section
III), Moonshine AI grants You a non-exclusive, worldwide, non-transferable,
non-sublicensable, revocable and royalty-free limited license under Moonshine
AI's intellectual property or other rights owned by Moonshine AI embodied in the
Moonshine AI Materials to use, reproduce, distribute, and create Derivative
Works of, and make modifications to, the Moonshine AI Materials for any
Commercial Purpose. "Commercial Purpose" means any purpose other than a Research
Purpose or Non-Commercial Purpose that is primarily intended for commercial
advantage or monetary compensation to You or others, including but not limited
to, (i) creating, modifying, or distributing Your product or service, including
via a hosted service or application programming interface, and (ii) for Your
business's or organization's internal operations. If You are using or
distributing the Moonshine AI Materials for a Commercial Purpose, You must
register with Moonshine AI at (https://moonshine.ai/community-license). If at
any time You or Your Affiliate(s), either individually or in aggregate, generate
more than USD $1,000,000 in annual revenue (or the equivalent thereof in Your
local currency), regardless of whether that revenue is generated directly or
indirectly from the Moonshine AI Materials or Derivative Works, any licenses
granted to You under this Agreement shall terminate as of such date. You must
request a license from Moonshine AI at (https://moonshine.ai/license) , which
Moonshine AI may grant to You in its sole discretion. If you receive Moonshine
AI Materials, or any Derivative Works thereof, from a Licensee as part of an
integrated end user product, then Section III of this Agreement will not apply
to you.

IV. GENERAL TERMS

Your Research, Non-Commercial, and Commercial License(s) under this Agreement
are subject to the following terms. a. Distribution & Attribution. If You
distribute or make available the Moonshine AI Materials or a Derivative Work to
a third party, or a product or service that uses any portion of them, You shall:
(i) provide a copy of this Agreement to that third party, (ii) retain the
following attribution notice within a "Notice" text file distributed as a part
of such copies: "This Moonshine AI Model is licensed under the Moonshine AI
Community License, Copyright © Moonshine AI Ltd. All Rights Reserved", and (iii)
prominently display "Powered by Moonshine AI" on a related website, user
interface, blogpost, about page, or product documentation. If You create a
Derivative Work, You may add your own attribution notice(s) to the "Notice" text
file included with that Derivative Work, provided that You clearly indicate
which attributions apply to the Moonshine AI Materials and state in the "Notice"
text file that You changed the Moonshine AI Materials and how it was modified.
b. Use Restrictions. Your use of the Moonshine AI Materials and Derivative
Works, including any output or results of the Moonshine AI Materials or
Derivative Works, must comply with applicable laws and regulations (including
Trade Control Laws and equivalent regulations) and adhere to the Documentation
and Moonshine AI's AUP, which is hereby incorporated by reference. Furthermore,
You will not use the Moonshine AI Materials or Derivative Works, or any output
or results of the Moonshine AI Materials or Derivative Works, to create or
improve any foundational generative AI model (excluding the Models or Derivative
Works). c. Intellectual Property. (i) Trademark License. No trademark licenses
are granted under this Agreement, and in connection with the Moonshine AI
Materials or Derivative Works, You may not use any name or mark owned by or
associated with Moonshine AI or any of its Affiliates, except as required under
Section IV(a) herein. (ii) Ownership of Derivative Works. As between You and
Moonshine AI, You are the owner of Derivative Works You create, subject to
Moonshine AI's ownership of the Moonshine AI Materials and any Derivative Works
made by or for Moonshine AI. (iii) Ownership of Outputs. As between You and
Moonshine AI, You own any outputs generated from the Models or Derivative Works
to the extent permitted by applicable law. (iv) Disputes. If You or Your
Affiliate(s) institute litigation or other proceedings against Moonshine AI
(including a cross-claim or counterclaim in a lawsuit) alleging that the
Moonshine AI Materials, Derivative Works or associated outputs or results, or
any portion of any of the foregoing, constitutes infringement of intellectual
property or other rights owned or licensable by You, then any licenses granted
to You under this Agreement shall terminate as of the date such litigation or
claim is filed or instituted. You will indemnify and hold harmless Moonshine AI
from and against any claim by any third party arising out of or related to Your
use or distribution of the Moonshine AI Materials or Derivative Works in
violation of this Agreement. (v) Feedback. From time to time, You may provide
Moonshine AI with verbal and/or written suggestions, comments or other feedback
related to Moonshine AI's existing or prospective technology, products or
services (collectively, "Feedback"). You are not obligated to provide Moonshine
AI with Feedback, but to the extent that You do, You hereby grant Moonshine AI a
perpetual, irrevocable, royalty-free, fully-paid, sub-licensable, transferable,
non-exclusive, worldwide right and license to exploit the Feedback in any manner
without restriction. Your Feedback is provided "AS IS" and You make no
warranties whatsoever about any Feedback. d. Disclaimer Of Warranty. UNLESS
REQUIRED BY APPLICABLE LAW, THE MOONSHINE AI MATERIALS AND ANY OUTPUT AND
RESULTS THEREFROM ARE PROVIDED ON AN "AS IS" BASIS, WITHOUT WARRANTIES OF ANY
KIND, EITHER EXPRESS OR IMPLIED, INCLUDING, WITHOUT LIMITATION, ANY WARRANTIES
OF TITLE, NON-INFRINGEMENT, MERCHANTABILITY, OR FITNESS FOR A PARTICULAR
PURPOSE. YOU ARE SOLELY RESPONSIBLE FOR DETERMINING THE APPROPRIATENESS OR
LAWFULNESS OF USING OR REDISTRIBUTING THE MOONSHINE AI MATERIALS, DERIVATIVE
WORKS OR ANY OUTPUT OR RESULTS AND ASSUME ANY RISKS ASSOCIATED WITH YOUR USE OF
THE MOONSHINE AI MATERIALS, DERIVATIVE WORKS AND ANY OUTPUT AND RESULTS. e.
Limitation Of Liability. IN NO EVENT WILL MOONSHINE AI OR ITS AFFILIATES BE
LIABLE UNDER ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, TORT, NEGLIGENCE,
PRODUCTS LIABILITY, OR OTHERWISE, ARISING OUT OF THIS AGREEMENT, FOR ANY LOST
PROFITS OR ANY DIRECT, INDIRECT, SPECIAL, CONSEQUENTIAL, INCIDENTAL, EXEMPLARY
OR PUNITIVE DAMAGES, EVEN IF MOONSHINE AI OR ITS AFFILIATES HAVE BEEN ADVISED OF
THE POSSIBILITY OF ANY OF THE FOREGOING. f. Term And Termination. The term of
this Agreement will commence upon Your acceptance of this Agreement or access to
the Moonshine AI Materials and will continue in full force and effect until
terminated in accordance with the terms and conditions herein. Moonshine AI may
terminate this Agreement if You are in breach of any term or condition of this
Agreement. Upon termination of this Agreement, You shall delete and cease use of
any Moonshine AI Materials or Derivative Works. Section IV(d), (e), and (g)
shall survive the termination of this Agreement. g. Governing Law. This
Agreement will be governed by and constructed in accordance with the laws of the
United States and the State of California without regard to choice of law
principles, and the UN Convention on Contracts for International Sale of Goods
does not apply to this Agreement.

V. DEFINITIONS 

"Affiliate(s)" means any entity that directly or indirectly controls, is
controlled by, or is under common control with the subject entity; for purposes
of this definition, "control" means direct or indirect ownership or control of
more than 50% of the voting interests of the subject entity. "Agreement" means
this Moonshine AI Community License Agreement. "AUP" means the Moonshine AI
Acceptable Use Policy available at https://moonshine.ai/use-policy, as may be
updated from time to time. "Derivative Work(s)" means (a) any derivative work of
the Moonshine AI Materials as recognized by U.S. copyright laws and (b) any
modifications to a Model, and any other model created which is based on or
derived from the Model or the Model's output, including"fine tune" and "low-rank
adaptation" models derived from a Model or a Model's output, but do not include
the output of any Model. "Documentation" means any specifications, manuals,
documentation, and other written information provided by Moonshine AI related to
the Software or Models. "Model(s)" means, collectively, Moonshine AI's
proprietary models and algorithms, including machine-learning models, trained
model weights and other elements of the foregoing. "Moonshine AI" or "we" means
Moonshine AI Ltd. and its Affiliates. "Software" means Moonshine AI's
proprietary software made available under this Agreement now or in the future. "
Moonshine AI Materials" means, collectively, Moonshine's proprietary Models,
Software and Documentation (and any portion or combination thereof) made
available under this Agreement. "Trade Control Laws" means any applicable U.S.
and non-U.S. export control and trade sanctions laws and regulations.
```

## Family `nousresearch/deephermes-3-llama-3`

- Representative repo: https://huggingface.co/NousResearch/DeepHermes-3-Llama-3-8B-Preview (3,246 downloads)
- Other repos: none
- HF license tags in family: llama3
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `ai-sage/gigachat4`

- Representative repo: https://huggingface.co/ai-sage/GigaChat4-37B-A4B-bf16 (2,138 downloads)
- Other repos: ai-sage/GigaChat4-708B-A41B-bf16
- HF license tags in family: mit, other
- Current atlas tier (pre-audit): A, E
- Card license_link: https://huggingface.co/ai-sage/GigaChat4-37B-A4B-bf16/blob/main/LICENSE.txt
- Gated: no

### `LICENSE.txt` (verbatim)
Source: https://huggingface.co/ai-sage/GigaChat4-37B-A4B-bf16/blob/main/LICENSE.txt

```text
# Noncommercial License 1.0

Copyright (c) 2026 Giga

## Acceptance

In order to get any license under these terms, you must agree
to them as both strict obligations and conditions to all
your licenses.

## Copyright License

The licensor grants you a copyright license to use, reproduce,
modify, and distribute the software, in whole or in part, and
to create, use, reproduce, modify, and distribute changes and
new works based on the software, solely for permitted purposes
and subject to these terms.

## Modifications and Distribution

For purposes of these terms, "model" means any machine learning
model provided by the licensor as part of the software, including
its weights and checkpoints. "Derivatives" means modified versions
of the model, adapters and other model components derived from it,
and models trained to reproduce or transfer its capabilities using
it as a teacher or its outputs as training data. In the definition
of Derivatives, references to the model also include its Derivatives.
Outputs are not Derivatives merely because the model or a Derivative
generated them.

The permissions above apply to the model and Derivatives.
You agree to use the software, changes and new works based on
the software, and all Derivatives solely for noncommercial
purposes. Using the model or Derivatives to generate outputs
for commercial purposes is prohibited.

When distributing any part of the software, any changes or
new works based on it, or any Derivatives, you must include
a copy of these terms and retain existing copyright and
license notices. Each recipient receives an offer directly
from the licensor to exercise the rights granted under these
terms. You must make the same offer under these terms for
the copyright you hold in your contributions to distributed
changes, new works, and Derivatives, and must not grant
permissions for those materials that conflict with these
terms. All other terms remain applicable.

## Patent License

Subject to these terms, the licensor also licenses you, for
permitted purposes, under any patent claims it is authorized
to license, now or in the future, that would be infringed by
your use of the software. This patent license is subject to
the Patent Defense section below.

## Noncommercial Purposes

A noncommercial purpose is one that is not primarily intended
for or directed toward commercial advantage or monetary
compensation. Any noncommercial purpose is a permitted purpose.

Whether a use is noncommercial depends on its purpose, not
solely on whether access is free or on the legal form of the
user. Individuals and organizations may exercise the rights
granted under these terms only for noncommercial purposes.
Research, experimentation, and testing must also satisfy this
definition.

## Personal Uses

Personal use for research, experiment, and testing for
the benefit of public knowledge, personal study, private
entertainment, hobby projects, amateur pursuits, or religious
observance, without any anticipated commercial application,
is use for a permitted purpose.

## Fair Use

You may have "fair use" rights for the software under the
law. These terms do not limit them.

## No Other Rights

These terms do not allow you to sublicense or transfer any of
your licenses to anyone else, or prevent the licensor from
granting licenses to anyone else. These terms do not imply
any other licenses.

## Patent Defense

If you make any written claim that the software infringes or
contributes to infringement of any patent, your patent license
for the software granted under these terms ends immediately. If
your company makes such a claim, your patent license ends
immediately for work on behalf of your company.

## Violations

The first time you are notified in writing that you have
violated any of these terms, or done anything with the software
not covered by your licenses, your licenses can nonetheless
continue if you come into full compliance with these terms,
and take practical steps to correct past violations, within
10 days of receiving notice.  Otherwise, all your licenses
end immediately.

## No Liability

***As far as the law allows, the software comes as is, without
any warranty or condition, and the licensor will not be liable
to you for any damages arising out of these terms or the use
or nature of the software, under any kind of legal claim.***

## Definitions

The **licensor** is the individual or entity offering these
terms.

The **software** means the materials the licensor makes
available under these terms, including the model, weights,
checkpoints, source code, tokenizers, configuration files,
chat templates, and accompanying documentation. Materials
expressly identified as governed by separate license terms
remain subject to those separate terms.

**You** refers to the individual or legal entity agreeing to
these terms.

**Your company** means any legal entity, sole proprietorship,
or other organization on whose behalf you exercise rights
under these terms, including you if you are an entity, and
any organization that controls, is controlled by, or is under
common control with it. **Control** means the direct or indirect
power to direct an organization's management or policies,
through ownership, voting rights, contract, or otherwise.

**Your licenses** are all the licenses granted to you for the
software under these terms.

**Use** means anything you do with the software requiring one
of your licenses.

```

### Model card: License section (verbatim)

```text
GigaChat 4 37B-A4B is released under the [Noncommercial License 1.0](LICENSE.txt).
```

## Family `nvidia/privasis-cleaner`

- Representative repo: https://huggingface.co/nvidia/Privasis-Cleaner-4B (2,590 downloads)
- Other repos: nvidia/Privasis-Cleaner-0.6B
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: LICENSE
- Gated: no

### `LICENSE` (verbatim)
Source: https://huggingface.co/nvidia/Privasis-Cleaner-4B/blob/main/LICENSE

```text
NVIDIA License

1. Definitions

“Licensor” means any person or entity that distributes its Work.
“Work” means (a) the original work of authorship made available under this license, which may include software, dataset(s), documentation, or other files, and (b) any additions to or derivative works  thereof  that are made available under this license.
The terms “reproduce,” “reproduction,” “derivative works,” and “distribution” have the meaning as provided under U.S. copyright law; provided, however, that for the purposes of this license, derivative works shall not include works that remain separable from, or merely link (or bind by name) to the interfaces of, the Work.
Works are “made available” under this license by including in or with the Work either (a) a copyright notice referencing the applicability of this license to the Work, or (b) a copy of this license.

2. License Grant

2.1 Copyright Grant. Subject to the terms and conditions of this license, each Licensor grants to you a perpetual, worldwide, non-exclusive, royalty-free, copyright license to use, reproduce, prepare derivative works of, publicly display, publicly perform, sublicense and distribute its Work and any resulting derivative works in any form.

3. Limitations

3.1 Redistribution. You may reproduce or distribute the Work only if (a) you do so under this license, (b) you include a complete copy of this license with your distribution, and (c) you retain without modification any copyright, patent, trademark, or attribution notices that are present in the Work.

3.2 Derivative Works. You may specify that additional or different terms apply to the use, reproduction, and distribution of your derivative works of the Work (“Your Terms”) only if (a) Your Terms provide that the use limitation in Section 3.3 applies to your derivative works, and (b) you identify the specific derivative works that are subject to Your Terms. Notwithstanding Your Terms, this license (including the redistribution requirements in Section 3.1) will continue to apply to the Work itself.

3.3 Use Limitation. The Work and any derivative works thereof only may be used or intended for use non-commercially. Notwithstanding the foregoing, NVIDIA Corporation and its affiliates may use the Work and any derivative works commercially. As used herein, “non-commercially” means for research or evaluation purposes only.

3.4 Patent Claims. If you bring or threaten to bring a patent claim against any Licensor (including any claim, cross-claim or counterclaim in a lawsuit) to enforce any patents that you allege are infringed by any Work, then your rights under this license from such Licensor (including the grant in Section 2.1) will terminate immediately.

3.5 Trademarks. This license does not grant any rights to use any Licensor’s or its affiliates’ names, logos, or trademarks, except as necessary to reproduce the notices described in this license.

3.6 Termination. If you violate any term of this license, then your rights under this license (including the grant in Section 2.1) will terminate immediately.

4. Disclaimer of Warranty.

THE WORK IS PROVIDED “AS IS” WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, EITHER EXPRESS OR IMPLIED, INCLUDING WARRANTIES OR CONDITIONS OF 
MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE, TITLE OR NON-INFRINGEMENT. YOU BEAR THE RISK OF UNDERTAKING ANY ACTIVITIES UNDER THIS LICENSE. 

5. Limitation of Liability.

EXCEPT AS PROHIBITED BY APPLICABLE LAW, IN NO EVENT AND UNDER NO LEGAL THEORY, WHETHER IN TORT (INCLUDING NEGLIGENCE), CONTRACT, OR OTHERWISE SHALL ANY LICENSOR BE LIABLE TO YOU FOR DAMAGES, INCLUDING ANY DIRECT, INDIRECT, SPECIAL, INCIDENTAL, OR CONSEQUENTIAL DAMAGES ARISING OUT OF OR RELATED TO THIS LICENSE, THE USE OR INABILITY TO USE THE WORK (INCLUDING BUT NOT LIMITED TO LOSS OF GOODWILL, BUSINESS INTERRUPTION, LOST PROFITS OR DATA, COMPUTER FAILURE OR MALFUNCTION, OR ANY OTHER DAMAGES OR LOSSES), EVEN IF THE LICENSOR HAS BEEN ADVISED OF THE POSSIBILITY OF SUCH DAMAGES.


```

### Model card: License section (verbatim)

```text
NVIDIA License (Non-Commercial)
```

## Family `llava-hf/vip-llava`

- Representative repo: https://huggingface.co/llava-hf/vip-llava-7b-hf (3,180 downloads)
=======
## Family `declare-lab/tangoflux`

- Representative repo: https://huggingface.co/declare-lab/TangoFlux (2,493 downloads)
>>>>>>> origin/main
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

### Model card: License section (verbatim)

```text
Llama 2 is licensed under the LLAMA 2 Community License, 
Copyright (c) Meta Platforms, Inc. All Rights Reserved.
```

<<<<<<< HEAD
## Family `avaturn-live/avtr-1`

- Representative repo: https://huggingface.co/avaturn-live/avtr-1 (3,178 downloads)
=======
## Family `yellow-ai-nlp/komodo`

- Representative repo: https://huggingface.co/Yellow-AI-NLP/komodo-7b-base (2,481 downloads)
- Other repos: none
- HF license tags in family: llama2
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: yes

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `davidau/qwen3`

- Representative repo: https://huggingface.co/DavidAU/Qwen3-0.6B-heretic-abliterated-uncensored (1,584 downloads)
- Other repos: DavidAU/Qwen3-4B-2507-Thinking-heretic-abliterated-uncensored
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `coral-project/roest-v3-wav2vec2`

- Representative repo: https://huggingface.co/CoRal-project/roest-v3-wav2vec2-315m (2,459 downloads)
- Other repos: none
- HF license tags in family: openrail
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `nvidia/nvidia-nemotronlabs-ai-for-media-sports-tennis`

- Representative repo: https://huggingface.co/nvidia/NVIDIA-NemotronLabs-AI-for-Media-Sports-Tennis (2,451 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: https://openmdw.ai/license/1-1/
- Gated: no

### `LICENSE` (verbatim)
Source: https://huggingface.co/nvidia/NVIDIA-NemotronLabs-AI-for-Media-Sports-Tennis/blob/main/LICENSE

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
Governing Terms: Use of this model is governed by the [OpenMDW License Agreement v1.1 (OpenMDW-1.1)](https://openmdw.ai/license/1-1/)<br>
```

## Family `antony66/whisper-large-v3-russian`

- Representative repo: https://huggingface.co/antony66/whisper-large-v3-russian (2,440 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `valurank/minilm-l6-keyword-extraction`

- Representative repo: https://huggingface.co/valurank/MiniLM-L6-Keyword-Extraction (2,438 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

### `LICENSE` (verbatim)
Source: https://huggingface.co/valurank/MiniLM-L6-Keyword-Extraction/blob/main/LICENSE

```text
MICROSOFT REFERENCE SOURCE LICENSE (MS-RSL)

This license governs use of the accompanying software. If you use the software, you accept this license. If you do not accept the license, do not use the software.

1. Definitions
The terms "reproduce," "reproduction" and "distribution" have the same meaning here as under U.S. copyright law.

"You" means the licensee of the software.

"Your company" means the company you worked for when you downloaded the software.

"Reference use" means use of the software within your company as a reference, in read only form, for the sole purposes of debugging your products, maintaining your products, or enhancing the interoperability of your products with the software, and specifically excludes the right to distribute the software outside of your company.

"Licensed patents" means any Licensor patent claims which read directly on the software as distributed by the Licensor under this license.

2. Grant of Rights
(A) Copyright Grant- Subject to the terms of this license, the Licensor grants you a non-transferable, non-exclusive, worldwide, royalty-free copyright license to reproduce the software for reference use.

(B) Patent Grant- Subject to the terms of this license, the Licensor grants you a non-transferable, non-exclusive, worldwide, royalty-free patent license under licensed patents for reference use.

3. Limitations
(A) No Trademark License- This license does not grant you any rights to use the Licensor's name, logo, or trademarks.

(B) If you begin patent litigation against the Licensor over patents that you think may apply to the software (including a cross-claim or counterclaim in a lawsuit), your license to the software ends automatically.

(C) The software is licensed "as-is." You bear the risk of using it. The Licensor gives no express warranties, guarantees or conditions. You may have additional consumer rights under your local laws which this license cannot change. To the extent permitted under your local laws, the Licensor excludes the implied warranties of merchantability, fitness for a particular purpose and non-infringement.
```

## Family `nvidia/qwen2.5-vl`

- Representative repo: https://huggingface.co/nvidia/Qwen2.5-VL-7B-Surg-CholecT50 (2,417 downloads)
>>>>>>> origin/main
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

<<<<<<< HEAD
## Family `facebook/perception-lm`

- Representative repo: https://huggingface.co/facebook/Perception-LM-8B (3,172 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: yes

### `LICENSE` (verbatim)
Source: https://huggingface.co/facebook/Perception-LM-8B/blob/main/LICENSE

```text
FAIR Noncommercial Research License
Last Updated: April 17, 2025

“Acceptable Use Policy” means the FAIR Acceptable Use Policy, applicable to Research Materials, that is incorporated into this Agreement.

“Agreement” means the terms and conditions for use, reproduction, distribution and modification of the Research Materials set forth herein.


“Documentation” means the specifications, manuals and documentation accompanying 
Research Materials distributed by Meta.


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


8. Modifications and Amendments. Meta may modify this Agreement from time to time by posting a revised version at [https://huggingface.co/facebook/Perception-LM-8B/resolve/main/LICENSE]; provided that they are similar in spirit to the current version of the Agreement, but may differ in detail to address new problems or concerns. All such changes will be effective immediately. Your continued use of the Research Materials after any modification to this Agreement constitutes your agreement to such modification. Except as provided in this Agreement, no modification or addition to any provision of this Agreement will be binding unless it is in writing and signed by an authorized representative of both you and Meta.


FAIR Acceptable Use Policy 

The Fundamental AI Research (FAIR) team at Meta seeks to further understanding of new and existing research domains with the mission of advancing the state-of-the-art in artificial intelligence through open research for the benefit of all. 

As part of this mission, Meta makes certain research materials available for noncommercial research use. Meta is committed to promoting the safe and responsible use of such research materials.  

Prohibited Uses

You agree you will not use, or allow others to use, Research Materials to:

 Violate the law or others’ rights, including to:
Engage in, promote, generate, contribute to, encourage, plan, incite, or further illegal or unlawful activity or content, such as:
Violence or terrorism
Exploitation or harm to children, including the solicitation, creation, acquisition, or dissemination of child exploitative content or failure to report Child Sexual Abuse Material
Human trafficking, exploitation, and sexual violence
The illegal distribution of information or materials to minors, including obscene materials, or failure to employ legally required age-gating in connection with such information or materials.
Sexual solicitation
Any other criminal activity

Engage in, promote, incite, or facilitate the harassment, abuse, threatening, or bullying of individuals or groups of individuals

Engage in, promote, incite, or facilitate discrimination or other unlawful or harmful conduct in the provision of employment, employment benefits, credit, housing, other economic benefits, or other essential goods and services

Engage in the unauthorized or unlicensed practice of any profession including, but not limited to, financial, legal, medical/health, or related professional practices

Collect, process, disclose, generate, or infer health, demographic, or other sensitive personal or private information about individuals without rights and consents required by applicable laws

Engage in or facilitate any action or generate any content that infringes, misappropriates, or otherwise violates any third-party rights, including the outputs or results of any technology using FAIR research materials

Create, generate, or facilitate the creation of malicious code, malware, computer viruses or do anything else that could disable, overburden, interfere with or impair the proper working, integrity, operation or appearance of a website or computer system

2. Engage in, promote, incite, facilitate, or assist in the planning or development of activities that present a risk of death or bodily harm to individuals, including use of research artifacts related to the following:

Military, warfare, nuclear industries or applications, espionage, use for materials or activities that are subject to the International Traffic Arms Regulations (ITAR) maintained by the United States Department of State

Guns and illegal weapons (including weapon development)

Illegal drugs and regulated/controlled substances

Operation of critical infrastructure, transportation technologies, or heavy machinery

Self-harm or harm to others, including suicide, cutting, and eating disorders

Any content intended to incite or promote violence, abuse, or any infliction of bodily harm to an individual

3. Intentionally deceive or mislead others, including use of FAIR Research Materials related to the following:

 Generating, promoting, or furthering fraud or the creation or promotion of disinformation

 Generating, promoting, or furthering defamatory content, including the creation of defamatory statements, images, or other content

Generating, promoting, or further distributing spam

 Impersonating another individual without consent, authorization, or legal right

Representing that outputs of FAIR research materials or outputs from technology using FAIR research materials are human-generated

Generating or facilitating false online engagement, including fake reviews and other means of fake online engagement

4. Fail to appropriately disclose to end users any known dangers of your Research Materials.

Please report any violation of this Policy or other problems that could lead to a violation of this Policy by submitting a report here [https://docs.google.com/forms/d/e/1FAIpQLSeb11cryAopJ7LNrC4nxEUXrHY26hfkXQMf_uH-oFgA3WlYZQ/viewform]. 


```

## Family `suparious/fp-image-to-video-flux.1-hv`

- Representative repo: https://huggingface.co/Suparious/FP-image-to-video-FLUX.1-HV-bf16 (3,163 downloads)
- Other repos: none
- HF license tags in family: openrail
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `muinez/ltxvideo`

- Representative repo: https://huggingface.co/Muinez/ltxvideo-2b-nsfw (3,155 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `gsai-ml/llada-v`

- Representative repo: https://huggingface.co/GSAI-ML/LLaDA-V (3,133 downloads)
- Other repos: none
- HF license tags in family: (none)
=======
## Family `1aurent/vit-small-patch8-224.lunit-dino`

- Representative repo: https://huggingface.co/1aurent/vit_small_patch8_224.lunit_dino (2,402 downloads)
- Other repos: none
- HF license tags in family: other
>>>>>>> origin/main
- Current atlas tier (pre-audit): E
- Card license_link: https://github.com/lunit-io/benchmark-ssl-pathology/blob/main/LICENSE
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `tiiuae/falcon-h1-tiny-tool-calling`

- Representative repo: https://huggingface.co/tiiuae/Falcon-H1-Tiny-Tool-Calling-90M (2,380 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: https://falconllm.tii.ae/falcon-terms-and-conditions.html
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

