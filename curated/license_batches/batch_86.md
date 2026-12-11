# License batch 86 (2026-12-11)

> For each model family below, classify into tiers A-E per 03_license_tiers.md (strict policy: debatable cases take the more conservative tier with a treatment_note). For each, output YAML: family, license_name, tier, conditions (list: mau_cap, attribution, naming_restriction, aup, maas_restriction, region_exclusion, output_use_restriction, copyleft_scope, non_commercial), the verbatim clause (<= 2 sentences) driving each condition, effective use-case verdicts (internal_tool, saas, on_device, finetune_redistribute, api_resale: allowed / conditional / prohibited / unclear), treatment_note, and confidence. Mark anything ambiguous E.

## Family `drivendata/pasketti-phonetic`

- Representative repo: https://huggingface.co/drivendata/pasketti-phonetic (3,081 downloads)
- Other repos: none
- HF license tags in family: bigcode-openrail-m
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `bigscience/bloom-7b1`

- Representative repo: https://huggingface.co/bigscience/bloom-7b1 (3,069 downloads)
- Other repos: none
- HF license tags in family: bigscience-bloom-rail-1.0
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

### `LICENSE` (verbatim)
Source: https://huggingface.co/bigscience/bloom-7b1/blob/main/LICENSE

```text
BigScience RAIL License v1.0
dated May 19, 2022




This is a license (the “License”) between you (“You”) and the participants of BigScience (“Licensor”). Whereas the Apache 2.0 license was applicable to resources used to develop the Model, the licensing conditions have been modified for the access and distribution of the Model. This has been done to further BigScience’s aims of promoting not just open-access to its artifacts, but also a responsible use of these artifacts. Therefore, this Responsible AI License (RAIL)[1] aims at having an open and permissive character while striving for responsible use of the Model.


                                                                    Section  I:  PREAMBLE


BigScience is a collaborative open innovation project aimed at the responsible development and use of large multilingual datasets and Large Language Models (“LLM”), as well as, the documentation of best practices and tools stemming from this collaborative effort. Further, BigScience participants wish to promote collaboration and sharing of research artifacts - including the Model - for the benefit of society, pursuant to this License.


The development and use of LLMs, and broadly artificial intelligence (“AI”), does not come without concerns. The world has witnessed how just a few companies/institutions are able to develop LLMs, and moreover, how Natural Language Processing techniques might, in some instances, become a risk for the public in general. Concerns might come in many forms, from racial discrimination to the treatment of sensitive information. 


BigScience believes in the intersection between open and responsible AI development, thus, this License aims to strike a balance between both in order to enable responsible open-science for large language models and future NLP techniques. 
This License governs the use of the BigScience BLOOM models (and their derivatives) and is informed by both the BigScience Ethical Charter and the model cards associated with the BigScience BLOOM models. BigScience has set forth its Ethical Charter representing the values of  its community. Although the BigScience community does not aim to impose its values on potential users of this Model, it is determined to take tangible steps towards protecting the community from inappropriate uses of the work being developed by BigScience.
Furthermore, the model cards for the BigScience BLOOM models will inform the user about the limitations of the Model, and thus serves as the basis of some of the use-based restrictions in this License (See Part II).




NOW THEREFORE, You and Licensor agree as follows:


1. Definitions 


1. "License" shall mean the terms and conditions for use, reproduction, and Distribution as defined in this document.
2. “Data” means a collection of texts extracted from the BigScience Corpus used with the Model, including to train, pretrain, or otherwise evaluate the Model. The Data is not licensed under this License. The BigScience Corpus is a collection of existing sources of language data documented on the BigScience website.
3. “Output” means the results of operating a Model as embodied in informational content resulting therefrom.
4. “Model” means any accompanying machine-learning based assemblies (including checkpoints), consisting of learnt weights, parameters (including optimizer states), corresponding to the BigScience BLOOM model architecture as embodied in the Complementary Material, that have been trained or tuned, in whole or in part, on the Data using the Complementary Material. 
5. “Derivatives of the Model” means all modifications to the Model, works based on the Model, or any other model which is created or initialized by transfer of patterns of the weights, parameters, activations or output of the Model, to the other model, in order to cause the other model to perform similarly to the Model, including - but not limited to - distillation methods entailing the use of intermediate data representations or methods based on the generation of synthetic data by the Model for training the other model.
6. “Complementary Material” shall mean the accompanying source code and scripts used to define, run, load, benchmark or evaluate the Model, and used to prepare data for training or evaluation. This includes any accompanying documentation, tutorials, examples etc.
7. “Distribution” means any transmission, reproduction, publication or other sharing of the Model or Derivatives of the Model to a third party, including providing the Model as a hosted service made available by electronic or other remote means - e.g. API-based or web access. 
8. “Licensor” means the copyright owner or entity authorized by the copyright owner that is granting the License, including the persons or entities that may have rights in the Model and/or distributing the Model.
9. "You" (or "Your") shall mean an individual or Legal Entity exercising permissions granted by this License and/or making use of the Model for whichever purpose and in any field of use, including usage of the Model in an end-use application - e.g. chatbot, translator.
10. “Third Parties” means individuals or legal entities that are not under common control with Licensor or You.
11. "Contribution" shall mean any work of authorship, including the original version of the Model and any modifications or additions to that Model or Derivatives of the Model thereof, that is intentionally submitted to Licensor for inclusion in the Model by the copyright owner or by an individual or Legal Entity authorized to submit on behalf of the copyright owner. For the purposes of this definition, “submitted” means any form of electronic, verbal, or written communication sent to the Licensor or its representatives, including but not limited to communication on electronic mailing lists, source code control systems, and issue tracking systems that are managed by, or on behalf of, the Licensor for the purpose of discussing and improving the Model, but excluding communication that is conspicuously marked or otherwise designated in writing by the copyright owner as "Not a Contribution." 
12. "Contributor" shall mean Licensor and any individual or Legal Entity on behalf of whom a Contribution has been received by Licensor and subsequently incorporated within the Model.


                                              Section II:   INTELLECTUAL PROPERTY RIGHTS
Both copyright and patent grants apply to the Model, Derivatives of the Model and Complementary Material. The Model and Derivatives of the Model are subject to additional terms as described in Section III.
2. Grant of Copyright License. Subject to the terms and conditions of this License, each Contributor hereby grants to You a perpetual, worldwide, non-exclusive, no-charge, royalty-free, irrevocable copyright license to reproduce, prepare, publicly display, publicly perform, sublicense, and distribute the Complementary Material, the Model, and Derivatives of the Model.
3. Grant of Patent License. Subject to the terms and conditions of this License, each Contributor hereby grants to You a perpetual, worldwide, non-exclusive, no-charge, royalty-free, irrevocable (except as stated in this paragraph) patent license to make, have made, use, offer to sell, sell, import, and otherwise transfer the Model and the Complementary Material, where such license applies only to those patent claims licensable by such Contributor that are necessarily infringed by their Contribution(s) alone or by combination of their Contribution(s) with the Model to which such Contribution(s) was submitted. If You institute patent litigation against any entity (including a cross-claim or counterclaim in a lawsuit) alleging that the Model and/or Complementary Material or a Contribution incorporated within the Model and/or Complementary Material constitutes direct or contributory patent infringement, then any patent licenses granted to You under this License for the Model and/or Work shall terminate as of the date such litigation is filed.


Section III: CONDITIONS OF USAGE, DISTRIBUTION AND REDISTRIBUTION


4. Distribution and Redistribution. You may host for Third Party remote access purposes (e.g. software-as-a-service), reproduce and distribute copies of the Model or Derivatives of the Model thereof in any medium, with or without modifications, provided that You meet the following conditions:
1. Use-based restrictions as referenced in paragraph 5 MUST be included as an enforceable provision by You in any type of legal agreement (e.g. a license) governing the use and/or distribution of the Model or Derivatives of the Model, and You shall give notice to subsequent users You Distribute to, that the Model or Derivatives of the Model are subject to paragraph 5. This provision does not apply to the use of Complementary Material.
2. You must give any Third Party recipients of the Model or Derivatives of the Model a copy of this License; 
3. You must cause any modified files to carry prominent notices stating that You changed the files; 
4. You must retain all copyright, patent, trademark, and attribution notices excluding those notices that do not pertain to any part of the Model, Derivatives of the Model.
You may add Your own copyright statement to Your modifications and may provide additional or different license terms and conditions - respecting paragraph 4.a. - for use, reproduction, or Distribution of Your modifications, or for any such Derivatives of the Model as a whole, provided Your use, reproduction, and Distribution of the Model otherwise complies with the conditions stated in this License.
5. Use-based restrictions. The restrictions set forth in Attachment A are considered Use-based restrictions. Therefore You cannot use the Model and the Derivatives of the Model for the specified restricted uses. You may use the Model subject to this License, including only for lawful purposes and in accordance with the License. Use may include creating any content with, finetuning, updating, running, training, evaluating and/or reparametrizing the Model. You shall require all of Your users who use the Model or a Derivative of the Model to comply with the terms of this paragraph (paragraph 5). 
6.  The Output You Generate. Except as set forth herein, Licensor claims no rights in the Output You generate using the Model. You are accountable for the Output you generate and its subsequent uses. No use of the output can contravene any provision as stated in the License. 


Section IV: OTHER PROVISIONS
7. Updates and Runtime Restrictions. To the maximum extent permitted by law, Licensor reserves the right to restrict (remotely or otherwise) usage of the Model in violation of this License, update the Model through electronic means, or modify the Output of the Model based on updates. You shall undertake reasonable efforts to use the latest version of the Model.
8. Trademarks and related. Nothing in this License permits You to make use of Licensors’ trademarks, trade names, logos or to otherwise suggest endorsement or misrepresent the relationship between the parties; and any rights not expressly granted herein are reserved by the Licensors.
9. Disclaimer of Warranty. Unless required by applicable law or agreed to in writing, Licensor provides the Model and the Complementary Material (and each Contributor provides its Contributions) on an "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied, including, without limitation, any warranties or conditions of TITLE, NON-INFRINGEMENT, MERCHANTABILITY, or FITNESS FOR A PARTICULAR PURPOSE. You are solely responsible for determining the appropriateness of using or redistributing the Model, Derivatives of the Model, and the Complementary Material and assume any risks associated with Your exercise of permissions under this License.
10. Limitation of Liability. In no event and under no legal theory, whether in tort (including negligence), contract, or otherwise, unless required by applicable law (such as deliberate and grossly negligent acts) or agreed to in writing, shall any Contributor be liable to You for damages, including any direct, indirect, special, incidental, or consequential damages of any character arising as a result of this License or out of the use or inability to use the Model and the Complementary Material (including but not limited to damages for loss of goodwill, work stoppage, computer failure or malfunction, or any and all other commercial damages or losses), even if such Contributor has been advised of the possibility of such damages.
11. Accepting Warranty or Additional Liability. While redistributing the Model, Derivatives of the Model and the Complementary Material thereof, You may choose to offer, and charge a fee for, acceptance of support, warranty, indemnity, or other liability obligations and/or rights consistent with this License. However, in accepting such obligations, You may act only on Your own behalf and on Your sole responsibility, not on behalf of any other Contributor, and only if You agree to indemnify, defend, and hold each Contributor harmless for any liability incurred by, or claims asserted against, such Contributor by reason of your accepting any such warranty or additional liability.
12. If any provision of this License is held to be invalid, illegal or unenforceable, the remaining provisions shall be unaffected thereby and remain valid as if such provision had not been set forth herein.
END OF TERMS AND CONDITIONS




















































Attachment A
Use Restrictions
You agree not to use the Model or Derivatives of the Model:
1. In any way that violates any applicable national, federal, state, local or international law or regulation;
2. For the purpose of exploiting, harming or attempting to exploit or harm minors in any way;
3. To generate or disseminate verifiably false information with the purpose of harming others;
4. To generate or disseminate personal identifiable information that can be used to harm an individual;
5. To generate or disseminate information or content, in any context (e.g. posts, articles, tweets, chatbots or other kinds of automated bots) without expressly and intelligibly disclaiming that the text is machine generated; 
6. To defame, disparage or otherwise harass others;
7. To impersonate or attempt to impersonate others;
8. For fully automated decision making that adversely impacts an individual’s legal rights or otherwise creates or modifies a binding, enforceable obligation;
9. For any use intended to or which has the effect of discriminating against or harming individuals or groups based on online or offline social behavior or known or predicted personal or personality characteristics
10. To exploit any of the vulnerabilities of a specific group of persons based on their age, social, physical or mental characteristics, in order to materially distort the behavior of a person pertaining to that group in a manner that causes or is likely to cause that person or another person physical or psychological harm;
11. For any use intended to or which has the effect of discriminating against individuals or groups based on legally protected characteristics or categories;
12. To provide medical advice and medical results interpretation; 
13. To generate or disseminate information for the purpose to be used for administration of justice, law enforcement, immigraton or asylum processes, such as predicting an individual will commit fraud/crime commitment (e.g. by text profiling, drawing causal relationships between assertions made in documents, indiscriminate and arbitrarily-targeted use).


________________
[1] https://arxiv.org/pdf/2011.03116.pdf
```

## Family `nvidia/cuda-autocomplete`

- Representative repo: https://huggingface.co/nvidia/CUDA-Autocomplete (3,063 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

### Model card: License section (verbatim)

```text
Use of this model is governed by the [NVIDIA Open Model License Agreement](https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/).

Additional Information.For Qwen2.5-Coder-7B, [Apache License, Version 2.0](https://huggingface.co/Qwen/Qwen2.5-Coder-7B/blob/main/LICENSE).
```

## Family `nyralabs/crisperwhisper2.0-medium`

- Representative repo: https://huggingface.co/nyralabs/CrisperWhisper2.0_medium (3,063 downloads)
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

## Family `openchat/openchat-3.5-0106-gemma`

- Representative repo: https://huggingface.co/openchat/openchat-3.5-0106-gemma (3,015 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: https://ai.google.dev/gemma/terms
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `lightricks/ltx-video-0.9.7-distilled`

- Representative repo: https://huggingface.co/Lightricks/LTX-Video-0.9.7-distilled (3,010 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `llava-hf/vip-llava`

- Representative repo: https://huggingface.co/llava-hf/vip-llava-7b-hf (2,998 downloads)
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

## Family `slplab/wav2vec2-large-robust-l2-english-phoneme-recognition`

- Representative repo: https://huggingface.co/slplab/wav2vec2-large-robust-L2-english-phoneme-recognition (2,995 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `pritamdeka/pubmedbert-mnli-snli-scinli-scitail-mednli-stsb`

- Representative repo: https://huggingface.co/pritamdeka/PubMedBERT-mnli-snli-scinli-scitail-mednli-stsb (2,988 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `tomaarsen/mpnet`

- Representative repo: https://huggingface.co/tomaarsen/mpnet-base-nli-matryoshka (2,968 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

