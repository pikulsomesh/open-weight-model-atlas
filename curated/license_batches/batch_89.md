# License batch 89 (2026-12-09)

> For each model family below, classify into tiers A-E per 03_license_tiers.md (strict policy: debatable cases take the more conservative tier with a treatment_note). For each, output YAML: family, license_name, tier, conditions (list: mau_cap, attribution, naming_restriction, aup, maas_restriction, region_exclusion, output_use_restriction, copyleft_scope, non_commercial), the verbatim clause (<= 2 sentences) driving each condition, effective use-case verdicts (internal_tool, saas, on_device, finetune_redistribute, api_resale: allowed / conditional / prohibited / unclear), treatment_note, and confidence. Mark anything ambiguous E.

## Family `bwittmann/vesselfm`

- Representative repo: https://huggingface.co/bwittmann/vesselFM (2,508 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

### `LICENSE` (verbatim)
Source: https://huggingface.co/bwittmann/vesselFM/blob/main/LICENSE

```text
Copyright (c) 2025 Biomedical Image Analysis and Machine Learning Lab, Department of Quantitative Biomedicine, UZH

vesselFM Open RAIL++-M
dated August 22, 2022

Section I: PREAMBLE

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

Both copyright and patent grants apply to the Model, Derivatives of the Model and Complementary Material. The Model and Derivatives of the Model are subject to additional terms as described in Section III and Attachment A & B.

2. Grant of Copyright License. Subject to the terms and conditions of this License, each Contributor hereby grants to You a perpetual, worldwide, non-exclusive, no-charge, royalty-free, irrevocable copyright license to reproduce, prepare, publicly display, publicly perform, sublicense, and distribute the Complementary Material, the Model, and Derivatives of the Model.
3. Grant of Patent License. Subject to the terms and conditions of this License and where and as applicable, each Contributor hereby grants to You a perpetual, worldwide, non-exclusive, no-charge, royalty-free, irrevocable (except as stated in this paragraph) patent license to make, have made, use, offer to sell, sell, import, and otherwise transfer the Model and the Complementary Material, where such license applies only to those patent claims licensable by such Contributor that are necessarily infringed by their Contribution(s) alone or by combination of their Contribution(s) with the Model to which such Contribution(s) was submitted. If You institute patent litigation against any entity (including a cross-claim or counterclaim in a lawsuit) alleging that the Model and/or Complementary Material or a Contribution incorporated within the Model and/or Complementary Material constitutes direct or contributory patent infringement, then any patent licenses granted to You under this License for the Model and/or Work shall terminate as of the date such litigation is asserted or filed.

Section III: CONDITIONS OF USAGE, DISTRIBUTION AND REDISTRIBUTION

4. Distribution and Redistribution. You may host for Third Party remote access purposes (e.g. software-as-a-service), reproduce and distribute copies of the Model or Derivatives of the Model thereof in any medium, with or without modifications, provided that You meet the following conditions:
Use-based restrictions as referenced in paragraph 5 MUST be included as an enforceable provision by You in any type of legal agreement (e.g. a license) governing the use and/or distribution of the Model or Derivatives of the Model, and You shall give notice to subsequent users You Distribute to, that the Model or Derivatives of the Model are subject to paragraph 5. This provision does not apply to the use of Complementary Material.
You must give any Third Party recipients of the Model or Derivatives of the Model a copy of this License;
You must cause any modified files to carry prominent notices stating that You changed the files;
You must retain all copyright, patent, trademark, and attribution notices excluding those notices that do not pertain to any part of the Model, Derivatives of the Model.
You may add Your own copyright statement to Your modifications and may provide additional or different license terms and conditions - respecting paragraph 4.a. - for use, reproduction, or Distribution of Your modifications, or for any such Derivatives of the Model as a whole, provided Your use, reproduction, and Distribution of the Model otherwise complies with the conditions stated in this License.
5. Use-based restrictions. The restrictions set forth in Attachment A are considered Use-based restrictions. Therefore You cannot use the Model and the Derivatives of the Model for the specified restricted uses. You may use the Model subject to this License, including only for lawful purposes and in accordance with the License. Use may include creating any content with, finetuning, updating, running, training, evaluating and/or reparametrizing the Model. You shall require all of Your users who use the Model or a Derivative of the Model to comply with the terms of this paragraph (paragraph 5).
6. The Output You Generate. Except as set forth herein, Licensor claims no rights in the Output You generate using the Model. You are accountable for the Output you generate and its subsequent uses. No use of the output can contravene any provision as stated in the License.

Section IV: OTHER PROVISIONS

7. Updates and Runtime Restrictions. To the maximum extent permitted by law, Licensor reserves the right to restrict (remotely or otherwise) usage of the Model in violation of this License.
8. Trademarks and related. Nothing in this License permits You to make use of Licensors’ trademarks, trade names, logos or to otherwise suggest endorsement or misrepresent the relationship between the parties; and any rights not expressly granted herein are reserved by the Licensors.
9. Disclaimer of Warranty. Unless required by applicable law or agreed to in writing, Licensor provides the Model and the Complementary Material (and each Contributor provides its Contributions) on an "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied, including, without limitation, any warranties or conditions of TITLE, NON-INFRINGEMENT, MERCHANTABILITY, or FITNESS FOR A PARTICULAR PURPOSE. You are solely responsible for determining the appropriateness of using or redistributing the Model, Derivatives of the Model, and the Complementary Material and assume any risks associated with Your exercise of permissions under this License.
10. Limitation of Liability. In no event and under no legal theory, whether in tort (including negligence), contract, or otherwise, unless required by applicable law (such as deliberate and grossly negligent acts) or agreed to in writing, shall any Contributor be liable to You for damages, including any direct, indirect, special, incidental, or consequential damages of any character arising as a result of this License or out of the use or inability to use the Model and the Complementary Material (including but not limited to damages for loss of goodwill, work stoppage, computer failure or malfunction, or any and all other commercial damages or losses), even if such Contributor has been advised of the possibility of such damages.
11. Accepting Warranty or Additional Liability. While redistributing the Model, Derivatives of the Model and the Complementary Material thereof, You may choose to offer, and charge a fee for, acceptance of support, warranty, indemnity, or other liability obligations and/or rights consistent with this License. However, in accepting such obligations, You may act only on Your own behalf and on Your sole responsibility, not on behalf of any other Contributor, and only if You agree to indemnify, defend, and hold each Contributor harmless for any liability incurred by, or claims asserted against, such Contributor by reason of your accepting any such warranty or additional liability.
12. If any provision of this License is held to be invalid, illegal or unenforceable, the remaining provisions shall be unaffected thereby and remain valid as if such provision had not been set forth herein.

END OF TERMS AND CONDITIONS


Attachment A

Use Restrictions
You agree to use the Model, Derivatives of the Model, and Model Output:
- Solely for research purposes 
- Solely for non-commercial use

Attachment B

Disclaimer
You acknowledge that the Model may have been trained on datasets with third-party license restrictions.
The Licensor makes no representations or warranties regarding the licensing status, completeness, or legal suitability of any datasets used to train the Model.
Use of the Model, Derivatives of the Model, and Model Outputs is strictly at your own risk. You are solely responsible for:
- Ensuring compliance with all potential applicable licenses, restrictions, obligations, and regulations associated with datasets used during model training (see https://arxiv.org/pdf/2411.17386)
- Model, Derivatives of the Model, and Model Output use in accordance with all applicable copyright, patent, trademark, and data-protection laws
- Not attempting to extract, reconstruct, or otherwise reproduce any portion of the training data used to develop the Model
- Any liability, damages, or claims arising from the use of the Model, Derivatives of the Model, and Model Outputs, including misuse or violation of any applicable law or license
- Proper attribution of datasets used during model training, the Model, Derivatives of the Model, and Model Outputs
- No rights or licenses to any datasets, source materials, annotations, or underlying training data are granted under this License, whether expressly or by implication
```

## Family `owen777/kontext-style-loras`

- Representative repo: https://huggingface.co/Owen777/Kontext-Style-Loras (2,506 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

### `LICENSE.md` (verbatim)
Source: https://huggingface.co/Owen777/Kontext-Style-Loras/blob/main/LICENSE.md

```text
FLUX.1 [dev] Non-Commercial License v1.1.1

Black Forest Labs Inc. (“we” or “our” or “Company”) is pleased to make available the weights, parameters and inference code for the FLUX.1 [dev] Model (as defined below) freely available for your non-commercial and non-production use as set forth in this FLUX.1 [dev] Non-Commercial License (“License”).  The “FLUX.1 [dev] Model” means the FLUX.1 [dev] AI models and models denoted as FLUX.1 [dev], including but not limited to FLUX.1 [dev], FLUX.1 Fill [dev], FLUX.1 Depth [dev], FLUX.1 Canny [dev], FLUX.1 Redux [dev], FLUX.1 Canny [dev] LoRA, FLUX.1 Depth [dev] LoRA, and FLUX.1 Kontext [dev], and their elements which includes algorithms, software, checkpoints, parameters, source code (inference code, evaluation code, and if applicable, fine-tuning code) and any other materials associated with the FLUX.1 [dev] AI models made available by Company under this License, including if any, the technical documentation, manuals and instructions for the use and operation thereof (collectively, “FLUX.1 [dev] Model”). Note that we may also make available certain elements of what is included in the definition of “FLUX.1 [dev] Model” under a separate license, such as the inference code, and nothing in this License will be deemed to restrict or limit any other licenses granted by us in such elements.

By downloading, accessing, using, Distributing (as defined below), or creating a Derivative (as defined below) of the FLUX.1 [dev] Model, you agree to the terms of this License. If you do not agree to this License, then you do not have any rights to access, use, Distribute or create a Derivative of the FLUX.1 [dev] Model and you must immediately cease using the FLUX.1 [dev] Model. If you are agreeing to be bound by the terms of this License on behalf of your employer or other entity, you represent and warrant to us that you have full legal authority to bind your employer or such entity to this License. If you do not have the requisite authority, you may not accept the License or access the FLUX.1 [dev] Model on behalf of your employer or other entity.

1. Definitions.
- a. “Derivative”  means any (i) modified version of the FLUX.1 [dev] Model (including but not limited to any customized or fine-tuned version thereof), (ii) work based on the FLUX.1 [dev] Model, or (iii) any other derivative work thereof. For the avoidance of doubt, Outputs are not considered Derivatives under this License.
- b. “Distribution” or “Distribute” or “Distributing” means providing or making available, by any means, a copy of the FLUX.1 [dev] Models and/or the Derivatives as the case may be.
- c. “Non-Commercial Purpose” means any of the following uses, but only so far as you do not receive any direct or indirect payment arising from the use of the FLUX.1 [dev] Model, Derivatives, or FLUX Content Filters (as defined below): (i) personal use for research, experiment, and testing for the benefit of public knowledge, personal study, private entertainment, hobby projects, or otherwise not directly or indirectly connected to any commercial activities, business operations, or employment responsibilities; (ii) use by commercial or for-profit entities for testing, evaluation, or non-commercial research and development in a non-production environment; and (iii) use by any charitable organization for charitable purposes, or for testing or evaluation. For clarity, use (a) for revenue-generating activity, (b) in direct interactions with or that has impact on end users, or (c) to train, fine tune or distill other models for commercial use, in each case is not a Non-Commercial Purpose.
- d. “Outputs” means any content generated by the operation of the FLUX.1 [dev] Models or the Derivatives from an input (such as an image input) or prompt (i.e., text instructions) provided by users. For the avoidance of doubt, Outputs do not include any components of the FLUX.1 [dev] Models, such as any fine-tuned versions of the FLUX.1 [dev] Models, the weights, or parameters.
- e.   “you” or “your” means the individual or entity entering into this License with Company.

2. License Grant.
- a. License. Subject to your compliance with this License, Company grants you a non-exclusive, worldwide, non-transferable, non-sublicensable, revocable, royalty free and limited license to access, use, create Derivatives of, and Distribute the FLUX.1 [dev] Models and Derivatives solely for your Non-Commercial Purposes. The foregoing license is personal to you, and you may not assign or sublicense this License or any other rights or obligations under this License without Company’s prior written consent; any such assignment or sublicense will be void and will automatically and immediately terminate this License.  Any restrictions set forth herein regarding the FLUX.1 [dev] Model also apply to any Derivative you create or that are created on your behalf.
- b. Non-Commercial Use Only.  You may only access, use, Distribute, or create Derivatives of the FLUX.1 [dev] Model or Derivatives for Non-Commercial Purposes.  If you want to use a FLUX.1 [dev] Model or a Derivative for any purpose that is not expressly authorized under this License, such as for a commercial activity, you must request a license from Company, which Company may grant to you in Company’s sole discretion and which additional use may be subject to a fee, royalty or other revenue share. Please see www.bfl.ai if you would like a commercial license.
- c. Reserved Rights. The grant of rights expressly set forth in this License are the complete grant of rights to you in the FLUX.1 [dev] Model, and no other licenses are granted, whether by waiver, estoppel, implication, equity or otherwise. Company and its licensors reserve all rights not expressly granted by this License.
- d. Outputs. We claim no ownership rights in and to the Outputs. You are solely responsible for the Outputs you generate and their subsequent uses in accordance with this License. You may use Output for any purpose (including for commercial purposes), except as expressly prohibited herein.  You may not use the Output to train, fine-tune or distill a model that is competitive with the FLUX.1 [dev] Model or the FLUX.1 Kontext [dev] Model.
- e. You may access, use, Distribute, or create Output of the FLUX.1 [dev] Model or Derivatives if you: (i) (A) implement and maintain content filtering measures (“Content Filters”) for your use of the FLUX.1 [dev] Model or Derivatives to prevent the creation, display, transmission, generation, or dissemination of unlawful or infringing content, which may include Content Filters that we may make available for use with the FLUX.1 [dev] Model (“FLUX Content Filters”), or (B) ensure Output undergoes review for unlawful or infringing content before public or non-public distribution, display, transmission or dissemination; and (ii) ensure Output includes disclosure (or other indication) that the Output was generated or modified using artificial intelligence technologies to the extent required under applicable law.

3. Distribution. Subject to this License, you may Distribute copies of the FLUX.1 [dev] Model and/or Derivatives made by you, under the following conditions:
- a. you must make available a copy of this License to third-party recipients of the FLUX.1 [dev] Models and/or Derivatives you Distribute, and specify that any rights to use the FLUX.1 [dev] Models and/or Derivatives shall be directly granted by Company to said third-party recipients pursuant to this License;
- b. you must prominently display the following notice alongside the Distribution of the FLUX.1 [dev] Model or Derivative (such as via a “Notice” text file distributed as part of such FLUX.1 [dev] Model or Derivative) (the “Attribution Notice”):

    “The FLUX.1 [dev] Model is licensed by Black Forest Labs Inc. under the FLUX.1 [dev] Non-Commercial License. Copyright Black Forest Labs Inc.
    IN NO EVENT SHALL BLACK FOREST LABS INC. BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH USE OF THIS MODEL.”

- c. in the case of Distribution of Derivatives made by you: (i) you must also include in the Attribution Notice a statement that you have modified the applicable FLUX.1 [dev] Model; (ii) any terms and conditions you impose on any third-party recipients relating to Derivatives made by or for you shall neither limit such third-party recipients’ use of the FLUX.1 [dev] Model or any Derivatives made by or for Company in accordance with this License nor conflict with any of its terms and conditions and must include disclaimer of warranties and limitation of liability provisions that are at least as protective of Company as those set forth herein; and (iii) you must not misrepresent or imply, through any means, that the Derivatives made by or for you and/or any modified version of the FLUX.1 [dev] Model you Distribute under your name and responsibility is an official product of the Company or has been endorsed, approved or validated by the Company, unless you are authorized by Company to do so in writing.

4. Restrictions.  You will not, and will not permit, assist or cause any third party to
- a. use, modify, copy, reproduce, create Derivatives of, or Distribute the FLUX.1 [dev] Model (or any Derivative thereof, or any data produced by the FLUX.1 [dev] Model), in whole or in part, (i) for any commercial or production purposes, (ii) military purposes, (iii) purposes of surveillance, including any research or development relating to surveillance, (iv) biometric processing, (v) in any manner that infringes, misappropriates, or otherwise violates (or is likely to infringe, misappropriate, or otherwise violate) any third party’s legal rights, including rights of publicity or “digital replica” rights, (vi) in any unlawful, fraudulent, defamatory, or abusive activity, (vii) to generate unlawful content, including child sexual abuse material, or non-consensual intimate images;  or (viii) in any manner that violates any applicable law and violating any privacy or security laws, rules, regulations, directives, or governmental requirements (including the General Data Privacy Regulation (Regulation (EU) 2016/679), the California Consumer Privacy Act, any and all laws governing the processing of biometric information, and the EU Artificial Intelligence Act (Regulation (EU) 2024/1689), as well as all amendments and successor laws to any of the foregoing;
- b. alter or remove copyright and other proprietary notices which appear on or in any portion of the FLUX.1 [dev] Model;
- c. utilize any equipment, device, software, or other means to circumvent or remove any security or protection used by Company in connection with the FLUX.1 [dev] Model, or to circumvent or remove any usage restrictions, or to enable functionality disabled by FLUX.1 [dev] Model;
- d. offer or impose any terms on the FLUX.1 [dev] Model that alter, restrict, or are inconsistent with the terms of this License;
- e. violate any applicable U.S. and non-U.S. export control and trade sanctions laws (“Export Laws”) in connection with your use or Distribution of any FLUX.1 [dev] Model;
- f. directly or indirectly Distribute, export, or otherwise transfer FLUX.1 [dev] Model  (i) to any individual, entity, or country prohibited by Export Laws; (ii) to anyone on U.S. or non-U.S. government restricted parties lists; (iii) for any purpose prohibited by Export Laws, including nuclear, chemical or biological weapons, or missile technology applications; (iv) use or download FLUX.1 [dev] Model if you or they are (a) located in a comprehensively sanctioned jurisdiction, (b) currently listed on any U.S. or non-U.S. restricted parties list, or (c) for any purpose prohibited by Export Laws; and (v) will not disguise your location through IP proxying or other methods.

5. DISCLAIMERS.  THE FLUX.1 [dev] MODEL AND FLUX CONTENT FILTERS ARE PROVIDED “AS IS” AND “WITH ALL FAULTS” WITH NO WARRANTY OF ANY KIND, EXPRESS OR IMPLIED. COMPANY EXPRESSLY DISCLAIMS ALL REPRESENTATIONS AND WARRANTIES, EXPRESS OR IMPLIED, WHETHER BY STATUTE, CUSTOM, USAGE OR OTHERWISE AS TO ANY MATTERS RELATED TO THE FLUX.1 [dev] MODEL AND FLUX CONTENT FILTERS, INCLUDING BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE, TITLE, SATISFACTORY QUALITY, OR NON-INFRINGEMENT. COMPANY MAKES NO WARRANTIES OR REPRESENTATIONS THAT THE FLUX.1 [dev] MODEL AND FLUX CONTENT FILTERS WILL BE ERROR FREE OR FREE OF VIRUSES OR OTHER HARMFUL COMPONENTS, OR PRODUCE ANY PARTICULAR RESULTS.

6. LIMITATION OF LIABILITY.  TO THE FULLEST EXTENT PERMITTED BY LAW, IN NO EVENT WILL COMPANY BE LIABLE TO YOU OR YOUR EMPLOYEES, AFFILIATES, USERS, OFFICERS OR DIRECTORS (A) UNDER ANY THEORY OF LIABILITY, WHETHER BASED IN CONTRACT, TORT, NEGLIGENCE, STRICT LIABILITY, WARRANTY, OR OTHERWISE UNDER THIS LICENSE, OR (B) FOR ANY INDIRECT, CONSEQUENTIAL, EXEMPLARY, INCIDENTAL, PUNITIVE OR SPECIAL DAMAGES OR LOST PROFITS, EVEN IF COMPANY HAS BEEN ADVISED OF THE POSSIBILITY OF SUCH DAMAGES. THE FLUX.1 [dev] MODEL, ITS CONSTITUENT COMPONENTS, FLUX CONTENT FILTERS, AND ANY OUTPUT (COLLECTIVELY, “MODEL MATERIALS”) ARE NOT DESIGNED OR INTENDED FOR USE IN ANY APPLICATION OR SITUATION WHERE FAILURE OR FAULT OF THE MODEL MATERIALS COULD REASONABLY BE ANTICIPATED TO LEAD TO SERIOUS INJURY OF ANY PERSON, INCLUDING POTENTIAL DISCRIMINATION OR VIOLATION OF AN INDIVIDUAL’S PRIVACY RIGHTS, OR TO SEVERE PHYSICAL, PROPERTY, OR ENVIRONMENTAL DAMAGE (EACH, A “HIGH-RISK USE”). IF YOU ELECT TO USE ANY OF THE MODEL MATERIALS FOR A HIGH-RISK USE, YOU DO SO AT YOUR OWN RISK. YOU AGREE TO DESIGN AND IMPLEMENT APPROPRIATE DECISION-MAKING AND RISK-MITIGATION PROCEDURES AND POLICIES IN CONNECTION WITH A HIGH-RISK USE SUCH THAT EVEN IF THERE IS A FAILURE OR FAULT IN ANY OF THE MODEL MATERIALS, THE SAFETY OF PERSONS OR PROPERTY AFFECTED BY THE ACTIVITY STAYS AT A LEVEL THAT IS REASONABLE, APPROPRIATE, AND LAWFUL FOR THE FIELD OF THE HIGH-RISK USE.

7. INDEMNIFICATION. You will indemnify, defend and hold harmless Company and our subsidiaries and affiliates, and each of our respective shareholders, directors, officers, employees, agents, successors, and assigns (collectively, the “Company Parties”) from and against any losses, liabilities, damages, fines, penalties, and expenses (including reasonable attorneys’ fees) incurred by any Company Party in connection with any claim, demand, allegation, lawsuit, proceeding, or investigation (collectively, “Claims”) arising out of or related to  (a) your access to or use of the FLUX.1 [dev] Model (including in connection with any Output, results or data generated from such access or use, or from your access or use of any FLUX Content Filters), including any High-Risk Use; (b) your Content Filters, including your failure to implement any Content Filters where required by this License such as in Section 2(e); (c)  your violation of this License; or (d) your violation, misappropriation or infringement of any rights of another (including intellectual property or other proprietary rights and privacy rights). You will promptly notify the Company Parties of any such Claims, and cooperate with Company Parties in defending such Claims. You will also grant the Company Parties sole control of the defense or settlement, at Company’s sole option, of any Claims. This indemnity is in addition to, and not in lieu of, any other indemnities or remedies set forth in a written agreement between you and Company or the other Company Parties.

8. Termination; Survival.
- a. This License will automatically terminate upon any breach by you of the terms of this License.
- b. We may terminate this License, in whole or in part, at any time upon notice (including electronic) to you.
- c. If you initiate any legal action or proceedings against Company or any other entity (including a cross-claim or counterclaim in a lawsuit), alleging that the FLUX.1 [dev] Model, any Derivative, or FLUX Content Filters, or any part thereof, infringe upon intellectual property or other rights owned or licensable by you, then any licenses granted to you under this License will immediately terminate as of the date such legal action or claim is filed or initiated.
- d. Upon termination of this License, you must cease all use, access or Distribution of the FLUX.1 [dev] Model, any Derivatives, and any FLUX Content Filters.  The following sections survive termination of this License  2(c), 2(d), 4-11.

9. Third Party Materials. The FLUX.1 [dev] Model may contain third-party software or other components (including free and open source software) (all of the foregoing, “Third Party Materials”), which are subject to the license terms of the respective third-party licensors. Your dealings or correspondence with third parties and your use of or interaction with any Third Party Materials are solely between you and the third party. Company does not control or endorse, and makes no representations or warranties regarding, any Third Party Materials, and your access to and use of such Third Party Materials are at your own risk.

10. Trademarks. You have not been granted any trademark license as part of this License and may not use any name, logo or trademark associated with Company without the prior written permission of Company, except to the extent necessary to make the reference required in the Attribution Notice as specified above or as is reasonably necessary in describing the FLUX.1 [dev] Model and its creators.

11. General. This License will be governed and construed under the laws of the State of Delaware without regard to conflicts of law provisions. If any provision or part of a provision of this License is unlawful, void or unenforceable, that provision or part of the provision is deemed severed from this License, and will not affect the validity and enforceability of any remaining provisions. The failure of Company to exercise or enforce any right or provision of this License will not operate as a waiver of such right or provision. This License does not confer any third-party beneficiary rights upon any other person or entity. This License, together with the documentation, contains the entire understanding between you and Company regarding the subject matter of this License, and supersedes all other written or oral agreements and understandings between you and Company regarding such subject matter.

```

## Family `nvidia/cosmos3-super-image2video`

- Representative repo: https://huggingface.co/nvidia/Cosmos3-Super-Image2Video (2,498 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: https://openmdw.ai/license/1-1/
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

### Model card: License section (verbatim)

```text
This model is released under the [OpenMDW1.1](https://openmdw.ai/license/1-1/)
```

## Family `nvidia/segformer-b1-finetuned-cityscapes-1024-1024`

- Representative repo: https://huggingface.co/nvidia/segformer-b1-finetuned-cityscapes-1024-1024 (2,496 downloads)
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

## Family `antony66/whisper-large-v3-russian`

- Representative repo: https://huggingface.co/antony66/whisper-large-v3-russian (2,481 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `unrestricted/sulphur-2`

- Representative repo: https://huggingface.co/Unrestricted/Sulphur-2-base (2,479 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

### `LICENSE.txt` (verbatim)
Source: https://huggingface.co/Unrestricted/Sulphur-2-base/blob/main/LICENSE.txt

```text
                         LTX-2 Community License Agreement
                           License date: January 5, 2026


By using or distributing any portion or element of LTX-2, you agree
to be bound by this Agreement.

   1. Definitions.

      "Agreement" means the terms and conditions for the license, use,
      reproduction, and distribution of LTX-2 and the Complementary
      Materials, as specified in this document.

      "Control" means the direct or indirect ownership of more than
      fifty percent (50%) of the voting securities or other ownership
      interests, or the power to direct the management and policies of
      such Entity through voting rights, contract, or otherwise.

      "Data" means a collection of information and/or content extracted
      from the dataset used with LTX-2, including to train, pretrain,
      or otherwise evaluate LTX-2. The Data is not licensed under this
      Agreement.

      "Derivatives of LTX-2" means all modifications to LTX-2, works
      based on LTX-2, or any other model which is created or initialized
      by transfer of patterns of the weights, parameters, activations or
      output of LTX-2, to the other model, in order to cause the other
      model to perform similarly to LTX-2, including – but not limited
      to - distillation methods entailing the use of intermediate data
      representations or methods based on the generation of synthetic
      data by LTX-2 for training the other model. For clarity, Derivatives
      of LTX-2 include: (i) any fine-tuned or adapted weights, parameters,
      or checkpoints derived from LTX-2; (ii) derivative model architectures
      that incorporate or are based upon LTX-2's architecture; and
      (iii) any modified or extended versions of the Complementary
      Materials. All intellectual property rights in Derivatives of LTX-2
      shall be subject to the terms of this Agreement, and you may not
      claim exclusive ownership rights in any Derivatives of LTX-2 that
      would restrict the rights granted herein.

      "Entity" means any individual, corporation, partnership, limited
      liability company, or other legal entity. For purposes of this
      Agreement, an Entity shall be deemed to include, on an aggregative
      basis, all subsidiaries, affiliates, and other companies under
      common Control with such Entity. When determining whether an Entity
      meets any threshold under this Agreement (including revenue
      thresholds), all subsidiaries, affiliates, and companies under
      common Control shall be considered collectively.

      "Harm" includes but is not limited to physical, mental,
      psychological, financial and reputational damage, pain, or loss.

      "Licensor" or "Lightricks" means the owner that is granting the
      license under this Agreement. For the purposes of this Agreement,
      the Licensor is Lightricks Ltd.

      "LTX-2" means the large language models, text/image/video/audio/3D
      generation models, and multimodal large language models and their
      software and algorithms, including trained model weights, parameters
      (including optimizer states), machine-learning model code,
      inference-enabling code, training-enabling code, fine-tuning
      enabling code, accompanying source code, scripts, documentation,
      tutorials, examples, and all other elements of the foregoing
      distributed and made publicly available by Lightricks (including,
      for example, at https://github.com/Lightricks/LTX-2) for the LTX-2
      model released on January 5, 2026. This license is applicable to
      all LTX-2 versions released since January 5, 2026, and all future
      releases of LTX-2 under this license.

      "Output" means the results of operating LTX-2 as embodied in
      informational content resulting therefrom.

      "you" (or "your") means an individual or legal Entity licensing
      LTX-2 in accordance with this Agreement and/or making use of LTX-2
      for whichever purpose and in any field of use, including usage of
      LTX-2 in an end-use application - e.g. chatbot, translator, image
      generator.

   2. Grant of License. Subject to the terms and conditions of this
      Agreement, you are granted a non-exclusive, worldwide,
      non-transferable and royalty-free limited license under Licensor's
      intellectual property or other rights owned by Licensor embodied
      in LTX-2 to use, reproduce, prepare, distribute, publicly display,
      publicly perform, sublicense, copy, create derivative works of,
      and make modifications to LTX-2, for any purpose, subject to the
      restrictions set forth in Attachment A; provided however, that
      Entities with annual revenues of at least $10,000,000 (the
      "Commercial Entities") are required to obtain a paid commercial
      use license in order to use LTX-2 and Derivatives of LTX-2,
      subject to the terms and provisions of a different license (the
      "Commercial Use Agreement"), as will be provided by the Licensor.
      Commercial Entities interested in such a commercial license are
      required to [contact Licensor](https://ltx.io/model/licensing).
      Any commercial use of LTX-2 or Derivatives of LTX-2 by the
      Commercial Entities not in accordance with this Agreement and/or
      the Commercial Use Agreement is strictly prohibited and shall be
      deemed a material breach of this Agreement. Such material breach
      will be subject, in addition to any license fees owed to Licensor
      for the period such Commercial Entity used LTX-2 (as will be
      determined by Licensor), to liquidated damages, which will be paid
      to Licensor immediately upon demand, in an amount equal to double
      the amount that would otherwise have been paid by you for the
      relevant period of time. Such amount reflects a reasonable estimation
      of the losses and administrative costs incurred due to such breach.
      You agree and understand that this remedy does not limit the Licensor's
      right to pursue other remedies available at law or equity.

   3. Distribution and Redistribution. You may host for third parties
      remote access purposes (e.g. software-as-a-service), reproduce
      and distribute copies of LTX-2 or Derivatives of LTX-2 thereof in
      any medium, with or without modifications, provided that you meet
      the following conditions:

      (a) Use-based restrictions as referenced in paragraph 4 and all
          provisions of Attachment A MUST be included as an enforceable
          provision by you in any type of legal agreement (e.g. a
          license) governing the use and/or distribution of LTX-2 or
          Derivatives of LTX-2, and you shall give notice to subsequent
          users you distribute to, that LTX-2 or Derivatives of LTX-2
          are subject to paragraph 4 and Attachment A in their entirety,
          including all use restrictions and acceptable use policies;

      (b) You must provide any third party recipients of LTX-2 or
          Derivatives of LTX-2 a copy of this Agreement, including all
          attachments and use policies. Any Derivative of LTX-2 (as
          defined in Section 1, including but not limited to fine-tuned
          weights, modified training code, models trained on Outputs, or
          any other derivative) must be distributed exclusively under
          the terms of this Agreement with a complete copy of this
          license included;

      (c) You must cause any modified files to carry prominent notices
          stating that you changed the files;

      (d) You must retain all copyright, patent, trademark, and
          attribution notices excluding those notices that do not
          pertain to any part of LTX-2, Derivatives of LTX-2.

      You may add your own copyright statement to your modifications and
      may provide additional or different license terms and conditions -
      respecting paragraph 3(a) - for use, reproduction, or distribution
      of your modifications, or for any such Derivatives of LTX-2 as a
      whole, provided your use, reproduction, and distribution of LTX-2
      otherwise complies with the conditions stated in this Agreement,
      and you provide a complete copy of this Agreement with any such
      use, reproduction and distribution of LTX-2 and any Derivatives
      thereof.

   4. Use-based restrictions. The restrictions set forth in Attachment A
      are considered Use-based restrictions. Therefore, you cannot use
      LTX-2 and the Derivatives of LTX-2 in violation of the specified
      restricted uses. You may use LTX-2 subject to this Agreement,
      including only for lawful purposes and in accordance with the
      Agreement. "Use" may include creating any content with, fine-tuning,
      updating, running, training, evaluating and/or re-parametrizing
      LTX-2. You shall require all of your users who use LTX-2 or a
      Derivative of LTX-2 to comply with the terms of this paragraph 4.

   5. The Output You Generate. Except as set forth herein, Licensor
      claims no rights in the Output you generate using LTX-2. You are
      accountable for input you insert into LTX-2, the Output you
      generate and its subsequent uses. No use of the Output can
      contravene any provision as stated in the Agreement.

   6. Updates and Runtime Restrictions. To the maximum extent permitted
      by law, Licensor reserves the right to restrict (remotely or
      otherwise) usage of LTX-2 in violation of this Agreement, update
      LTX-2 through electronic means, or modify the Output of LTX-2
      based on updates. You shall undertake reasonable efforts to use
      the latest version of LTX-2. Any use of the non-current version
      of LTX-2 is done solely at your risk.

   7. Export Controls and Sanctions Compliance. You acknowledge that
      LTX-2, Derivatives of LTX-2 may be subject to export control laws
      and regulations, including but not limited to the U.S. Export
      Administration Regulations and sanctions programs administered by
      the Office of Foreign Assets Control (OFAC). You represent and
      warrant that you and any users of LTX-2 are not (i) located in,
      organized under the laws of, or ordinarily resident in any country
      or territory subject to comprehensive sanctions; (ii) identified
      on any U.S. government restricted party list, including the
      Specially Designated Nationals and Blocked Persons List; or
      (iii) otherwise prohibited from receiving LTX-2 under applicable
      law. You shall not export, re-export, or transfer LTX-2, directly
      or indirectly, in violation of any applicable export control or
      sanctions laws or regulations. You agree to comply with all
      applicable trade control laws and shall indemnify and hold
      Licensor harmless from any claims arising from your failure to
      comply with such laws.

   8. Trademarks and related. Nothing in this Agreement permits you to
      make use of Licensor's trademarks, trade names, logos or to
      otherwise suggest endorsement or misrepresent the relationship
      between the parties; and any rights not expressly granted herein
      are reserved by the Licensor.

   9. Disclaimer of Warranty. Unless required by applicable law or
      agreed to in writing, Licensor provides LTX-2 on an "AS IS" BASIS,
      WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or
      implied, including, without limitation, any warranties or
      conditions of TITLE, NON-INFRINGEMENT, MERCHANTABILITY, or FITNESS
      FOR A PARTICULAR PURPOSE. You are solely responsible for
      determining the appropriateness of using or redistributing LTX-2
      and Derivatives of LTX-2 and assume any risks associated with
      your exercise of permissions under this Agreement.

   10. Limitation of Liability. In no event and under no legal theory,
       whether in tort (including negligence), contract, or otherwise,
       unless required by applicable law (such as deliberate and grossly
       negligent acts) or agreed to in writing, shall Licensor be liable
       to you for damages, including any direct, indirect, special,
       incidental, or consequential damages of any character arising as
       a result of this Agreement or out of the use or inability to use
       LTX-2 (including but not limited to damages for loss of goodwill,
       work stoppage, computer failure or malfunction, or any and all
       other commercial damages or losses), even if Licensor has been
       advised of the possibility of such damages.

   11. Accepting Warranty or Additional Liability. While redistributing
       LTX-2 and Derivatives of LTX-2, you may, provided you do not
       violate the terms of this Agreement, choose to offer and charge
       a fee for, acceptance of support, warranty, indemnity, or other
       liability obligations. However, in accepting such obligations,
       you may act only on your own behalf and on your sole
       responsibility, not on behalf of Licensor, and only if you agree
       to indemnify, defend, and hold Licensor harmless for any liability
       incurred by, or claims asserted against Licensor, by reason of
       your accepting any such warranty or additional liability.

   12. Governing Law. This Agreement and all relations, disputes, claims
       and other matters arising hereunder (including non-contractual
       disputes or claims) will be governed exclusively by, and construed
       exclusively in accordance with, the laws of the State of New York.
       To the extent permitted by law, choice of laws rules and the
       United Nations Convention on Contracts for the International Sale
       of Goods will not apply. For the purposes of adjudicating any
       action or proceeding to enforce the terms of this Agreement, you
       hereby irrevocably consent to the exclusive jurisdiction of, and
       venue in, the federal and state courts located in the County of
       New York within the State of New York. The prevailing party in
       any claim or dispute between the parties under this Agreement
       will be entitled to reimbursement of its reasonable attorneys'
       fees and costs. You hereby waive the right to a trial by jury,
       to participate in a class or representative action (including in
       arbitration), or to combine individual proceedings in court or
       in arbitration without the consent of all parties.

   13. Term and Termination. This Agreement is effective upon your
       acceptance and continues until terminated. Licensor may terminate
       this Agreement immediately upon written notice to you if you
       breach any provision of this Agreement, including but not limited
       to violations of the use restrictions in Attachment A or
       unauthorized commercial use. Upon termination: (a) all rights
       granted to you under this Agreement will immediately cease;
       (b) you must immediately cease all use of LTX-2 and Derivatives
       of LTX-2; (c) you must delete or destroy all copies of LTX-2
       and Derivatives of LTX-2 in your possession or control; and
       (d) you must notify any third parties to whom you distributed
       LTX-2 or Derivatives of LTX-2 of the termination. Sections 8-13,
       and Section 15 shall survive termination of this Agreement.
       Termination does not relieve you of any obligations incurred
       prior to termination, including payment obligations under
       Section 2. In addition, if You commence a lawsuit or other
       proceedings (including a cross-claim or counterclaim in a lawsuit)
       against Licensor or any person or entity alleging that LTX-2 or
       any Output, or any portion of any of the foregoing, infringe any
       intellectual property or other right owned or licensable by you,
       then all licenses granted to you under this Agreement shall
       terminate as of the date such lawsuit or other proceeding is filed.

   14. Disputes and Arbitration. All disputes arising in connection with
       this Agreement shall be finally settled by arbitration under the
       Rules of Arbitration of the International Chamber of Commerce
       ("ICC Rules"), by one (1) arbitrator appointed in accordance with
       the ICC Rules. The seat of arbitration shall be New York, NY, USA,
       and the proceedings shall be conducted in English. The arbitrator
       shall be empowered to grant any relief that a court could grant.
       Judgment on the arbitration award may be entered by any court
       having jurisdiction thereof. Each party waives its right to a
       trial by jury and to participate in any class or representative
       action.

   15. If any provision of this Agreement is held to be
       invalid, illegal
       or unenforceable, the remaining provisions shall be unaffected
       thereby and remain valid as if such provision had not been set
       forth herein.

   END OF TERMS AND CONDITIONS

   ATTACHMENT A: Use Restrictions

      When using the Outputs, LTX-2 and any Derivatives thereof, you
      will comply with the Acceptable Use Policy. In addition, you
      agree not to use the Outputs, LTX-2 or its Derivatives in any
      of the following ways:

      1. In any way that violates any applicable national, federal,
         state, local or international law or regulation;

      2. For the purpose of exploiting, Harming or attempting to
         exploit or Harm minors in any way;

      3. To generate or disseminate false information and/or content
         with the purpose of Harming others;

      4. To generate or disseminate personal identifiable information
         that can be used to Harm an individual;

      5. To generate or disseminate information and/or content (e.g.
         images, code, posts, articles), and place the information
         and/or content in any context (e.g. bot generating tweets)
         without expressly and intelligibly disclaiming that the
         information and/or content is machine generated;

      6. To defame, disparage or otherwise harass others;

      7. To impersonate or attempt to impersonate (e.g. deepfakes)
         others without their consent;

      8. For fully automated decision making that adversely impacts an
         individual's legal rights or otherwise creates or modifies a
         binding, enforceable obligation;

      9. For any use intended to or which has the effect of
         discriminating against or Harming individuals or groups based
         on online or offline social behavior or known or predicted
         personal or personality characteristics;

      10. To exploit any of the vulnerabilities of a specific group of
          persons based on their age, social, physical or mental
          characteristics, in order to materially distort the behavior
          of a person pertaining to that group in a manner that causes
          or is likely to cause that person or another person physical
          or psychological Harm;

      11. For any use intended to or which has the effect of
          discriminating against individuals or groups based on legally
          protected characteristics or categories;

      12. To provide medical advice and medical results interpretation;

      13. To generate or disseminate information for the purpose to be
          used for administration of justice, law enforcement,
          immigration or asylum processes, such as predicting an
          individual will commit fraud/crime commitment (e.g. by text
          profiling, drawing causal relationships between assertions
          made in documents, indiscriminate and arbitrarily-targeted use);

      14. To generate and/or disseminate malware (including – but not
          limited to – ransomware) or any other content to be used for
          the purpose of harming electronic systems;

      15. To engage in, promote, incite, or facilitate discrimination
          or other unlawful or harmful conduct in the provision of
          employment, employment benefits, credit, housing, or other
          essential goods and services;

      16. To engage in, promote, incite, or facilitate the harassment,
          abuse, threatening, or bullying of individuals or groups of
          individuals;

      17. For military, warfare, nuclear industries or applications,
          weapons development, or any use in connection with activities
          that may cause death, personal injury, or severe physical or
          environmental damage;

      18. For commercial use only: To train, improve, or fine-tune any
          other machine learning model, artificial intelligence system,
          or competing model, except for Derivatives of LTX-2 as
          expressly permitted under this Agreement;

      19. To circumvent, disable, or interfere with any technical
          limitations, safety features, content filters, or use
          restrictions implemented in LTX-2 by Licensor;

      20. To use LTX-2 or Derivatives of LTX-2 in any product, service,
          or application that directly competes with Licensor's
          commercial products or services, or is designed to replace or
          substitute Licensor's offerings in the market, without
          obtaining a separate commercial license from Licensor.

```

## Family `nvidia/qwen2.5-vl`

- Representative repo: https://huggingface.co/nvidia/Qwen2.5-VL-7B-Surg-CholecT50 (2,479 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: https://huggingface.co/nvidia/Qwen2.5-VL-7B-Surg-CholecT50/resolve/main/License.docx
- Gated: no

### `License.docx` (verbatim)
Source: https://huggingface.co/nvidia/Qwen2.5-VL-7B-Surg-CholecT50/blob/main/License.docx

```text
PK     ! �7�=�     [Content_Types].xml �(�                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 ��]K�@���C�[i�z!"M�8GA��0ݝ����S���I�m�=�	$3��>;	��ś5��TyW��|,2t������t5:Y"p�wX�&q1=<�<����.bAΥLj�R�:��>Z ��s@��9ʓ��T*������_,ai(�|��ID�D��i��
!�Jq]�8�)e�&�\��E�7�eB]�>����hb�1{�Hw`�K�����jiY�o���ӗe����n!z�)�̭ɻ���m���H�2��?E���D,�u�Ex���`�{AJ��y�mtֽ��@����038�Z�^�M���xo��ͶH�|�>$�l��ެ�Z=��Tm�t���{�뭨Q�4[-y�w|c�{�-h �70Cs�J������ Oe[4�G�(׿��;   �� PK     ! <]��/  s   _rels/.rels �(�                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 ���J1���!供���Hw{#BAAd}�1��n2!I�}{�Ң+�ڋ^f���7'd6_��}��lɧY�ZIJ۶�o��䎳�*��b��������b1�N����%�bt�B١���C�:y1}+�hQy~+�o^<�B��/�g���)��4Z�ɥA\!p�*T�Ӽ�:m�j�-ƒ+�/�8�%k.��V�� ���q�g���3���拼jW��9Bc�����$��&�ȋ?��tlk=�c?��y�Ӧ���]�3���?�����T�   �� PK     ! ʀ��  ߝ     word/document.xml�]�r�ʒ��U�S|J�����Ʒ�[uf�7�Rci0��Vv�Oy��:�j�e%O��#	�;�''9�R�F�����_�����O�Y�xa�&4Z5�'t���m�z�{ө�$��K�0`okK���~������37ts�H��C伭��4:k6g��4i�='�p�6�p��S�a͇0v�bKh�oQ:,I�}�iR��9�����F�rә�8e��4�gQ��fg���B�CQ�%%=����V��_DZ�CIy�=�S_FIܥ�~%i�R�e�v�i�+�a��9�9M�2�k�i�i��M�[���%�l���^�"xjEa.�Ϧ�n�C���[P	��qp�?�f�<6�,{>�X=���^��6���O�����e���b�\k��>�A2�v���ܜD�b���/�=DS�1�ffð&xH���Y˟�(�M$�z�&l��h�$x�����\�@�Sw�;�X4:9�����H�;pZt�QA:ޚ�:p�1%��Y$D�h~��%Z�����+ƨ��Ҕ�h��4H�=��ʊ�r^�wt��&�E.�55�Q������3h哳�0�?֘�F�u�Ι}�1���E0���G �����}��8���]�Z�s�i�����n�g��bޖT��v�/+�b������ >�&tGok����������B�M��O񎪨�v��3�"K���[c�1N�>��잂M�<O� ��_k��:�47���8{4�A�@�8��%��Y�9�؂�{MR-����ě���(�� oδ ��������uB?��uE������b�(1�e��f����a�	A�8t�Q�p�t��fz�Ǎ^��_��g���m���ޝC%�X���,����,a�=���>� a�Ayٝ�07%I��Y�������	�y�O��s)�V�&�J���PD|/FTG4�#�����"���{ő��Lz��/���GH0���I�#$�P�r���_{,��V]鑣S�B��,�,�� �mI���4�c(]�g��o�Jb����̞�VUdKi�T��5�I���NA������x.��{x��~9-���F����G���/�"sF���`I"�&�0�^�$錦���4�n)4Ƀ߄���-)mUѶ��uT�e>�7T�xR�ħ@�j�v�~߿���c8���σt�eAIN�+a��y����SB�,�1�M��e��S���Y.�Au{�!|<
%⟲���	�X����sf �K��� ��h��Y�K�|!��P&���糤^��s2�����'�-��C]7���4D�һ}q��;�8�V��I�P�����dA��@'cWbN+p�}��<Y8 �l�8G��
/n��h�$Z�֊F[һ�g`k����� y���h�l�ƙ����'���c��]8����RG�yYɖs����{E�c�B-�6`�	�&(�{.ss�v�7�FK�g)�������,|`�,�gzq�
d$Z�Q� ��I��J�J�b��J�%Ub�3��̨� LW�iV�%$f�G����4��G����K�{�'�
�o=��%�<��SQ�<\.��A�B�c���;��,+֦b�,�e�*�[(�Ҵ���EAJ8�E���PU�*mv<��8TB�&C���/���a����-�JP�@T�T[�a>B�ȇ�e�<M�����~�n٩$�h%�n�*IB������{tf?gK���J�^�����w�ū����6 K���ޏ1����+ֿ<[p���"���o���T�B���hY�TU��ϕ���Ԯ��[ZG�e�u���A�XϦ����;R���$X1V�����������I�E1��A��W��Ӓ�"Ǩ3��
��[R�e� �"bq�������υg�0x�>���x�p�K��7Ә�U)�v]��*IQ;z�Y�@>��ϲ^s ���c;!_��F�[���ґO��;�']'	/�R��j�U�J��嘡 ����b�m^�k �C\)�EV[�X�����l�����R���)�m�ʽv���V���W��%�5�����w�$t�V���k�E���45���nT�V/�?g�������h�2z�w]ث\��Aq�V#V· ���d̩^a��F)��0 X�M��Bk7$IX-��~�ߠ )��3�|BS-��\+z|ID��0��th^9�t�,���
���CכBc�"wiV�68O4e|�1u��LH��|y9ϫA��Ke�i7�J��;]C��M� �x��#N���C�#6���e�#��
�Tpe���\Bx�R	�$s�i�Y���A��Ly�IZ���K;汬�$����0]�Zۍ��ѫ�_~���&���_��z#�o��YS�6嫡�3�"5�,[��a�"W���uq�>g˙�9�-_��dJ_7�Aa�:������Vf�����u��P��"��-����J�\K��̺��L�&ߘj|�xi���!VY�LC�U��U�Y!ZW�ږ��nY�=�8+�|�V�m�5�uTqsoCU4M<b@B&�o�<�̀V{@���B�v˱����1��w�  zP�-A��4µ��7�N8�����/Od|�O�Ɠ❟�{C��8 ��)��B����S|�tQjG���7Ϯ���h	�l�0�#���Gϛpyz�N=ߣ){�|��W�'�� �����?�O[����D|�G����*e��4hL�e���%�_����q�1�Ief�ϨE��Ecg�O���,r�>u<����{�^��1-]�U1�cT[��S�[����2�֓�gΖ��ɬ��dȓ��So��~6_�#�1��!����ZCVH���3��Q/HRnrV�JK<� k�d����o�D�ΖC�r���m'\��,��a�>�,����0[&�/s���`���gw�/�z����_�r�?<� [���1I�hw��._�œ�H�(�g�Z��ۛ�˰�js����@Q.��D-C�t�SeC}�}��l(b{��r�P�b����+Z5���Cz�t�9��S��%�L��I�J��H��-�� ��@��p ,�!�2����$���R~�\R'~x&<�v����â�K�%�y��z� �"E�e�{��kxnn%��}�OK�(F��_a�?c��")������0�6Va�*�I�<���lwXu��B4"�fT{{NL2�=_UX�J�sb]KW����
�Y1���R�e| �m�j#j�n��:���(��X�����X!7>�^�#�,�N?��'۲�sa�����A� 7Ⱥ�/V]�R��'Y�ٱ_�UI�:����?J�T��-E������M��.����@��K��\�~#��GW�m�21]DC	��ؓ˫�	��F#m0��1��j`��j W=�>���Y'ԶF���pd�yM�ݰo[p��k�\<I� ,�Ⱥ�Z��qm�jK�V?�P��;kd\��i�ݷ'�gO(�=7����6��ڈ�Gë�U'{ҷPW�7��79��Y�I�|��&��q����o(���M��P�Q�5cb���H�[P&T�6�����;{D�����~��g��#�-Q6:���iN��Xs��#? �s���q�||������q�|���u߿	��ؾsWMh�Up���e���{۪�eɖ(�O��Jɟ�9��aX�	�8��u{p\|1mh:���v�`�
��B�a���օ�G�r5�ssiq<�'W�	y���o_X�z]G>��#��Gn�EƗZ���M�d��y;&W!�2�wڅ5.c||ȴG�� �6Z���yE�4 ���+��c�?�� ��hi���ꍬ���w�V�c��1Gp� �}X�V.N��:�\M��;�b�ڿB��G.����ӯ����������Ա��P%w`Lm�!����iv�zě�N���F�bO`
�P���08�������}	��[pC3�Ð��B� �ul�����qY�4!�� �����p�oY
�+��WLJ:'���5s��jb�>��l,�JbW�v&Ewc��Q��wi�f�]�ȹލ��Q$���8��F֗�a����uc.�f���D[��0�`�_�-R~��&1��ܝ�:�������k0WC/u�����6��󯷡��_���r��   �� PK     ! ��  9   word/_rels/document.xml.rels �(�                                                                                                                                                                                                                                                                 ���N�0��H���w�@A�N/�R��M6?"YG���c��PE=��c��籼Zu��@�C
�(�����J�[��y�XS�[C�`@���j���f���w»�SP3�OR���N���H��4���G[�^��B��㥴SHO<ŶP`��-�l��oS�M��&�wH|&B~����圷նBV0#��<�CH����p�d�a���kbT���<�88�s�ː�!������Q���	�T��i�2�p����!O>|�  �� PK     ! _���  �     word/footnotes.xml��ێ�0��+���s�m��n�U�n� ^��� ۄ��kN]�X5������=�g�:'"U��xS8�a%���LV�Q������_�<��s͸&�1��\���!�
Ǆ"5�	�\�bN!?L`�e}�s�;!9&J��;!J>��E���g�Hjrn�`����G�L���E�QhUu@�Q ��C��#�n1��wI�q��KZ�#u��p.3�.)��<B��{&&,�Nޒ4��t%�}�"�Uh&,!�I�����$K�I�o��W��R{��߲f�5$g�*]��>����8�(a���$5y�Lŉ��K3�q9�K����s��z�ڿZ�����r�hzU~��=v�"j�>�^�RB�	n��Vr��ͧ����/���*7�m9Iϲ�8�]���I�׳~�D� �T:�ź�X*�Q<W���H���h,�p^�.��oq�\Q}�<-�mߴ��~�`���n�sb^c$Lץ8���-5�L�9�Z�b�h����\��^ۛ(sl��և����"H�$�\c�G~�
�9�������ś?��j^����?�j���ົo�rԦ9�,�ݙ��)��~���C�n`a3�(�J��(0g:aY�nx��{#���]{���tSؽ�Z��   �� PK     ! ��TI�  �     word/endnotes.xml���n�0�����xbM��M� E[D�$e�o_R��Fn )�=�|�g�����2�@����Ap��p,��k����d	<mOP&8Y���n���m�pa��,�븐xRcd��)aH�0���bgn�`P�vX����r&��Dk����A���~�D��:;��)C�-#��\vA���0��h0j��h:
dUuH�q�+��Ǒ�.i1�uI�q��qb�.$���N(������!��ˉKd�+ͨ9Y�?�1����WC`Q2���L$$���"� W<��'������K�A�~���V�M�M������8g��2kP���Qp�R�t6�fo�5��Q,��+dг���ڶ�mh�}�W{ǲ�򏉁�c7���#��5k%̞�v�Q��Hnг�Ԁ��c��eQ3�ⶺ��,��s�ǡmb��=�@�B�Q��]��K'&I���=���"��#�a�܉]�[�?WTߕ�eK���=���p:XUq^6�91/)���2?�P�5��l�y�Z�r�h���Sr,�n��$�=׵���N�؜��h"�BF(`M��O��9i����l�����4���j߂�Y�Ϲ�o������>\L�ƴ%;�g�{�Gi����\P��Q7����Q�c%�ZXpCy^�^���_	g=������sU���s��  �� PK     ! ��g��  �      word/theme/theme1.xml�YK�G�����z��a�5�H�k�6޵���Rk���i��ڵ0�`�r	��C��B1��c�I���I3-�ď]�	��U?�������4s����:G��[=Wq��ؘ$aǽ}0,�\GH��e	�,܋;�v�����8�:n$��|�,F0��96�	�M���.�c��AoL˵J�Q�I\'A1��1��v�Jwg�|@�_"�Q��TcCBc�Ӫ�P�!�qa�1;>����P$$Lt܊�s�;�k!*dsrC���[
��5-��õ���^��֯Tn��Ac�X�� 4�NS.��f-��(mZt���z����׷�]_}��Mo?�s���o��^��7�kP�llᛕn�kx�(I�[�ߨ�ݮ!F/[�m�6kKx�*�+�OdQ����C h�"IG.fx�F�%��8�$� �f(a�+�ʰR������(:�QN:��!��#Nf��^�n��ŋ����|���Ǐ_>�u����e��y�7?}���/����͓o�x�ǿ�����_�A�g��?{�������rt����:>vn�6hY ���8��Kt�P�)z #}}�(��zش����4�gޏ�\�Z�=�h�q랮���V�'�}q>��n!td[;���`>��'6�A��7)��8��Qsl��E�.!�]�Ȉ3�&ҹK�"V��C#�2��$�,l�߆m��8=Fm����D��@ԦSÌ��\����4��E2���_�ap!��!����6�|aнi���=��M$�djC�"���>��gV�$���+b
!���LZI0�>�%��C���ې���f��v$03��N�)���H�]N��ћ�Fh�bL�1c�ܾbó�a�����el��Udƪ�'X@����c�0Bv�����b#�,P#^�����\u�5^�hj�R�ա���!bc�ZoF�+��x]p��r�@���������ζ9@�X �U�-݂���LD'-6��M�C����Q��$yk�Q�����
��O-�өw���T:E�d��)�mV5�c��5}4Onb�G,г�欦���4E����9�d�*��G�d��E?Z=��Z�§>B�\P�+t�#�쏇0�;Zh��iAs���9�m�3���~�f�LU����P83&�p��V�j���=6NG���sM@2��k5e�LG���Z���A늀�}��Lu��j�-$��N�E�¢����_K���� �H��RFn�c�T~��S�t�1�m�,�k+���i�D.�L�0����>e_�3���)�i4[��*�l���=��\�5#4����x���T��I�ɥ�?$�̸�}$������Db�PC���@��[��T{�Dɵ+����W��x2�#Y0�ua.Ub�=!Xu�H�G�c���-��Ue�1rm�1��ά����G�xߒQDgZ�(�d��u{M'��tsWf���P9�ķ�ۅ�D.i\ �ִ珏w��Xey�`����\�^庢[��B�Z��AM1�P�FMj�X�[�f�qڷ�fԪbUW��֋mvx"���J��¯���+�4��Uv�/�9'�A��zA�J��?(yu�Rj��z�������V���C0��⪟�=��t�|o�Ƿ��ǫR�܈�e������w��<hԆ�z��(���a���Z�v���������>t�#����kZ�F5J^���ڥ�W�u�f�5�������W�ռv�  �� PK     ! ���  �     word/settings.xml�X�o�6�����K)�F�B�k�f�{�%:&"�E�q���;RRl'l���KLݏ�}G���C]M��h.��3���%on/�_n�Y8�t�6%�D�.��M�^��ۛ��cJ��n"�nY�ӭR�r>�-�iw!Z� ���
>�����n��
Q�T�5��:̑���A����d�D�j^Hщ��,K����?#�|�ޞ%Ůf�2�U`�h�-o�QZ��� ܎B���}]�����w�B��/1O3�R�� Au5ț�b�LУ��=�hD��թ��u�3~�^'#d́�T/_'��Ï�u�3�D@�{��v��~"�+U�}��1Gs�K���"�D�:ɣ�C}�wW��{�#_K*��ʯ.��o!�s�'PIc��	�?f�]�A/ :Wp�|���-��Y~0�k 
^lV�*��ZVU�+*FA�~y+i��H1<J���3������d���]��h��rz�bK�G1�ji
�()�q_)�*��MB���R���ei/��z#��&�����=�'��
ۖ�5��@1:�6��F�����_`�n����~B��|��D�9us�؟��ժ����5���Ŀ%�9�I���&�.raU$�6��d7��V�P�r��_YԔv�� ќ�?a��`���	���в�Q��j�E�L��o���B�oJ�_��o6L�]v�ȥ؛8�c��!���u��g�w�;6J��ݡ�B�.�c-�F��t�^|�Ny����'$�-����<�|+�q���^��H��Y���^hEr�3�2��-s�x^��V<��p�=AR�K<+���V�����oG�8n�X�!Zĩ�1���G�Γ;!�F���"�f�'~X������Q[��Eȵ�  8�� ��(�z�>v��	]��܊ �vEe� �<����	��!����C���GHj���ba��"��Ft�:y`�4BhE<�$vd��Z�Q�<��%Q��yr�#�S�v����-&�[=�s/��s�&֊$J�U�88ͬ5�xN�[���$����D~Y-HR� ��I�l��4��Z�i� fG����1
�UZ�ɭVg����,d)T��'Gߪ���(��'HJr��O��Yd�y�V/��TOg�J�A���Hh���N���u�w��]̛_3���)�ڭGp6끮�U�Å<��eɻFU�����=�vH+����t��R���K���͸��x�������֫�����	�k�O����x��`�ďԌf/kf_V}��J��H��i�����ֽ�V�v�\=L(�*��3�[4`�`���-�g�{Xih����F�w�ᑆ�42�ȑ�4_Ӷ0�Jx���4.5}#�J�Y��?#�A0��}��+z;u�Wczs{.A?`�ݤ�ٔ�[����P��C�>��.z�+��H���M	9b���R`e�ABr7F}���<���:!��&�+ld%=�aF0����h�b��p��1�Gy���C���=��  �� PK     ! ?�S�  �~     word/styles.xmlԝ]sۺ��;����U{�ز��d�s�V���8������$tH*����j	�n<ӛ�"���}� ŏ�~J��'�r!������(�i(#�ޟ���}z�f�K#˔���y>���_���㻼x�y(@��K��Ѳ(V��p����+����%�P����e�իP&+V���E�|ptxx:�0Y�\,D�?�p��0��Q��R�����Qf�*�!�s5�$.y	i�P"�L�rQ�V��zdP�||h�J�-�8�Ӑ?�o*Ɓ��9"�qNk��,�_g,@�F!�&�~�����ʣ"Z�p�h[V�%˗6��xR���$|w}�ʌ�cER�$X��|��3�'�]A���^�+���`�����6�>V���dZ���;��Bܩn������Hs1R{8ˋ�\�֝K�G�0/�͗"��b�_��'��GGǛ-S݃ƶ����m<}�}f���4W���^�.��A5��k���S���(�:0+ˑ���e���Y�v��uSj����L�L����۷��Oĕ�"�Z_L�"�?�<���h���O�lTB�N�ߓ�S�8�>>�|���ڛ2��/� ��^�m����l\���~ə���xa��Bi��m;s�3v�-TC��j���:y��N_����j��K5d0��!�F�P���f uǡF4�!64ǡ%4�!4ǡ4Ǒ�h�#��G�"8�]Yh%�đ�����?��C�w�������q��w?��r���_�����5�[N��k%������E*�i8���e��4<}��� 	0ee�ăi!3��g�����+�@.���_g<�q���\�E��3^�3�G|r:���4䔉M�Eʃt��	rs���X<��ݷ!��:�ٺXj���NX���]���>|�p_iHp��cN��B�b�5|m`0×3|e`0�V̨\Tш<UшVш�V�'��*��*��*�p�݉"6%ޞu������R��0�3q�25~��Ι�,c�[-}��k��Υ���;�cZM��כ��Q�t=ܡ��j��j��j�p�ݨi���]Ѭgf�y�*ZC�%����v��X1<ö�$��L�X�����:��o���۲��j�*�v�B�2��M�z^�L-��>�8��<�#ΊL��fK�Ȅ���?&�%˅Y+5���K��<�ۘ��&n_%L������sp'Wz��C��E!2fu&�o?���4�P����h�D��l*2%IFD$5�� 9��?��\�,���f�����D�KV夃@[�.>��C02��L��BT��#�Y����?<^�Ȁ����ua�?�������&4pç&����`����6pT���,υ�'To�p7<��_�U<�l�����yp$s���I�S���lx��%L�#8%gx��DD����Q����b``�~��~��~�N	#�X0�<#=���c���������������l�!�����b,$U�YH�MZ�d%3�=!?���� -i��\��BdZ^�M���c��v��
�>'�fQ����(�c)�έm8Ʋy��>3s���.��,�KG<s��m��˳�����^�=?��e̖��~sz��r�`o��o���Gf7<�d�Qx3�餿����林��L�ay���y��r;KnX����m��iitڰ����=�&�YW��k<G�ueQm��lW"Ֆm)x֕E�a�-����}?��1*rS0rrSz�ʍ��7�S�#;�h���'@�7��^��,��7~p�S׵�8�9Z9��?\5��ۏ�ˍѻ���ѫ9�Q%�M�]�܈�Eʍ@W+xD�U+h��V�ާZA�O�0p#zO��P!-�37%T`�%THA"�B��P�'Th�*��*��R�B��P!-T�@"�B���;ͽ�
)h�BZ����/*��	��R|�
)h�BZ��*D��
h�BJ���K���*D��
h������
�}�
)>B��P!-T�@"�B��P!%T`�%THA"�B��P͏��
�qB��>B��B
Z��*D��
h�BZ��*0�*���
h�BDW~V?Q�.���z:�����Uթo���6j��镛��^�K)��'f��"汐���gu�k.�@���u�}��M�Х�^�)����T��R޶���L�-����ږ�0x�Ut�.7���0�*3���a�U�-s��mBwUf�:��[�'�.λ�'=�tZ__
]�h�܄����ڔc(��As�F�M�F7O'X7
a7�/�Pf�P��M���B0���(�PC�_�aaĆ���/�n�W��?��j��5<�aC	�PC6��N��!�;��j8�Æ���l�!�+� �j��5D����ѡ�l�!jH�
5�����CQ]�6gQ�FE�2�M�,C��2�g��c�dY{��,��j	�js�j����7znB�0�	�x:1���Q��Q~�ƭ��B�/T7j�j�j�j�3Ը�Rg�q�%w�q���P�VKm��/�n�W�q���P�VK��ƭ�ܡƭ��B�[-���Zj����j�j�3ԸՒ;Ը�R[�q���P�VKm�ƭ���ƭ�:C�[-u��Zr��Zj5n��j�j�-ԸՒ3Ը�Rg�q���P�VK7�D<j����w��e��?��{��\�?y��3j����_i�y/��~�|���nݮ�O�����Q��*m�{T��6�W?ז-C�T�Tm�ճ�MUϠ�o�2O��m��Zӑmn�]�t��{ou���	��g#�N��qu�mU��P�g�ovS\��<V�+{=���Oy߰��r��j�E�w|hY��^>}�i��2�4;S~�����w�<���gJ�Z��ns1�PO��֐K�������N����]z����jm)�nO�k�"Snυ���xx|yzrrY~kU��0�������~��S�fquww9Xc�tu����|wȍ[��X��Cm7U�b�d�~z{y8�����D�f��<���o2a�j�� ��	s���X�"�q5I�_�Xn��gاb��\	���]5�z�+�֯;1i��]BF��:t��)�e�~,x��v�>M4}5�OΪ"��Ք�b�m_��آ}���㓣j��xO�ن�I�������;L�KK�~4�0�L�W=Twq*�<��%y�]m}qN3tEk;�:�VNW�FN�m���Z�w�T�/���aqEi�������r����o�w�~�"lǈFB�N�L�Y�P׎��<���E`���kg�۪�_(������6{(�����ιVe��F�q��|�o�W��   �� PK     ! �eQ  �i     word/webSettings.xml�]�n�6}/�0���3�l�@�آ@Q��(��LCR��~})_��F�ZEE�a8�)�D�!��#���/U9y�����)\��$_�>+�ӿ?���I�&�,)�"��>������?�[]����l&e�\U��t޶˫٬I�y�4�~�/��{_WI���*��y\^��Z&mqW�E�<C!�tS�����4����*_����:/�_4�b���V���|�-k��M�*7xUR,^`@�������o/��l�h��X������ L��a���r�Ȇ��"���o��=�@�����5��j�6����hֵM�d�4�}�|���窳w�^����urW�Ѓ&�L����`��.�_���-t�pc7a�e�S�=NVW�ӌ��Ypn}��g��瞒2�鬫�����Պ��O�ü���_����m����u�fuWj��Yb��7���s]a������҇�<�~Q�]ٰ�wW4�m��C���o�s�/��}(�u���N�����x���	N@���n !H(�����7��q�]�;�)a,wH���oz0*��q�	錄����M3�[`$@hlb'f�����BM�� ���LI�U������	V�f1xb`����Df�،d�Ek���g(P;����>f$�r�a�G���j�L� �>��-hKF�>~�wNk)���=���B2�{I^�0 NXҁ��r4�T�)�%�A#H��Mf�X��!i4QfF�HN
!��]�cF:�G��$b��ωo��4)

�z�Ь�ܠEڎ�tʃ`U	MVY����Y��H�h�G	�H�H�<1�#)%:В����6`�����cZ�dZX�7Ņ� ��q(-	β�����Hh�G��fB:JH��H������[��SM��� ����b`ۏ�9pFp��o{%�D�=�Ķ?j{I(���e�#��k�۳�����?H�0�?���+�B9ѯ��H�I���b�瞘��0��d�B��"�$�8����n!�?_��#����Kp����?���T$Q�x�!�5�!!?�|VF�a6�,g�B����^��NHB`Pf�K��@�>���bK��.ՂӀ#�Ԁ(9������O��7���b���%:	�m��#Zn<�e�?	$�1���mo�
�'���"8� �<�0H��D��?���a&�|�� �~Qi�8�묄�\|1Z�)�B�R!�~�fJ:�GH 6��y��R�mQ_󏾾������_K�ү����M����t�/   �� PK     ! fSJ<0  �     word/fontTable.xmlܓ�n�0��'���	I�T��h��^L�8�k�A�	����@�u*��Es���s����ё˵�Q2�(b�ꂫC�~?�n�(�����X��̢���Ow�������H��ʹzǖVL;�5S�,�����9Ē�?M}C����{.�;�)�K�c�[(�,9e�6�)�c�����@k�Bk�)j�)�f���I���,�@�S��.���;
((OpXI�Ȧ�+����4ƺg�P9��bgy��b���fF����H�C���G,[��������G*b�1�M0������t�㠴!{$��"�� �Wp�oa�N!�G�l����("��|oxH�Di����L����x����b��V�X�!�F܅K"�8Q�rk�D������{�R� ��=�����q�C]$��0D��}$��
��>2�D����	�Iǡ�s��;W&��d6zbm�KK�^1��%����73�d��$#~�+#�u�.F�3qd�SV�� 7t����i2o`,�V�W�0�?��i����ʽzD����G�_��_   �� PK     ! �D  �   docProps/core.xml �(�                                                                                                                                                                                                                                                                 |��N�0E�H�C�}j'myDi�x���D�����4q,{ ���Iڔ��݌�Ӌ��>�:U��&��E%�^-�c~���!ג��i�����(&��{[�����]"̂�MB�k(��x���[eK���+j���И�Zrɑ���H�H)���E��B%ht4�Dt�E��;8�)������A�N�_Nƺ�'�����#���{�*�f%�d�	*, K����x}�����ZX�X��ƪM��^��L;��|M]Y�����6	NXe�?dxw�.�˾)��Mv	�Mp�ݱ��퀅O���l�9�6݆�o2��$}�;�izu�ߒ,f�4dQ�s�'���ˍ���r����Y�N��<�N��lL��|�4�  �� PK     ! ���  �   docProps/app.xml �(�                                                                                                                                                                                                                                                                 �S�n�0��?�ǔ�4��A�ȡmXI�je�H�d��_ߥT�r�St�����۷�Q;�b�I�
�����V��rqÊ���`��;bd����	�cHcA6��>%��<�=�'tl�q��Da�q�4Z�S�-��gey��-������ ����^�ک�/>UGOzRT�z	����| D��J�(gD���c�z �]�������b�� *Q�����>"�g�V����V�Eפ�3[d��)�
آz:e)�8_��Vn�y���Q^g�C$�
��vـ�(�B�#�n@g���<�J.Q����X�s�V� A�M�O�S��N������1֗r�%8O���sw�����N�f;�Ց������]��R�����?⣯�]^��=<'Gs�i���h&���lFGbK,�4�a(!`����a}��� ��S�T��jR��-щ�Mސ�  �� PK     ! ��+  E   docProps/custom.xml �(�                                                                                                                                                                                                                                                                 ��]o�0��'�?D�7�GBt�	il����2�I���Qlhi��>�����eʕm��������SUgh�2z���H�&��n��0��k�K�a^��7ӏ�w���q
l�%���G��QYq��ہk)LSq��Cd�B	Xq�@��b<���:S���\��7:���҈+�����^o:�-~	��)9	_�|�Hp��2�#��-�Y�"�aLo�|�ϖ? �&�0м��7����3?@��$#C8���W�d.� �)���l�_j~(A���nT֏�5�]s�q�>Gol�IɺRn��u2f8c�$(�)C1Ry@,������qW_54-�P�=�g%S��t�upL1��g�dG鈦#���a�������Z����*�@���vE��u�w����7J4ƚ���S�Z�V����@\��x�:{����c�������3���{�
Ű I{��w��O���lW���Ѵ-�N�G�G!z�&�|�*���]��6G����'   �� PK     ! �k��   3     docMetadata/LabelInfo.xmlT�Mn� � �0v�X�����z��5?�!Q��w/�ݍ�4���t��<q�.řʓ��I����>��Jr�h���3��L��d������r!�y<n��Gγ�0@>g���ZN&����h�~;�W,`� ��gg�u�]7�A1Ѷ��Rtl���h�e�����Ǻ )	X�TǷ�һ��]��Ck����^�V�to5S\�j��j;��<���L����   �� PK-      ! �7�=�                     [Content_Types].xmlPK-      ! <]��/  s               �  _rels/.relsPK-      ! ʀ��  ߝ               1  word/document.xmlPK-      ! ��  9               #  word/_rels/document.xml.relsPK-      ! _���  �               r  word/footnotes.xmlPK-      ! ��TI�  �               N  word/endnotes.xmlPK-      ! ��g��  �                )   word/theme/theme1.xmlPK-      ! ���  �               .'  word/settings.xmlPK-      ! ?�S�  �~               I-  word/styles.xmlPK-      ! �eQ  �i               �:  word/webSettings.xmlPK-      ! fSJ<0  �               �?  word/fontTable.xmlPK-      ! �D  �               ;B  docProps/core.xmlPK-      ! ���  �               �D  docProps/app.xmlPK-      ! ��+  E               H  docProps/custom.xmlPK-      ! �k��   3               EK  docMetadata/LabelInfo.xmlPK      �  gL    
```

### Model card: License section (verbatim)

```text
Please see the [NSCLv1 license](./License.docx). <br>
```

## Family `apple/openelm`

- Representative repo: https://huggingface.co/apple/OpenELM-270M (2,472 downloads)
- Other repos: none
- HF license tags in family: apple-amlr
- Current atlas tier (pre-audit): E
- Card license_link: LICENSE
- Gated: no

### `LICENSE` (verbatim)
Source: https://huggingface.co/apple/OpenELM-270M/blob/main/LICENSE

```text
Disclaimer: IMPORTANT: This Apple Machine Learning Research Model is
specifically developed and released by Apple Inc. ("Apple") for the sole purpose
of scientific research of artificial intelligence and machine-learning
technology. “Apple Machine Learning Research Model” means the model, including
but not limited to algorithms, formulas, trained model weights, parameters,
configurations, checkpoints, and any related materials (including
documentation).

This Apple Machine Learning Research Model is provided to You by
Apple in consideration of your agreement to the following terms, and your use,
modification, creation of Model Derivatives, and or redistribution of the Apple
Machine Learning Research Model constitutes acceptance of this Agreement. If You
do not agree with these terms, please do not use, modify, create Model
Derivatives of, or distribute this Apple Machine Learning Research Model or
Model Derivatives.

* License Scope: In consideration of your agreement to abide by the following
  terms, and subject to these terms, Apple hereby grants you a personal,
  non-exclusive, worldwide, non-transferable, royalty-free, revocable, and
  limited license, to use, copy, modify, distribute, and create Model
  Derivatives (defined below) of the Apple Machine Learning Research Model
  exclusively for Research Purposes. You agree that any Model Derivatives You
  may create or that may be created for You will be limited to Research Purposes
  as well. “Research Purposes” means non-commercial scientific research and
  academic development activities, such as experimentation, analysis, testing
  conducted by You with the sole intent to advance scientific knowledge and
  research. “Research Purposes” does not include any commercial exploitation,
  product development or use in any commercial product or service.

* Distribution of Apple Machine Learning Research Model and Model Derivatives:
  If you choose to redistribute Apple Machine Learning Research Model or its
  Model Derivatives, you must provide a copy of this Agreement to such third
  party, and ensure that the following attribution notice be provided: “Apple
  Machine Learning Research Model is licensed under the Apple Machine Learning
  Research Model License Agreement.” Additionally, all Model Derivatives must
  clearly be identified as such, including disclosure of modifications and
  changes made to the Apple Machine Learning Research Model. The name,
  trademarks, service marks or logos of Apple may not be used to endorse or
  promote Model Derivatives or the relationship between You and Apple. “Model
  Derivatives” means any models or any other artifacts created by modifications,
  improvements, adaptations, alterations to the architecture, algorithm or
  training processes of the Apple Machine Learning Research Model, or by any
  retraining, fine-tuning of the Apple Machine Learning Research Model.

* No Other License: Except as expressly stated in this notice, no other rights
  or licenses, express or implied, are granted by Apple herein, including but
  not limited to any patent, trademark, and similar intellectual property rights
  worldwide that may be infringed by the Apple Machine Learning Research Model,
  the Model Derivatives or by other works in which the Apple Machine Learning
  Research Model may be incorporated.

* Compliance with Laws: Your use of Apple Machine Learning Research Model must
  be in compliance with all applicable laws and regulations.

* Term and Termination: The term of this Agreement will begin upon your
  acceptance of this Agreement or use of the Apple Machine Learning Research
  Model and will continue until terminated in accordance with the following
  terms. Apple may terminate this Agreement at any time if You are in breach of
  any term or condition of this Agreement. Upon termination of this Agreement,
  You must cease to use all Apple Machine Learning Research Models and Model
  Derivatives and permanently delete any copy thereof. Sections 3, 6 and 7 will
  survive termination.

* Disclaimer and Limitation of Liability: This Apple Machine Learning Research
  Model and any outputs generated by the Apple Machine Learning Research Model
  are provided on an “AS IS” basis. APPLE MAKES NO WARRANTIES, EXPRESS OR
  IMPLIED, INCLUDING WITHOUT LIMITATION THE IMPLIED WARRANTIES OF
  NON-INFRINGEMENT, MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE,
  REGARDING THE APPLE MACHINE LEARNING RESEARCH MODEL OR OUTPUTS GENERATED BY
  THE APPLE MACHINE LEARNING RESEARCH MODEL. You are solely responsible for
  determining the appropriateness of using or redistributing the Apple Machine
  Learning Research Model and any outputs of the Apple Machine Learning Research
  Model and assume any risks associated with Your use of the Apple Machine
  Learning Research Model and any output and results. IN NO EVENT SHALL APPLE BE
  LIABLE FOR ANY SPECIAL, INDIRECT, INCIDENTAL OR CONSEQUENTIAL DAMAGES ARISING
  IN ANY WAY OUT OF THE USE, REPRODUCTION, MODIFICATION AND/OR DISTRIBUTION OF
  THE APPLE MACHINE LEARNING RESEARCH MODEL AND ANY OUTPUTS OF THE APPLE MACHINE
  LEARNING RESEARCH MODEL, HOWEVER CAUSED AND WHETHER UNDER THEORY OF CONTRACT,
  TORT (INCLUDING NEGLIGENCE), STRICT LIABILITY OR OTHERWISE, EVEN IF APPLE HAS
  BEEN ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.

* Governing Law: This Agreement will be governed by and construed under the laws
  of the State of California without regard to its choice of law principles. The
  Convention on Contracts for the International Sale of Goods shall not apply to
  the Agreement except that the arbitration clause and any arbitration hereunder
  shall be governed by the Federal Arbitration Act, Chapters 1 and 2. 

Copyright (C) 2025 Apple Inc. All Rights Reserved.

```

## Family `realrebelai/lingbot-comfyui`

- Representative repo: https://huggingface.co/realrebelai/LingBot_ComfyUI (2,470 downloads)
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

## Family `coral-project/roest-v3-wav2vec2`

- Representative repo: https://huggingface.co/CoRal-project/roest-v3-wav2vec2-315m (2,459 downloads)
- Other repos: none
- HF license tags in family: openrail
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

