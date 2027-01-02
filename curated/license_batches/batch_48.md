# License batch 48 (2027-01-02)

> For each model family below, classify into tiers A-E per 03_license_tiers.md (strict policy: debatable cases take the more conservative tier with a treatment_note). For each, output YAML: family, license_name, tier, conditions (list: mau_cap, attribution, naming_restriction, aup, maas_restriction, region_exclusion, output_use_restriction, copyleft_scope, non_commercial), the verbatim clause (<= 2 sentences) driving each condition, effective use-case verdicts (internal_tool, saas, on_device, finetune_redistribute, api_resale: allowed / conditional / prohibited / unclear), treatment_note, and confidence. Mark anything ambiguous E.

## Family `tencent/srpo`

- Representative repo: https://huggingface.co/tencent/SRPO (3,437 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: https://github.com/Tencent-Hunyuan/SRPO/blob/main/LICENSE.txt
- Gated: no

### `LICENSE.txt` (verbatim, truncated)
Source: https://huggingface.co/tencent/SRPO/blob/main/LICENSE.txt

```text
Tencent is pleased to support the open source community by making Directly Aligning the Full Diffusion Trajectory with Fine-Grained Human Preference available.

Copyright (C) 2025 Tencent.  All rights reserved. The below components in this distribution may have been modified by Tencent ("Tencent Modifications"). All Tencent Modifications are Copyright (C) Tencent.

Directly Aligning the Full Diffusion Trajectory with Fine-Grained Human Preference is licensed under the License Terms of Directly Aligning the Full Diffusion Trajectory with Fine-Grained Human Preference except for the third-party components listed below, which is licensed under different terms. Directly Aligning the Full Diffusion Trajectory with Fine-Grained Human Preference does not impose any additional limitations beyond what is outlined in the respective licenses of these third-party components. Users must comply with all terms and conditions of original licenses of these third-party components and must ensure that the usage of the third party components adheres to all relevant laws and regulations. 

In case you believe there have been errors in the attribution below, you may submit the concerns to us for review and correction. 

For avoidance of doubts, Directly Aligning the Full Diffusion Trajectory with Fine-Grained Human Preference refers to the training code, inference-enabling code, parameters and weights made publicly available by Tencent in accordance with the License Terms of Directly Aligning the Full Diffusion Trajectory with Fine-Grained Human Preference.

License Terms of Directly Aligning the Full Diffusion Trajectory with Fine-Grained Human Preference:
--------------------------------------------------------------------
Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the "Software"), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:

- You agree to use the Directly Aligning the Full Diffusion Trajectory with Fine-Grained Human Preference only for academic purposes, and refrain from using it for any commercial or production purposes under any circumstances.

- The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.


--------------------------------------------------------------------
The Directly Aligning the Full Diffusion Trajectory with Fine-Grained Human Preference parameters and weights were fine-tuned based on Flux.1-dev Model.

The FLUX.1 [dev] Model is licensed by Black Forest Labs Inc. under the FLUX.1 [dev] Non-Commercial License. Copyright Black Forest Labs Inc. IN NO EVENT SHALL BLACK FOREST LABS INC. BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH USE OF THIS MODEL.

Any rights to use the FLUX.1 [dev] Models and/or Derivatives shall be directly granted by Black Forest Labs Inc. to recipients pursuant to the FLUX.1 [dev] Non-Commercial License v1.1.1.

FLUX.1 [dev] Non-Commercial License v1.1.1

Black Forest Labs Inc. (“we” or “our” or “Company”) is pleased to make available the weights, parameters and inference code for the FLUX.1 [dev] Model (as defined below) freely available for your non-commercial and non-production use as set forth in this FLUX.1 [dev] Non-Commercial License (“License”). The “FLUX.1 [dev] Model” means the FLUX.1 [dev] AI models and models denoted as FLUX.1 [dev], including but not limited to FLUX.1 [dev], FLUX.1 Fill [dev], FLUX.1 Depth [dev], FLUX.1 Canny [dev], FLUX.1 Redux [dev], FLUX.1 Canny [dev] LoRA, FLUX.1 Depth [dev] LoRA, and FLUX.1 Kontext [dev], and their elements which includes algorithms, software, checkpoints, parameters, source code (inference code, evaluation code, and if applicable, fine-tuning code) and any other materials associated with the FLUX.1 [dev] AI models made available by Company under this License, including if any, the technical documentation, manuals and instructions for the use and operation thereof (collectively, “FLUX.1 [dev] Model”). Note that we may also make available certain elements of what is included in the definition of “FLUX.1 [dev] Model” under a separate license, such as the inference code, and nothing in this License will be deemed to restrict or limit any other licenses granted by us in such elements.

By downloading, accessing, using, Distributing (as defined below), or creating a Derivative (as defined below) of the FLUX.1 [dev] Model, you agree to the terms of this License. If you do not agree to this License, then you do not have any rights to access, use, Distribute or create a Derivative of the FLUX.1 [dev] Model and you must immediately cease using the FLUX.1 [dev] Model. If you are agreeing to be bound by the terms of this License on behalf of your employer or other entity, you represent and warrant to us that you have full legal authority to bind your employer or such entity to this License. If you do not have the requisite authority, you may not accept the License or access the FLUX.1 [dev] Model on behalf of your employer or other entity.

Definitions.
a. “Derivative” means any (i) modified version of the FLUX.1 [dev] Model (including but not limited to any customized or fine-tuned version thereof), (ii) work based on the FLUX.1 [dev] Model, or (iii) any other derivative work thereof. For the avoidance of doubt, Outputs are not considered Derivatives under this License.
b. “Distribution” or “Distribute” or “Distributing” means providing or making available, by any means, a copy of the FLUX.1 [dev] Models and/or the Derivatives as the case may be.
c. “Non-Commercial Purpose” means any of the following uses, but only so far as you do not receive any direct or indirect payment arising from the use of the FLUX.1 [dev] Model, Derivatives, or FLUX Content Filters (as defined below): (i) personal use for research, experiment, and testing for the benefit of public knowledge, personal study, private entertainment, hobby projects, or otherwise not directly or indirectly connected to any commercial activities, business operations, or employment responsibilities; (ii) use by commercial or for-profit entities for testing, evaluation, or non-commercial research and development in a non-production environment; and (iii) use by any charitable organization for charitable purposes, or for testing or evaluation. For clarity, use (a) for revenue-generating activity, (b) in direct interactions with or that has impact on end users, or (c) to train, fine tune or distill other models for commercial use, in each case is not a Non-Commercial Purpose.
d. “Outputs” means any content generated by the operation of the FLUX.1 [dev] Models or the Derivatives from an input (such as an image input) or prompt (i.e., text instructions) provided by users. For the avoidance of doubt, Outputs do not include any components of the FLUX.1 [dev] Models, such as any fine-tuned versions of the FLUX.1 [dev] Models, the weights, or parameters.
e. “you” or “your” means the individual or entity entering into this License with Company.
License Grant.
a. License. Subject to your compliance with this License, Company grants you a non-exclusive, worldwide, non-transferable, non-sublicensable, revocable, royalty free and limited license to access, use, create Derivatives of, and Distribute the FLUX.1 [dev] Models and Derivatives solely for your Non-Commercial Purposes. The foregoing license is personal to you, and you may not assign or sublicense this License or any other rights or obligations under this License without Company’s prior written consent; any such assignment or sublicense will be void and will automatically and immediately terminate this License. Any restrictions set forth herein regarding the FLUX.1 [dev] Model also apply to any Derivative you create or that are created on your behalf.
b. Non-Commercial Use Only. You may only access, use, Distribute, or create Derivatives of the FLUX.1 [dev] Model or Derivatives for Non-Commercial Purposes. If you want to use a FLUX.1 [dev] Model or a Derivative for any purpose that is not expressly authorized under this License, such as for a commercial activity, you must request a license from Company, which Company may grant to you in Company’s sole discretion and which additional use may be subject to a fee, royalty or other revenue share. Please see www.bfl.ai if you would like a commercial license.
c. Reserved Rights. The grant of rights expressly set forth in this License are the complete grant of rights to you in the FLUX.1 [dev] Model, and no other licenses are granted, whether by waiver, estoppel, implication, equity or otherwise. Company and its licensors reserve all rights not expressly granted by this License.
d. Outputs. We claim no ownership rights in and to the Outputs. You are solely responsible for the Outputs you generate and their subsequent uses in accordance with this License. You may use Output for any purpose (including for commercial purposes), except as expressly prohibited herein. You may not use the Output to train, fine-tune or distill a model that is competitive with the FLUX.1 [dev] Model or the FLUX.1 Kontext [dev] Model.
e. You may access, use, Distribute, or create Output of the FLUX.1 [dev] Model or Derivatives if you: (i) (A) implement and maintain content filtering measures (“Content Filters”) for your use of the FLUX.1 [dev] Model or Derivatives to prevent the creation, display, transmission, generation, or dissemination of unlawful or infringing content, which may include Content Filters that we may make available for use with the FLUX.1 [dev] Model (“FLUX Content Filters”), or (B) ensure Output undergoes review for unlawful or infringing content before public or non-public distribution, display, transmission or dissemination; and (ii) ensure Output includes disclosure (or other indication) that the Output was generated or modified using artificial intelligence technologies to the extent required under applicable law.
Distribution. Subject to this License, you may Distribute copies of the FLUX.1 [dev] Model and/or Derivatives made by you, under the following conditions:
a. you must make available a copy of this License to third-party recipients of the FLUX.1 [dev] Models and/or Derivatives you Distribute, and specify that any rights to use the FLUX.1 [dev] Models and/or Derivatives shall be directly granted by Company to said third-party recipients pursuant to this License;

b. you must prominently display the following notice alongside the Distribution of the FLUX.1 [dev] Model or Derivative (such as via a “Notice” text file distributed as part of such FLUX.1 [dev] Model or Derivative) (the “Attribution Notice”):

“The FLUX.1 [dev] Model is licensed by Black Forest Labs Inc. under the FLUX.1 [dev] Non-Commercial License. Copyright Black Forest Labs Inc. IN NO EVENT SHALL BLACK FOREST LABS INC. BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH USE OF THIS MODEL.”

c. in the case of Distribution of Derivatives made by you: (i) you must also include in the Attribution Notice a statement that you have modified the applicable FLUX.1 [dev] Model; (ii) any terms and conditions you impose on any third-party recipients relating to Derivatives made by or for you shall neither limit such third-party recipients’ use of the FLUX.1 [dev] Model or any Derivatives made by or for Company in accordance with this License nor conflict with any of its terms and conditions and must include disclaimer of warranties and limitation of liability provisions that are at least as protective of Company as those set forth herein; and (iii) you must not misrepresent or imply, through any means, that the Derivatives made by or for you and/or any modified version of the FLUX.1 [dev] Model you Distribute under your name and responsibility is an official product of the Company or has been endorsed, approved or validated by the Company, unless you are authorized by Company to do so in writing.

Restrictions. You will not, and will not permit, assist or cause any third party to
a. use, modify, copy, reproduce, create Derivatives of, or Distribute the FLUX.1 [dev] Model (or any Derivative thereof, or any data produced by the FLUX.1 [dev] Model), in whole or in part, (i) for any commercial or production purposes, (ii) military purposes, (iii) purposes of surveillance, including any research or development relating to surveillance, (iv) biometric processing, (v) in any manner that infringes, misappropriates, or otherwise violates (or is likely to infringe, misappropriate, or otherwise violate) any third party’s legal rights, including rights of publicity or “digital replica” rights, (vi) in any unlawful, fraudulent, defamatory, or abusive activity, (vii) to generate unlawful content, including child sexual abuse material, or non-consensual intimate images; or (viii) in any manner that violates any applicable law and violating any privacy or security laws, rules, regulations, directives, or governmental requirements (including the General Data Privacy Regulation (Regulation (EU) 2016/679), the California Consumer Privacy Act, any and all laws governing the processing of biometric information, and the EU Artificial Intelligence Act (Regulation (EU) 2024/1689), as well as all amendments and successor laws to any of the foregoing;
b. alter or remove copyright and other proprietary notices which appear on or in any portion of the FLUX.1 [dev] Model;
c. utilize any equipment, device, software, or other means to circumvent or remove any security or protection used by Company in connection with the FLUX.1 [dev] Model, or to circumvent or remove any usage restrictions, or to enable functionality disabled by FLUX.1 [dev] Model;
d. offer or impose any terms on the FLUX.1 [dev] Model that alter, restrict, or are inconsistent with the terms of this License;
e. violate any applicable U.S. and non-U.S. export control and trade sanctions laws (“Export Laws”) in connection with your use or Distribution of any FLUX.1 [dev] Model;
f. directly or indirectly Distribute, export, or otherwise transfer FLUX.1 [dev] Model (i) to any individual, entity, or country prohibited by Export Laws; (ii) to anyone on U.S. or non-U.S. government restricted parties lists; (iii) for any purpose prohibited by Export Laws, including nuclear, chemical or biological weapons, or missile technology applications; (iv) use or download FLUX.1 [dev] Model if you or they are (a) located in a comprehensively sanctioned jurisdiction, (b) currently listed on any U.S. or non-U.S. restricted parties list, or (c) for any purpose prohibited by Export Laws; and (v) will not disguise your location through IP proxying or other methods.
DISCLAIMERS. THE FLUX.1 [dev] MODEL AND FLUX CONTENT FILTERS ARE PROVIDED “AS IS” AND “WITH ALL FAULTS” WITH NO WARRANTY OF ANY KIND, EXPRESS OR IMPLIED. COMPANY EXPRESSLY DISCLAIMS ALL REPRESENTATIONS AND WARRANTIES, EXPRESS OR IMPLIED, WHETHER BY STATUTE, CUSTOM, USAGE OR OTHERWISE AS TO ANY MATTERS RELATED TO THE FLUX.1 [dev] MODEL AND FLUX CONTENT FILTERS, INCLUDING BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE, TITLE, SATISFACTORY QUALITY, OR NON-INFRINGEMENT. COMPANY MAKES NO WARRANTIES OR REPRESENTATIONS THAT THE FLUX.1 [dev] MODEL AND FLUX CONTENT FILTERS WILL BE ERROR FREE OR FREE OF VIRUSES OR OTHER HARMFUL COMPONENTS, OR PRODUCE ANY PARTICULAR RESULTS.

LIMITATION OF LIABILITY. TO THE FULLEST EXTENT PERMITTED BY LAW, IN NO EVENT WILL COMPANY BE LIABLE TO YOU OR YOUR EMPLOYEES, AFFILIATES, USERS, OFFICERS OR DIRECTORS (A) UNDER ANY THEORY OF LIABILITY, WHETHER BASED IN CONTRACT, TORT, NEGLIGENCE, STRICT LIABILITY, WARRANTY, OR OTHERWISE UNDER THIS LICENSE, OR (B) FOR ANY INDIRECT, CONSEQUENTIAL, EXEMPLARY, INCIDENTAL, PUNITIVE OR SPECIAL DAMAGES OR LOST PROFITS, EVEN IF COMPANY HAS BEEN ADVISED OF THE POSSIBILITY OF SUCH DAMAGES. THE FLUX.1 [dev] MODEL, ITS CONSTITUENT COMPONENTS, FLUX CONTENT FILTERS, AND ANY OUTPUT (COLLECTIVELY, “MODEL MATERIALS”) ARE NOT DESIGNED OR INTENDED FOR USE IN ANY APPLICATION OR SITUATION WHERE FAILURE OR FAULT OF THE MODEL MATERIALS COULD REASONABLY BE ANTICIPATED TO LEAD TO SERIOUS INJURY OF ANY PERSON, INCLUDING POTENTIAL DISCRIMINATION OR VIOLATION OF AN INDIVIDUAL’S PRIVACY RIGHTS, OR TO SEVERE PHYSICAL, PROPERTY, OR ENVIRONMENTAL DAMAGE (EACH, A “HIGH-RISK USE”). IF YOU ELECT TO USE ANY OF THE MODEL MATERIALS FOR A HIGH-RISK USE, YOU DO SO AT YOUR OWN RISK. YOU AGREE TO DESIGN AND IMPLEMENT APPROPRIATE DECISION-MAKING AND RISK-MITIGATION PROCEDURES AND POLICIES IN CONNECTION WITH A HIGH-RISK USE SUCH THAT EVEN IF THERE IS A FAILURE OR FAULT IN ANY OF THE MODEL MATERIALS, THE SAFETY OF PERSONS OR PROPERTY AFFECTED BY THE ACTIVITY STAYS AT A LEVEL THAT IS REASONABLE, APPROPRIATE, AND LAWFUL FOR THE FIELD OF THE HIGH-RISK USE.

INDEMNIFICATION. You will indemnify, defend and hold harmless Company and our subsidiaries and affiliates, and each of our respective shareholders, directors, officers, employees, agents, successors, and assigns (collectively, the “Company Parties”) from and against any losses, liabilities, damages, fines, penalties, and expenses (including reasonable attorneys’ fees) incurred by any Company Party in connection with any claim, demand, allegation, lawsuit, proceeding, or investigation (collectively, “Claims”) arising out of or related to (a) your access to or use of the FLUX.1 [dev] Model (including in connection with any Output, results or data generated from such access or use, or from your access or use of any FLUX Content Filters), including any High-Risk Use; (b) your Content Filters, including your failure to implement any Content Filters where required by this License such as in Section 2(e); (c) your violation of this License; or (d) your violation, misappropriation or infringement of any rights of another (including intellectual property or other proprietary rights and privacy rights). You will promptly notify the Company Parties of any such Claims, and cooperate with Company Parties in defending such Claims. You will also grant the Company Parties sole control of the defense or settlement, at Company’s sole option, of any Claims. This indemnity is in addition to, and not in lieu of, any other indemnities or remedies set forth in a written agreement between you and Company or the other Company Parties.

Termination; Survival.

a. This License will automatically terminate upon any breach by you of the terms of this License.
b. We may terminate this License, in whole or in part, at any time upon notice (including electronic) to you.
c. If you initiate any legal action or proceedings against Company or any other entity (including a cross-claim or counterclaim in a lawsuit), alleging that the FLUX.1 [dev] Model, any Derivative, or FLUX Content Filters, or any part thereof, infringe upon intellectual property or other rights owned or licensable by you, then any licenses granted to you under this License will immediately terminate as of the date such legal action or claim is filed or initiated.
d. Upon termination of this License, you must cease all use, access or Distribution of the FLUX.1 [dev] Model, any Derivatives, and any FLUX Content Filters. The following sections survive termination of this License 2(c), 2(d), 4-11.
Third Party Materials. The FLUX.1 [dev] Model may contain third-party software or other components (including free and open source software) (all of the foregoing, “Third Party Materials”), which are subject to the license terms of the respective third-party licensors. Your dealings or correspondence with third parties and your use of or interaction with any Third Party Materials are solely between you and the third party. Company does not control or endorse, and makes no representations or warranties regarding, any Third Party Materials, and your access to and use of such Third Party Materials are at your own risk.

Trademarks. You have not been granted any trademark license as part of this License and may not use any name, logo or trademark associated with Company without the prior written permission of Company, except to the extent necessary to make the reference required in the Attribution Notice as specified above or as is reasonably necessary in describing the FLUX.1 [dev] Model and its creators.

General. This License will be governed and construed under the laws of the State of Delaware without regard to conflicts of law provisions. If any provision or part of a provision of this License is unlawful, void or unenforceable, that provision or part of the provision is deemed severed from this License, and will not affect the validity and enforceability of any remaining provisions. The failure of Company to exercise or enforce any right or provision of this License will not operate as a waiver of such right or provision. This License does not confer any third-party beneficiary rights upon any other person or entity. This License, together with the documentation, contains the entire understanding between you and Company regarding the subject matter of this License, and supersedes all other written or oral agreements and understandings between you and Company regarding such subject matter.




--------------------------------------------------------------------
The code of Directly Aligning the Full Diffusion Trajectory with Fine-Grained Human Preference is built on and with the aid of the following open source projects. Credits are given to these projects.

Open Source Software Licensed under the Apache-2.0:
--------------------------------------------------------------------
1. dancegrpo
Copyright (c) 2025 DanceGRPO original author and authors
This software was modified by Tencent

2. fastvideo
Copyright (c) 2025 FastVideo original author and authors
This software was modified by Tencent
Terms of the Apache-2.0:
--------------------------------------------------------------------
For license: Apache-2.0
-----------------------
Apache License
Version 2.0, January 2004
http://www.apache.org/licenses/

TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

1. Definitions.

"License" shall mean the terms and conditions for use, reproduction, and distribution as defined by Sections 1 through 9 of this document.

"Licensor" shall mean the copyright owner or entity authorized by the copyright owner that is granting the License.

"Legal Entity" shall mean the union of the acting entity and all other entities that control, are controlled by, or are under common control with that entity. For the purposes of this definition, "control" means (i) the power, direct or indirect, to cause the direction or management of such entity, whether by contract or otherwise, or (ii) ownership of fifty percent (50%) or more of the outstanding shares, or (iii) beneficial ownership of such entity.

"You" (or "Your") shall mean an individual or Legal Entity exercising permissions granted by this License.

"Source" form shall mean the preferred form for making modifications, including but not limited to software source code, documentation source, and configuration files.

"Object" form shall mean any form resulting from mechanical transformation or translation of a Source form, including but not limited to compiled object code, generated documentation, and conversions to other media types.

"Work" shall mean the work of authorship, whether in Source or Object form, made available under the License, as indicated by a copyright notice that is included in or attached to the work (an example is provided in the Appendix below).

"Derivative Works" shall mean any work, whether in Source or Object form, that is based on (or derived from) the Work and for which the editorial revisions, annotations, elaborations, or other modifications represent, as a whole, an original work of authorship. For the purposes of this License, Derivative Works shall not include works that remain separable from, or merely link (or bind by name) to
```

### Model card: License section (verbatim)

```text
SRPO is licensed under the License Terms of SRPO. See `./License.txt` for more details.
```

## Family `dreamlike-art/dreamlike-anime-1.0`

- Representative repo: https://huggingface.co/dreamlike-art/dreamlike-anime-1.0 (3,411 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

### `LICENSE.md` (verbatim)
Source: https://huggingface.co/dreamlike-art/dreamlike-anime-1.0/blob/main/LICENSE.md

```text
Copyright (c) 2023 Dreamlike Tech Ltd.

contact@dreamlike.art

Modified CreativeML Open RAIL-M
dated January 8, 2022

Section I: PREAMBLE

This License governs the use of the model (and its derivatives) and is informed by the model card associated with the model.

NOW THEREFORE, You and Licensor agree as follows:

1. Definitions

- "License" means the terms and conditions for use, reproduction, and Distribution as defined in this document.
- "Data" means a collection of information and/or content extracted from the dataset used with the Model, including to train, pretrain, or otherwise evaluate the Model. The Data is not licensed under this License.
- "Output" means the results of operating a Model as embodied in informational content resulting therefrom.
- "Model" means any accompanying machine-learning based assemblies (including checkpoints), consisting of learnt weights, parameters (including optimizer states), corresponding to the model architecture as embodied in the Complementary Material, that have been trained or tuned, in whole or in part on the Data, using the Complementary Material.
- "Derivatives of the Model" means all modifications to the Model, works based on the Model, or any other model which is created or initialized by transfer of patterns of the weights, parameters, activations or output of the Model, to the other model, in order to cause the other model to perform similarly to the Model, including - but not limited to - distillation methods entailing the use of intermediate data representations or methods based on the generation of synthetic data by the Model for training the other model.
- "Complementary Material" means the accompanying source code and scripts used to define, run, load, benchmark or evaluate the Model, and used to prepare data for training or evaluation, if any. This includes any accompanying documentation, tutorials, examples, etc, if any.
- "Distribution" means any transmission, reproduction, publication or other sharing of the Model or Derivatives of the Model to a third party, including providing the Model as a hosted service made available by electronic or other remote means - e.g. API-based or web access.
- "Licensor" means the copyright owner or entity authorized by the copyright owner that is granting the License, including the persons or entities that may have rights in the Model and/or distributing the Model.
- "You" (or "Your") means an individual or Legal Entity exercising permissions granted by this License and/or making use of the Model for whichever purpose and in any field of use, including usage of the Model in an end-use application - e.g. chatbot, translator, image generator.
- "Third Parties" means individuals or legal entities that are not under common control with Licensor or You.
- "Contribution" means any work of authorship, including the original version of the Model and any modifications or additions to that Model or Derivatives of the Model thereof, that is intentionally submitted to Licensor for inclusion in the Model by the copyright owner or by an individual or Legal Entity authorized to submit on behalf of the copyright owner. For the purposes of this definition, "submitted" means any form of electronic, verbal, or written communication sent to the Licensor or its representatives, including but not limited to communication on electronic mailing lists, source code control systems, and issue tracking systems that are managed by, or on behalf of, the Licensor for the purpose of discussing and improving the Model, but excluding communication that is conspicuously marked or otherwise designated in writing by the copyright owner as "Not a Contribution."
- "Contributor" means Licensor and any individual or Legal Entity on behalf of whom a Contribution has been received by Licensor and subsequently incorporated within the Model.

Section II: INTELLECTUAL PROPERTY RIGHTS

Both copyright and patent grants apply to the Model, Derivatives of the Model and Complementary Material. The Model and Derivatives of the Model are subject to additional terms as described in Section III.

2. Grant of Copyright License. Subject to the terms and conditions of this License, each Contributor hereby grants to You a perpetual, worldwide, non-exclusive, no-charge, royalty-free, irrevocable copyright license to reproduce, prepare, publicly display, publicly perform, sublicense, and distribute the Complementary Material, the Model, and Derivatives of the Model.
3. Grant of Patent License. Subject to the terms and conditions of this License and where and as applicable, each Contributor hereby grants to You a perpetual, worldwide, non-exclusive, no-charge, royalty-free, irrevocable (except as stated in this paragraph) patent license to make, have made, use, offer to sell, sell, import, and otherwise transfer the Model and the Complementary Material, where such license applies only to those patent claims licensable by such Contributor that are necessarily infringed by their Contribution(s) alone or by combination of their Contribution(s) with the Model to which such Contribution(s) was submitted. If You institute patent litigation against any entity (including a cross-claim or counterclaim in a lawsuit) alleging that the Model and/or Complementary Material or a Contribution incorporated within the Model and/or Complementary Material constitutes direct or contributory patent infringement, then any patent licenses granted to You under this License for the Model and/or Work shall terminate as of the date such litigation is asserted or filed.

Section III: CONDITIONS OF USAGE, DISTRIBUTION AND REDISTRIBUTION

4. Distribution and Redistribution. You may host for Third Party remote access purposes (e.g. software-as-a-service), reproduce and distribute copies of the Model or Derivatives of the Model thereof in any medium, with or without modifications, provided that You meet the following conditions:
- **You are not allowed to host, finetune, or do inference with the model or its derivatives on websites/apps/etc. If you want to, please email us at contact@dreamlike.art**
- **You are free to host the model card and files (Without any actual inference or finetuning) on both commercial and non-commercial websites/apps/etc.  Please state the full model name (Dreamlike Anime 1.0) and include the license as well as a link to the model card (https://huggingface.co/dreamlike-art/dreamlike-anime-1.0)**  
- **You are free to use the outputs (images) of the model for commercial purposes in teams of 10 or less**
- **If you are using the model or its derivatives through a website/app/etc. in breach of this license, you are not allowed to use the outputs of the model or the outputs of the model's derivatives in any way, both commercial and non-commercial.**
- Use-based restrictions as referenced in paragraph 5 MUST be included as an enforceable provision by You in any type of legal agreement (e.g. a license) governing the use and/or distribution of the Model or Derivatives of the Model, and You shall give notice to subsequent users You Distribute to, that the Model or Derivatives of the Model are subject to paragraph 5. This provision does not apply to the use of Complementary Material.
- You must give any Third Party recipients of the Model or Derivatives of the Model a copy of this License;
- You must cause any modified files to carry prominent notices stating that You changed the files;
- You must retain all copyright, patent, trademark, and attribution notices excluding those notices that do not pertain to any part of the Model, Derivatives of the Model.
- You may add Your own copyright statement to Your modifications and may provide additional or different license terms and conditions - respecting paragraph 4.a. - for use, reproduction, or Distribution of Your modifications, or for any such Derivatives of the Model as a whole, provided Your use, reproduction, and Distribution of the Model otherwise complies with the conditions stated in this License.
5. Use-based restrictions. The restrictions set forth in Attachment A are considered Use-based restrictions. Therefore You cannot use the Model and the Derivatives of the Model for the specified restricted uses. You may use the Model subject to this License, including only for lawful purposes and in accordance with the License. Use may include creating any content with, finetuning, updating, running, training, evaluating and/or reparametrizing the Model. You shall require all of Your users who use the Model or a Derivative of the Model to comply with the terms of this paragraph (paragraph 5).
6. The Output You Generate. Except as set forth herein, Licensor claims no rights in the Output You generate using the Model. You are accountable for the Output you generate and its subsequent uses. No use of the output can contravene any provision as stated in the License.

Section IV: OTHER PROVISIONS

7. Updates and Runtime Restrictions. To the maximum extent permitted by law, Licensor reserves the right to restrict (remotely or otherwise) usage of the Model in violation of this License, update the Model through electronic means, or modify the Output of the Model based on updates. You shall undertake reasonable efforts to use the latest version of the Model.
8. Trademarks and related. Nothing in this License permits You to make use of Licensors’ trademarks, trade names, logos or to otherwise suggest endorsement or misrepresent the relationship between the parties; and any rights not expressly granted herein are reserved by the Licensors.
9. Disclaimer of Warranty. Unless required by applicable law or agreed to in writing, Licensor provides the Model and the Complementary Material (and each Contributor provides its Contributions) on an "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied, including, without limitation, any warranties or conditions of TITLE, NON-INFRINGEMENT, MERCHANTABILITY, or FITNESS FOR A PARTICULAR PURPOSE. You are solely responsible for determining the appropriateness of using or redistributing the Model, Derivatives of the Model, and the Complementary Material and assume any risks associated with Your exercise of permissions under this License.
10. Limitation of Liability. In no event and under no legal theory, whether in tort (including negligence), contract, or otherwise, unless required by applicable law (such as deliberate and grossly negligent acts) or agreed to in writing, shall any Contributor be liable to You for damages, including any direct, indirect, special, incidental, or consequential damages of any character arising as a result of this License or out of the use or inability to use the Model and the Complementary Material (including but not limited to damages for loss of goodwill, work stoppage, computer failure or malfunction, or any and all other commercial damages or losses), even if such Contributor has been advised of the possibility of such damages.
11. Accepting Warranty or Additional Liability. While redistributing the Model, Derivatives of the Model and the Complementary Material thereof, You may choose to offer, and charge a fee for, acceptance of support, warranty, indemnity, or other liability obligations and/or rights consistent with this License. However, in accepting such obligations, You may act only on Your own behalf and on Your sole responsibility, not on behalf of any other Contributor, and only if You agree to indemnify, defend, and hold each Contributor harmless for any liability incurred by, or claims asserted against, such Contributor by reason of your accepting any such warranty or additional liability.
12. If any provision of this License is held to be invalid, illegal or unenforceable, the remaining provisions shall be unaffected thereby and remain valid as if such provision had not been set forth herein.
13. **The Licensor has a unilateral right to change the terms of the license at any time for any reason.**
14. **The Licensor has a right to prohibit the use of the model or the model's derivatives at any time, for any reason, by anyone.**


END OF TERMS AND CONDITIONS




Attachment A

Use Restrictions

You agree not to use the Model or Derivatives of the Model:
- In any way that violates any applicable national, federal, state, local or international law or regulation;
- For the purpose of exploiting, harming or attempting to exploit or harm minors in any way;
- To generate or disseminate verifiably false information and/or content with the purpose of harming others;
- To generate or disseminate personal identifiable information that can be used to harm an individual;
- To defame, disparage or otherwise harass others;
- For fully automated decision making that adversely impacts an individual’s legal rights or otherwise creates or modifies a binding, enforceable obligation;
- For any use intended to or which has the effect of discriminating against or harming individuals or groups based on online or offline social behavior or known or predicted personal or personality characteristics;
- To exploit any of the vulnerabilities of a specific group of persons based on their age, social, physical or mental characteristics, in order to materially distort the behavior of a person pertaining to that group in a manner that causes or is likely to cause that person or another person physical or psychological harm;
- For any use intended to or which has the effect of discriminating against individuals or groups based on legally protected characteristics or categories;
- To provide medical advice and medical results interpretation;
- To generate or disseminate information for the purpose to be used for administration of justice, law enforcement, immigration or asylum processes, such as predicting an individual will commit fraud/crime commitment (e.g. by text profiling, drawing causal relationships between assertions made in documents, indiscriminate and arbitrarily-targeted use).
- **To generate NFTs**
```

### Model card: License section (verbatim)

```text
This model is licesed under a **modified** CreativeML OpenRAIL-M license.

- **You are not allowed to host, finetune, or do inference with the model or its derivatives on websites/apps/etc. If you want to, please email us at contact@dreamlike.art**
- **You are free to host the model card and files (Without any actual inference or finetuning) on both commercial and non-commercial websites/apps/etc.  Please state the full model name (Dreamlike Anime 1.0) and include the license as well as a link to the model card (https://huggingface.co/dreamlike-art/dreamlike-anime-1.0)**  
- **You are free to use the outputs (images) of the model for commercial purposes in teams of 10 or less**
- You can't use the model to deliberately produce nor share illegal or harmful outputs or content
- The authors claims no rights on the outputs you generate, you are free to use them and are accountable for their use which must not go against the provisions set in the license
- You may re-distribute the weights. If you do, please be aware you have to include the same use restrictions as the ones in the license and share a copy of the **modified** CreativeML OpenRAIL-M to all your users (please read the license entirely and carefully) Please read the full license here: https://huggingface.co/dreamlike-art/dreamlike-anime-1.0/blob/main/LICENSE.md
```

## Family `zjujish/stateflow`

- Representative repo: https://huggingface.co/zjuJish/StateFlow (3,408 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: LICENSE
- Gated: no

### `LICENSE` (verbatim)
Source: https://huggingface.co/zjuJish/StateFlow/blob/main/LICENSE

```text
TENCENT HY-WORLDPLAY COMMUNITY LICENSE AGREEMENT
Tencent HY-WorldPlay Release Date: December 17, 2025
THIS LICENSE AGREEMENT DOES NOT APPLY IN THE EUROPEAN UNION, UNITED KINGDOM AND SOUTH KOREA AND IS EXPRESSLY LIMITED TO THE TERRITORY, AS DEFINED BELOW.
By clicking to agree or by using, reproducing, modifying, distributing, performing or displaying any portion or element of the Tencent HY-WorldPlay Works, including via any Hosted Service, You will be deemed to have recognized and accepted the content of this Agreement, which is effective immediately.
1.	DEFINITIONS.
a.	“Acceptable Use Policy” shall mean the policy made available by Tencent as set forth in the Exhibit A.
b.	“Agreement” shall mean the terms and conditions for use, reproduction, distribution, modification, performance and displaying of Tencent HY-WorldPlay Works or any portion or element thereof set forth herein.
c.	“Documentation” shall mean the specifications, manuals and documentation for Tencent HY-WorldPlay made publicly available by Tencent.
d.	“Hosted Service” shall mean a hosted service offered via an application programming interface (API), web access, or any other electronic or remote means.
e.	“Licensee,” “You” or “Your” shall mean a natural person or legal entity exercising the rights granted by this Agreement and/or using the Tencent HY-WorldPlay Works for any purpose and in any field of use.
f.	“Materials” shall mean, collectively, Tencent’s proprietary Tencent HY-WorldPlay and Documentation (and any portion thereof) as made available by Tencent under this Agreement.
g.	“Model Derivatives” shall mean all: (i) modifications to Tencent HY-WorldPlay or any Model Derivative of Tencent HY-WorldPlay; (ii) works based on Tencent HY-WorldPlay or any Model Derivative of Tencent HY-WorldPlay; or (iii) any other machine learning model which is created by transfer of patterns of the weights, parameters, operations, or Output of Tencent HY-WorldPlay or any Model Derivative of Tencent HY-WorldPlay, to that model in order to cause that model to perform similarly to Tencent HY-WorldPlay or a Model Derivative of Tencent HY-WorldPlay, including distillation methods, methods that use intermediate data representations, or methods based on the generation of synthetic data Outputs by Tencent HY-WorldPlay or a Model Derivative of Tencent HY-WorldPlay for training that model. For clarity, Outputs by themselves are not deemed Model Derivatives.
h.	“Output” shall mean the information and/or content output of Tencent HY-WorldPlay or a Model Derivative that results from operating or otherwise using Tencent HY-WorldPlay or a Model Derivative, including via a Hosted Service.
i.	“Tencent,” “We” or “Us” shall mean the applicable entity or entities in the Tencent corporate family that own(s) intellectual property or other rights embodied in or utilized by the Materials..
j.	“Tencent HY-WorldPlay” shall mean the 3D generation models and their software and algorithms, including trained model weights, parameters (including optimizer states), machine-learning model code, inference-enabling code, training-enabling code, fine-tuning enabling code and other elements of the foregoing made publicly available by Us at [https://github.com/Tencent-Hunyuan/HY-WorldPlay].
k.	“Tencent HY-WorldPlay Works” shall mean: (i) the Materials; (ii) Model Derivatives; and (iii) all derivative works thereof.
l.	“Territory” shall mean the worldwide territory, excluding the territory of the European Union, United Kingdom and South Korea.
m.	“Third Party” or “Third Parties” shall mean individuals or legal entities that are not under common control with Us or You.
n.	“including” shall mean including but not limited to.
2.	GRANT OF RIGHTS.
We grant You, for the Territory only, a non-exclusive, non-transferable and royalty-free limited license under Tencent’s intellectual property or other rights owned by Us embodied in or utilized by the Materials to use, reproduce, distribute, create derivative works of (including Model Derivatives), and make modifications to the Materials, only in accordance with the terms of this Agreement and the Acceptable Use Policy, and You must not violate (or encourage or permit anyone else to violate) any term of this Agreement or the Acceptable Use Policy.
3.	DISTRIBUTION.
You may, subject to Your compliance with this Agreement, distribute or make available to Third Parties the Tencent HY-WorldPlay Works, exclusively in the Territory, provided that You meet all of the following conditions:
a.	You must provide all such Third Party recipients of the Tencent HY-WorldPlay Works or products or services using them a copy of this Agreement;
b.	You must cause any modified files to carry prominent notices stating that You changed the files;
c.	You are encouraged to: (i) publish at least one technology introduction blogpost or one public statement expressing Your experience of using the Tencent HY-WorldPlay Works; and (ii) mark the products or services developed by using the Tencent HY-WorldPlay Works to indicate that the product/service is “Powered by Tencent Hunyuan”; and
d.	All distributions to Third Parties (other than through a Hosted Service) must be accompanied by a “Notice” text file that contains the following notice: “Tencent HY-WorldPlay is licensed under the Tencent HY-WorldPlay Community License Agreement, Copyright © 2025 Tencent. All Rights Reserved. The trademark rights of “Tencent Hunyuan” are owned by Tencent or its affiliate.”
You may add Your own copyright statement to Your modifications and, except as set forth in this Section and in Section 5, may provide additional or different license terms and conditions for use, reproduction, or distribution of Your modifications, or for any such Model Derivatives as a whole, provided Your use, reproduction, modification, distribution, performance and display of the work otherwise complies with the terms and conditions of this Agreement (including as regards the Territory). If You receive Tencent HY-WorldPlay Works from a Licensee as part of an integrated end user product, then this Section 3 of this Agreement will not apply to You.
4.	ADDITIONAL COMMERCIAL TERMS.
If, on the Tencent HY-WorldPlay version release date, the monthly active users of all products or services made available by or for Licensee is greater than 1 million monthly active users in the preceding calendar month, You must request a license from Tencent, which Tencent may grant to You in its sole discretion, and You are not authorized to exercise any of the rights under this Agreement unless or until Tencent otherwise expressly grants You such rights.
Subject to Tencent's written approval, you may request a license for the use of Tencent HY-WorldPlay by submitting the following information to hunyuan3d@tencent.com:
a.	Your company’s name and associated business sector that plans to use Tencent HY-WorldPlay.
b.	Your intended use case and the purpose of using Tencent HY-WorldPlay.
c.	Your plans to modify Tencent HY-WorldPlay or create Model Derivatives.
5.	RULES OF USE.
a.	Your use of the Tencent HY-WorldPlay Works must comply with applicable laws and regulations (including trade compliance laws and regulations) and adhere to the Acceptable Use Policy for the Tencent HY-WorldPlay Works, which is hereby incorporated by reference into this Agreement. You must include the use restrictions referenced in these Sections 5(a) and 5(b) as an enforceable provision in any agreement (e.g., license agreement, terms of use, etc.) governing the use and/or distribution of Tencent HY-WorldPlay Works and You must provide notice to subsequent users to whom You distribute that Tencent HY-WorldPlay Works are subject to the use restrictions in these Sections 5(a) and 5(b).
b.	You must not use the Tencent HY-WorldPlay Works or any Output or results of the Tencent HY-WorldPlay Works to improve any other AI model (other than Tencent HY-WorldPlay or Model Derivatives thereof).
c.	You must not use, reproduce, modify, distribute, or display the Tencent HY-WorldPlay Works, Output or results of the Tencent HY-WorldPlay Works outside the Territory. Any such use outside the Territory is unlicensed and unauthorized under this Agreement.
6.	INTELLECTUAL PROPERTY.
a.	Subject to Tencent’s ownership of Tencent HY-WorldPlay Works made by or for Tencent and intellectual property rights therein, conditioned upon Your compliance with the terms and conditions of this Agreement, as between You and Tencent, You will be the owner of any derivative works and modifications of the Materials and any Model Derivatives that are made by or for You.
b.	No trademark licenses are granted under this Agreement, and in connection with the Tencent HY-WorldPlay Works, Licensee may not use any name or mark owned by or associated with Tencent or any of its affiliates, except as required for reasonable and customary use in describing and distributing the Tencent HY-WorldPlay Works. Tencent hereby grants You a license to use “Tencent Hunyuan” (the “Mark”) in the Territory solely as required to comply with the provisions of Section 3(c), provided that You comply with any applicable laws related to trademark protection. All goodwill arising out of Your use of the Mark will inure to the benefit of Tencent.
c.	If You commence a lawsuit or other proceedings (including a cross-claim or counterclaim in a lawsuit) against Us or any person or entity alleging that the Materials or any Output, or any portion of any of the foregoing, infringe any intellectual property or other right owned or licensable by You, then all licenses granted to You under this Agreement shall terminate as of the date such lawsuit or other proceeding is filed. You will defend, indemnify and hold harmless Us from and against any claim by any Third Party arising out of or related to Your or the Third Party’s use or distribution of the Tencent HY-WorldPlay Works.
d.	Tencent claims no rights in Outputs You generate. You and Your users are solely responsible for Outputs and their subsequent uses.
7.	DISCLAIMERS OF WARRANTY AND LIMITATIONS OF LIABILITY.
a.	We are not obligated to support, update, provide training for, or develop any further version of the Tencent HY-WorldPlay Works or to grant any license thereto.
b.	UNLESS AND ONLY TO THE EXTENT REQUIRED BY APPLICABLE LAW, THE TENCENT HY-WORLDPLAY WORKS AND ANY OUTPUT AND RESULTS THEREFROM ARE PROVIDED “AS IS” WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES OF ANY KIND INCLUDING ANY WARRANTIES OF TITLE, MERCHANTABILITY, NONINFRINGEMENT, COURSE OF DEALING, USAGE OF TRADE, OR FITNESS FOR A PARTICULAR PURPOSE. YOU ARE SOLELY RESPONSIBLE FOR DETERMINING THE APPROPRIATENESS OF USING, REPRODUCING, MODIFYING, PERFORMING, DISPLAYING OR DISTRIBUTING ANY OF THE TENCENT HY-WORLDPLAY WORKS OR OUTPUTS AND ASSUME ANY AND ALL RISKS ASSOCIATED WITH YOUR OR A THIRD PARTY’S USE OR DISTRIBUTION OF ANY OF THE TENCENT HY-WORLDPLAY WORKS OR OUTPUTS AND YOUR EXERCISE OF RIGHTS AND PERMISSIONS UNDER THIS AGREEMENT.
c.	TO THE FULLEST EXTENT PERMITTED BY APPLICABLE LAW, IN NO EVENT SHALL TENCENT OR ITS AFFILIATES BE LIABLE UNDER ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, TORT, NEGLIGENCE, PRODUCTS LIABILITY, OR OTHERWISE, FOR ANY DAMAGES, INCLUDING ANY DIRECT, INDIRECT, SPECIAL, INCIDENTAL, EXEMPLARY, CONSEQUENTIAL OR PUNITIVE DAMAGES, OR LOST PROFITS OF ANY KIND ARISING FROM THIS AGREEMENT OR RELATED TO ANY OF THE TENCENT HY-WORLDPLAY WORKS OR OUTPUTS, EVEN IF TENCENT OR ITS AFFILIATES HAVE BEEN ADVISED OF THE POSSIBILITY OF ANY OF THE FOREGOING.
8.	SURVIVAL AND TERMINATION.
a.	The term of this Agreement shall commence upon Your acceptance of this Agreement or access to the Materials and will continue in full force and effect until terminated in accordance with the terms and conditions herein.
b.	We may terminate this Agreement if You breach any of the terms or conditions of this Agreement. Upon termination of this Agreement, You must promptly delete and cease use of the Tencent HY-WorldPlay Works. Sections 6(a), 6(c), 7 and 9 shall survive the termination of this Agreement.
9.	GOVERNING LAW AND JURISDICTION.
a.	This Agreement and any dispute arising out of or relating to it will be governed by the laws of the Hong Kong Special Administrative Region of the People’s Republic of China, without regard to conflict of law principles, and the UN Convention on Contracts for the International Sale of Goods does not apply to this Agreement.
b.	Exclusive jurisdiction and venue for any dispute arising out of or relating to this Agreement will be a court of competent jurisdiction in the Hong Kong Special Administrative Region of the People’s Republic of China, and Tencent and Licensee consent to the exclusive jurisdiction of such court with respect to any such dispute.

EXHIBIT A
ACCEPTABLE USE POLICY

Tencent reserves the right to update this Acceptable Use Policy from time to time.
Last modified: November 5, 2024

Tencent endeavors to promote safe and fair use of its tools and features, including Tencent HY-WorldPlay. You agree not to use Tencent HY-WorldPlay or Model Derivatives:
1.	Outside the Territory;
2.	In any way that violates any applicable national, federal, state, local, international or any other law or regulation;
3.	To harm Yourself or others;
4.	To repurpose or distribute output from Tencent HY-WorldPlay or any Model Derivatives to harm Yourself or others;
5.	To override or circumvent the safety guardrails and safeguards We have put in place;
6.	For the purpose of exploiting, harming or attempting to exploit or harm minors in any way;
7.	To generate or disseminate verifiably false information and/or content with the purpose of harming others or influencing elections;
8.	To generate or facilitate false online engagement, including fake reviews and other means of fake online engagement;
9.	To intentionally defame, disparage or otherwise harass others;
10.	To generate and/or disseminate malware (including ransomware) or any other content to be used for the purpose of harming electronic systems;
11.	To generate or disseminate personal identifiable information with the purpose of harming others;
12.	To generate or disseminate information (including images, code, posts, articles), and place the information in any public context (including –through the use of bot generated tweets), without expressly and conspicuously identifying that the information and/or content is machine generated;
13.	To impersonate another individual without consent, authorization, or legal right;
14.	To make high-stakes automated decisions in domains that affect an individual’s safety, rights or wellbeing (e.g., law enforcement, migration, medicine/health, management of critical infrastructure, safety components of products, essential services, credit, employment, housing, education, social scoring, or insurance);
15.	In a manner that violates or disrespects the social ethics and moral standards of other countries or regions;
16.	To perform, facilitate, threaten, incite, plan, promote or encourage violent extremism or terrorism;
17.	For any use intended to discriminate against or harm individuals or groups based on protected characteristics or categories, online or offline social behavior or known or predicted personal or personality characteristics;
18.	To intentionally exploit any of the vulnerabilities of a specific group of persons based on their age, social, physical or mental characteristics, in order to materially distort the behavior of a person pertaining to that group in a manner that causes or is likely to cause that person or another person physical or psychological harm;
19.	For military purposes;
20.	To engage in the unauthorized or unlicensed practice of any profession including, but not limited to, financial, legal, medical/health, or other professional practices.

```

### `NOTICE` (verbatim)
Source: https://huggingface.co/zjuJish/StateFlow/blob/main/NOTICE

```text
Tencent HY-WorldPlay is licensed under the Tencent HY-WorldPlay Community License Agreement, Copyright © 2025 Tencent. All Rights Reserved. The trademark rights of “Tencent Hunyuan” are owned by Tencent or its affiliate.

StateFlow modifies the autoregressive model through fine-tuning and camera-dependent memory selection.

```

### Model card: License section (verbatim)

```text
The Tencent HY-WorldPlay Community License Agreement is included in `LICENSE`; attribution is preserved in `NOTICE` and `THIRD_PARTY_NOTICES.md`. StateFlow modifies the base model through fine-tuning and memory selection.
```

## Family `microsoft/maira-2`

- Representative repo: https://huggingface.co/microsoft/maira-2 (3,341 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: https://huggingface.co/microsoft/maira-2/blob/main/LICENSE
- Gated: yes

### `LICENSE` (verbatim)
Source: https://huggingface.co/microsoft/maira-2/blob/main/LICENSE

```text
MICROSOFT RESEARCH LICENSE TERMS
IF YOU LIVE IN THE UNITED STATES, PLEASE READ THE “BINDING ARBITRATION AND CLASS ACTION WAIVER” SECTION BELOW. IT AFFECTS HOW DISPUTES ARE RESOLVED.
These license terms are an agreement between you and Microsoft Corporation (or one of its affiliates). They apply to the source code, object code, machine learning models, or data (collectively “Materials”) that accompany this license. IF YOU COMPLY WITH THESE LICENSE TERMS, YOU HAVE THE RIGHTS BELOW. BY USING THE MATERIALS, YOU ACCEPT THESE TERMS.
1) INSTALLATION AND USE RIGHTS TO THE MATERIALS.
Subject to the terms of this agreement, you have the below rights, if applicable, to use the Materials solely for non-commercial, non-revenue generating, research purposes:
a) Source Code. If source code is included, you may use and modify the source code, but you may not distribute the source code. 
b) Object Code. If object code is included, you may use the object code, but you may not distribute the object code.
c) Models.  If machine learning model(s) are included, you may use the model(s), but you may not distribute the models.
d) Data. If data is included, you may use and modify the data, but your use and modification must be consistent with the consent under which the data was provided and/or gathered and you may not distribute the data or your modifications to the data.
2) SCOPE OF LICENSE. The Materials are licensed, not sold. Microsoft reserves all other rights. Unless applicable law gives you more rights despite this limitation, you will not (and have no right to):
a) work around any technical limitations in the Materials that only allow you to use it in certain ways;
b) reverse engineer, decompile or disassemble the Materials;
c) remove, minimize, block, or modify any notices of Microsoft or its suppliers in the Materials;
d) use the Materials in any way that is against the law or to create or propagate malware; or
e) share, publish, distribute or lend the Materials, provide the Materials as a stand-alone hosted solution for others to use, or transfer the Materials or this agreement to any third party.
3) PERSONAL DATA.  If the data (set forth in Section 1(c) above) includes or is found to include any data that enables any ability to identify an individual (“Personal Data”), you will not use such Personal Data for any purpose other than was authorized and consented to by the data subject/research participant.  You will not use Personal Data to contact any person.  You will keep Personal Data in strict confidence.  You will not share any Personal Data that is collected or in your possession with any third party for any reason and as required under the original consent agreement.  Further, you will destroy the Personal Data and any backup or copies, immediately upon the completion of your research.  
4) LICENSE TO MICROSOFT.  Notwithstanding the limitations in Section 1, you may distribute your modifications back to Microsoft, and if you do provide Microsoft with modifications of the Materials, you hereby grant Microsoft, without any restrictions or limitations, a non-exclusive, perpetual, irrevocable, royalty-free, assignable and sub-licensable license, to reproduce, publicly perform or display, install, use, modify, post, distribute, make and have made, sell and transfer such modifications and derivatives for any purpose.
5) PUBLICATION.  You may publish (or present papers or articles) on your results from using the Materials provided that no material or substantial portion of the Materials is included in any such publication or presentation.
6) FEEDBACK. Any feedback about the Materials provided by you to us is voluntarily given, and Microsoft shall be free to use the feedback as it sees fit without obligation or restriction of any kind, even if the feedback is designated by you as confidential.  Such feedback shall be considered a contribution and licensed to Microsoft under the terms of Section 4 above.
7) COMPLIANCE WITH TRADE LAWS. You acknowledge that the Materials may be subject to applicable trade laws in one or more countries.  You will comply with all relevant laws and regulations applicable to the import or export of the Materials, including but not limited to, trade laws such as the U.S. Export Administration Regulations or other end-user, end use, and destination restrictions by the U.S. and other governments, as well as sanctions regulations administered by the U.S. Office of Foreign Assets Control. Microsoft may suspend or terminate the agreement immediately to the extent that Microsoft reasonably concludes that continued performance would violate trade laws or put it at risk of becoming subject to sanctions or penalties under trade laws. For additional information, see www.microsoft.com/exporting.
8) SUPPORT SERVICES. Microsoft is not obligated under this agreement to provide any support services for the Materials. Any support provided is “as is”, “with all faults”, and without warranty of any kind.
9) BINDING ARBITRATION AND CLASS ACTION WAIVER. This Section applies if you live in (or, if a business, your principal place of business is in) the United States.  If you and Microsoft have a dispute, you and Microsoft agree to try for 60 days to resolve it informally. If you and Microsoft can’t, you and Microsoft agree to binding individual arbitration before the American Arbitration Association under the Federal Arbitration Act (“FAA”), and not to sue in court in front of a judge or jury. Instead, a neutral arbitrator will decide. Class action lawsuits, class-wide arbitrations, private attorney-general actions, and any other proceeding where someone acts in a representative capacity are not allowed; nor is combining individual proceedings without the consent of all parties. The complete Arbitration Agreement contains more terms and is at aka.ms/arb-agreement-1. You and Microsoft agree to these terms.
10) ENTIRE AGREEMENT. This agreement, and any other terms Microsoft may provide for supplements, updates, or third-party applications, is the entire agreement for the Materials.
11) APPLICABLE LAW AND PLACE TO RESOLVE DISPUTES. If you acquired the Materials in the United States or Canada, the laws of the state or province where you live (or, if a business, where your principal place of business is located) govern the interpretation of this agreement, claims for its breach, and all other claims (including consumer protection, unfair competition, and tort claims), regardless of conflict of laws principles, except that the FAA governs everything related to arbitration. If you acquired the Materials in any other country, its laws apply, except that the FAA governs everything related to arbitration. If U.S. federal jurisdiction exists, you and Microsoft consent to exclusive jurisdiction and venue in the federal court in King County, Washington for all disputes heard in court (excluding arbitration). If not, you and Microsoft consent to exclusive jurisdiction and venue in the Superior Court of King County, Washington for all disputes heard in court (excluding arbitration).
12) CONSUMER RIGHTS; REGIONAL VARIATIONS. This agreement describes certain legal rights. You may have other rights, including consumer rights, under the laws of your state, province, or country. Separate and apart from your relationship with Microsoft, you may also have rights with respect to the party from which you acquired the Materials. This agreement does not change those other rights if the laws of your state, province, or country do not permit it to do so. For example, if you acquired the Materials in one of the below regions, or mandatory country law applies, then the following provisions apply to you:
a) Australia. You have statutory guarantees under the Australian Consumer Law and nothing in this agreement is intended to affect those rights.
b) Canada. If you acquired this software in Canada, you may stop receiving updates by turning off the automatic update feature, disconnecting your device from the Internet (if and when you re-connect to the Internet, however, the Materials will resume checking for and installing updates), or uninstalling the Materials. The product documentation, if any, may also specify how to turn off updates for your specific device or software.
c) Germany and Austria.
 i. Warranty. The properly licensed software will perform substantially as described in any Microsoft materials that accompany the Materials. However, Microsoft gives no contractual guarantee in relation to the licensed software.
 ii. Limitation of Liability. In case of intentional conduct, gross negligence, claims based on the Product Liability Act, as well as, in case of death or personal or physical injury, Microsoft is liable according to the statutory law.
Subject to the foregoing clause (ii), Microsoft will only be liable for slight negligence if Microsoft is in breach of such material contractual obligations, the fulfillment of which facilitate the due performance of this agreement, the breach of which would endanger the purpose of this agreement and the compliance with which a party may constantly trust in (so-called "cardinal obligations"). In other cases of slight negligence, Microsoft will not be liable for slight negligence.
13) DISCLAIMER OF WARRANTY. THE MATERIALS ARE LICENSED “AS IS.” YOU BEAR THE RISK OF USING THEM. MICROSOFT GIVES NO EXPRESS WARRANTIES, GUARANTEES, OR CONDITIONS. TO THE EXTENT PERMITTED UNDER APPLICABLE LAWS, MICROSOFT EXCLUDES ALL IMPLIED WARRANTIES, INCLUDING MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE, AND NON-INFRINGEMENT.

14) LIMITATION ON AND EXCLUSION OF DAMAGES. IF YOU HAVE ANY BASIS FOR RECOVERING DAMAGES DESPITE THE PRECEDING DISCLAIMER OF WARRANTY, YOU CAN RECOVER FROM MICROSOFT AND ITS SUPPLIERS ONLY DIRECT DAMAGES UP TO U.S. $5.00. YOU CANNOT RECOVER ANY OTHER DAMAGES, INCLUDING CONSEQUENTIAL, LOST PROFITS, SPECIAL, INDIRECT OR INCIDENTAL DAMAGES.
This limitation applies to (a) anything related to the Materials, services, content (including code) on third party Internet sites, or third party applications; and (b) claims for breach of contract, warranty, guarantee, or condition; strict liability, negligence, or other tort; or any other claim; in each case to the extent permitted by applicable law.
It also applies even if Microsoft knew or should have known about the possibility of the damages. The above limitation or exclusion may not apply to you because your state, province, or country may not allow the exclusion or limitation of incidental, consequential, or other damages.
```

## Family `chendy/nitrofusion`

- Representative repo: https://huggingface.co/ChenDY/NitroFusion (3,270 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

### Model card: License section (verbatim)

```text
NitroSD-Realism is released under [cc-by-nc-4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/deed.en), following its base model *DMD2*.

NitroSD-Vibrant is released under [openrail++](https://huggingface.co/stabilityai/stable-diffusion-xl-base-1.0/blob/main/LICENSE.md).

<!-- ## Contact 

Feel free to contact us if you have any questions about the paper!

Dar-Yen Chen [@surrey.ac.uk](mailto:@surrey.ac.uk)
```

## Family `nexusflow/athene-v2`

- Representative repo: https://huggingface.co/Nexusflow/Athene-V2-Chat (3,269 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `keremberke/yolov5n-license-plate`

- Representative repo: https://huggingface.co/keremberke/yolov5n-license-plate (3,216 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `vsevolod/company-names-similarity-sentence-transformer`

- Representative repo: https://huggingface.co/Vsevolod/company-names-similarity-sentence-transformer (3,210 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `sand-ai/magi-2`

- Representative repo: https://huggingface.co/sand-ai/MAGI-2 (3,198 downloads)
- Other repos: sand-ai/MAGI-2-preview
- HF license tags in family: apache-2.0, other
- Current atlas tier (pre-audit): A, E
- Card license_link: LICENSE
- Gated: no

### `LICENSE` (verbatim, truncated)
Source: https://huggingface.co/sand-ai/MAGI-2/blob/main/LICENSE

```text
MAGI Model Community License Agreement v1.0

Release Date: December 29, 2026

This MAGI Model Community License Agreement (this “Agreement”) applies to the MAGI model materials made available to the public by SANDAI PTE. LIMITED and its affiliates (using the brand name Sand AI, referred to herein as “we,” “us” or “our”). Please pay particular attention to Sections III through V concerning restrictions on Commercial Use, distribution and model training. By clicking to accept this Agreement, or by downloading, copying, distributing, modifying or otherwise using any Materials under this Agreement, you agree to and are bound by all of its terms and conditions. If you accept this Agreement or use the Materials on behalf of a legal entity or other organization, you represent that you have the authority to accept this Agreement on its behalf. In such circumstances, “you” means that organization and its Affiliates.

I. Definitions

1. “Materials” means, collectively, the MAGI-2 base model weights, accompanying inference source code, documentation, technical reports and other content expressly designated as subject to this Agreement, in each case as made publicly available by us under this Agreement, including any part thereof and any updated versions that we expressly designate as subject to this Agreement.

2. “Derivative Models” means models created by modifying the Materials or by using the parameters, weights or source code of the Materials as a basis for continued training, fine-tuning, distillation, merging, pruning, quantization, format conversion or other similar processes, as well as components such as delta weights and low-rank adapters (LoRA) trained for MAGI-2 or any of the foregoing models. Such components shall be deemed Derivative Models under this Agreement even if made available separately from the base model. For the avoidance of doubt, models trained solely on Output do not constitute Derivative Models; training or improving any other artificial intelligence model in this manner is subject to the prohibition in Section V.2.

3. “Licensed Materials” means the Materials and Derivative Models collectively.

4. “Output” means any content or result generated or obtained through inference using the Licensed Materials, including text, images, audio, video and associated metadata. If Output is edited, combined, adapted or converted into another format, the content originally generated using the Licensed Materials shall remain Output.

5. “Affiliate” means any entity that directly or indirectly controls, is controlled by, or is under common direct or indirect control with a party.

6. “Commercial Use” means any use of the Licensed Materials or Output in the course of business activities or for the purpose of obtaining direct or indirect economic benefit, including, without limitation: (1) use in products or services sold, licensed, leased or otherwise provided by you or your Affiliates in the course of business, including related research and development, validation, bidding, fundraising, advertising and other commercial content production, promotion, customer trials, delivery and operation, or use to reduce operating costs; (2) monetization through fees, advertising, traffic referrals, commissions, tips, bundled sales, membership benefits or other means; (3) provision of Hosted Services to third parties, or provision of commercial deployment, operation or maintenance services to third parties; (4) testing, evaluation, demonstrations or promotion for any of the foregoing purposes; and (5) any use by a for-profit organization, including internal technology selection, research and development, training and evaluation, as well as use by others on behalf of, as commissioned by, or to meet the specific business needs of such an organization. All of the foregoing constitute Commercial Use regardless of whether fees are actually charged, revenue is received or a profit is realized. The following activities do not constitute Commercial Use, provided that they do not fall within any of the foregoing circumstances: personal learning, personal non-commercial creative activities, non-profit teaching, academic research, non-profit open-source research projects and internal evaluations that are independently conducted by non-profit organizations and that generate no revenue.

7. “Hosted Services” means any form of service that enables a third party to access all or part of the functionality of the Licensed Materials through a website, application, API, SDK, plug-in, workflow or other remote means, including the provision solely of generation capabilities or inference interfaces, and the incorporation of the Licensed Materials into products or services that you offer to others. Such services constitute Hosted Services regardless of whether fees are charged or model weights are delivered.

II. Grant of Rights

1. Subject to your continued compliance with this Agreement (including Annex 1, the Acceptable Use Policy), we grant you a limited, non-exclusive, revocable, non-transferable, non-sublicensable, worldwide and royalty-free license to download, run, use, reproduce, modify, publicly display, demonstrate and distribute the Licensed Materials and create Derivative Models, and to generate, display and share Output, in each case for non-commercial purposes. Commercial Use is subject to Section III, and distribution and model training are subject to Sections IV and V, respectively. The rights granted under this Section are contractual rights and are not contingent on the Materials qualifying for copyright protection in any jurisdiction.

2. This Agreement does not grant you any right to use “MAGI,” “Sand AI” or any of our other names, trademarks, trade names, logos, domain names or account names, except to the extent reasonably necessary to fulfill attribution or identification obligations under this Agreement or to accurately identify the source of the model. Any such use is limited to those purposes, does not constitute a trademark license, and shall not be construed as official approval, collaboration or endorsement. Any goodwill arising from your use of such identifiers shall accrue to us.

3. We reserve all rights not expressly granted to you under this Agreement. No license is granted by implication.

4. Any third-party open-source components included in the Materials are subject to their respective open-source licenses. This Agreement does not alter the rights or obligations under those licenses. The license granted under this Agreement with respect to the Materials applies only to model weights, code, documentation and other materials in which we hold rights.

III. Commercial Use

1. Before engaging in any Commercial Use of the Licensed Materials (including Derivative Models) or Output, you must enter into a separate written commercial license agreement with us and obtain express authorization. This restriction applies without any threshold based on revenue, number of users, number of calls or scale of use. You must not commission, permit or assist others to engage in unauthorized Commercial Use. To request a commercial license, please contact us at opensource@sand.ai. We may determine, at our sole discretion, whether to grant a commercial license, whether to charge license fees or royalties or require revenue sharing, and whether to require separate, express authorization for each activity, such as fine-tuning, distributing Licensed Materials, providing Hosted Services or sublicensing. An application, negotiations, unilateral payment or the absence of a response does not constitute authorization.

2. You may engage in Commercial Use only within the scope expressly specified in the commercial license agreement as to the authorized entities, products or services, purposes, term, territory and scale. Any use outside the scope of authorization shall be deemed unauthorized. You are responsible for determining the legality of downloading, using, modifying or distributing the Licensed Materials and using Output in the relevant countries or regions, and for complying with all applicable laws and regulations relating to your activities.

3. Upon expiration or termination of a commercial license, unless otherwise expressly agreed in writing in the commercial license agreement, you shall immediately cease all Commercial Use undertaken under that license, including ceasing to run the Licensed Materials in the relevant products or services and ceasing to provide the Licensed Materials or their functionality to third parties.

4. If you engage in Commercial Use under a commercial license, you shall maintain such records as are necessary to demonstrate the scope of authorization and the actual use. If we have reasonable grounds to suspect unauthorized Commercial Use, we may provide our reasons in writing and require you, within a reasonable period, to provide explanations and evidence directly relevant to verifying the matter.

5. Any unauthorized Commercial Use of the Licensed Materials or Output constitutes a material breach of this Agreement. We may terminate the license pursuant to Section VIII and seek damages in accordance with applicable law.

IV. Distribution and Redistribution

1. Subject to compliance with this Agreement, you may reproduce and distribute the Licensed Materials free of charge for non-commercial purposes through public repositories, mirrors or other means, including original weights, Derivative Models, delta weights, adapter components and code. When distributing the Licensed Materials, you shall: (1) retain a copy of this Agreement and the copyright notice (Copyright © 2026 SANDAI PTE. LIMITED. All rights reserved.) in the distributed copies; (2) prominently indicate any modified files in the files themselves or accompanying documentation; (3) state, in the name or description of each Derivative Model you distribute, that it is a modification based on the MAGI model; and (4) include a NOTICE file containing the following: “The MAGI model is released under the MAGI Model Community License Agreement. Copyright © 2026 SANDAI PTE. LIMITED. To the maximum extent permitted by law, the licensor shall not be liable for any claims, damages or other liability arising out of the use of this model, whether in contract, tort or otherwise.”

2. Before providing any Licensed Materials or related products or services (including Hosted Services) to a third party, you shall ensure that the recipient is subject, with respect to its use, to terms no less restrictive than those of this Agreement, including the use restrictions, Annex 1 (Acceptable Use Policy), the Commercial Use provisions in Section III and Section V.2, and shall expressly inform the recipient that such restrictions apply. You shall bear corresponding responsibility if the recipient breaches those terms. If you distribute the Licensed Materials free of charge through a public repository or mirror, you shall be deemed to have fulfilled the foregoing obligations under this paragraph if you include the relevant documents in accordance with Section IV.1 and prominently notify users of the foregoing restrictions on the download page or repository homepage, providing the full text of this Agreement or a link to it.

3. Except as expressly permitted under this Agreement, you shall not impose terms inconsistent with this Agreement on the Licensed Materials, Derivative Models or their distribution, relax the restrictions on Commercial Use or model training, restrict the rights of recipients under this Agreement, or circumvent this Agreement through product integration, SDK wrapping, terms of service, technical measures or other means. The terms you impose on recipients shall include disclaimers and limitations of liability no less protective than those in this Agreement. If you know or should know that a particular recipient is engaging in unauthorized Commercial Use, you shall not continue to provide Licensed Materials or technical support for such use.

4. Where end users use the Licensed Materials through hardware, software or services (rather than downloading the model directly) and do not obtain a copy of the Licensed Materials, the provider of the end product need not comply with the requirements to provide accompanying documents under Section IV.1, but shall remain subject to the other provisions of this Agreement, including Section III, Section V.2, Section VI and Annex 1. The delivery of a device with a copy of the Licensed Materials pre-installed shall still constitute distribution; merely sharing Output does not constitute distribution of the Licensed Materials.

V. Derivative Models and Output

1. Any additions independently created by you in the Derivative Models you create belong to you in accordance with applicable law. Our rights in the Materials are not affected by your modification or training activities. The use and distribution of Derivative Models remain subject to this Agreement, including Sections III and IV.

2. Unless you have obtained our prior, specific written authorization, you shall not use, or commission or assist others to use, the Licensed Materials, Derivative Models or their Output (including intermediate results, features, embeddings, logs and synthetic data) to improve or develop any other artificial intelligence model through training, fine-tuning, distillation, alignment, model extraction or any other means, nor shall you, for any such purpose, make bulk calls to the Licensed Materials or create or provide training datasets. The foregoing restrictions do not apply to the creation or improvement, for non-commercial purposes, of Derivative Models as defined in Section I.2 based on the weights or parameters of MAGI-2 or its Derivative Models.

3. Except as otherwise provided in this Agreement, we claim no ownership or other intellectual property rights in Output generated by you using the Licensed Materials. Ownership of rights in Output is determined by applicable law, and your use of Output remains subject to this Agreement, including Section III and Section V.2. We make no representations or warranties as to whether Output is eligible for legal protection, the ownership of rights in Output, or whether Output infringes third-party rights. You shall not represent that any Output was created, approved or endorsed by us, and shall bear independent responsibility for the legality and compliance of the generation, use and distribution of Output.

4. Any Commercial Use of the Licensed Materials or Derivative Models remains subject to Section III, and you shall comply with the requirements of Sections III.2 and VI.2.

VI. Use Restrictions

1. You shall not use any Licensed Materials or Output in violation of Annex 1 (Acceptable Use Policy), and when providing Hosted Services, you shall take reasonable measures to ensure that your users likewise comply with that Policy.

2. Any person or entity that deploys the Licensed Materials in a product or service shall independently bear full responsibility for the legality and compliance of that deployment. We have no control over your deployment or any downstream deployment. Before offering and throughout the operation of the relevant services, you shall implement and maintain technical and organizational measures commensurate with the associated risks to prevent the generation or dissemination of content that violates this Agreement or infringes third-party rights. If you provide content generation services to others, you shall comply with applicable legal requirements for labeling generated content, provide a complaint channel and promptly address non-compliant content.

3. You are responsible for ensuring that your use of the Licensed Materials complies with the laws and regulations of applicable jurisdictions, including export control, import and export administration, and economic sanctions laws and regulations. You shall not provide, export or transfer the Licensed Materials to any sanctioned country, region, entity or individual, or use them for any restricted end use.

4. You shall not misrepresent your relationship with us in any way, including by claiming that Licensed Materials modified by you are official versions, the product of official collaboration or certified by us.

5. If you initiate litigation or any other legal proceeding against us or our Affiliates alleging that the Materials we release themselves infringe your intellectual property rights, all licenses granted to you under this Agreement shall terminate as of the date on which such litigation or proceeding is initiated.

6. Any breach of this Section shall result in the immediate termination of the license under this Agreement without further notice.

VII. Disclaimer of Warranties and Limitation of Liability

1. The Licensed Materials are provided on an “AS IS” basis without warranties of any kind, express or implied, including, without limitation, warranties of merchantability, fitness for a particular purpose, freedom from viruses and non-infringement. You are responsible for assessing whether the Licensed Materials and Output are suitable for your purposes and assume the risks associated with their use. We are under no obligation to provide support, updates or training for the Licensed Materials or to develop subsequent versions.

2. To the maximum extent permitted by law, neither we nor our Affiliates shall be liable for any damages arising out of or in connection with this Agreement or the Licensed Materials, whether based on breach of contract, tort, negligence, product liability or any other legal basis, including direct, indirect, incidental, special, consequential or punitive damages, or loss of profits, revenue, data or goodwill, even if we have been advised of the possibility of such damages.

3. You shall bear sole responsibility for and handle any third-party claims, complaints, administrative penalties or other losses arising out of your use of the Licensed Materials or Output. You shall compensate us for any losses we incur as a result. If you breach this Agreement, we may require you to cease the breach and compensate us for losses and reasonable enforcement costs, and may seek injunctive relief in accordance with applicable law. Payment of damages does not constitute ratification of any prior Commercial Use or reinstate any terminated license.

VIII. Term and Termination

1. This Agreement takes effect when you click to accept it or first download, copy, distribute, modify or otherwise use any Materials under this Agreement.

2. If you breach this Agreement, we may immediately terminate the license granted under this Agreement without prior notice. Upon receiving notice, you shall immediately cease using the Licensed Materials and Derivative Models, discontinue related services that rely on the Licensed Materials, destroy all copies in your possession and notify all downstream recipients or publish a notice through the original distribution channels.

3. Upon termination of this Agreement, you shall not continue to use the Licensed Materials or Derivative Models. Downstream use of Derivative Models that have already been distributed remains subject to this Agreement. If a downstream recipient violates the prohibitions on Commercial Use or model training under this Agreement, the authorization granted to that recipient under this Agreement shall automatically terminate.

4. The provisions of this Agreement concerning definitions, together with Section III, the provisions of Section V concerning ownership of rights and use restrictions, and Sections VI, VII, VIII and IX shall survive termination of this Agreement or of the license granted hereunder.

IX. Miscellaneous

1. This Agreement applies to this release. We may issue updated versions of this Agreement applicable to Materials released subsequently, without affecting your rights under this Agreement in respect of versions you have already lawfully obtained.

2. This Agreement is governed by the laws of Singapore, without regard to its conflict-of-laws rules. The United Nations Convention on Contracts for the International Sale of Goods does not apply to this Agreement. Any dispute arising out of or in connection with this Agreement shall be resolved by the parties through amicable negotiations. If the negotiations fail, the dispute shall be submitted to the exclusive jurisdiction of the courts of the Republic of Singapore, and both parties consent to the jurisdiction of those courts.

3. This Agreement constitutes the entire agreement between the parties with respect to its subject matter. If any separate written license agreement entered into by the parties conflicts with this Agreement, the separate written license agreement shall prevail with respect to matters expressly addressed therein. If any provision of this Agreement is held invalid or unenforceable, the validity and enforceability of the remaining provisions shall not be affected. A party’s failure or delay in exercising any right shall not constitute a waiver of that right. To the extent that applicable law prohibits the exclusion or restriction of any use by contract, such use shall not be subject to the restrictions of this Agreement and shall not constitute a breach or result in termination of the license.

4. We may send notices through announcements in the model repository, announcements on our official website or emails to the email address you have provided. Announcements shall be deemed delivered on the date of publication, and emails on the date they are successfully sent. You may contact us at opensource@sand.ai.

Annex 1: Acceptable Use Policy (AUP)

We may update this Policy in response to changes in laws and regulations, regulatory requirements or risks, and notify you of such updates through announcements in the model repository or on our official website. The updated Policy shall apply to subsequent use of the Licensed Materials and Derivative Models from the date of the announcement. However, any changes that materially increase your existing obligations or restrict your existing rights shall take effect with respect to you only upon your separate consent, unless otherwise required by mandatory provisions of law.

You shall not, and shall not permit any third party to, use the Licensed Materials or Output in connection with any of the following:

1. Engaging in, promoting or facilitating violence, terrorism, or child exploitation or abuse;

2. Engaging in or facilitating human trafficking, sexual violence, harassment, bullying, intimidation or stalking;

3. Generating or disseminating pornographic content, including any sexualized content involving minors, as well as non-consensual intimate imagery;

4. Generating or disseminating content depicting identifiable real persons (including their likenesses, voices, appearances or movements) without their express consent, or creating deepfakes for false commercial endorsements, deception, fraud, defamation or retaliation;

5. Any scenario that endangers national security, public safety, public order or ethical standards, including circumventing or undermining systems for guiding public opinion or managing content;

6. Making discriminatory, derogatory or harmful depictions, judgments or profiles of particular individuals or groups;

7. Providing medical, legal, financial, psychological or other professional advice in a manner that constitutes unlicensed practice or without disclosing to users the involvement of artificial intelligence;

8. Interfering with elections, voting or public policy discussions, generating false news content, or committing fraud by impersonating others or fabricating their voices or likenesses;

9. Unlawfully collecting, processing or disclosing personal information, including sensitive personal information and biometric information, or scraping or aggregating personal information on a large scale;

10. Infringing, misappropriating or otherwise violating any third party’s intellectual property rights, personality rights, privacy rights or other lawful rights or interests;

11. Generating or disseminating malicious code, or attempting, without authorization, to circumvent, compromise or probe the security safeguards of the Licensed Materials or any system. Non-commercial security evaluation solely of local models in an isolated environment that you own or are authorized to use does not in itself breach this paragraph;

12. Conducting mass surveillance, social scoring or automated discriminatory decision-making, or using the Licensed Materials or Output to control the operation of critical information infrastructure;

13. Military purposes or military end uses;

14. Any scenario that may harm minors’ physical or mental health or infringe their other rights or interests, including generating content unsuitable for minors;

15. Using the Licensed Materials or Output in a manner that violates applicable laws or regu
```

### `NOTICE` (verbatim)
Source: https://huggingface.co/sand-ai/MAGI-2/blob/main/NOTICE

```text
The MAGI model is released under the MAGI Model Community License Agreement. Copyright © 2026 SANDAI PTE. LIMITED. To the maximum extent permitted by law, the licensor shall not be liable for any claims, damages or other liability arising out of the use of this model, whether in contract, tort or otherwise.


This project is built on and with the aid of the following open source projects. Credits are given to these projects.

In case you believe there have been errors in the attribution below, you may submit the concerns to us at opensource@sand.ai for review and correction.


Open Source Software Licensed under the Apache License Version 2.0:
--------------------------------------------------------------------
1. Qwen3.5-27B
Copyright 2026 Alibaba Cloud

2. Wan2.2 VAE
Copyright 2024-2025 The Alibaba Wan Team Authors. All rights reserved.

3. εar-VAE
Copyright (c) εar-VAE original author and authors


Terms of the Apache License Version 2.0:
--------------------------------------------------------------------
Apache License

Version 2.0, January 2004

http://www.apache.org/licenses/

TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION
1. Definitions.

"License" shall mean the terms and conditions for use, reproduction, and distribution as defined by Sections 1 through 9 of this document.

"Licensor" shall mean the copyright owner or entity authorized by the copyright owner that is granting the License.

"Legal Entity" shall mean the union of the acting entity and all other entities that control, are controlled by, or are under common control with that entity. For the purposes of this definition, "control" means (i) the power, direct or indirect, to cause the direction or management of such entity, whether by contract or otherwise, or (ii) ownership of fifty percent (50%) or more of the outstanding shares, or (iii) beneficial ownership of such entity.

"You" (or "Your") shall mean an individual or Legal Entity exercising permissions granted by this License.

"Source" form shall mean the preferred form for making modifications, including but not limited to software source code, documentation source, and configuration files.

"Object" form shall mean any form resulting from mechanical transformation or translation of a Source form, including but not limited to compiled object code, generated documentation, and conversions to other media types.

"Work" shall mean the work of authorship, whether in Source or Object form, made available under the License, as indicated by a copyright notice that is included in or attached to the work (an example is provided in the Appendix below).

"Derivative Works" shall mean any work, whether in Source or Object form, that is based on (or derived from) the Work and for which the editorial revisions, annotations, elaborations, or other modifications represent, as a whole, an original work of authorship. For the purposes of this License, Derivative Works shall not include works that remain separable from, or merely link (or bind by name) to the interfaces of, the Work and Derivative Works thereof.

"Contribution" shall mean any work of authorship, including the original version of the Work and any modifications or additions to that Work or Derivative Works thereof, that is intentionally submitted to Licensor for inclusion in the Work by the copyright owner or by an individual or Legal Entity authorized to submit on behalf of the copyright owner. For the purposes of this definition, "submitted" means any form of electronic, verbal, or written communication sent to the Licensor or its representatives, including but not limited to communication on electronic mailing lists, source code control systems, and issue tracking systems that are managed by, or on behalf of, the Licensor for the purpose of discussing and improving the Work, but excluding communication that is conspicuously marked or otherwise designated in writing by the copyright owner as "Not a Contribution."

"Contributor" shall mean Licensor and any individual or Legal Entity on behalf of whom a Contribution has been received by Licensor and subsequently incorporated within the Work.

2. Grant of Copyright License. Subject to the terms and conditions of this License, each Contributor hereby grants to You a perpetual, worldwide, non-exclusive, no-charge, royalty-free, irrevocable copyright license to reproduce, prepare Derivative Works of, publicly display, publicly perform, sublicense, and distribute the Work and such Derivative Works in Source or Object form.

3. Grant of Patent License. Subject to the terms and conditions of this License, each Contributor hereby grants to You a perpetual, worldwide, non-exclusive, no-charge, royalty-free, irrevocable (except as stated in this section) patent license to make, have made, use, offer to sell, sell, import, and otherwise transfer the Work, where such license applies only to those patent claims licensable by such Contributor that are necessarily infringed by their Contribution(s) alone or by combination of their Contribution(s) with the Work to which such Contribution(s) was submitted. If You institute patent litigation against any entity (including a cross-claim or counterclaim in a lawsuit) alleging that the Work or a Contribution incorporated within the Work constitutes direct or contributory patent infringement, then any patent licenses granted to You under this License for that Work shall terminate as of the date such litigation is filed.

4. Redistribution. You may reproduce and distribute copies of the Work or Derivative Works thereof in any medium, with or without modifications, and in Source or Object form, provided that You meet the following conditions:

(a) You must give any other recipients of the Work or Derivative Works a copy of this License; and

(b) You must cause any modified files to carry prominent notices stating that You changed the files; and

(c) You must retain, in the Source form of any Derivative Works that You distribute, all copyright, patent, trademark, and attribution notices from the Source form of the Work, excluding those notices that do not pertain to any part of the Derivative Works; and

(d) If the Work includes a "NOTICE" text file as part of its distribution, then any Derivative Works that You distribute must include a readable copy of the attribution notices contained within such NOTICE file, excluding those notices that do not pertain to any part of the Derivative Works, in at least one of the following places: within a NOTICE text file distributed as part of the Derivative Works; within the Source form or documentation, if provided along with the Derivative Works; or, within a display generated by the Derivative Works, if and wherever such third-party notices normally appear. The contents of the NOTICE file are for informational purposes only and do not modify the License. You may add Your own attribution notices within Derivative Works that You distribute, alongside or as an addendum to the NOTICE text from the Work, provided that such additional attribution notices cannot be construed as modifying the License.

You may add Your own copyright statement to Your modifications and may provide additional or different license terms and conditions for use, reproduction, or distribution of Your modifications, or for any such Derivative Works as a whole, provided Your use, reproduction, and distribution of the Work otherwise complies with the conditions stated in this License.

5. Submission of Contributions. Unless You explicitly state otherwise, any Contribution intentionally submitted for inclusion in the Work by You to the Licensor shall be under the terms and conditions of this License, without any additional terms and conditions. Notwithstanding the above, nothing herein shall supersede or modify the terms of any separate license agreement you may have executed with Licensor regarding such Contributions.

6. Trademarks. This License does not grant permission to use the trade names, trademarks, service marks, or product names of the Licensor, except as required for reasonable and customary use in describing the origin of the Work and reproducing the content of the NOTICE file.

7. Disclaimer of Warranty. Unless required by applicable law or agreed to in writing, Licensor provides the Work (and each Contributor provides its Contributions) on an "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied, including, without limitation, any warranties or conditions of TITLE, NON-INFRINGEMENT, MERCHANTABILITY, or FITNESS FOR A PARTICULAR PURPOSE. You are solely responsible for determining the appropriateness of using or redistributing the Work and assume any risks associated with Your exercise of permissions under this License.

8. Limitation of Liability. In no event and under no legal theory, whether in tort (including negligence), contract, or otherwise, unless required by applicable law (such as deliberate and grossly negligent acts) or agreed to in writing, shall any Contributor be liable to You for damages, including any direct, indirect, special, incidental, or consequential damages of any character arising as a result of this License or out of the use or inability to use the Work (including but not limited to damages for loss of goodwill, work stoppage, computer failure or malfunction, or any and all other commercial damages or losses), even if such Contributor has been advised of the possibility of such damages.

9. Accepting Warranty or Additional Liability. While redistributing the Work or Derivative Works thereof, You may choose to offer, and charge a fee for, acceptance of support, warranty, indemnity, or other liability obligations and/or rights consistent with this License. However, in accepting such obligations, You may act only on Your own behalf and on Your sole responsibility, not on behalf of any other Contributor, and only if You agree to indemnify, defend, and hold each Contributor harmless for any liability incurred by, or claims asserted against, such Contributor by reason of your accepting any such warranty or additional liability.

END OF TERMS AND CONDITIONS

```

### Model card: License section (verbatim)

```text
The MAGI-2 weights are released under the [MAGI Model Community License Agreement v1.0](LICENSE).
Read it in full before you use them; in short:

- **Non-commercial use is free:** personal learning and creative work, non-profit teaching, academic research and
  non-profit open-source projects may download, run, modify and share MAGI-2 and what it generates.
- **Commercial use needs a separate written license,** whatever the scale. That includes any use by a for-profit
  organization, internal evaluation included, and offering MAGI-2 to others as a hosted service. Write to
  [opensource@sand.ai](mailto:opensource@sand.ai).
- **No training of other models:** MAGI-2 and its outputs may not be used to train, fine-tune or distill other models
  without our written permission. Fine-tunes, LoRAs, quantizations and other derivatives of MAGI-2 itself are allowed
  for non-commercial purposes.
- **Redistribution** must keep [LICENSE](LICENSE) and [NOTICE](NOTICE), mark modified files, and name a derivative
  model as based on MAGI. Recipients must be bound by the same restrictions.
- **Acceptable use:** every use is subject to the Acceptable Use Policy in Annex 1 of the license.

The text encoder, Wan2.2 VAE and εar-VAE weights are not part of this repository and are under their authors' licenses.
```

## Family `deepmount00/llama-3.1`

- Representative repo: https://huggingface.co/DeepMount00/Llama-3.1-8b-ITA (3,135 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

