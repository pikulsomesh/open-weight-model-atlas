# License batch 42 (2026-12-07)

> For each model family below, classify into tiers A-E per 03_license_tiers.md (strict policy: debatable cases take the more conservative tier with a treatment_note). For each, output YAML: family, license_name, tier, conditions (list: mau_cap, attribution, naming_restriction, aup, maas_restriction, region_exclusion, output_use_restriction, copyleft_scope, non_commercial), the verbatim clause (<= 2 sentences) driving each condition, effective use-case verdicts (internal_tool, saas, on_device, finetune_redistribute, api_resale: allowed / conditional / prohibited / unclear), treatment_note, and confidence. Mark anything ambiguous E.

## Family `comfy-org/hunyuan-image-2.1`

- Representative repo: https://huggingface.co/Comfy-Org/Hunyuan-Image-2.1 (28,815 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: https://github.com/Tencent-Hunyuan/HunyuanImage-2.1/blob/master/LICENSE
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `llamaindex/ocria-nano-1`

- Representative repo: https://huggingface.co/llamaindex/OCRia-nano-1 (28,146 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: LICENSE
- Gated: no

### `LICENSE` (verbatim)
Source: https://huggingface.co/llamaindex/OCRia-nano-1/blob/main/LICENSE

```text
                    OCRia-nano-1 MODEL LICENSE

Licensor: LlamaIndex, Inc.
Based on the AI Pubs Open RAIL-M License, Version 0.1, March 2, 2023 (http://licenses.ai/), as modified below.

LICENSING INQUIRIES: Anyone interested in licensing the Model or the Licensed Code, including for uses that Attachment A restricts, may contact LlamaIndex at https://www.llamaindex.ai/contact. This notice does not change the terms below.

PLEASE READ THESE TERMS CAREFULLY BEFORE USING THE MODEL, THE LICENSED CODE OR A DERIVATIVE WORK OF EITHER MADE AVAILABLE IN CONNECTION WITH THESE TERMS.  BY DOWNLOADING, REPRODUCING, DISTRIBUTING OR USING THE MODEL, THE LICENSED CODE OR A DERIVATIVE WORK OF EITHER IN ANY MANNER, YOU (“YOU”) AGREE TO BE BOUND BY THESE TERMS (THE “AGREEMENT”) TO THE EXCLUSION OF ALL OTHER TERMS. YOU REPRESENT AND WARRANT THAT YOU HAVE THE AUTHORITY TO ENTER INTO THIS AGREEMENT; IF YOU ARE ENTERING INTO THIS AGREEMENT ON BEHALF OF AN ORGANIZATION OR ENTITY, REFERENCES TO AND “YOU” IN THIS AGREEMENT, REFER TO THAT ORGANIZATION OR ENTITY. IF YOU DO NOT AGREE TO ALL OF THE FOLLOWING, YOU MAY NOT DOWNLOAD, REPRODUCE, DISTRIBUTE OR USE THE MODEL, THE LICENSED CODE OR A DERIVATIVE WORK OF EITHER IN ANY MANNER.
 Section  I:  PREAMBLE
This OpenRAIL-M License, as modified, is generally applicable to any machine-learning Model.
The “Open” nomenclature indicates that the licensed Model is be freely accessible to downstream and other users.  The “RAIL” nomenclature indicates that there are use restrictions prohibiting the use of the Model. These restrictions are intended to avoid potential misuse. This License specifies that the  use restrictions in the original License must apply to such derivatives. As modified, this License also covers the Licensed Code that Licensor distributes with the Model, on the same terms as the Model (see paragraph 1A).
NOW THEREFORE, You and Licensor agree as follows:
1. Definitions
(a) “Complementary Material” means the applicable source code and scripts used to define, run, load, benchmark or evaluate the Model, and used to prepare data for training or evaluation, if any. This includes any accompanying documentation, tutorials, examples, and any related information, if any. Complementary Material is not licensed under this License, except for the Licensed Code, which is.
(b) "Contribution" means any work, including the original version of the Model and any modifications or additions to that Model or Derivatives of the Model thereof, that is intentionally submitted to Licensor for inclusion in the Model by the rights owner or by an individual or legal entity authorized to submit on behalf of the rights owner. For the purposes of this definition, “submitted” means any form of electronic, verbal, or written communication sent to the Licensor or its representatives, including but not limited to communication on electronic mailing lists, source code control systems, and issue tracking systems that are managed by, or on behalf of, the Licensor for the purpose of discussing and improving the Model, but excluding communication that is conspicuously marked or otherwise designated in writing by the rights owner as "Not a Contribution."
(c) "Contributor"  means Licensor and any individual or legal entity on behalf of whom a Contribution has been received by Licensor and subsequently incorporated within the Model.
(d) “Data” means a collection of information and/or content extracted from the dataset used with the Model, including to train, pretrain, or otherwise evaluate the Model. The Data is not licensed under this License.
(e) “Derivatives of the Model” means all modifications to the Model, works based on the Model, or any other model which is created or initialized by transfer of patterns of the weights, parameters, activations or output of the Model, to the other model, in order to cause the other model to perform similarly to the Model, including - but not limited to - distillation methods entailing the use of intermediate data representations or methods based on the generation of synthetic data by the Model for training the other model.
(f) “Distribution” means any transmission, reproduction, publication, distribution, or other sharing of the Licensed Materials to a third party, including providing the Model or the Licensed Code as a hosted service made available by electronic or other remote means, including but not limited to API-based or web access.
(g) “Harm” includes but is not limited to physical, mental, psychological, financial and reputational damage, pain, or loss
(h) "License" means the terms and conditions for use, reproduction, and Distribution as defined in this document.
(i) “Licensor” means LlamaIndex, Inc., the rights owner of the Model, together with any entity authorized by it to distribute the Model.
(j) “Model” means any accompanying machine-learning based assemblies (including checkpoints), consisting of learnt weights, parameters (including optimizer states), corresponding to the model architecture as embodied in the Complementary Material, that have been trained or tuned, in whole or in part on the Data, using the Complementary Material.
(k) “Output” means the results of operating a Model or the Licensed Code as embodied in informational content resulting therefrom, including transcriptions and layout boxes.
(l) “Third Parties” means individuals or legal entities that are not under common control with Licensor or You.
(m) "You" (or "Your")  means an individual or legal entity exercising permissions granted by this License and/or making use of the Model for whichever purpose and in any field of use, including usage of the Model in an end-use application, including but not limited to a chatbot, translator, or image generator.
(n) “Research Purposes” means (i) non-commercial research, teaching and study, including at academic and non-profit institutions; (ii) evaluating or benchmarking the Model, by any person or organization, including publishing the results; and (iii) internal research and development that does not use the Model, its Derivatives or its Output in a product, service or production workflow offered to or used for third parties or for Your business operations.
(o) “Competing Service” means any product or service, including any API, hosted service or software, that offers document parsing, optical character recognition, or extraction of text, tables, charts or fields from documents, and that competes with any product or service offered by Licensor or its affiliates, including LlamaParse and LlamaCloud.
(p) “Licensed Code” means the configuration and data files (including character sets and model metadata), and any source code, that Licensor distributes together with the Model under this License in the repository in which Licensor publishes the Model, and any other file Licensor marks as licensed under this License. LiteParse, the software Licensor publishes to run the Model, is licensed separately under the Apache License, Version 2.0, and is not Licensed Code.
(q) “Derivatives of the Licensed Code” means any modification of the Licensed Code, any work based on or derived from the Licensed Code, including a translation or port of it to another programming language or framework, and any software that incorporates the Licensed Code in whole or in part.
(r) “Licensed Materials” means the Model, Derivatives of the Model, the Licensed Code and Derivatives of the Licensed Code.
1A. Licensed Code. Every grant, condition, use-based restriction and other provision of this License that applies to the Model applies equally to the Licensed Code, and every provision that applies to Derivatives of the Model applies equally to Derivatives of the Licensed Code. In particular, the Licensed Code may be used, reproduced, modified and Distributed only as this License permits for the Model, and the use-based restrictions of Attachment A, including its revenue and funding thresholds and the Competing Service restriction, apply to the Licensed Code and to its Output. The Licensed Code is not open-source software.
                                              Section II:   INTELLECTUAL PROPERTY RIGHTS
Both copyright and patent grants may apply to the Model and Derivatives of the Model. The Model and Derivatives of the Model are subject to additional terms as described in Section III, which shall govern the use of the Model and Derivatives of the Model even in the event Section II is held unenforceable.
2. Grant of Copyright License. Subject to the terms and conditions of this License, each Contributor hereby grants to You a perpetual, worldwide, non-exclusive, no-charge, royalty-free, irrevocable copyright license to reproduce, prepare, publicly display, publicly perform, sublicense, and distribute the Model and Derivatives of the Model.
3. Grant of Patent License. Subject to the terms and conditions of this License and where and as applicable, each Contributor hereby grants to You a perpetual, worldwide, non-exclusive, no-charge, royalty-free, irrevocable (except as stated in this paragraph) patent license to make, have made, use, offer to sell, sell, import, and otherwise transfer the Model and/or Derivatives of the Model where such license applies only to those patent claims licensable by such Contributor that are necessarily infringed by their Contribution(s) alone or by combination of their Contribution(s) with the Model or Derivatives of the Model to which such Contribution(s) was submitted. If You institute patent litigation against any entity (including a cross-claim or counterclaim in a lawsuit) alleging that the Model or Derivative of the Model and/or a Contribution incorporated within the Model or Derivative of the Model constitutes direct or contributory patent infringement, then any patent licenses granted to You under this License for the Model and/or Derivative of the Model shall terminate as of the date such litigation is asserted or filed.
Section III: CONDITIONS OF USAGE, DISTRIBUTION AND REDISTRIBUTION
4. Distribution and Redistribution. You may host the Model or Derivatives of the Model for remote access by Third Parties, including but not limited to  software-as-a-service, reproduce,  or Distribute copies of the Model or Derivatives of the Model thereof in any medium, with or without modifications, provided that You meet the conditions in this Section III:
(a) Use-based restrictions in paragraph 5 MUST be included as an enforceable provision by You in any type of legal agreement (for example, a license) governing the use and/or distribution of the Model or Derivatives of the Model, and You shall give notice to subsequent users You Distribute to, that the Model and Derivatives of the Model are subject to paragraph 5;
(b) You must give any Third Party recipients of the Model or Derivatives of the Model a copy of this License;
(c) You must cause any modified files to carry prominent notices stating that You changed the files; and
(d) You must retain all copyright, patent, trademark, and attribution notices excluding those notices that do not pertain to any part of the Model or  Derivatives of the Model.
You may add Your own copyright statement to Your modifications and may provide additional or different license terms and conditions, consistent with paragraph 4.a., for use, reproduction, or Distribution of Your modifications, or for any such Derivatives of the Model as a whole, provided Your use, reproduction, and Distribution of the Model otherwise complies with the conditions stated in this License.
5. Use-based restrictions. The restrictions set forth in Attachment A are considered Use-based restrictions. Accordingly, You cannot use the Model or the Derivatives of the Model in violation of such restrictions. You may use the Model subject to this License, including only for lawful purposes and in accordance with the License. Use may include creating any content with, fine-tuning, updating, running, training, evaluating and/or re-parametrizing the Model. You shall require all of Your users who use the Model or a Derivative of the Model to comply with the terms of this paragraph 5.
6.  The Output You Generate. Except as set forth herein, Licensor claims no rights in the Output You generate using the Model. You are solely responsible for the Output you generate and its subsequent uses. No use of the Output can contravene any provision as stated in the License.
7.  Attribution.  In connection with any use or Distribution of any Model or Derivatives of the Model, You agree to give appropriate credit and attribution to Licensor, provide a link to the original Model or Derivatives of the Model, provide a copy of this License, and identify any changes You have made to the Model or Derivatives of the Model (collectively, the “Attribution”).  The Attribution must not suggest endorsement by any Licensor.
8.  Share-a-Like.  As a condition to the license and authorizations herein, You agree to apply this License (to the exclusion of all others) to any and all copies of the Model, Derivatives of the Model, and any changes or improvements to the Model or Derivatives of the Model. This paragraph does not apply to Output, except that Output may not be used to create a Derivative of the Model (for example, by distillation) other than for Research Purposes.
Section IV: OTHER PROVISIONS
9. Updates and Runtime Restrictions. To the maximum extent permitted by law, Licensor reserves the right to restrict (remotely or otherwise) usage of the Model in violation of this License, update the Model through electronic means, or cause modification to the Output resulting from updates to the Model based.
10. Trademarks and related. Nothing in this License permits You to make use of Licensors’ trademarks, trade names, logos or to otherwise suggest endorsement or misrepresent the relationship between the parties; and any rights not expressly granted herein are reserved by the Licensors.
11. Disclaimer of Warranty. Unless required by applicable law or agreed to in writing, Licensor provides the Model (and each Contributor provides its Contributions) on an "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied, including, without limitation, any warranties or conditions of TITLE, NON-INFRINGEMENT, MERCHANTABILITY, or FITNESS FOR A PARTICULAR PURPOSE. You are solely responsible for determining the appropriateness of using or redistributing the Model and Derivatives of the Model, and assume any risks associated with Your exercise of permissions under this License.
12. Limitation of Liability. In no event and under no legal theory, whether in tort (including negligence), contract, or otherwise, unless required by applicable law (such as deliberate and grossly negligent acts) or agreed to in writing, shall any Contributor be liable to You for damages, including any direct, indirect, special, incidental, or consequential damages of any character arising as a result of this License or out of the use or inability to use the Model (including but not limited to damages for loss of goodwill, work stoppage, computer failure or malfunction, or any and all other commercial damages or losses), even if such Contributor has been advised of the possibility of such damages.
13. Accepting Warranty or Additional Liability. While Distributing the Model or Derivatives of the Model, You may choose to charge a fee in exchange for support, warranty, indemnity, or other obligations and/or rights consistent with this License. However, in accepting such obligations, You may act only on Your own behalf and on Your sole responsibility, not on behalf of any other Contributor or Licensor, and only if You agree to indemnify, defend, and hold each Contributor and the Licensor harmless for any liability incurred by, or claims asserted against, such Contributor or Licensor by reason of your accepting any such warranty or additional liability.
14. If any provision of this License is held to be invalid, illegal or unenforceable, the remaining provisions shall be unaffected thereby and remain valid as if such provision had not been set forth herein.
END OF TERMS AND CONDITIONS

 Attachment A
USE RESTRICTIONS
As conditions to the Licenses set forth in this Agreement, You agree not to use, reproduce, modify, create or Distribute the Licensed Materials or Output (collectively, “Use”)  in any of the following ways:
1. Legal:
(a) In any way that violates any applicable national, federal, state, local or international law or regulation; or
(b) to directly or indirectly infringe or misappropriate any third party intellectual property rights (including those of Licensor or any Contributor)
2. Commercial:
(a) for any purpose if You (your employer, or the entity you are affiliated with) generated more than two million US Dollars ($2,000,000) in gross revenue in the prior year, except where Your Use is limited to personal use or Research Purposes;
(b) for any purpose if You (your employer, or the entity you are affiliated with) has raised more than two million US dollars ($2,000,000) in total equity or debt funding from any source, except where Your Use is limited to personal use or Research Purposes; or
(c) to provide, or as part of, a Competing Service, whatever Your revenue or funding, except for Research Purposes.
Anyone interested in licensing the Model or the Licensed Code, including commercial and broader use licenses for the uses restricted above, may contact LlamaIndex at: https://www.llamaindex.ai/contact

Attachment B
THIRD-PARTY NOTICE
The Model was trained by Licensor and does not include third-party model weights. Part of its training labels were produced by OCRia-1, a model of Licensor; training also used public datasets under their own licenses, as listed in the Model's technical report. The Data is not licensed under this License.
The Model is run by LiteParse (https://github.com/run-llama/liteparse), licensed under the Apache License, Version 2.0, and by ONNX Runtime (https://github.com/microsoft/onnxruntime), licensed under the MIT License, or tract (https://github.com/sonos/tract), licensed under the Apache License, Version 2.0 or the MIT License. None of these are included in the Model, and each is governed by its own license.

```

### Model card: License section (verbatim)

```text
The weights are released under the [OCRia-nano-1 Model License](LICENSE), based on the AI Pubs Open RAIL-M license:

- **Free for research:** academic and non-profit research, teaching, evaluation and benchmarking by anyone (including
  publishing the results), and internal R&D that does not reach a product or production workflow.
- **Free for personal use, and for commercial use** by organizations under $2M in annual revenue and under $2M in
  total funding.
- **Commercial license needed** above those thresholds, and for any use in a document parsing, OCR or extraction
  product or service that competes with LlamaParse or LlamaCloud, whatever your size.

**Licensing:** anyone interested in licensing OCRia-nano-1 may contact LlamaIndex at
[https://www.llamaindex.ai/contact](https://www.llamaindex.ai/contact).

You own your outputs. [LiteParse](https://github.com/run-llama/liteparse), which runs the models, is open source under
the Apache License 2.0 and is not covered by this license; ONNX Runtime (MIT), which LiteParse downloads to run them,
keeps its own license. See Attachment B of the license.
```

## Family `deepseek-ai/deepseek-vl2-tiny`

- Representative repo: https://huggingface.co/deepseek-ai/deepseek-vl2-tiny (27,938 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: https://github.com/deepseek-ai/DeepSeek-LLM/blob/HEAD/LICENSE-MODEL
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `bm-k/kosimcse-roberta-multitask`

- Representative repo: https://huggingface.co/BM-K/KoSimCSE-roberta-multitask (27,820 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `theimposterimposters/lustify-v2.0`

- Representative repo: https://huggingface.co/TheImposterImposters/LUSTIFY-v2.0 (27,812 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `darknight9121/flux.2-klein`

- Representative repo: https://huggingface.co/darknight9121/FLUX.2-klein-base-9B-bucket-uncensored (27,571 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

### `LICENSE.md` (verbatim)
Source: https://huggingface.co/darknight9121/FLUX.2-klein-base-9B-bucket-uncensored/blob/main/LICENSE.md

```text
FLUX Non-Commercial License v2.1

Black Forest Labs Inc. (“we” or “our” or “Company”) is pleased to make the weights, parameters, and inference code for the FLUX Model (as defined below) freely available for your non-commercial and non-production use as set forth in this FLUX Non-Commercial License (“License”).  “FLUX Model” includes, individually and collectively, the models denoted as FLUX.x [dev], where “.x” denotes the FLUX Model version number, and models made available under the License, as indicated by a license notice that is included in or attached to the work, and their elements which includes algorithms, software, checkpoints, parameters, source code (inference code, evaluation code, and if applicable, fine-tuning code) and any other materials associated with the FLUX AI models made available by Company under this License, including if any, the technical documentation, manuals, and instructions for the use and operation thereof. Note that we may also make available certain elements of what is included in the definition of “FLUX Model” under a separate license, such as the inference code, and nothing in this License will be deemed to restrict or limit any other licenses granted by us in such elements.

By downloading, accessing, using, Distributing (as defined below), or creating a Derivative (as defined below) of the FLUX Model, you agree to the terms of this License. If you do not agree to this License, then you do not have any rights to access, use, Distribute or create a Derivative of the FLUX Model and you must immediately cease using the FLUX Model. If you are agreeing to be bound by the terms of this License on behalf of your employer or other entity, you represent and warrant to us that you have full legal authority to bind your employer or such entity to this License. If you do not have the requisite authority, you may not accept the License or access the FLUX Model on behalf of your employer or other entity.

 1. Definitions.
 - a. “Derivative”  means any (i) modified version of the FLUX Model (including but not limited to any customized or fine-tuned version thereof), (ii) work based on the FLUX Model, or (iii) any other derivative work thereof. For the avoidance of doubt, Outputs are not considered Derivatives under this License.
 - b. “Distribution” or “Distribute” or “Distributing” means providing or making available, by any means, a copy of the FLUX Model and/or the Derivatives as the case may be.
 - c. “Non-Commercial Purpose” means any of the following uses, but only so far as you do not receive any direct or indirect payment arising from the use of the FLUX Model, Derivatives, or Content Filters (as defined below): (i) personal use for research, experimentation, and testing for the benefit of public knowledge, personal study, private entertainment, hobby projects, or otherwise not directly or indirectly connected to any commercial activities, business operations, or employment responsibilities; (ii) use by commercial or for-profit entities for testing, evaluation, or non-commercial research and development in a non-production environment; and (iii) use by any charitable organization for charitable purposes, or for testing or evaluation. For clarity, use (a) for revenue-generating activity, (b) in direct interactions with or that has impact on end users, or (c) to train, fine tune, or distill other models for commercial use, in each case, is not a Non-Commercial Purpose.
 - d. “Outputs” means any content generated by the operation of the FLUX Model or Derivatives from an input (such as an image input) or prompt (i.e., text instructions) provided by users. For the avoidance of doubt, Outputs do not include any components of the FLUX Model, such as any fine-tuned versions of the FLUX Model, the weights, or parameters.
 - e.   “you” or “your” means the individual or entity entering into this License with Company.

2. License Grant.
- a. License. Subject to your compliance with this License, Company grants you a non-exclusive, worldwide, non-transferable, non-sublicensable, revocable, royalty free, and limited license to access, use, create Derivatives of, and Distribute the FLUX Model and Derivatives solely for your Non-Commercial Purposes. The foregoing license is personal to you, and you may not assign or sublicense this License or any other rights or obligations under this License without Company’s prior written consent; any such assignment or sublicense will be void and will automatically and immediately terminate this License.  Any restrictions set forth herein regarding the FLUX Model also apply to any Derivative you create or that are created on your behalf.
- b. Non-Commercial Use Only.  You may only access, use, Distribute, or create Derivatives of the FLUX Model or Derivatives for Non-Commercial Purposes.  If you want to use a FLUX Model or a Derivative for any purpose that is not expressly authorized under this License, such as for a commercial activity, you must request a license from Company, which Company may grant to you in Company’s sole discretion and which additional use may be subject to a fee, royalty or other revenue share. Please see https://bfl.ai/licensing if you would like a commercial license.
- c. Reserved Rights. The grant of rights expressly set forth in this License are the complete grant of rights to use the FLUX Model, and no other licenses are granted, whether by waiver, estoppel, implication, equity, or otherwise. Company and its licensors reserve all rights not expressly granted by this License.
- d. Outputs. We claim no ownership rights in and to the Outputs. You are solely responsible for the Outputs you generate and their subsequent uses in accordance with this License. You may use Output for any purpose (including for commercial purposes), except as expressly prohibited herein. You may not use the Output to train, fine-tune, or distill a model that is competitive with a FLUX Model.
- e. You may access, use, Distribute, or create Output of the FLUX Model or Derivatives if you: (i) (A) implement and maintain content filtering measures (“Content Filters”) for your use of the FLUX Model or Derivatives to prevent the creation, display, transmission, generation, or dissemination of unlawful or infringing content, which may include Content Filters that we may make available for use with the FLUX Model (“Provided Content Filters”), or (B) ensure Output undergoes review for unlawful or infringing content before public or non-public distribution, display, transmission or dissemination; and (ii) ensure Output includes disclosure (or other indication) that the Output was generated or modified using artificial intelligence technologies to the extent required under applicable law.

3. Distribution. Subject to this License, you may Distribute copies of the FLUX Model and/or Derivatives made by you, under the following conditions:
- a. you must make available a copy of this License to third-party recipients of the FLUX Mode and/or Derivatives you Distribute, and specify that any rights to use the FLUX Model and/or Derivatives shall be directly granted by Company to said third-party recipients pursuant to this License;
- b. you must prominently display the following notice alongside the Distribution of the FLUX Model or Derivative (such as via a “Notice” text file distributed as part of such FLUX Model or Derivative) (the “Attribution Notice”):

> This FLUX Model is licensed by Black Forest Labs Inc. under the FLUX Non-Commercial License. Copyright Black Forest Labs Inc. IN NO EVENT SHALL BLACK FOREST LABS INC. BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH USE OF THIS MODEL.

- c. in the case of Distribution of Derivatives made by you: (i) you must also include in the Attribution Notice a statement that you have modified the applicable FLUX Model; (ii) any terms and conditions you impose on any third-party recipients relating to Derivatives made by or for you shall neither limit such third-party recipients’ use of the FLUX Model or any Derivatives made by or for Company in accordance with this License nor conflict with any of its terms and conditions and must include disclaimer of warranties and limitation of liability provisions that are at least as protective of Company as those set forth herein; and (iii) you must not misrepresent or imply, through any means, that the Derivatives made by or for you and/or any modified version of the FLUX Model you Distribute under your name and responsibility is an official product of the Company or has been endorsed, approved or validated by the Company, unless you are authorized by Company to do so in writing.

4. Restrictions.  You will not, and will not permit, assist or cause any third party to
- a. use, modify, copy, reproduce, create Derivatives of, or Distribute the FLUX Model (or any Derivative thereof, or any data produced by the FLUX Model), in whole or in part, (i) for any commercial or production purposes, (ii) military purposes, (iii) purposes of surveillance, including any research or development relating to surveillance, (iv) biometric processing, (v) in any manner that infringes, misappropriates, or otherwise violates (or is likely to infringe, misappropriate, or otherwise violate) any third party’s legal rights, including rights of publicity or “digital replica” rights, (vi) in any unlawful, fraudulent, defamatory, or abusive activity, (vii) to generate unlawful content, including child sexual abuse material, or non-consensual intimate images; or (viii) in any manner that violates any applicable law and any privacy or security laws, rules, regulations, directives, or governmental requirements (including the General Data Privacy Regulation (Regulation (EU) 2016/679), the California Consumer Privacy Act, any and all laws governing the processing of biometric information, and the EU Artificial Intelligence Act (Regulation (EU) 2024/1689), as well as all amendments and successor laws to any of the foregoing);
  - b. alter or remove copyright and other proprietary notices which appear on or in any portion of the FLUX Model;
  - c. utilize any equipment, device, software, or other means to circumvent or remove any security or protection used by Company in connection with the FLUX Model, or to circumvent or remove any usage restrictions, or to enable functionality disabled by FLUX  Model;
  - d. offer or impose any terms on the FLUX Model that alter, restrict, or are inconsistent with the terms of this License;
  - e. violate any applicable U.S. and non-U.S. export control and trade sanctions laws (“Export Laws”) in connection with your use or Distribution of any FLUX Model;
  - f. directly or indirectly Distribute, export, or otherwise transfer FLUX Model (i) to any individual, entity, or country prohibited by Export Laws; (ii) to anyone on U.S. or non-U.S. government restricted parties lists; (iii) for any purpose prohibited by Export Laws, including nuclear, chemical or biological weapons, or missile technology applications; (iv) use or download FLUX Model if you or they are (a) located in a comprehensively sanctioned jurisdiction, (b) currently listed on any U.S. or non-U.S. restricted parties list, or (c) for any purpose prohibited by Export Laws; and (v) will not disguise your location through IP proxying or other methods.

5. DISCLAIMERS.  THE FLUX MODEL AND PROVIDED CONTENT FILTERS ARE PROVIDED “AS IS” AND “WITH ALL FAULTS” WITH NO WARRANTY OF ANY KIND, EXPRESS OR IMPLIED. COMPANY EXPRESSLY DISCLAIMS ALL REPRESENTATIONS AND WARRANTIES, EXPRESS OR IMPLIED, WHETHER BY STATUTE, CUSTOM, USAGE OR OTHERWISE AS TO ANY MATTERS RELATED TO THE FLUX MODEL AND PROVIDED CONTENT FILTERS, INCLUDING BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE, TITLE, SATISFACTORY QUALITY, OR NON-INFRINGEMENT. COMPANY MAKES NO WARRANTIES OR REPRESENTATIONS THAT THE FLUX MODEL AND PROVIDED CONTENT FILTERS WILL BE ERROR FREE OR FREE OF VIRUSES OR OTHER HARMFUL COMPONENTS, OR PRODUCE ANY PARTICULAR RESULTS.

6. LIMITATION OF LIABILITY.  TO THE FULLEST EXTENT PERMITTED BY LAW, IN NO EVENT WILL COMPANY BE LIABLE TO YOU OR YOUR EMPLOYEES, AFFILIATES, USERS, OFFICERS OR DIRECTORS (A) UNDER ANY THEORY OF LIABILITY, WHETHER BASED IN CONTRACT, TORT, NEGLIGENCE, STRICT LIABILITY, WARRANTY, OR OTHERWISE UNDER THIS LICENSE, OR (B) FOR ANY INDIRECT, CONSEQUENTIAL, EXEMPLARY, INCIDENTAL, PUNITIVE OR SPECIAL DAMAGES OR LOST PROFITS, EVEN IF COMPANY HAS BEEN ADVISED OF THE POSSIBILITY OF SUCH DAMAGES. THE FLUX MODEL, ITS CONSTITUENT COMPONENTS, PROVIDED CONTENT FILTERS, AND ANY OUTPUT (COLLECTIVELY, “MODEL MATERIALS”) ARE NOT DESIGNED OR INTENDED FOR USE IN ANY APPLICATION OR SITUATION WHERE FAILURE OR FAULT OF THE MODEL MATERIALS COULD REASONABLY BE ANTICIPATED TO LEAD TO SERIOUS INJURY OF ANY PERSON, INCLUDING POTENTIAL DISCRIMINATION OR VIOLATION OF AN INDIVIDUAL’S PRIVACY RIGHTS, OR TO SEVERE PHYSICAL, PROPERTY, OR ENVIRONMENTAL DAMAGE (EACH, A “HIGH-RISK USE”). IF YOU ELECT TO USE ANY OF THE MODEL MATERIALS FOR A HIGH-RISK USE, YOU DO SO AT YOUR OWN RISK. YOU AGREE TO DESIGN AND IMPLEMENT APPROPRIATE DECISION-MAKING AND RISK-MITIGATION PROCEDURES AND POLICIES IN CONNECTION WITH A HIGH-RISK USE SUCH THAT EVEN IF THERE IS A FAILURE OR FAULT IN ANY OF THE MODEL MATERIALS, THE SAFETY OF PERSONS OR PROPERTY AFFECTED BY THE ACTIVITY STAYS AT A LEVEL THAT IS REASONABLE, APPROPRIATE, AND LAWFUL FOR THE FIELD OF THE HIGH-RISK USE.

7. INDEMNIFICATION. You will indemnify, defend and hold harmless Company and our subsidiaries and affiliates, and each of our respective shareholders, directors, officers, employees, agents, successors, and assigns (collectively, the “Company Parties”) from and against any losses, liabilities, damages, fines, penalties, and expenses (including reasonable attorneys’ fees) incurred by any Company Party in connection with any claim, demand, allegation, lawsuit, proceeding, or investigation (collectively, “Claims”) arising out of or related to  (a) your access to or use of the FLUX Model (including in connection with any Output, results or data generated from such access or use, or from your access or use of any Content Filters), including any High-Risk Use; (b) your Content Filters, including your failure to implement any Content Filters where required by this License such as in Section 2(e); (c) your violation of this License; or (d) your violation, misappropriation or infringement of any rights of another (including intellectual property or other proprietary rights and privacy rights). You will promptly notify the Company Parties of any such Claims, and cooperate with Company Parties in defending such Claims. You will also grant the Company Parties sole control of the defense or settlement, at Company’s sole option, of any Claims. This indemnity is in addition to, and not in lieu of, any other indemnities or remedies set forth in a written agreement between you and Company or the other Company Parties.

8. Termination; Survival.
        a. This License will automatically terminate upon any breach by you of the terms of this License.
        b. We may terminate this License, in whole or in part, at any time upon notice (including electronic) to you.
        c. If you initiate any legal action or proceedings against Company or any other entity (including a cross-claim or counterclaim in a lawsuit), alleging that the FLUX Model, any Derivative, or Provided Content Filters, or any part thereof, infringe upon intellectual property or other rights owned or licensable by you, then any licenses granted to you under this License will immediately terminate as of the date such legal action or claim is filed or initiated.
        d. Upon termination of this License, you must cease all use, access or Distribution of the FLUX Model, any Derivatives, and any Provided Content Filters.  The following sections survive termination of this License: 2(c), 2(d), 4-11.

9. Third Party Materials. The FLUX Model and Provided Content Filters may contain third-party software or other components (including free and open source software) (all of the foregoing, “Third Party Materials”), which are subject to the license terms of the respective third-party licensors. Your dealings or correspondence with third parties and your use of or interaction with any Third Party Materials are solely between you and the third party. Company does not control or endorse, and makes no representations or warranties regarding, any Third Party Materials, and your access to and use of such Third Party Materials are at your own risk.

10. Trademarks. You have not been granted any trademark license as part of this License and may not use any name, logo or trademark associated with Company without the prior written permission of Company, except to the extent necessary to make the reference required in the Attribution Notice as specified above or as is reasonably necessary in describing the FLUX Model and its creators.

11. General. This License will be governed and construed under the laws of the State of Delaware without regard to conflicts of law provisions. If any provision or part of a provision of this License is unlawful, void or unenforceable, that provision or part of the provision is deemed severed from this License, and will not affect the validity and enforceability of any remaining provisions. The failure of Company to exercise or enforce any right or provision of this License will not operate as a waiver of such right or provision. This License does not confer any third-party beneficiary rights upon any other person or entity. This License, together with the documentation, contains the entire understanding between you and Company regarding the subject matter of this License, and supersedes all other written or oral agreements and understandings between you and Company regarding such subject matter.

```

## Family `facebook/mask2former-swin-small-coco-instance`

- Representative repo: https://huggingface.co/facebook/mask2former-swin-small-coco-instance (27,521 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `nyralabs/crisperwhisper2.0-large`

- Representative repo: https://huggingface.co/nyralabs/CrisperWhisper2.0_large (27,346 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: LICENSE.md
- Gated: no

### `LICENSE.md` (verbatim)
Source: https://huggingface.co/nyralabs/CrisperWhisper2.0_large/blob/main/LICENSE.md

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

## Family `moondream/moondream3`

- Representative repo: https://huggingface.co/moondream/moondream3-preview (27,329 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

### `LICENSE.md` (verbatim)
Source: https://huggingface.co/moondream/moondream3-preview/blob/main/LICENSE.md

```text
| License | Business Source License (BSL 1.1) |
| --- | --- |
| Licensor | M87 Labs, Inc. |
| Licensed Work | “Moondream 3 (Preview)” including Model Weights and any Derivatives (“Derivatives” include fine-tunes, merges, quantizations, weight deltas, and other weight-level modifications or conversions.) |
| Additional Use Grant | You may make production use of the Licensed Work, provided Your use does not include offering the Licensed Work to third parties on a hosted or embedded basis in order to compete with M87 Labs’s paid version(s) of the Licensed Work. For purposes of this license:<br><br>A “competitive offering” is a Product that is offered to third parties on a paid basis, including through paid support arrangements, that significantly overlaps with the capabilities of M87 Labs’s paid version(s) of the Licensed Work. If Your Product is not a competitive offering when You first make it generally available, it will not become a competitive offering later due to M87 Labs releasing a new version of the Licensed Work with additional capabilities. In addition, Products that are not provided on a paid basis are not competitive.<br><br>“Product” means software that is offered to end users to manage in their own environments or offered as a service on a hosted basis.<br><br>“Embedded” means including the source code or executable code from the Licensed Work in a competitive offering. “Embedded” also means packaging the competitive offering in such a way that the Licensed Work must be accessed or downloaded for the competitive offering to operate.<br><br>Hosting or using the Licensed Work(s) for internal purposes within an organization is not considered a competitive offering. M87 Labs considers your organization to include all of your affiliates under common control. |
| Change Date | Two years after the first public release of this version of the Licensed Work |
| Change License | Apache License, Version 2.0 |

For information about alternative licensing arrangements for the Licensed Work, please contact [contact@m87.ai](mailto:contact@m87.ai).

The text of the Business Source License 1.1 follows. License text copyright (c) 2020 MariaDB Corporation Ab, All Rights Reserved. “Business Source License” is a trademark of MariaDB Corporation Ab.

## Terms

The Licensor hereby grants you the right to copy, modify, create derivative works, redistribute, and make non-production use of the Licensed Work. The Licensor may make an Additional Use Grant, above, permitting limited production use.

Effective on the Change Date, or the fourth anniversary of the first publicly available distribution of a specific version of the Licensed Work under this License, whichever comes first, the Licensor hereby grants you rights under the terms of the Change License, and the rights granted in the paragraph above terminate.

If your use of the Licensed Work does not comply with the requirements currently in effect as described in this License, you must purchase a commercial license from the Licensor, its affiliated entities, or authorized resellers, or you must refrain from using the Licensed Work.

All copies of the original and modified Licensed Work, and derivative works of the Licensed Work, are subject to this License. This License applies separately for each version of the Licensed Work and the Change Date may vary for each version of the Licensed Work released by Licensor.

You must conspicuously display this License on each original or modified copy of the Licensed Work. If you receive the Licensed Work in original or modified form from a third party, the terms and conditions set forth in this License apply to your use of that work.

Any use of the Licensed Work in violation of this License will automatically terminate your rights under this License for the current and all other versions of the Licensed Work.

This License does not grant you any right in any trademark or logo of Licensor or its affiliates (provided that you may use a trademark or logo of Licensor as expressly required by this License).TO THE EXTENT PERMITTED BY APPLICABLE LAW, THE LICENSED WORK IS PROVIDED ON AN “AS IS” BASIS. LICENSOR HEREBY DISCLAIMS ALL WARRANTIES AND CONDITIONS, EXPRESS OR IMPLIED, INCLUDING (WITHOUT LIMITATION) WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE, NON-INFRINGEMENT, AND TITLE.

```

## Family `stabilityai/stable-audio-open-1.0`

- Representative repo: https://huggingface.co/stabilityai/stable-audio-open-1.0 (26,992 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: LICENSE
- Gated: yes

### `LICENSE.md` (verbatim)
Source: https://huggingface.co/stabilityai/stable-audio-open-1.0/blob/main/LICENSE.md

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

