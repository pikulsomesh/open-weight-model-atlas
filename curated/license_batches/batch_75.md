# License batch 75 (2026-12-06)

> For each model family below, classify into tiers A-E per 03_license_tiers.md (strict policy: debatable cases take the more conservative tier with a treatment_note). For each, output YAML: family, license_name, tier, conditions (list: mau_cap, attribution, naming_restriction, aup, maas_restriction, region_exclusion, output_use_restriction, copyleft_scope, non_commercial), the verbatim clause (<= 2 sentences) driving each condition, effective use-case verdicts (internal_tool, saas, on_device, finetune_redistribute, api_resale: allowed / conditional / prohibited / unclear), treatment_note, and confidence. Mark anything ambiguous E.

## Family `demo-leaderboard/gpt2-demo`

- Representative repo: https://huggingface.co/demo-leaderboard/gpt2-demo (3,202 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `facebook/perception-lm`

- Representative repo: https://huggingface.co/facebook/Perception-LM-8B (3,154 downloads)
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

## Family `nousresearch/deephermes-3-llama-3`

- Representative repo: https://huggingface.co/NousResearch/DeepHermes-3-Llama-3-8B-Preview (3,138 downloads)
- Other repos: none
- HF license tags in family: llama3
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `nvidia/privasis-cleaner`

- Representative repo: https://huggingface.co/nvidia/Privasis-Cleaner-4B (2,511 downloads)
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

## Family `ai-sage/gigachat4`

- Representative repo: https://huggingface.co/ai-sage/GigaChat4-37B-A4B-bf16 (2,031 downloads)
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

## Family `nyralabs/crisperwhisper2.0-medium`

- Representative repo: https://huggingface.co/nyralabs/CrisperWhisper2.0_medium (3,099 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: LICENSE.md
- Gated: no

### `LICENSE.md` (verbatim)
Source: https://huggingface.co/nyralabs/CrisperWhisper2.0_medium/blob/main/LICENSE.md

```text
# CrisperWhisper 2.0 — Licensing

CrisperWhisper 2.0 is distributed under **two separate licenses**, depending on the component:

| Component | License |
| --- | --- |
| **Software** — inference code, pre- and post-processing code, and scripts | **MIT License** (Part A) — permissive, including commercial use |
| **Model** — model weights, checkpoints, parameters, configuration files, tokenizers/lexica — **and any Outputs** generated by the Model | **nyra health Non-Commercial Research License** (Part B) — Non-Commercial Use only |

**In short:** the **inference code and other Software is MIT-licensed** and may be used for any purpose, including commercially. Only the **model weights and the Outputs they generate** are licensed for **Non-Commercial Use only**; any commercial use of the model weights or Outputs requires a separate commercial license from nyra health GmbH (see Part B, Section 2.3).

The two licenses are independent: nothing in Part B restricts your rights in the Software under Part A, and the MIT grant in Part A does not extend to the model weights or Outputs.

---

# PART A — MIT License (Software / Inference Code)

Copyright (c) 2026 nyra health GmbH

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

**Scope of Part A.** For the purposes of this Part A, **"Software" means the inference code, pre- and post-processing code, and scripts** made available by nyra health GmbH for running CrisperWhisper 2.0. This MIT License applies **only** to that Software. It does **not** apply to the model weights, checkpoints, parameters, configuration files, tokenizers/lexica, or to any Outputs generated by the Model, all of which are licensed exclusively under Part B below.

---

# PART B — NYRA HEALTH NON-COMMERCIAL RESEARCH LICENSE AGREEMENT (Model Weights and Outputs)

**Version 1.0 — Effective Date: 17 July 2026**

By downloading, accessing, using, reproducing, or distributing any portion or element of the Licensed Materials or Outputs (as defined below), you ("Licensee") agree to be bound by this Agreement.

**This license permits Non-Commercial Use only. Any commercial use of the Licensed Materials, Derivative Works, or Outputs requires a separate commercial license, which may be obtained from the Licensor (see Section 2.3). This Agreement does not apply to the Software (inference code and scripts), which is licensed separately under the MIT License in Part A.**

---

## 1. Definitions

**"Agreement"** means this Non-Commercial Research License Agreement (Part B).

**"Licensor"** or **"we"** means **nyra health GmbH**, with its registered seat in Vienna, Austria, business address Salzgries 19/3-4, 1010 Vienna, Austria, registered in the Austrian company register (Firmenbuch) at the Commercial Court of Vienna (Handelsgericht Wien) under FN 534581 z.

**"Licensee"** or **"you"** means the natural or legal person exercising rights under this Agreement, or the entity on whose behalf such person acts, provided such person has the legal authority to bind that entity.

**"Model(s)"** means Licensor's proprietary machine-learning models for automatic speech recognition made available under this Agreement, including model architectures, trained model weights, checkpoints, parameters, configuration files, tokenizers/lexica, and any other elements of the foregoing.

**"Software"** means Licensor's inference code, pre- and post-processing code, and scripts. **The Software is licensed separately under the MIT License set out in Part A and is expressly NOT subject to this Agreement or to any Non-Commercial restriction.** The Software is defined here only to distinguish it from the Licensed Materials.

**"Documentation"** means any specifications, model cards, manuals, and other written information provided by Licensor relating to the Models.

**"Licensed Materials"** means the Models and Documentation, individually or in any combination. For the avoidance of doubt, the Licensed Materials do **not** include the Software (which is MIT-licensed under Part A).

**"Output(s)"** means any content generated by operating the Models, including without limitation transcripts, text, timestamps, confidence scores, embeddings, logits, intermediate representations, and derived annotations.

**"Derivative Work(s)"** means:
(a) any adaptation, modification, or other transformation of the Licensed Materials within the meaning of applicable copyright law, including the Austrian Copyright Act (Urheberrechtsgesetz, UrhG);
(b) any modification of a Model, including fine-tuned, quantized, pruned, merged, converted, or otherwise altered versions of a Model or its weights; and
(c) **any other model, system, or set of parameters that is created, trained, fine-tuned, distilled, or otherwise derived, in whole or in part, from a Model, from the weights of a Model, or from Outputs — including any model trained on datasets that incorporate Outputs.**

For clarity, Derivative Works concern the Model weights and Outputs only. The Software is not a Derivative Work and is governed solely by Part A. Outputs themselves are not Derivative Works, but their use is restricted under Section 4.

**"Research Use"** means use for the purpose of scientific research, academic study, experimentation, evaluation, benchmarking, reproducibility, teaching, or internal technical investigation, whether conducted in an academic, non-profit, governmental, or commercial setting, **provided that** no Commercial Gain is derived from the Licensed Materials, Derivative Works, or Outputs.

**"Commercial Gain"** means any direct or indirect monetary or other commercial advantage or compensation, including without limitation: selling, licensing, or renting the Licensed Materials, Derivative Works, or Outputs; offering them as, or as part of, a paid or revenue-generating product or service (including advertising-financed services); using them in production systems serving customers; or using Outputs to render services to third parties for remuneration.

**"Non-Commercial Use"** means Research Use and any other use from which no Commercial Gain is derived. Non-Commercial Use does not include any production or operational deployment of the Licensed Materials or Derivative Works.

---

## 2. Grant of Rights

2.1. Subject to your full compliance with this Agreement, Licensor grants you a non-exclusive, worldwide, non-transferable, non-sublicensable, royalty-free, and limited license under Licensor's intellectual property rights in the Licensed Materials to:

&nbsp;&nbsp;&nbsp;&nbsp;(a) use, reproduce, and run the Licensed Materials;
&nbsp;&nbsp;&nbsp;&nbsp;(b) create Derivative Works of the Licensed Materials; and
&nbsp;&nbsp;&nbsp;&nbsp;(c) distribute the Licensed Materials and Derivative Works;

in each case **solely for Non-Commercial Use**, including Research Use in commercial and non-commercial settings.

2.2. No rights are granted beyond those expressly set out in this Agreement. All rights not expressly granted are reserved by Licensor. The license granted in Section 2.1 may not be revoked by Licensor at will; it may be terminated only in accordance with Section 9 (in particular, for breach of this Agreement or for good cause).

2.3. **Commercial License Availability.** Any commercial use of the Licensed Materials, Derivative Works, or Outputs — including without limitation production deployment, incorporation into products or services, hosted services, and API access provided to third parties, whether or not substantial additional functionality is added — is **not** permitted under this Agreement and **requires a separate written commercial license from Licensor**. Licensor expressly offers such commercial licenses. To request a commercial license, contact nyra health GmbH at **licensing@nyra-labs.com**. No commercial rights are granted by this Agreement, by payment of any fee, or by any conduct of the parties other than a written commercial license agreement signed by Licensor.

---

## 3. License Inheritance for Derivative Works (Share-Alike)

3.1. **Every Derivative Work — including, for the avoidance of doubt, any model trained, fine-tuned, or distilled in whole or in part on Outputs — is and remains subject to this Agreement in its entirety.**

3.2. You may **not** release, distribute, publish, or make available any Derivative Work under any license terms other than this Agreement, nor under any terms that remove, weaken, or circumvent the restrictions of this Agreement. In particular, Derivative Works may not be released under permissive or open-source licenses (e.g. MIT, Apache 2.0, BSD) or under any license permitting commercial use. This restriction concerns Derivative Works of the Model weights and Outputs; it does not affect the MIT-licensed Software under Part A.

3.3. If you distribute or make available the Licensed Materials or any Derivative Work to a third party, you must:
&nbsp;&nbsp;&nbsp;&nbsp;(a) provide that third party with a complete copy of this Agreement;
&nbsp;&nbsp;&nbsp;&nbsp;(b) contractually bind that third party to the terms of this Agreement before or upon access; and
&nbsp;&nbsp;&nbsp;&nbsp;(c) retain the following attribution notice in a "NOTICE" text file distributed with all copies:
> "The CrisperWhisper 2.0 model weights are licensed under the nyra health Non-Commercial Research License, © 2026 nyra health GmbH, Vienna, Austria. All rights reserved. Commercial licenses are available from nyra health GmbH. The accompanying inference code is licensed separately under the MIT License."

3.4. If you create a Derivative Work, you may add your own attribution notices to the NOTICE file, provided you clearly indicate which attributions apply to which components and state that and how the Licensed Materials were modified.

3.5. As between you and Licensor, you own Derivative Works created by you, subject at all times to Licensor's rights in the Licensed Materials and to the restrictions of this Agreement.

---

## 4. Restrictions on Outputs

4.1. You may generate and use Outputs solely in connection with Non-Commercial Use. You must not derive any Commercial Gain from Outputs, including by selling, licensing, or otherwise commercially exploiting Outputs or datasets containing Outputs.

4.2. **You must not use Outputs, in whole or in part, to train, fine-tune, distill, or otherwise improve any machine-learning model intended for commercial use or commercial distribution.**

4.3. Any model trained wholly or partly on Outputs constitutes a Derivative Work under Section 1 and is subject to the license-inheritance obligations of Section 3, irrespective of the proportion of Outputs in the training data.

4.4. If you distribute or publish Outputs or datasets containing Outputs (for Non-Commercial Use), you must (a) clearly mark them as generated by the Model, and (b) impose on all recipients, by contract, the restrictions of this Section 4 and Section 3.

---

## 5. Prohibited Uses

You must not, and must not permit or enable third parties to:

&nbsp;&nbsp;&nbsp;&nbsp;(a) use the Licensed Materials, Derivative Works, or Outputs for any purpose from which Commercial Gain is derived, unless and to the extent you have obtained a separate written commercial license from Licensor pursuant to Section 2.3;
&nbsp;&nbsp;&nbsp;&nbsp;(b) offer the Licensed Materials or Derivative Works to third parties as, or as part of, a hosted service, API, or similar offering (mere distribution for download, e.g. via a public model repository, in compliance with Section 3, is permitted);
&nbsp;&nbsp;&nbsp;&nbsp;(c) remove, obscure, or alter license texts, attribution notices, or provenance information;
&nbsp;&nbsp;&nbsp;&nbsp;(d) use the Licensed Materials, Derivative Works, or Outputs in violation of applicable law, including data protection law (in particular the GDPR when processing speech recordings containing personal data);
&nbsp;&nbsp;&nbsp;&nbsp;(e) misrepresent machine-generated transcripts as certified or human-verified transcriptions in legal, medical, or official proceedings.

---

## 6. Warranty

6.1. The Licensed Materials and Outputs are provided **"as is"**. To the extent permitted by mandatory Austrian law, Licensor disclaims all warranties (Gewährleistung) and guarantees, whether express or implied, including warranties of merchantability, fitness for a particular purpose, accuracy of Outputs, and non-infringement. §§ 922 ff of the Austrian Civil Code (ABGB) are excluded to the extent legally permissible in the given context.

6.2. Automatic speech recognition produces errors. You are solely responsible for reviewing Outputs and for determining the appropriateness of using the Licensed Materials, Derivative Works, and Outputs, and you assume all risks associated with such use.

---

## 7. Liability

7.1. Licensor shall be liable without limitation for damage caused intentionally (Vorsatz) or by gross negligence (grobe Fahrlässigkeit), and for personal injury (death, bodily injury, damage to health).

7.2. To the extent permitted by mandatory law, liability for slight negligence (leichte Fahrlässigkeit) — except for personal injury — is excluded, as is liability for indirect damage, consequential damage, lost profits, loss of data, and pure economic loss.

7.3. Mandatory statutory liability, including under the Austrian Product Liability Act (Produkthaftungsgesetz), remains unaffected.

7.4. You shall indemnify and hold harmless Licensor from and against any third-party claims arising out of or related to your use or distribution of the Licensed Materials, Derivative Works, or Outputs in violation of this Agreement or applicable law.

---

## 8. Intellectual Property; No Trademark License

8.1. No trademark or trade-name licenses are granted under this Agreement. Neither party may use names or marks of the other except as required for reasonable and customary attribution and redistribution as set out in Section 3.

8.2. If you initiate legal proceedings (including a counterclaim) against Licensor alleging that the Licensed Materials, Derivative Works, or Outputs infringe intellectual property or other rights owned or licensable by you, all licenses granted to you under this Agreement terminate as of the date such proceedings are filed.

---

## 9. Term and Termination

9.1. This Agreement takes effect upon your acceptance of it or your first access to the Licensed Materials and remains in force until terminated.

9.2. Licensor may terminate this Agreement with immediate effect if you breach any of its terms. In addition, either party may terminate for good cause (aus wichtigem Grund).

9.3. Upon termination, you must immediately cease all use of, and delete, the Licensed Materials and all Derivative Works in your possession or control, and confirm such deletion in writing upon request. This does not affect your rights in the Software under Part A.

9.4. Sections 4 (as regards Outputs already generated), 6, 7, 8, 10, and 11 survive termination.

---

## 10. Governing Law and Jurisdiction

10.1. This Agreement is governed by the substantive laws of the **Republic of Austria**, excluding its conflict-of-law rules and excluding the UN Convention on Contracts for the International Sale of Goods (CISG).

10.2. The exclusive place of jurisdiction for all disputes arising out of or in connection with this Agreement is the court with subject-matter jurisdiction for the first district of **Vienna**, Austria. Mandatory statutory venues for consumers (in particular under the Austrian Consumer Protection Act, KSchG, and the Brussels Ia Regulation) remain unaffected.

---

## 11. Final Provisions

11.1. **Severability (salvatorische Klausel).** If any provision of this Agreement is or becomes invalid or unenforceable, the validity of the remaining provisions remains unaffected. The invalid provision shall be replaced by a valid provision that most closely reflects its economic purpose.

11.2. **Entire agreement; written form.** This Agreement constitutes the entire agreement between the parties regarding the Licensed Materials. Amendments and supplements must be made in writing; this also applies to any waiver of this written-form requirement.

11.3. **No waiver.** Failure to enforce any provision does not constitute a waiver of the right to enforce it later.

11.4. **Language.** This Agreement is executed in the English language. Any translations provided are for convenience only; the English version is exclusively authoritative.

11.5. **Assignment.** You may not assign or transfer this Agreement or any rights hereunder without Licensor's prior written consent. Licensor may assign this Agreement to a legal successor.

---

**© 2026 nyra health GmbH, Salzgries 19/3-4, 1010 Vienna, Austria. All rights reserved.**

```

### Model card: License section (verbatim)

```text
The model weights are released under the
[Nyra Health Non-Commercial Research License](https://huggingface.co/nyralabs/CrisperWhisper2.0_large/blob/main/LICENSE.md):
free for research and other non-commercial use; any commercial use requires
a commercial license. The Pro models are available under commercial license
only. For commercial licensing of either,
[contact Nyra](https://www.nyra-labs.com/crisperwhisper).
```

## Family `gsai-ml/llada-v`

- Representative repo: https://huggingface.co/GSAI-ML/LLaDA-V (3,086 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `nvidia/llama-nemotron-rerank-vl`

- Representative repo: https://huggingface.co/nvidia/llama-nemotron-rerank-vl-1b-v2 (2,787 downloads)
- Other repos: nvidia/llama-nemotron-rerank-vl-1b-v2-fp8
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
- Gated: no

### `LICENSE` (verbatim)
Source: https://huggingface.co/nvidia/llama-nemotron-rerank-vl-1b-v2/blob/main/LICENSE

```text
All binary model files are licensed under NVIDIA Open Model License Agreement.
All source code files are licensed under the Apache 2.0 License. 

------------
NVIDIA Open Model License Agreement
Last Modified: October 24, 2025
https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/

This NVIDIA Open Model License Agreement (the “Agreement”) is a legal agreement between the Legal Entity You represent, or if no entity is identified, You and NVIDIA Corporation and its Affiliates (“NVIDIA”) and governs Your use of the Models that NVIDIA provides to You under this Agreement. NVIDIA and You are each a “party” and collectively the “parties.”

NVIDIA models released under this Agreement are intended to be used permissively and enable the further development of AI technologies. Subject to the terms of this Agreement, NVIDIA confirms that:

- Models are commercially usable.
- You are free to create and distribute Derivative Models.
- NVIDIA does not claim ownership to any outputs generated using the Models or Derivative Models.
By using, reproducing, modifying, distributing, performing or displaying any portion or element of the Model or Derivative Model, or otherwise accepting the terms of this Agreement, you agree to be bound by this Agreement.

1. Definitions. The following definitions apply to this Agreement:

1.1 "Derivative Model" means all (a) modifications to the Model, (b) works based on the Model, and (c) any other derivative works of the Model. An output is not a Derivative Model.

1.2 "Legal Entity" means the union of the acting entity and all other entities that control, are controlled by, or are under common control with that entity. For the purposes of this definition, "control" means (a) the power, direct or indirect, to cause the direction or management of such entity, whether by contract or otherwise, or (b) ownership of fifty percent (50%) or more of the outstanding shares, or (c) beneficial ownership of such entity.

1.3 “Model” means the machine learning model, software, checkpoints, learnt weights, algorithms, parameters, configuration files and documentation shared under this Agreement.

1.4 "NVIDIA Cosmos Model" means a multimodal Model shared under this Agreement

1.5 "Special-Purpose Model" means a Model that is only competent in a narrow set of purpose-specific tasks and should not be used for unintended or general-purpose applications

1.6 “You” or “Your” means an individual or Legal Entity exercising permissions granted by this Agreement.

2. Conditions for Use, License Grant, AI Ethics and IP Ownership.

2.1 Conditions for Use. The Model and any Derivative Model are subject to additional terms as described in Section 2 and Section 3 of this Agreement and govern Your use. If You institute copyright or patent litigation against any entity (including a cross-claim or counterclaim in a lawsuit) alleging that the Model or a Derivative Model constitutes direct or contributory copyright or patent infringement, then any licenses granted to You under this Agreement for that Model or Derivative Model will terminate as of the date such litigation is filed. If You bypass, disable, reduce the efficacy of, or circumvent any technical limitation, safety guardrail or associated safety guardrail hyperparameter, encryption, security, digital rights management, or authentication mechanism (collectively “Guardrail”) contained in the Model without a substantially similar Guardrail appropriate for your use case, your rights under this Agreement will automatically terminate. NVIDIA may indicate in relevant documentation that a Model is a Special-Purpose Model. NVIDIA may update this Agreement to comply with legal and regulatory requirements at any time and You agree to either comply with any updated license or cease Your copying, use, and distribution of the Model and any Derivative Model.

2.2 License Grant. The rights granted herein are explicitly conditioned on Your full compliance with the terms of this Agreement. Subject to the terms and conditions of this Agreement, NVIDIA hereby grants to You a perpetual, worldwide, non-exclusive, no-charge, royalty-free, revocable (as stated in Section 2.1) license to publicly perform, publicly display, reproduce, use, create derivative works of, make, have made, sell, offer for sale, distribute (through multiple tiers of distribution) and import the Model.

2.3 AI Ethics. Use of the Models under the Agreement must be consistent with NVIDIA’s Trustworthy AI terms found at https://www.nvidia.com/en-us/agreements/trustworthy-ai/terms/.

2.4 NVIDIA owns the Model and any Derivative Models created by NVIDIA. Subject to NVIDIA’s underlying ownership rights in the Model or its Derivative Models, You are and will be the owner of Your Derivative Models. NVIDIA claims no ownership rights in outputs. You are responsible for outputs and their subsequent uses. Except as expressly granted in this Agreement, (a) NVIDIA reserves all rights, interests and remedies in connection with the Model and (b) no other license or right is granted to you by implication, estoppel or otherwise.

3. Redistribution. You may reproduce and distribute copies of the Model or Derivative Models thereof in any medium, with or without modifications, provided that You meet the following conditions:

3.1 If you distribute the Model, You must give any other recipients of the Model a copy of this Agreement and include the following attribution notice within a “Notice” text file with such copies: “Licensed by NVIDIA Corporation under the NVIDIA Open Model License”;

3.2 If you distribute or make available a NVIDIA Cosmos Model, or a product or service (including an AI model) that contains or uses a NVIDIA Cosmos Model, use a NVIDIA Cosmos Model to create a Derivative Model, or use a NVIDIA Cosmos Model or its outputs to create, train, fine tune, or otherwise improve an AI model, you will include “Built on NVIDIA Cosmos” on a related website, user interface, blogpost, about page, or product documentation; and

3.3 You may add Your own copyright statement to Your modifications and may provide additional or different license terms and conditions for use, reproduction, or distribution of Your modifications, or for any such Derivative Models as a whole, provided Your use, reproduction, and distribution of the Model otherwise complies with the conditions stated in this Agreement.

4. Separate Components. The Models may include or be distributed with components provided with separate legal notices or terms that accompany the components, such as an Open Source Software License or other third-party license. The components are subject to the applicable other licenses, including any proprietary notices, disclaimers, requirements and extended use rights; except that this Agreement will prevail regarding the use of third-party Open Source Software License, unless a third-party Open Source Software License requires its license terms to prevail. “Open Source Software License” means any software, data or documentation subject to any license identified as an open source license by the Open Source Initiative (https://opensource.org), Free Software Foundation (https://www.fsf.org) or other similar open source organization or listed by the Software Package Data Exchange (SPDX) Workgroup under the Linux Foundation (https://www.spdx.org).

5. Trademarks. This Agreement does not grant permission to use the trade names, trademarks, service marks, or product names of NVIDIA, except as required for reasonable and customary use in describing the origin of the Model and reproducing the content of the “Notice” text file.

6. Disclaimer of Warranty. Unless required by applicable law or agreed to in writing, NVIDIA provides the Model on an “AS IS” BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied, including, without limitation, any warranties or conditions of TITLE, NON-INFRINGEMENT, MERCHANTABILITY, or FITNESS FOR A PARTICULAR PURPOSE. You are solely responsible for reviewing Model documentation, including any Special-Purpose Model limitations, and determining the appropriateness of using or redistributing the Model, Derivative Models and outputs. You assume any risks associated with Your exercise of permissions under this Agreement.

7. Limitation of Liability. In no event and under no legal theory, whether in tort (including negligence), contract, or otherwise, unless required by applicable law (such as deliberate and grossly negligent acts) or agreed to in writing, will NVIDIA be liable to You for damages, including any direct, indirect, special, incidental, or consequential damages of any character arising as a result of this Agreement or out of the use or inability to use the Model, Derivative Models or outputs (including but not limited to damages for loss of goodwill, work stoppage, computer failure or malfunction, or any and all other commercial damages or losses), even if NVIDIA has been advised of the possibility of such damages.

8. Indemnity. You will indemnify and hold harmless NVIDIA from and against any claim by any third party arising out of or related to your use or distribution of the Model, Derivative Models or outputs.

9. Feedback. NVIDIA appreciates your feedback, and You agree that NVIDIA may use it without restriction or compensation to You.

10. Governing Law. This Agreement will be governed in all respects by the laws of the United States and the laws of the State of Delaware, without regard to conflict of laws principles or the United Nations Convention on Contracts for the International Sale of Goods. The state and federal courts residing in Santa Clara County, California will have exclusive jurisdiction over any dispute or claim arising out of or related to this Agreement, and the parties irrevocably consent to personal jurisdiction and venue in those courts; except that, either party may apply for injunctive remedies or an equivalent type of urgent legal relief in any jurisdiction.

11. Trade and Compliance. You agree to comply with all applicable export, import, trade and economic sanctions laws and regulations, as amended, including without limitation U.S. Export Administration Regulations and Office of Foreign Assets Control regulations. These laws include restrictions on destinations, end-users and end-use.

Version Release Date: October 24, 2025

-----------------
                                 Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/
   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION
   1. Definitions.
      "License" shall mean the terms and conditions for use, reproduction,
      and distribution as defined by Sections 1 through 9 of this document.
      "Licensor" shall mean the copyright owner or entity authorized by
      the copyright owner that is granting the License.
      "Legal Entity" shall mean the union of the acting entity and all
      other entities that control, are controlled by, or are under common
      control with that entity. For the purposes of this definition,
      "control" means (i) the power, direct or indirect, to cause the
      direction or management of such entity, whether by contract or
      otherwise, or (ii) ownership of fifty percent (50%) or more of the
      outstanding shares, or (iii) beneficial ownership of such entity.
      "You" (or "Your") shall mean an individual or Legal Entity
      exercising permissions granted by this License.
      "Source" form shall mean the preferred form for making modifications,
      including but not limited to software source code, documentation
      source, and configuration files.
      "Object" form shall mean any form resulting from mechanical
      transformation or translation of a Source form, including but
      not limited to compiled object code, generated documentation,
      and conversions to other media types.
      "Work" shall mean the work of authorship, whether in Source or
      Object form, made available under the License, as indicated by a
      copyright notice that is included in or attached to the work
      (an example is provided in the Appendix below).
      "Derivative Works" shall mean any work, whether in Source or Object
      form, that is based on (or derived from) the Work and for which the
      editorial revisions, annotations, elaborations, or other modifications
      represent, as a whole, an original work of authorship. For the purposes
      of this License, Derivative Works shall not include works that remain
      separable from, or merely link (or bind by name) to the interfaces of,
      the Work and Derivative Works thereof.
      "Contribution" shall mean any work of authorship, including
      the original version of the Work and any modifications or additions
      to that Work or Derivative Works thereof, that is intentionally
      submitted to Licensor for inclusion in the Work by the copyright owner
      or by an individual or Legal Entity authorized to submit on behalf of
      the copyright owner. For the purposes of this definition, "submitted"
      means any form of electronic, verbal, or written communication sent
      to the Licensor or its representatives, including but not limited to
      communication on electronic mailing lists, source code control systems,
      and issue tracking systems that are managed by, or on behalf of, the
      Licensor for the purpose of discussing and improving the Work, but
      excluding communication that is conspicuously marked or otherwise
      designated in writing by the copyright owner as "Not a Contribution."
      "Contributor" shall mean Licensor and any individual or Legal Entity
      on behalf of whom a Contribution has been received by Licensor and
      subsequently incorporated within the Work.
   2. Grant of Copyright License. Subject to the terms and conditions of
      this License, each Contributor hereby grants to You a perpetual,
      worldwide, non-exclusive, no-charge, royalty-free, irrevocable
      copyright license to reproduce, prepare Derivative Works of,
      publicly display, publicly perform, sublicense, and distribute the
      Work and such Derivative Works in Source or Object form.
   3. Grant of Patent License. Subject to the terms and conditions of
      this License, each Contributor hereby grants to You a perpetual,
      worldwide, non-exclusive, no-charge, royalty-free, irrevocable
      (except as stated in this section) patent license to make, have made,
      use, offer to sell, sell, import, and otherwise transfer the Work,
      where such license applies only to those patent claims licensable
      by such Contributor that are necessarily infringed by their
      Contribution(s) alone or by combination of their Contribution(s)
      with the Work to which such Contribution(s) was submitted. If You
      institute patent litigation against any entity (including a
      cross-claim or counterclaim in a lawsuit) alleging that the Work
      or a Contribution incorporated within the Work constitutes direct
      or contributory patent infringement, then any patent licenses
      granted to You under this License for that Work shall terminate
      as of the date such litigation is filed.
   4. Redistribution. You may reproduce and distribute copies of the
      Work or Derivative Works thereof in any medium, with or without
      modifications, and in Source or Object form, provided that You
      meet the following conditions:
      (a) You must give any other recipients of the Work or
          Derivative Works a copy of this License; and
      (b) You must cause any modified files to carry prominent notices
          stating that You changed the files; and
      (c) You must retain, in the Source form of any Derivative Works
          that You distribute, all copyright, patent, trademark, and
          attribution notices from the Source form of the Work,
          excluding those notices that do not pertain to any part of
          the Derivative Works; and
      (d) If the Work includes a "NOTICE" text file as part of its
          distribution, then any Derivative Works that You distribute must
          include a readable copy of the attribution notices contained
          within such NOTICE file, excluding those notices that do not
          pertain to any part of the Derivative Works, in at least one
          of the following places: within a NOTICE text file distributed
          as part of the Derivative Works; within the Source form or
          documentation, if provided along with the Derivative Works; or,
          within a display generated by the Derivative Works, if and
          wherever such third-party notices normally appear. The contents
          of the NOTICE file are for informational purposes only and
          do not modify the License. You may add Your own attribution
          notices within Derivative Works that You distribute, alongside
          or as an addendum to the NOTICE text from the Work, provided
          that such additional attribution notices cannot be construed
          as modifying the License.
      You may add Your own copyright statement to Your modifications and
      may provide additional or different license terms and conditions
      for use, reproduction, or distribution of Your modifications, or
      for any such Derivative Works as a whole, provided Your use,
      reproduction, and distribution of the Work otherwise complies with
      the conditions stated in this License.
   5. Submission of Contributions. Unless You explicitly state otherwise,
      any Contribution intentionally submitted for inclusion in the Work
      by You to the Licensor shall be under the terms and conditions of
      this License, without any additional terms or conditions.
      Notwithstanding the above, nothing herein shall supersede or modify
      the terms of any separate license agreement you may have executed
      with Licensor regarding such Contributions.
   6. Trademarks. This License does not grant permission to use the trade
      names, trademarks, service marks, or product names of the Licensor,
      except as required for reasonable and customary use in describing the
      origin of the Work and reproducing the content of the NOTICE file.
   7. Disclaimer of Warranty. Unless required by applicable law or
      agreed to in writing, Licensor provides the Work (and each
      Contributor provides its Contributions) on an "AS IS" BASIS,
      WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or
      implied, including, without limitation, any warranties or conditions
      of TITLE, NON-INFRINGEMENT, MERCHANTABILITY, or FITNESS FOR A
      PARTICULAR PURPOSE. You are solely responsible for determining the
      appropriateness of using or redistributing the Work and assume any
      risks associated with Your exercise of permissions under this License.
   8. Limitation of Liability. In no event and under no legal theory,
      whether in tort (including negligence), contract, or otherwise,
      unless required by applicable law (such as deliberate and grossly
      negligent acts) or agreed to in writing, shall any Contributor be
      liable to You for damages, including any direct, indirect, special,
      incidental, or consequential damages of any character arising as a
      result of this License or out of the use or inability to use the
      Work (including but not limited to damages for loss of goodwill,
      work stoppage, computer failure or malfunction, or any and all
      other commercial damages or losses), even if such Contributor
      has been advised of the possibility of such damages.
   9. Accepting Warranty or Additional Liability. While redistributing
      the Work or Derivative Works thereof, You may choose to offer,
      and charge a fee for, acceptance of support, warranty, indemnity,
      or other liability obligations and/or rights consistent with this
      License. However, in accepting such obligations, You may act only
      on Your own behalf and on Your sole responsibility, not on behalf
      of any other Contributor, and only if You agree to indemnify,
      defend, and hold each Contributor harmless for any liability
      incurred by, or claims asserted against, such Contributor by reason
      of your accepting any such warranty or additional liability.
   END OF TERMS AND CONDITIONS
   APPENDIX: How to apply the Apache License to your work.
      To apply the Apache License to your work, attach the following
      boilerplate notice, with the fields enclosed by brackets "[]"
      replaced with your own identifying information. (Don't include
      the brackets!)  The text should be enclosed in the appropriate
      comment syntax for the file format. We also recommend that a
      file or class name and description of purpose be included on the
      same "printed page" as the copyright notice for easier
      identification within third-party archives.

   Copyright [yyyy] [name of copyright owner]

   Licensed under the Apache License, Version 2.0 (the "License");
   you may not use this file except in compliance with the License.
   You may obtain a copy of the License at

       http://www.apache.org/licenses/LICENSE-2.0

   Unless required by applicable law or agreed to in writing, software
   distributed under the License is distributed on an "AS IS" BASIS,
   WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
   See the License for the specific language governing permissions and
   limitations under the License.

   

```

### Model card: License section (verbatim)

```text
The use of this model is governed by the [NVIDIA Open Model License Agreement](https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/) and the use of the post-processing scripts are licensed under [Apache 2.0](https://www.apache.org/licenses/LICENSE-2.0.txt).
Additional Information: [Llama 3.2 Community Model License Agreement](https://www.llama.com/llama3_2/license/). Built with Llama.
```

## Family `99eren99/piper-turkish-tts`

- Representative repo: https://huggingface.co/99eren99/piper-turkish-tts (3,071 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `sdadas/st-polish-paraphrase-from-mpnet`

- Representative repo: https://huggingface.co/sdadas/st-polish-paraphrase-from-mpnet (3,066 downloads)
- Other repos: none
- HF license tags in family: lgpl
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

