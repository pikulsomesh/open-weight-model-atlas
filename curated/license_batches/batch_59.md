# License batch 59 (2026-12-10)

> For each model family below, classify into tiers A-E per 03_license_tiers.md (strict policy: debatable cases take the more conservative tier with a treatment_note). For each, output YAML: family, license_name, tier, conditions (list: mau_cap, attribution, naming_restriction, aup, maas_restriction, region_exclusion, output_use_restriction, copyleft_scope, non_commercial), the verbatim clause (<= 2 sentences) driving each condition, effective use-case verdicts (internal_tool, saas, on_device, finetune_redistribute, api_resale: allowed / conditional / prohibited / unclear), treatment_note, and confidence. Mark anything ambiguous E.

## Family `onnx-models/all-minilm-l6-v2-onnx`

- Representative repo: https://huggingface.co/onnx-models/all-MiniLM-L6-v2-onnx (9,809 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `nvidia/llama-3.1-nemotron-safety-guard`

- Representative repo: https://huggingface.co/nvidia/Llama-3.1-Nemotron-Safety-Guard-8B-v3 (9,737 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

### Model card: License section (verbatim)

```text
GOVERNING TERMS: Your use of this model is governed by the NVIDIA Open Model License. Additional Information: Llama 3.1 Community License Agreement. Built with Llama.

**Model Developer:** NVIDIA

**Model Dates:**

Trained between Feb 2025 and July 2025

### Deployment Geography: 
Global

### Use Case: 
This model is intended for developers and researchers building LLMs 

### Release Date: 
10/28/2025
```

## Family `typhoon-ai/llama-3-typhoon-v1.5`

- Representative repo: https://huggingface.co/typhoon-ai/llama-3-typhoon-v1.5-8b-instruct (9,735 downloads)
- Other repos: none
- HF license tags in family: llama3
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

### `LICENSE` (verbatim)
Source: https://huggingface.co/typhoon-ai/llama-3-typhoon-v1.5-8b-instruct/blob/main/LICENSE

```text
META LLAMA 3 COMMUNITY LICENSE AGREEMENT
Meta Llama 3 Version Release Date: April 18, 2024

“Agreement” means the terms and conditions for use, reproduction, distribution and modification of the
Llama Materials set forth herein.

“Documentation” means the specifications, manuals and documentation accompanying Meta Llama 3
distributed by Meta at https://llama.meta.com/get-started/.

“Licensee” or “you” means you, or your employer or any other person or entity (if you are entering into
this Agreement on such person or entity’s behalf), of the age required under applicable laws, rules or
regulations to provide legal consent and that has legal authority to bind your employer or such other
person or entity if you are entering in this Agreement on their behalf.

“Meta Llama 3” means the foundational large language models and software and algorithms, including
machine-learning model code, trained model weights, inference-enabling code, training-enabling code,
fine-tuning enabling code and other elements of the foregoing distributed by Meta at
https://llama.meta.com/llama-downloads.

“Llama Materials” means, collectively, Meta’s proprietary Meta Llama 3 and Documentation (and any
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
thereof), or a product or service that uses any of them, including another AI model, you shall (A) provide
a copy of this Agreement with any such Llama Materials; and (B) prominently display “Built with Meta
Llama 3” on a related website, user interface, blogpost, about page, or product documentation. If you
use the Llama Materials to create, train, fine tune, or otherwise improve an AI model, which is
distributed or made available, you shall also include “Llama 3” at the beginning of any such AI model
name.

      ii. If you receive Llama Materials, or any derivative works thereof, from a Licensee as part 
of an integrated end user product, then Section 2 of this Agreement will not apply to you.

      iii. You must retain in all copies of the Llama Materials that you distribute the following
attribution notice within a “Notice” text file distributed as a part of such copies: “Meta Llama 3 is
licensed under the Meta Llama 3 Community License, Copyright © Meta Platforms, Inc. All Rights
Reserved.”

      iv. Your use of the Llama Materials must comply with applicable laws and regulations
(including trade compliance laws and regulations) and adhere to the Acceptable Use Policy for the Llama
Materials (available at https://llama.meta.com/llama3/use-policy), which is hereby incorporated by
reference into this Agreement.

      v. You will not use the Llama Materials or any output or results of the Llama Materials to
improve any other large language model (excluding Meta Llama 3 or derivative works thereof).

2. Additional Commercial Terms. If, on the Meta Llama 3 version release date, the monthly active users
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
use “Llama 3” (the “Mark”) solely as required to comply with the last sentence of Section 1.b.i. You will
comply with Meta’s brand guidelines (currently accessible at
https://about.meta.com/brand/resources/meta/company-brand/ ). All goodwill arising out of your use
of the Mark will inure to the benefit of Meta.

  b. Subject to Meta’s ownership of Llama Materials and derivatives made by or for Meta, with
respect to any derivative works and modifications of the Llama Materials that are made by you, as
between you and Meta, you are and will be the owner of such derivative works and modifications.

  c. If you institute litigation or other proceedings against Meta or any entity (including a
cross-claim or counterclaim in a lawsuit) alleging that the Llama Materials or Meta Llama 3 outputs or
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

## Family `nvidia/cosmos3-h-dreams`

- Representative repo: https://huggingface.co/nvidia/Cosmos3-H-Dreams (9,674 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
- Gated: no

### `LICENSE` (verbatim)
Source: https://huggingface.co/nvidia/Cosmos3-H-Dreams/blob/main/LICENSE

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
GOVERNING DOWNLOAD TERMS: Use of the model is governed by the [NVIDIA Open Model License Agreement](https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/).

Additional Information: Use of the [Cosmos3-H-Embodied-Nano](https://huggingface.co/nvidia/Cosmos3-H-Embodied-Nano) base model is governed by the [NVIDIA Open Model License Agreement](https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/).
```

## Family `shenzhi-wang/llama3`

- Representative repo: https://huggingface.co/shenzhi-wang/Llama3-8B-Chinese-Chat (9,623 downloads)
- Other repos: none
- HF license tags in family: llama3
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

### `LICENSE` (verbatim)
Source: https://huggingface.co/shenzhi-wang/Llama3-8B-Chinese-Chat/blob/main/LICENSE

```text
META LLAMA 3 COMMUNITY LICENSE AGREEMENT
Meta Llama 3 Version Release Date: April 18, 2024

“Agreement” means the terms and conditions for use, reproduction, distribution and modification of the
Llama Materials set forth herein.

“Documentation” means the specifications, manuals and documentation accompanying Meta Llama 3
distributed by Meta at https://llama.meta.com/get-started/.

“Licensee” or “you” means you, or your employer or any other person or entity (if you are entering into
this Agreement on such person or entity’s behalf), of the age required under applicable laws, rules or
regulations to provide legal consent and that has legal authority to bind your employer or such other
person or entity if you are entering in this Agreement on their behalf.

“Meta Llama 3” means the foundational large language models and software and algorithms, including
machine-learning model code, trained model weights, inference-enabling code, training-enabling code,
fine-tuning enabling code and other elements of the foregoing distributed by Meta at
https://llama.meta.com/llama-downloads.

“Llama Materials” means, collectively, Meta’s proprietary Meta Llama 3 and Documentation (and any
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
thereof), or a product or service that uses any of them, including another AI model, you shall (A) provide
a copy of this Agreement with any such Llama Materials; and (B) prominently display “Built with Meta
Llama 3” on a related website, user interface, blogpost, about page, or product documentation. If you
use the Llama Materials to create, train, fine tune, or otherwise improve an AI model, which is
distributed or made available, you shall also include “Llama 3” at the beginning of any such AI model
name.

      ii. If you receive Llama Materials, or any derivative works thereof, from a Licensee as part 
of an integrated end user product, then Section 2 of this Agreement will not apply to you.

      iii. You must retain in all copies of the Llama Materials that you distribute the following
attribution notice within a “Notice” text file distributed as a part of such copies: “Meta Llama 3 is
licensed under the Meta Llama 3 Community License, Copyright © Meta Platforms, Inc. All Rights
Reserved.”

      iv. Your use of the Llama Materials must comply with applicable laws and regulations
(including trade compliance laws and regulations) and adhere to the Acceptable Use Policy for the Llama
Materials (available at https://llama.meta.com/llama3/use-policy), which is hereby incorporated by
reference into this Agreement.

      v. You will not use the Llama Materials or any output or results of the Llama Materials to
improve any other large language model (excluding Meta Llama 3 or derivative works thereof).

2. Additional Commercial Terms. If, on the Meta Llama 3 version release date, the monthly active users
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
use “Llama 3” (the “Mark”) solely as required to comply with the last sentence of Section 1.b.i. You will
comply with Meta’s brand guidelines (currently accessible at
https://about.meta.com/brand/resources/meta/company-brand/ ). All goodwill arising out of your use
of the Mark will inure to the benefit of Meta.

  b. Subject to Meta’s ownership of Llama Materials and derivatives made by or for Meta, with
respect to any derivative works and modifications of the Llama Materials that are made by you, as
between you and Meta, you are and will be the owner of such derivative works and modifications.

  c. If you institute litigation or other proceedings against Meta or any entity (including a
cross-claim or counterclaim in a lawsuit) alleging that the Llama Materials or Meta Llama 3 outputs or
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

## Family `aida-upm/mstsb-paraphrase-multilingual-mpnet`

- Representative repo: https://huggingface.co/AIDA-UPM/mstsb-paraphrase-multilingual-mpnet-base-v2 (9,577 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `tokyotech-llm/llama-3-swallow`

- Representative repo: https://huggingface.co/tokyotech-llm/Llama-3-Swallow-8B-Instruct-v0.1 (9,553 downloads)
- Other repos: none
- HF license tags in family: llama3
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

### `LICENSE` (verbatim)
Source: https://huggingface.co/tokyotech-llm/Llama-3-Swallow-8B-Instruct-v0.1/blob/main/LICENSE

```text
META LLAMA 3 COMMUNITY LICENSE AGREEMENT
Meta Llama 3 Version Release Date: April 18, 2024

“Agreement” means the terms and conditions for use, reproduction, distribution and modification of the
Llama Materials set forth herein.

“Documentation” means the specifications, manuals and documentation accompanying Meta Llama 3
distributed by Meta at https://llama.meta.com/get-started/.

“Licensee” or “you” means you, or your employer or any other person or entity (if you are entering into
this Agreement on such person or entity’s behalf), of the age required under applicable laws, rules or
regulations to provide legal consent and that has legal authority to bind your employer or such other
person or entity if you are entering in this Agreement on their behalf.

“Meta Llama 3” means the foundational large language models and software and algorithms, including
machine-learning model code, trained model weights, inference-enabling code, training-enabling code,
fine-tuning enabling code and other elements of the foregoing distributed by Meta at
https://llama.meta.com/llama-downloads.

“Llama Materials” means, collectively, Meta’s proprietary Meta Llama 3 and Documentation (and any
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
thereof), or a product or service that uses any of them, including another AI model, you shall (A) provide
a copy of this Agreement with any such Llama Materials; and (B) prominently display “Built with Meta
Llama 3” on a related website, user interface, blogpost, about page, or product documentation. If you
use the Llama Materials to create, train, fine tune, or otherwise improve an AI model, which is
distributed or made available, you shall also include “Llama 3” at the beginning of any such AI model
name.

      ii. If you receive Llama Materials, or any derivative works thereof, from a Licensee as part 
of an integrated end user product, then Section 2 of this Agreement will not apply to you.

      iii. You must retain in all copies of the Llama Materials that you distribute the following
attribution notice within a “Notice” text file distributed as a part of such copies: “Meta Llama 3 is
licensed under the Meta Llama 3 Community License, Copyright © Meta Platforms, Inc. All Rights
Reserved.”

      iv. Your use of the Llama Materials must comply with applicable laws and regulations
(including trade compliance laws and regulations) and adhere to the Acceptable Use Policy for the Llama
Materials (available at https://llama.meta.com/llama3/use-policy), which is hereby incorporated by
reference into this Agreement.

      v. You will not use the Llama Materials or any output or results of the Llama Materials to
improve any other large language model (excluding Meta Llama 3 or derivative works thereof).

2. Additional Commercial Terms. If, on the Meta Llama 3 version release date, the monthly active users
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
use “Llama 3” (the “Mark”) solely as required to comply with the last sentence of Section 1.b.i. You will
comply with Meta’s brand guidelines (currently accessible at
https://about.meta.com/brand/resources/meta/company-brand/ ). All goodwill arising out of your use
of the Mark will inure to the benefit of Meta.

  b. Subject to Meta’s ownership of Llama Materials and derivatives made by or for Meta, with
respect to any derivative works and modifications of the Llama Materials that are made by you, as
between you and Meta, you are and will be the owner of such derivative works and modifications.

  c. If you institute litigation or other proceedings against Meta or any entity (including a
cross-claim or counterclaim in a lawsuit) alleging that the Llama Materials or Meta Llama 3 outputs or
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

### `Notice` (verbatim)
Source: https://huggingface.co/tokyotech-llm/Llama-3-Swallow-8B-Instruct-v0.1/blob/main/Notice

```text
Meta Llama 3 is licensed under the Meta Llama 3 Community License, Copyright © Meta Platforms, Inc. All Rights Reserved.
```

### `USE_POLICY.md` (verbatim)
Source: https://huggingface.co/tokyotech-llm/Llama-3-Swallow-8B-Instruct-v0.1/blob/main/USE_POLICY.md

```text
# Meta Llama 3 Acceptable Use Policy

Meta is committed to promoting safe and fair use of its tools and features, including Meta Llama 3. If you
access or use Meta Llama 3, you agree to this Acceptable Use Policy (“Policy”). The most recent copy of
this policy can be found at [https://llama.meta.com/llama3/use-policy](https://llama.meta.com/llama3/use-policy)

## Prohibited Uses

We want everyone to use Meta Llama 3 safely and responsibly. You agree you will not use, or allow
others to use, Meta Llama 3 to:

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
    6. Engage in or facilitate any action or generate any content that infringes, misappropriates, or otherwise violates any third-party rights, including the outputs or results of any products or services using the Llama Materials
    7. Create, generate, or facilitate the creation of malicious code, malware, computer viruses or do anything else that could disable, overburden, interfere with or impair the proper working, integrity, operation or appearance of a website or computer system

2. Engage in, promote, incite, facilitate, or assist in the planning or development of activities that present a risk of death or bodily harm to individuals, including use of Meta Llama 3 related to the following:
    1. Military, warfare, nuclear industries or applications, espionage, use for materials or activities that are subject to the International Traffic Arms Regulations (ITAR) maintained by the United States Department of State
    2. Guns and illegal weapons (including weapon development)
    3. Illegal drugs and regulated/controlled substances
    4. Operation of critical infrastructure, transportation technologies, or heavy machinery
    5. Self-harm or harm to others, including suicide, cutting, and eating disorders
    6. Any content intended to incite or promote violence, abuse, or any infliction of bodily harm to an individual

3. Intentionally deceive or mislead others, including use of Meta Llama 3 related to the following:
    1. Generating, promoting, or furthering fraud or the creation or promotion of disinformation
    2. Generating, promoting, or furthering defamatory content, including the creation of defamatory statements, images, or other content
    3. Generating, promoting, or further distributing spam
    4. Impersonating another individual without consent, authorization, or legal right
    5. Representing that the use of Meta Llama 3 or outputs are human-generated
    6. Generating or facilitating false online engagement, including fake reviews and other means of fake online engagement

4. Fail to appropriately disclose to end users any known dangers of your AI system

Please report any violation of this Policy, software “bug,” or other problems that could lead to a violation
of this Policy through one of the following means:

● Reporting issues with the model: [https://github.com/meta-llama/llama3](https://github.com/meta-llama/llama3)
● Reporting risky content generated by the model:
developers.facebook.com/llama_output_feedback
● Reporting bugs and security concerns: facebook.com/whitehat/info
● Reporting violations of the Acceptable Use Policy or unlicensed uses of Meta Llama 3:
LlamaUseReport@meta.com
```

### Model card: License section (verbatim)

```text
[META LLAMA 3 COMMUNITY LICENSE](https://llama.meta.com/llama3/license/)
```

## Family `stabilityai/stable-virtual-camera`

- Representative repo: https://huggingface.co/stabilityai/stable-virtual-camera (9,551 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: https://huggingface.co/stabilityai/stable-virtual-camera/blob/main/LICENSE
- Gated: yes

### `LICENSE` (verbatim)
Source: https://huggingface.co/stabilityai/stable-virtual-camera/blob/main/LICENSE

```text
Stability AI Non-Commercial License Agreement
Last Updated: February 20, 2025

I. INTRODUCTION

This Stability AI Non-Commercial License Agreement (the “Agreement”) applies to any individual person or entity
(“You”, “Your” or “Licensee”) that uses or distributes any portion or element of the Stability AI Materials or
Derivative Works thereof for any Research & Non-Commercial use. Capitalized terms not otherwise defined herein
are defined in Section IV below.

This Agreement is intended to allow research and non-commercial uses of the Model free of charge.

By clicking “I Accept” or by using or distributing or using any portion or element of the Stability Materials
or Derivative Works, You agree that You have read, understood and are bound by the terms of this Agreement.

If You are acting on behalf of a company, organization, or other entity, then “You” includes you and that entity,
and You agree that You:
(i) are an authorized representative of such entity with the authority to bind such entity to this Agreement, and
(ii) You agree to the terms of this Agreement on that entity’s behalf.

---

II. RESEARCH & NON-COMMERCIAL USE LICENSE

Subject to the terms of this Agreement, Stability AI grants You a non-exclusive, worldwide, non-transferable,
non-sublicensable, revocable, and royalty-free limited license under Stability AI’s intellectual property or other
rights owned by Stability AI embodied in the Stability AI Materials to use, reproduce, distribute, and create
Derivative Works of, and make modifications to, the Stability AI Materials for any Research or Non-Commercial Purpose.

- **“Research Purpose”** means academic or scientific advancement, and in each case, is not primarily intended
  for commercial advantage or monetary compensation to You or others.
- **“Non-Commercial Purpose”** means any purpose other than a Research Purpose that is not primarily intended
  for commercial advantage or monetary compensation to You or others, such as personal use (i.e., hobbyist)
  or evaluation and testing.

---

III. GENERAL TERMS

Your Research or Non-Commercial license under this Agreement is subject to the following terms.

### a. Distribution & Attribution
If You distribute or make available the Stability AI Materials or a Derivative Work to a third party, or a product
or service that uses any portion of them, You shall:
1. Provide a copy of this Agreement to that third party.
2. Retain the following attribution notice within a **"Notice"** text file distributed as a part of such copies:

   **"This Stability AI Model is licensed under the Stability AI Non-Commercial License,
   Copyright © Stability AI Ltd. All Rights Reserved."**

3. Prominently display **“Powered by Stability AI”** on a related website, user interface, blog post,
   about page, or product documentation.
4. If You create a Derivative Work, You may add your own attribution notice(s) to the **"Notice"** text file
   included with that Derivative Work, provided that You clearly indicate which attributions apply to the
   Stability AI Materials and state in the **"Notice"** text file that You changed the Stability AI Materials
   and how it was modified.

### b. Use Restrictions
Your use of the Stability AI Materials and Derivative Works, including any output or results of the Stability
AI Materials or Derivative Works, must comply with applicable laws and regulations (including Trade Control
Laws and equivalent regulations) and adhere to the Documentation and Stability AI’s AUP, which is hereby
incorporated by reference.

Furthermore, You will not use the Stability AI Materials or Derivative Works, or any output or results of the
Stability AI Materials or Derivative Works, to create or improve any foundational generative AI model
(excluding the Model or Derivative Works).

### c. Intellectual Property

#### (i) Trademark License
No trademark licenses are granted under this Agreement, and in connection with the Stability AI Materials
or Derivative Works, You may not use any name or mark owned by or associated with Stability AI or any of
its Affiliates, except as required under Section IV(a) herein.

#### (ii) Ownership of Derivative Works
As between You and Stability AI, You are the owner of Derivative Works You create, subject to Stability AI’s
ownership of the Stability AI Materials and any Derivative Works made by or for Stability AI.

#### (iii) Ownership of Outputs
As between You and Stability AI, You own any outputs generated from the Model or Derivative Works to the extent
permitted by applicable law.

#### (iv) Disputes
If You or Your Affiliate(s) institute litigation or other proceedings against Stability AI (including a
cross-claim or counterclaim in a lawsuit) alleging that the Stability AI Materials, Derivative Works, or
associated outputs or results, or any portion of any of the foregoing, constitutes infringement of intellectual
property or other rights owned or licensable by You, then any licenses granted to You under this Agreement
shall terminate as of the date such litigation or claim is filed or instituted.

You will indemnify and hold harmless Stability AI from and against any claim by any third party arising out
of or related to Your use or distribution of the Stability AI Materials or Derivative Works in violation of
this Agreement.

#### (v) Feedback
From time to time, You may provide Stability AI with verbal and/or written suggestions, comments, or other
feedback related to Stability AI’s existing or prospective technology, products, or services (collectively,
“Feedback”).

You are not obligated to provide Stability AI with Feedback, but to the extent that You do, You hereby grant
Stability AI a **perpetual, irrevocable, royalty-free, fully-paid, sub-licensable, transferable, non-exclusive,
worldwide right and license** to exploit the Feedback in any manner without restriction.

Your Feedback is provided **“AS IS”** and You make no warranties whatsoever about any Feedback.

---

IV. DEFINITIONS

- **“Affiliate(s)”** means any entity that directly or indirectly controls, is controlled by, or is under common
  control with the subject entity. For purposes of this definition, “control” means direct or indirect ownership
  or control of more than 50% of the voting interests of the subject entity.
- **“AUP”** means the Stability AI Acceptable Use Policy available at https://stability.ai/use-policy, as may
  be updated from time to time.
- **"Derivative Work(s)"** means:
  (a) Any derivative work of the Stability AI Materials as recognized by U.S. copyright laws.
  (b) Any modifications to a Model, and any other model created which is based on or derived from the Model or
      the Model’s output, including **fine-tune** and **low-rank adaptation** models derived from a Model or
      a Model’s output, but does not include the output of any Model.
- **“Model”** means Stability AI’s Stable Virtual Camera model.
- **"Stability AI" or "we"** means Stability AI Ltd. and its Affiliates.
- **"Software"** means Stability AI’s proprietary software made available under this Agreement now or in the future.
- **“Stability AI Materials”** means, collectively, Stability’s proprietary Model, Software, and Documentation
  (and any portion or combination thereof) made available under this Agreement.
- **“Trade Control Laws”** means any applicable U.S. and non-U.S. export control and trade sanctions laws and regulations.

```

### Model card: License section (verbatim)

```text
- **Non-Commercial License:** Free for research and non-commercial use by organizations and individuals. Please refer to Stability AI's Non-Commercial License, available [here](https://huggingface.co/stabilityai/stable-virtual-camera/blob/main/LICENSE), for more information.
```

## Family `google/translategemma`

- Representative repo: https://huggingface.co/google/translategemma-4b-it (9,539 downloads)
- Other repos: none
- HF license tags in family: gemma
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: yes

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `nvidia/mit-b1`

- Representative repo: https://huggingface.co/nvidia/mit-b1 (9,489 downloads)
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

