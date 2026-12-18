# License batch 96 (2026-12-18)

> For each model family below, classify into tiers A-E per 03_license_tiers.md (strict policy: debatable cases take the more conservative tier with a treatment_note). For each, output YAML: family, license_name, tier, conditions (list: mau_cap, attribution, naming_restriction, aup, maas_restriction, region_exclusion, output_use_restriction, copyleft_scope, non_commercial), the verbatim clause (<= 2 sentences) driving each condition, effective use-case verdicts (internal_tool, saas, on_device, finetune_redistribute, api_resale: allowed / conditional / prohibited / unclear), treatment_note, and confidence. Mark anything ambiguous E.

## Family `novelai/clio-v1-legacy`

- Representative repo: https://huggingface.co/NovelAI/clio-v1-legacy (2,102 downloads)
- Other repos: none
- HF license tags in family: gpl-2.0
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `nvidia/cosmos-h-surgical-simulator`

- Representative repo: https://huggingface.co/nvidia/Cosmos-H-Surgical-Simulator (2,089 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
- Gated: no

### `LICENSE` (verbatim)
Source: https://huggingface.co/nvidia/Cosmos-H-Surgical-Simulator/blob/main/LICENSE

```text
NVIDIA Open Model License Agreement

IMPORTANT NOTICE – PLEASE READ AND AGREE BEFORE USING THE NVIDIA MODELS.

Last Modified: October 24, 2025

This NVIDIA Open Model License Agreement (the "Agreement") is a legal
agreement between the Legal Entity You represent, or if no entity is
identified, You and NVIDIA Corporation and its Affiliates ("NVIDIA") and
governs Your use of the Models that NVIDIA provides to You under this
Agreement. NVIDIA and You are each a "party" and collectively the "parties."

NVIDIA models released under this Agreement are intended to be used
permissively and enable the further development of AI technologies. Subject
to the terms of this Agreement, NVIDIA confirms that:

  * Models are commercially usable.
  * You are free to create and distribute Derivative Models.
  * NVIDIA does not claim ownership to any outputs generated using the
    Models or Derivative Models.

By using, reproducing, modifying, distributing, performing or displaying any
portion or element of the Model or Derivative Model, or otherwise accepting
the terms of this Agreement, you agree to be bound by this Agreement.


1. Definitions.

   The following definitions apply to this Agreement:

   1.1 "Derivative Model" means all (a) modifications to the Model,
       (b) works based on the Model, and (c) any other derivative works of
       the Model. An output is not a Derivative Model.

   1.2 "Legal Entity" means the union of the acting entity and all other
       entities that control, are controlled by, or are under common control
       with that entity. For the purposes of this definition, "control"
       means (a) the power, direct or indirect, to cause the direction or
       management of such entity, whether by contract or otherwise, or
       (b) ownership of fifty percent (50%) or more of the outstanding
       shares, or (c) beneficial ownership of such entity.

   1.3 "Model" means the machine learning model, software, checkpoints,
       learnt weights, algorithms, parameters, configuration files and
       documentation shared under this Agreement.

   1.4 "NVIDIA Cosmos Model" means a multimodal Model shared under this
       Agreement.

   1.5 "Special-Purpose Model" means a Model that is only competent in a
       narrow set of purpose-specific tasks and should not be used for
       unintended or general-purpose applications.

   1.6 "You" or "Your" means an individual or Legal Entity exercising
       permissions granted by this Agreement.


2. Conditions for Use, License Grant, AI Ethics and IP Ownership.

   2.1 Conditions for Use. The Model and any Derivative Model are subject to
       additional terms as described in Section 2 and Section 3 of this
       Agreement and govern Your use. If You institute copyright or patent
       litigation against any entity (including a cross-claim or counterclaim
       in a lawsuit) alleging that the Model or a Derivative Model
       constitutes direct or contributory copyright or patent infringement,
       then any licenses granted to You under this Agreement for that Model
       or Derivative Model will terminate as of the date such litigation is
       filed. If You bypass, disable, reduce the efficacy of, or circumvent
       any technical limitation, safety guardrail or associated safety
       guardrail hyperparameter, encryption, security, digital rights
       management, or authentication mechanism (collectively "Guardrail")
       contained in the Model without a substantially similar Guardrail
       appropriate for your use case, your rights under this Agreement will
       automatically terminate. NVIDIA may indicate in relevant documentation
       that a Model is a Special-Purpose Model. NVIDIA may update this
       Agreement to comply with legal and regulatory requirements at any time
       and You agree to either comply with any updated license or cease Your
       copying, use, and distribution of the Model and any Derivative Model.

   2.2 License Grant. The rights granted herein are explicitly conditioned on
       Your full compliance with the terms of this Agreement. Subject to the
       terms and conditions of this Agreement, NVIDIA hereby grants to You a
       perpetual, worldwide, non-exclusive, no-charge, royalty-free,
       revocable (as stated in Section 2.1) license to publicly perform,
       publicly display, reproduce, use, create derivative works of, make,
       have made, sell, offer for sale, distribute (through multiple tiers of
       distribution) and import the Model.

   2.3 AI Ethics. Use of the Models under the Agreement must be consistent
       with NVIDIA's Trustworthy AI terms found at
       https://www.nvidia.com/en-us/agreements/trustworthy-ai/terms/.

   2.4 NVIDIA owns the Model and any Derivative Models created by NVIDIA.
       Subject to NVIDIA's underlying ownership rights in the Model or its
       Derivative Models, You are and will be the owner of Your Derivative
       Models. NVIDIA claims no ownership rights in outputs. You are
       responsible for outputs and their subsequent uses. Except as expressly
       granted in this Agreement, (a) NVIDIA reserves all rights, interests
       and remedies in connection with the Model and (b) no other license or
       right is granted to you by implication, estoppel or otherwise.


3. Redistribution.

   You may reproduce and distribute copies of the Model or Derivative Models
   thereof in any medium, with or without modifications, provided that You
   meet the following conditions:

   3.1 If you distribute the Model, You must give any other recipients of the
       Model a copy of this Agreement and include the following attribution
       notice within a "Notice" text file with such copies: "Licensed by
       NVIDIA Corporation under the NVIDIA Open Model License";

   3.2 If you distribute or make available a NVIDIA Cosmos Model, or a
       product or service (including an AI model) that contains or uses a
       NVIDIA Cosmos Model, use a NVIDIA Cosmos Model to create a Derivative
       Model, or use a NVIDIA Cosmos Model or its outputs to create, train,
       fine tune, or otherwise improve an AI model, you will include "Built
       on NVIDIA Cosmos" on a related website, user interface, blogpost,
       about page, or product documentation; and

   3.3 You may add Your own copyright statement to Your modifications and may
       provide additional or different license terms and conditions for use,
       reproduction, or distribution of Your modifications, or for any such
       Derivative Models as a whole, provided Your use, reproduction, and
       distribution of the Model otherwise complies with the conditions
       stated in this Agreement.


4. Separate Components.

   The Models may include or be distributed with components provided with
   separate legal notices or terms that accompany the components, such as an
   Open Source Software License or other third-party license. The components
   are subject to the applicable other licenses, including any proprietary
   notices, disclaimers, requirements and extended use rights; except that
   this Agreement will prevail regarding the use of third-party Open Source
   Software License, unless a third-party Open Source Software License
   requires its license terms to prevail. "Open Source Software License"
   means any software, data or documentation subject to any license
   identified as an open source license by the Open Source Initiative
   (https://opensource.org), Free Software Foundation (https://www.fsf.org)
   or other similar open source organization or listed by the Software
   Package Data Exchange (SPDX) Workgroup under the Linux Foundation
   (https://www.spdx.org).


5. Trademarks.

   This Agreement does not grant permission to use the trade names,
   trademarks, service marks, or product names of NVIDIA, except as required
   for reasonable and customary use in describing the origin of the Model and
   reproducing the content of the "Notice" text file.


6. Disclaimer of Warranty.

   UNLESS REQUIRED BY APPLICABLE LAW OR AGREED TO IN WRITING, NVIDIA
   PROVIDES THE MODEL ON AN "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS
   OF ANY KIND, EITHER EXPRESS OR IMPLIED, INCLUDING, WITHOUT LIMITATION, ANY
   WARRANTIES OR CONDITIONS OF TITLE, NON-INFRINGEMENT, MERCHANTABILITY, OR
   FITNESS FOR A PARTICULAR PURPOSE. YOU ARE SOLELY RESPONSIBLE FOR REVIEWING
   MODEL DOCUMENTATION, INCLUDING ANY SPECIAL-PURPOSE MODEL LIMITATIONS, AND
   DETERMINING THE APPROPRIATENESS OF USING OR REDISTRIBUTING THE MODEL,
   DERIVATIVE MODELS AND OUTPUTS. YOU ASSUME ANY RISKS ASSOCIATED WITH YOUR
   EXERCISE OF PERMISSIONS UNDER THIS AGREEMENT.


7. Limitation of Liability.

   IN NO EVENT AND UNDER NO LEGAL THEORY, WHETHER IN TORT (INCLUDING
   NEGLIGENCE), CONTRACT, OR OTHERWISE, UNLESS REQUIRED BY APPLICABLE LAW
   (SUCH AS DELIBERATE AND GROSSLY NEGLIGENT ACTS) OR AGREED TO IN WRITING,
   WILL NVIDIA BE LIABLE TO YOU FOR DAMAGES, INCLUDING ANY DIRECT, INDIRECT,
   SPECIAL, INCIDENTAL, OR CONSEQUENTIAL DAMAGES OF ANY CHARACTER ARISING AS
   A RESULT OF THIS AGREEMENT OR OUT OF THE USE OR INABILITY TO USE THE
   MODEL, DERIVATIVE MODELS OR OUTPUTS (INCLUDING BUT NOT LIMITED TO DAMAGES
   FOR LOSS OF GOODWILL, WORK STOPPAGE, COMPUTER FAILURE OR MALFUNCTION, OR
   ANY AND ALL OTHER COMMERCIAL DAMAGES OR LOSSES), EVEN IF NVIDIA HAS BEEN
   ADVISED OF THE POSSIBILITY OF SUCH DAMAGES.


8. Indemnity.

   You will indemnify and hold harmless NVIDIA from and against any claim by
   any third party arising out of or related to your use or distribution of
   the Model, Derivative Models or outputs.


9. Feedback.

   NVIDIA appreciates your feedback, and You agree that NVIDIA may use it
   without restriction or compensation to You.


10. Governing Law.

    This Agreement will be governed in all respects by the laws of the United
    States and the laws of the State of Delaware, without regard to conflict
    of laws principles or the United Nations Convention on Contracts for the
    International Sale of Goods. The state and federal courts residing in
    Santa Clara County, California will have exclusive jurisdiction over any
    dispute or claim arising out of or related to this Agreement, and the
    parties irrevocably consent to personal jurisdiction and venue in those
    courts; except that, either party may apply for injunctive remedies or an
    equivalent type of urgent legal relief in any jurisdiction.


11. Trade and Compliance.

    You agree to comply with all applicable export, import, trade and
    economic sanctions laws and regulations, as amended, including without
    limitation U.S. Export Administration Regulations and Office of Foreign
    Assets Control regulations. These laws include restrictions on
    destinations, end-users and end-use.


Version Release Date: October 24, 2025

Source: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/

Copyright (c) NVIDIA Corporation. All rights reserved.

```

### Model card: License section (verbatim)

```text
Use of this model is governed by the [NVIDIA Open Model License Agreement](https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/).
```

## Family `lumiopen/llama-poro-2`

- Representative repo: https://huggingface.co/LumiOpen/Llama-Poro-2-8B-Instruct (2,073 downloads)
- Other repos: none
- HF license tags in family: llama3.3
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

### Model card: License section (verbatim)

```text
Built with Llama

Poro 2 8B Instruct is released under the Llama 3.3 Community License. Please review the license terms before use.
```

## Family `xiaozaa/catvton-flux-alpha`

- Representative repo: https://huggingface.co/xiaozaa/catvton-flux-alpha (2,072 downloads)
- Other repos: none
- HF license tags in family: cc-by-nc-2.0
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `realrebelai/lingbot-comfyui`

- Representative repo: https://huggingface.co/realrebelai/LingBot_ComfyUI (2,063 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: https://huggingface.co/robbyant/lingbot-video-dense-1.3b
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

### Model card: License section (verbatim)

```text
Weights inherit the upstream **LingBot-Video license** (see `license_link`). This repo is
a format repack only; review the upstream terms before commercial use or redistribution.

Repack + nodes by [RealRebelAI](https://huggingface.co/realrebelai).
```

## Family `stabilityai/stable-video-diffusion-img2vid-xt-1-1`

- Representative repo: https://huggingface.co/stabilityai/stable-video-diffusion-img2vid-xt-1-1 (2,058 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: LICENSE.md
- Gated: yes

### `LICENSE.md` (verbatim)
Source: https://huggingface.co/stabilityai/stable-video-diffusion-img2vid-xt-1-1/blob/main/LICENSE.md

```text
STABILITY AI COMMUNITY LICENSE AGREEMENT
	
Last Updated: July 5, 2024

1. INTRODUCTION

This Agreement applies to any individual person or entity (“You”, “Your” or “Licensee”) that uses or distributes any portion or element of the Stability AI Materials  or Derivative Works thereof for any Research & Non-Commercial or Commercial purpose. Capitalized terms not otherwise defined herein are defined in Section V below.

This Agreement is intended to allow research, non-commercial, and limited commercial uses of the Models free of charge. In order to ensure that certain limited commercial uses of the Models continue to be allowed, this Agreement  preserves free access to the Models for people or organizations  generating annual revenue of less than US $1,000,000 (or local currency equivalent).  

By clicking “I Accept”  or by using or distributing or using any portion or element of the Stability Materials or Derivative Works, You agree that You have read, understood and are bound by the terms of this Agreement. If You are acting on behalf of a company, organization or other entity, then “You” includes you and that entity, and You agree that You: (i) are an authorized representative of such entity with the authority to bind such entity to this Agreement, and (ii) You agree to the terms of this Agreement on that entity’s behalf. 

2. RESEARCH & NON-COMMERCIAL USE LICENSE

Subject to the terms of this Agreement, Stability AI grants You a non-exclusive, worldwide, non-transferable, non-sublicensable, revocable and royalty-free limited license under Stability AI’s intellectual property or other rights owned by Stability AI embodied in the Stability AI Materials to use, reproduce, distribute, and create Derivative Works of, and make modifications to, the Stability AI Materials for any Research or Non-Commercial Purpose. “Research Purpose” means academic or scientific advancement, and in each case, is not primarily intended for commercial advantage or monetary compensation to You or others. “Non-Commercial Purpose” means any purpose other than a Research Purpose that is not primarily intended for commercial advantage or monetary compensation to You or others, such as personal use (i.e., hobbyist) or evaluation and testing.  

3. COMMERCIAL USE LICENSE

Subject to the terms of this Agreement (including the remainder of this Section III), Stability AI grants You a non-exclusive, worldwide, non-transferable, non-sublicensable, revocable and royalty-free limited license under Stability AI’s intellectual property or other rights owned by Stability AI embodied in the Stability AI Materials to use, reproduce, distribute, and create Derivative Works of, and make modifications to, the Stability AI Materials for any Commercial Purpose. “Commercial Purpose” means any purpose other than a Research Purpose or Non-Commercial Purpose that is primarily intended for commercial advantage or monetary compensation to You or others, including but not limited to, (i) creating, modifying, or distributing Your product or service, including via a hosted service or application programming interface, and (ii) for Your business’s or organization’s internal operations. 
If You are using or distributing the Stability AI Materials for a Commercial Purpose, You must register with Stability AI at (https://stability.ai/community-license). If at any time You or Your Affiliate(s), either individually or in aggregate, generate more than USD $1,000,000 in annual revenue (or the equivalent thereof in Your local currency), regardless of whether that revenue is generated directly or indirectly from the Stability AI Materials or Derivative Works, any licenses granted to You under this Agreement shall terminate as of such date. You must request a license from Stability AI at (https://stability.ai/enterprise) , which Stability AI may grant to You in its sole discretion. If you receive Stability AI Materials, or any Derivative Works thereof, from a Licensee as part of an integrated end user product, then Section III of this Agreement will not apply to you.

4. GENERAL TERMS

Your Research, Non-Commercial, and Commercial License(s) under this Agreement are subject to the following terms.
a.  Distribution & Attribution. If You distribute or make available the Stability AI Materials or a Derivative Work to a third party, or a product or service that uses any portion of them, You shall: (i) provide a copy of this Agreement to that third party, (ii) retain the following attribution notice within a "Notice" text file distributed as a part of such copies: "This Stability AI Model is licensed under the Stability AI Community License, Copyright ©  Stability AI Ltd. All Rights Reserved”, and (iii) prominently display “Powered by Stability AI” on a related website, user interface, blogpost, about page, or product documentation.  If You create a Derivative Work, You may add your own attribution notice(s) to the “Notice” text file included with that Derivative Work, provided that You clearly indicate which attributions apply to the Stability AI Materials and state in the “Notice” text file that You changed the Stability AI Materials and how it was modified.
b.  Use Restrictions. Your use of the Stability AI Materials and Derivative Works, including any output or results of the Stability AI Materials or Derivative Works, must comply with applicable laws and regulations (including Trade Control Laws and equivalent regulations) and adhere to the Documentation and Stability AI’s AUP, which is hereby incorporated by reference. Furthermore, You will not use the Stability AI Materials or Derivative Works, or any output or results of the Stability AI Materials or Derivative Works, to create or improve any foundational generative AI model (excluding the Models or Derivative Works). 
c.  Intellectual Property. 
(i) Trademark License.  No trademark licenses are granted under this Agreement, and in connection with the Stability AI Materials or Derivative Works, You may not use any name or mark owned by or associated with Stability AI or any of its Affiliates, except as required under Section IV(a) herein.
(ii)  Ownership of Derivative Works.  As between You and Stability AI, You are the owner of Derivative Works You create, subject to Stability AI’s ownership of the Stability AI Materials and any Derivative Works made by or for Stability AI.
(iii)  Ownership of Outputs. As between You and Stability AI, You own any outputs generated from the Models or Derivative Works to the extent permitted by applicable law. 
(iv)  Disputes.  If You or Your Affiliate(s) institute litigation or other proceedings against Stability AI (including a cross-claim or counterclaim in a lawsuit) alleging that the Stability AI Materials, Derivative Works or associated outputs or results, or any portion of any of the foregoing, constitutes infringement of intellectual property or other rights owned or licensable by You, then any licenses granted to You under this Agreement shall terminate as of the date such litigation or claim is filed or instituted. You will indemnify and hold harmless Stability AI from and against any claim by any third party arising out of or related to Your use or distribution of the Stability AI Materials or Derivative Works in violation of this Agreement.
(v)  Feedback.  From time to time, You may provide Stability AI with verbal and/or written suggestions, comments or other feedback related to Stability AI’s existing or prospective technology, products or services (collectively, “Feedback”). You are not obligated to provide Stability AI with Feedback, but to the extent that You do, You hereby grant Stability AI a perpetual, irrevocable, royalty-free, fully-paid, sub-licensable, transferable, non-exclusive, worldwide right and license to exploit the Feedback in any manner without restriction. Your Feedback is provided “AS IS” and You make no warranties whatsoever about any Feedback.
d.  Disclaimer Of Warranty. UNLESS REQUIRED BY APPLICABLE LAW, THE STABILITY AI MATERIALS AND ANY OUTPUT AND RESULTS THEREFROM ARE PROVIDED ON AN "AS IS" BASIS, WITHOUT WARRANTIES OF ANY KIND, EITHER EXPRESS OR IMPLIED, INCLUDING, WITHOUT LIMITATION, ANY WARRANTIES OF TITLE, NON-INFRINGEMENT, MERCHANTABILITY, OR FITNESS FOR A PARTICULAR PURPOSE. YOU ARE SOLELY RESPONSIBLE FOR DETERMINING THE APPROPRIATENESS OR LAWFULNESS OF USING OR REDISTRIBUTING THE STABILITY AI MATERIALS, DERIVATIVE WORKS OR ANY OUTPUT OR RESULTS AND ASSUME ANY RISKS ASSOCIATED WITH YOUR USE OF THE STABILITY AI MATERIALS, DERIVATIVE WORKS AND ANY OUTPUT AND RESULTS.
e.  Limitation Of Liability. IN NO EVENT WILL STABILITY AI OR ITS AFFILIATES BE LIABLE UNDER ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, TORT, NEGLIGENCE, PRODUCTS LIABILITY, OR OTHERWISE, ARISING OUT OF THIS AGREEMENT, FOR ANY LOST PROFITS OR ANY DIRECT, INDIRECT, SPECIAL, CONSEQUENTIAL, INCIDENTAL, EXEMPLARY OR PUNITIVE DAMAGES, EVEN IF STABILITY AI OR ITS AFFILIATES HAVE BEEN ADVISED OF THE POSSIBILITY OF ANY OF THE FOREGOING.
f.  Term And Termination. The term of this Agreement will commence upon Your acceptance of this Agreement or access to the Stability AI Materials and will continue in full force and effect until terminated in accordance with the terms and conditions herein. Stability AI may terminate this Agreement if You are in breach of any term or condition of this Agreement. Upon termination of this Agreement, You shall delete and cease use of any Stability AI Materials or Derivative Works. Section IV(d), (e), and (g) shall survive the termination of this Agreement.
g.  Governing Law.  This Agreement will be governed by and constructed in accordance with the laws of the United States and the State of California without regard to choice of law principles, and the UN Convention on Contracts for International Sale of Goods does not apply to this Agreement.

5. DEFINITIONS 

“Affiliate(s)” means any entity that directly or indirectly controls, is controlled by, or is under common control with the subject entity; for purposes of this definition, “control” means direct or indirect ownership or control of more than 50% of the voting interests of the subject entity.

"Agreement" means this Stability AI Community License Agreement.

“AUP” means the Stability AI Acceptable Use Policy available at (https://stability.ai/use-policy), as may be updated from time to time.

"Derivative Work(s)” means (a) any derivative work of the Stability AI Materials as recognized by U.S. copyright laws and (b) any modifications to a Model, and any other model created which is based on or derived from the Model or the Model’s output, including “fine tune” and “low-rank adaptation” models derived from a Model or a Model’s output, but do not include the output of any Model.

“Documentation” means any specifications, manuals, documentation, and other written information provided by Stability AI related to the Software or Models.

“Model(s)" means, collectively, Stability AI’s proprietary models and algorithms, including machine-learning models, trained model weights and other elements of the foregoing listed on Stability’s Core Models Webpage available at (https://stability.ai/core-models), as may be updated from time to time.

"Stability AI" or "we" means Stability AI Ltd. and its Affiliates.

"Software" means Stability AI’s proprietary software made available under this Agreement now or in the future.

“Stability AI Materials” means, collectively, Stability’s proprietary Models, Software and Documentation (and any portion or combination thereof) made available under this Agreement. 

“Trade Control Laws” means any applicable U.S. and non-U.S. export control and trade sanctions laws and regulations.
```

## Family `xtools-at/medgemma-2-e4b`

- Representative repo: https://huggingface.co/xtools-at/medgemma-2-E4B-it-UNCENSORED-heretic (2,057 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: https://developers.google.com/health-ai-developer-foundations/terms
- Gated: no

### `LICENSE.md` (verbatim)
Source: https://huggingface.co/xtools-at/medgemma-2-E4B-it-UNCENSORED-heretic/blob/main/LICENSE.md

```text
By using, reproducing, modifying, distributing, performing, or displaying any
portion or element of the HAI-DEF Services (as defined below), or otherwise
accepting these Health AI Developer Foundations Terms of Use (the
"**Agreement**"), you agree to be bound by this Agreement.

## Section 1: DEFINITIONS

### 1.1 Definitions

(a) "**Clinical Use**" means, any use in diagnosis or treatment of patients
(including as part of a research study).

(b) "**Distribution** " or "**Distribute** " means any transmission, publication,
or other sharing of HAI-DEF or Model Derivatives to a third party, including by
providing or making HAI-DEF or its functionality available as a hosted service
via API, web access, or any other electronic or remote means ("**Hosted
Service**").

(c) "**Google**" means Google LLC.

(d) "**Health AI Developer Foundations** " or "**HAI-DEF** " means the set of
machine learning language models, trained model weights, and parameters
identified at
[developers.google.com/health-ai-developer-foundations](https://developers.google.com/health-ai-developer-foundations.md.txt),
regardless of the source that you obtained it from.

(e) "**Health AI Developer Foundations Services** " or "**HAI-DEF Services**"
means collectively HAI-DEF or Model Derivatives, including as may be accessed or
used via a Hosted Service.

(f) "**Health Regulatory Authority**" means any regulatory authority that
oversees health-related products and services, including any national, supra
national, regional, state, or local regulatory authority, department, bureau,
commission, council, or other authority that is responsible for granting Health
Regulatory Authorizations allowing distribution of products, or overseeing the
development, use, manufacture, transport, storage, or commercialization of
products and services for the diagnosis, cure, prevention, treatment, and/or
mitigation of disorders, diseases, or conditions in humans.

(g) "**Health Regulatory Authorization**" means, with respect to any country or
jurisdiction, all approvals, registrations, licenses, or authorizations from the
relevant Regulatory Authority in a country or jurisdiction for conducting
research, Clinical Use, marketing and/or commercializing of a product or service
in such country or jurisdiction.

(h) "**Model Derivatives**" means (i) all modifications to HAI-DEF, (ii) all
works based on HAI-DEF, or (iii) any other machine learning model which is
created by transfer of patterns of the weights, parameters, operations, or
Output of HAI-DEF, to that model in order to cause that model to perform
similarly to HAI-DEF, including distillation methods that use intermediate data
representations or methods based on the generation of synthetic data Outputs by
HAI-DEF for training that model. Outputs are not deemed Model Derivatives.

(i) "**Output**" means the information content output of HAI-DEF or a Model
Derivative that results from operating or otherwise using HAI-DEF or the Model
Derivative, including via a Hosted Service.

### 1.2

In this Agreement, "**including** " means "**including but not limited to**".

## Section 2: ELIGIBILITY AND USAGE

### 2.1 Eligibility

You represent and warrant that you have the legal capacity to enter into this
Agreement (including being of sufficient age of consent). If you are accessing
or using any of the HAI-DEF Services for or on behalf of a legal entity, (a) you
are entering into this Agreement on behalf of yourself and that legal entity,
(b) you represent and warrant that you have the authority to act on behalf of
and bind that entity to this Agreement, and (c) references to "**you** " or
"**your**" in the remainder of this Agreement refers to both you (as an
individual) and that entity.

### 2.2 Use

You may use, reproduce, modify, Distribute, perform, or display any of the
HAI-DEF Services only in accordance with the terms of this Agreement, and must
not violate (or encourage or permit anyone else to violate) any term of this
Agreement. HAI-DEF's recipe source code, model inference code, model training
code, utility code, and other source code deliverables are licensed under Apache
2.0 available at
<https://www.apache.org/licenses/LICENSE-2.0>.

## Section 3: DISTRIBUTION AND RESTRICTIONS

### 3.1 Distribution and Redistribution

You may reproduce or Distribute copies of HAI-DEF or Model Derivatives if you
meet all of the following conditions:

1. You must include the use restrictions in Section 3.2 as an enforceable provision in any agreement (e.g., license agreement, terms of use, etc.) governing the use and/or Distribution of HAI-DEF or Model Derivatives and you must notify subsequent users you Distribute to that HAI-DEF or Model Derivatives are subject to the use restrictions in Section 3.2.
2. You must provide all third party recipients of HAI-DEF or Model Derivatives a copy of this Agreement.
3. You must, when applicable, seek Health Regulatory Authorization from the relevant Health Regulatory Authority.
4. You must cause any modified files to carry prominent notices stating that you modified the files.
5. All Distributions (other than through a Hosted Service) must be accompanied by a "**Notice** " text file that contains the following notice: "**HAI-DEF
   is provided under and subject to the Health AI Developer Foundations Terms
   of Use found at
   https://developers.google.com/health-ai-developer-foundations/terms**".

You may add your own intellectual property statement to your modifications and,
except as set forth in this Section, may provide additional or different terms
and conditions for use, reproduction, or Distribution of your modifications, or
for any such Model Derivatives as a whole, provided your use, reproduction,
modification, Distribution, performance, and display of HAI-DEF otherwise
complies with the terms and conditions of this Agreement. Any additional or
different terms and conditions you impose must not conflict with the terms of
this Agreement.

### 3.2 Use Restrictions

You must not use any of the HAI-DEF Services:

1. for the restricted uses described in the Health AI Developer Foundations Prohibited Use Policy at <https://developers.google.com/health-ai-developer-foundations/prohibited-use-policy> ("**Prohibited Use Policy**"), which is hereby incorporated by reference into this Agreement;
2. for any use that could cause a Health Regulatory Authority to deem Google to be a "manufacturer" of a medical device; or
3. in violation of applicable laws and regulations.

To the maximum extent permitted by law and without limiting any of Google's
other rights, Google reserves the right to restrict (remotely or otherwise)
usage of any of the HAI-DEF Services that Google reasonably believes are in
violation of this Agreement.

### 3.3 Generated Output

Google will not claim ownership over any original Outputs you generate using
HAI-DEF. You acknowledge that Google or HAI-DEF may generate the same or similar
Outputs for others, including Google, and that Google reserves all of Google's
rights in the Outputs it generates independently of you. You and your users are
solely responsible for Outputs and their subsequent uses.

## Section 4: ADDITIONAL PROVISIONS

### 4.1 Updates

Google may update HAI-DEF from time to time.

### 4.2 Trademarks

Nothing in this Agreement grants you any rights to use Google's trademarks,
trade names, logos or to otherwise suggest endorsement or misrepresent the
relationship between you and Google. Google reserves any rights not expressly
granted herein.

### 4.3 DISCLAIMER OF WARRANTY

UNLESS REQUIRED BY APPLICABLE LAW, THE HAI-DEF SERVICES AND OUTPUTS ARE PROVIDED
ON AN "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, EITHER
EXPRESS OR IMPLIED, INCLUDING ANY WARRANTIES OR CONDITIONS OF TITLE,
NON-INFRINGEMENT, MERCHANTABILITY, OR FITNESS FOR A PARTICULAR PURPOSE. YOU ARE
SOLELY RESPONSIBLE FOR DETERMINING THE APPROPRIATENESS OF USING, REPRODUCING,
MODIFYING, PERFORMING, DISPLAYING, OR DISTRIBUTING ANY OF THE HAI-DEF SERVICES
OR OUTPUTS AND ASSUME ANY AND ALL RISKS ASSOCIATED WITH YOUR USE OR DISTRIBUTION
OF ANY OF THE HAI-DEF SERVICES OR OUTPUTS AND YOUR EXERCISE OF RIGHTS AND
PERMISSIONS UNDER THIS AGREEMENT. YOU AGREE THAT GOOGLE WILL NOT BE DEEMED TO BE
FURNISHING ANY MEDICAL ADVICE OR HEALTH CARE SERVICES BY VIRTUE OF PROVIDING THE
HAI-DEF SERVICES.

### 4.4 LIMITATION OF LIABILITY

TO THE MAXIMUM EXTENT PERMITTED BY APPLICABLE LAW, IN NO EVENT AND UNDER NO
LEGAL THEORY, WHETHER IN TORT (INCLUDING NEGLIGENCE), PRODUCT LIABILITY,
CONTRACT, OR OTHERWISE, UNLESS REQUIRED BY APPLICABLE LAW, WILL GOOGLE OR ITS
AFFILIATES BE LIABLE TO YOU FOR DAMAGES, INCLUDING ANY DIRECT, INDIRECT,
SPECIAL, INCIDENTAL, EXEMPLARY, CONSEQUENTIAL, OR PUNITIVE DAMAGES, OR LOST
PROFITS OF ANY KIND ARISING FROM THIS AGREEMENT OR RELATED TO ANY OF THE HAI-DEF
SERVICES OR OUTPUTS EVEN IF GOOGLE OR ITS AFFILIATES HAVE BEEN ADVISED OF THE
POSSIBILITY OF SUCH DAMAGES.

### 4.5 Indemnification

Unless prohibited by applicable law, you will defend and indemnify Google, and
its affiliates, directors, officers, employees, and contractors against all
liabilities, damages, losses, costs, fees (including legal fees), and expenses
relating to any allegations or third-party legal proceeding (including
regulatory proceedings) to the extent arising from: (a) your violation of any
term of this Agreement; (b) damage or injury to any person or property as a
result of your use of HAI-DEF (including your modification, Distribution,
reproduction, performance, display, or adaptation of HAI-DEF); (c) your gross
negligence or willful misconduct in connection with HAI-DEF; or (d) any claim
that any modifications or combinations to HAI-DEF made by you, including Model
Derivatives, infringe or violate a third party's intellectual property or other
rights, including applicable privacy or data protection rights.

### 4.6 Term, Termination, and Survival

The term of this Agreement will commence upon your acceptance of this Agreement
(including acceptance by your use, modification, or Distribution, reproduction,
performance, or display of any portion or element of the HAI-DEF Services) and
will continue in full force and effect until terminated in accordance with the
terms of this Agreement. Google may terminate this Agreement if you are in
breach of any term of this Agreement or if Google reasonably determines that a
Health Regulatory Authority may deem that Google is, or is reasonably likely to
be considered a "manufacturer" of a medical device in connection with your use
of the HAI-DEF Services. Upon termination of this Agreement, you must delete and
cease use and Distribution of all copies of HAI-DEF and Model Derivatives in
your possession or control. Sections 1, 2.1, 3.3, and 4.2 to 4.7 will survive
the termination of this Agreement.

### 4.7 General Legal Terms

This Agreement states all terms agreed between the parties and supersedes all
other agreements between the parties relating to its subject matter. If any
provision of this Agreement is held to be invalid, illegal or unenforceable, the
rest of the Agreement will remain in effect. Google's delay or omission in
exercising any right under this Agreement will not be treated as a waiver of
that right. CALIFORNIA LAW WILL GOVERN ALL DISPUTES ARISING OUT OF OR RELATING
TO THIS AGREEMENT AND THE HAI-DEF SERVICES, REGARDLESS OF ANY CONFLICT OF LAWS
RULES. THESE DISPUTES WILL BE RESOLVED EXCLUSIVELY IN THE FEDERAL OR STATE
COURTS OF SANTA CLARA COUNTY, CALIFORNIA, USA, AND THE PARTIES CONSENT TO
PERSONAL JURISDICTION IN THOSE COURTS.
```

## Family `internlm/internlm-xcomposer2-4khd`

- Representative repo: https://huggingface.co/internlm/internlm-xcomposer2-4khd-7b (2,039 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `akahsizrr/voltron-1.1-mini`

- Representative repo: https://huggingface.co/Akahsizrr/voltron-1.1-mini (2,031 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `yellow-ai-nlp/komodo`

- Representative repo: https://huggingface.co/Yellow-AI-NLP/komodo-7b-base (2,018 downloads)
- Other repos: none
- HF license tags in family: llama2
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: yes

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

