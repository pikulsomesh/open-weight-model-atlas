# License batch 101 (2026-12-11)

> For each model family below, classify into tiers A-E per 03_license_tiers.md (strict policy: debatable cases take the more conservative tier with a treatment_note). For each, output YAML: family, license_name, tier, conditions (list: mau_cap, attribution, naming_restriction, aup, maas_restriction, region_exclusion, output_use_restriction, copyleft_scope, non_commercial), the verbatim clause (<= 2 sentences) driving each condition, effective use-case verdicts (internal_tool, saas, on_device, finetune_redistribute, api_resale: allowed / conditional / prohibited / unclear), treatment_note, and confidence. Mark anything ambiguous E.

## Family `nihui-szyl/h3-ncnn`

- Representative repo: https://huggingface.co/nihui-szyl/h3-ncnn (1,072 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/LICENSE
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `nvidia/nemotron-3-super`

- Representative repo: https://huggingface.co/nvidia/Nemotron-3-Super-120B-A12B-BF16-MTPv2 (1,063 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-nemotron-open-model-license/
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

### Model card: License section (verbatim)

```text
**Governing Download Terms:** Use of this model/checkpoint is governed by the [NVIDIA Nemotron Open Model License](https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-nemotron-open-model-license/).
```

## Family `lsx-uniwue/llammlein`

- Representative repo: https://huggingface.co/LSX-UniWue/LLaMmlein_7B (1,059 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

### `license.md` (verbatim)
Source: https://huggingface.co/LSX-UniWue/LLaMmlein_7B/blob/main/license.md

```text
~~~
Generated on: 2024-11-15 08:52:22.151000+00:00
License ID: 0b3ca1f8-7fa5-4733-ad10-b7f0399c0961
License Template Version: cfdfad24589013bace51f03eb06cb0f461bc12e5
~~~

### **LLäMmlein RESEARCH-ONLY RAIL-M**

Licensed Artifact(s):

- Model

The model has been trained on data from CommonCrawl, so their terms may apply: <https://commoncrawl.org/terms-of-use>

**Section I: PREAMBLE**

This Research-Only RAIL License is generally applicable to the Artifact(s) identified above.

For valuable consideration, You and Licensor agree as follows:

**1. Definitions**

(a) “**Application**” refers to a sequence of instructions or statements written in machine code language, including object code (that is the product of a compiler), binary code (data using a two-symbol system) or an intermediate language (such as register transfer language).

(b) “**Artifact**” refers to a software application (in either binary or source code format), Model, and/or Source Code, in accordance with what is specified above as the “Licensed Artifact”.

(c) ”**Contribution**" means any work, including any modifications or additions to an Artifact, that is intentionally submitted to Licensor for inclusion or incorporation in the Artifact directly or indirectly by the rights owner. For the purposes of this definition, “**submitted**” means any form of electronic, verbal, or written communication sent to the Licensor or its representatives, including but not limited to communication on electronic mailing lists, source code control systems, and issue tracking systems that are managed by, or on behalf of, the Licensor for the purpose of discussing, sharing and improving the Artifact, but excluding communication that is conspicuously marked or otherwise designated in writing by the contributor as "**Not a Contribution.**"

(d) "**Contributor**" means Licensor or any other individual or legal entity that creates or owns a Contribution that is added to or incorporated into an Artifact or its Derivative.

(e) **“Data”** means a collection of information and/or content extracted from the dataset used with a given Model, including to train, pretrain, or otherwise evaluate the Model. The Data is not licensed under this License.

(f) **“Derivative**” means a work derived from or based upon an Artifact, and includes all modified versions of such Artifact.

(g) **“Distribution”** means any transmission, reproduction, publication or other sharing of an Artifact or Derivative to a third party, including providing a hosted service incorporating the Artifact, which is made available by electronic or other remote means - e.g. API-based or web access.

(h) “**Harm**” includes but is not limited to physical, mental, psychological, financial and reputational damage, pain, or loss.

(i) "**License**" means the terms and conditions for use, reproduction, and Distribution as defined in this document.

(j) “**Licensor**” means the rights owner (by virtue of creation or documented transfer of ownership) or entity authorized by the rights owner (e.g., exclusive licensee) that is granting the rights in this License.

(k) “**Model**” means any machine-learning based assembly or assemblies (including checkpoints), consisting of learnt weights, parameters (including optimizer states), corresponding to the model architecture as embodied in the Source Code.

(l) **“Output”** means the results of operating a Model as embodied in informational content resulting therefrom.

(m) “**Permitted Purpose**” means for academic or research purposes only.

(n) “**Source Code**” means any collection of text written using human-readable programming language, including the code and scripts used to define, run, load, benchmark or evaluate a Model or any component thereof, and/or used to prepare data for training or evaluation, if any. Source Code includes any accompanying documentation, tutorials, examples, etc, if any. For clarity, the term “Source Code” as used in this License includes any and all Derivatives of such Source Code.

(o) “**Third Parties**” means individuals or legal entities that are not under common control with Licensor or You.

(p) **“Use”** includes accessing, using, copying, modifying, and/or distributing an Artifact; in connection with a Model as Artifact, Use also includes creating content, fine-tuning, updating, running, training, evaluating and/or re-parametrizing such Model.

(q) "**You**" (or "**Your**") means an individual or legal entity receiving and exercising permissions granted by this License and/or making use of the Artifact for permitted purposes and in any permitted field of use, including usage of the Artifact in an end-use application - e.g. chatbot, translator, image generator, etc.

**Section II: INTELLECTUAL PROPERTY RIGHTS**

Both copyright and patent grants may apply to the Artifact. The Artifact is subject to additional terms as described in Section III below, which govern the use of the Artifact in the event that Section II is held unenforceable or inapplicable.

**2. Grant of Copyright License**. Conditioned upon compliance with Section III below and subject to the terms and conditions of this License, each Contributor hereby grants to You, only in connection with the Permitted Purpose, a worldwide, non-exclusive, royalty-free copyright license to reproduce, use, publicly display, publicly perform, sublicense, and distribute the Artifact and Derivatives thereof.

**3. Grant of Patent License**. Conditioned upon compliance with Section III below and subject to the terms and conditions of this License, and only where and as applicable, each Contributor hereby grants to You, only in connection with the Permitted Purpose, a worldwide, non-exclusive, royalty-free, irrevocable (except as stated in this paragraph) patent license to make, have made, use, sell, offer to sell, import, and otherwise transfer the Artifact where such license applies only to those patent claims licensable by such Contributor that are necessarily infringed by their Contribution(s) alone or by combination of their Contribution(s) with the Artifact to which such Contribution(s) was submitted. If You institute patent litigation against any entity (including a cross-claim or counterclaim in a lawsuit) alleging that the Artifact and/or a Contribution incorporated within the Artifact constitutes direct or contributory patent infringement, then any patent licenses granted to You under this License in connection with the Artifact shall terminate as of the date such litigation is asserted or filed.

Licensor and Contributor each have the right to grant the licenses above.

**Section III: CONDITIONS OF USAGE, DISTRIBUTION AND REDISTRIBUTION**

**4. Use-based restrictions.** The restrictions set forth in Attachment A are mandatory Use-based restrictions. Therefore You may not Use the Artifact in violation of such restrictions. You may Use the Artifact only subject to this License. You shall require all of Your users who use the Artifact or its Derivative to comply with the terms of this paragraph and only for the Permitted Purpose.

**5. The Output You Generate with a Model (as Artfact).** Except as set forth herein, Licensor claims no rights in the Output You generate. You are accountable for the Output You generate and its subsequent uses. No use of the Output may contravene any provision as stated in this License.

**6. Distribution and Redistribution**. You may host for Third Party remote access purposes (e.g. software-as-a-service), reproduce and distribute copies of the Artifact or its Derivatives in any medium, with or without modifications, provided that You meet the following conditions:

1. Use-based restrictions in paragraph 4 MUST be included as a condition precedent to effect any type of legal agreement (e.g. a license) governing the use and/or distribution of the Artifact or its Derivatives, and You shall give such notice to any subsequent Third Party recipients;
2. You shall give any Third Party recipients of the Artifact or its Derivatives a copy of this License;
3. You shall cause any modified files to carry prominent notices stating that You changed the files;
4. You shall retain all copyright, patent, trademark, and attribution notices excluding those notices that do not pertain to any part of the Artifact or its Derivatives.
5. You and any Third Party recipients of the Artifact or its Derivative shall adhere to the Permitted Purpose.

You may add Your own copyright statement to Your modifications and may provide additional or different license terms and conditions with respect to paragraph **6.1.,** to govern the use, reproduction, or Distribution of Your modifications, or for any Derivative, **provided that** Your use, reproduction, and Distribution of the Artifact or its Derivative otherwise complies with the conditions stated in this License. In other words, the Use-based restrictions in Attachment A form the minimum set of terms for You to license to Third Parties any Artifact or its Derivative, but You may add more restrictive terms if You deem it necessary.

**Section IV: OTHER PROVISIONS**

**7. Updates and Runtime Restrictions.** To the maximum extent permitted by law, Licensor reserves the right to restrict (remotely or otherwise) usage of the Artifact in violation of this License or update the Artifact through electronic means.

**8. Trademarks and related.** Nothing in this License permits You to make use of Licensors’ trademarks, trade names, logos or to otherwise suggest endorsement or misrepresent the relationship between the parties; and any rights not expressly granted herein are reserved by the Licensors.

**9. Disclaimer of Warranty**. Unless required by applicable law or agreed to in writing, Licensor provides the Artifact (and each Contributor provides its Contributions) on an "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied, including, without limitation, any warranties or conditions of TITLE, NON-INFRINGEMENT, MERCHANTABILITY, or FITNESS FOR A PARTICULAR PURPOSE. You are solely responsible for determining the appropriateness of using the Artifact, and assume any risks associated with Your exercise of permissions under this License.

**10. Limitation of Liability**. In no event and under no legal theory, whether in tort (including negligence), contract, or otherwise, unless required by applicable law (such as deliberate and grossly negligent acts) or agreed to in writing, shall any Contributor be liable to You for damages, including any direct, indirect, special, incidental, or consequential damages of any character arising as a result of this License or out of the use or inability to use the Artifact (including but not limited to damages for loss of goodwill, work stoppage, computer failure or malfunction, or any and all other commercial damages or losses), even if such Contributor has been advised of the possibility of such damages.

**11.** If any provision of this License is held to be invalid, illegal or unenforceable, the remaining provisions shall be unaffected thereby and remain valid as if such provision had not been set forth herein.

**12.** **Term and Termination.** The term of this License will commence upon the earlier of (a) Your acceptance of this License or (b) accessing the Artifact; and will continue in full force and effect until terminated in accordance with the terms and conditions herein. Licensor may terminate this License if You are in breach of any term or condition of this Agreement. Upon termination of this Agreement, You shall delete and cease use of the Artifact. Section 10 shall survive the termination of this License.

END OF TERMS AND CONDITIONS

**Attachment A**

### **USE RESTRICTIONS**

You agree not to use the Artifact or its Derivatives in any of the following ways:

1. Discrimination

   (a) To discriminate or exploit individuals or groups based on legally protected characteristics and/or vulnerabilities.

   (b) For purposes of administration of justice, law enforcement, immigration, or asylum processes, such as predicting that a natural person will commit a crime or the likelihood thereof.

   (c) To engage in, promote, incite, or facilitate discrimination or other unlawful or harmful conduct in the provision of employment, employment benefits, credit, housing, or other essential goods and services.

2. Military

   (a) For weaponry or warfare.

3. Legal

   (a) To engage or enable fully automated decision-making that adversely impacts a natural person\'s legal rights without expressly and intelligibly disclosing the impact to such natural person and providing an appeal process.

   (b) To engage or enable fully automated decision-making that creates, modifies or terminates a binding, enforceable obligation between entities; whether these include natural persons or not.

4. Disinformation

   (a) To create, present or disseminate verifiably false or misleading information for economic gain or to intentionally deceive the public, including creating false impersonations of natural persons.

   (b) To synthesize or modify a natural person\'s appearance, voice, or other individual characteristics, unless prior informed consent of said natural person is obtained.

   (c) To autonomously interact with a natural person, in text or audio format, unless disclosure and consent is given prior to interaction that the system engaging in the interaction is not a natural person.

   (d) To defame or harm a natural person\'s reputation, such as by generating, creating, promoting, or spreading defamatory content (statements, images, or other content).

5. Privacy

   (a) To utilize personal information to infer additional personal information about a natural person, including but not limited to legally protected characteristics, vulnerabilities or categories; unless informed consent from the data subject to collect said inferred personal information for a stated purpose and defined duration is received.

6. Health

   (a) To provide medical advice or make clinical decisions without necessary (external) accreditation of the system; unless the use is (i) in an internal research context with independent and accountable oversight and/or (ii) with medical professional oversight that is accompanied by any related compulsory certification and/or safety/quality standard for the implementation of the technology.

7. General

   (a) To defame, disparage or otherwise harass others.

   (b) To Intentionally deceive or mislead others, including failing to appropriately disclose to end users any known dangers of your system.

```

### Model card: License section (verbatim)

```text
We release the LLäMmlein models under a research-only RAIL-M license. See [license.md](./license.md) for details.
[Data Take Down](https://www.informatik.uni-wuerzburg.de/datascience/projects/nlp/llammlein/)
```

## Family `google/t5gemma-s-s-ul2`

- Representative repo: https://huggingface.co/google/t5gemma-s-s-ul2 (1,051 downloads)
- Other repos: none
- HF license tags in family: gemma
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: yes

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `fabriciocarraro/lfm3`

- Representative repo: https://huggingface.co/fabriciocarraro/LFM3-1.7B-BR (1,049 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: LICENSE
- Gated: no

### `LICENSE` (verbatim)
Source: https://huggingface.co/fabriciocarraro/LFM3-1.7B-BR/blob/main/LICENSE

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
This model is a Derivative Work of LFM3-1.7B, distributed under the **LFM Open License v1.0** (the `LICENSE` file is the base model's, unchanged). Commercial use is licensed only for entities with annual revenue under US$10M. Only `model.safetensors` was modified. No training data is redistributed here.
```

## Family `nbailab/borealis-embed`

- Representative repo: https://huggingface.co/NbAiLab/borealis-embed-212m (1,046 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: https://huggingface.co/NbAiLab/borealis-embed-212m/blob/main/LICENSE
- Gated: no

### `LICENSE` (verbatim)
Source: https://huggingface.co/NbAiLab/borealis-embed-212m/blob/main/LICENSE

```text
                               NB-License
                         Version 1.0, June 2026
                        https://ai.nb.no/license/

This license (henceforth: NB-license) establishes terms and conditions for use
of Borealis models with the following copyright notice: Borealis Copyright 2026
Nasjonalbiblioteket.

This model is a fine-tuned derivative of Gemma 3, licensed under the Gemma Terms
of Use. The original model is available from Google at
https://deepmind.google/models/gemma/gemma-3/. Modifications, fine-tuning, and
subsequent derivative works are distributed under the NB-license. The original
Gemma Terms of Use notices, disclaimers, attribution, and use restrictions
remain fully intact and are provided at https://ai.google.dev/gemma/terms. The
additional usage restrictions apply only to our derivative work.

1. Definitions.

- "License" means the terms and conditions for use, reproduction, and
Distribution as defined in this document.

- "Licensor" means the copyright owner or entity authorized by the copyright
owner that is granting the License, including the persons or entities that may
have rights in the Model and/or distributing the Model.

- "You" (or "Your") means an individual or Legal Entity exercising permissions
granted by this License and/or making use of the Model for whichever purpose and
in any field of use, including usage of the Model in an end-use application -
e.g. chatbot, translator, image generator.

- "Third Parties" means individuals or legal entities that are not under common
control with Licensor or You.

- "Data" means a collection of information and/or content extracted from the
dataset used with the Model, including to train, pretrain, or otherwise evaluate
the Model. The Data is not licensed under this License.

- "Output" means the results of operating a Model as embodied in informational
content resulting therefrom.

- "Model" means any accompanying machine-learning based assemblies (including
checkpoints), consisting of learnt weights, parameters (including optimizer
states), corresponding to the model architecture as embodied in the
Complementary Material, that have been trained or tuned, in whole or in part on
the Data, using the Complementary Material.

- "Derivatives of the Model" means all modifications to the Model, works based
on the Model, or any other model which is created or initialized by transfer of
patterns of the weights, parameters, activations or output of the Model, to the
other model, in order to cause the other model to perform similarly to the
Model, including - but not limited to - distillation methods entailing the use
of intermediate data representations or methods based on the generation of
synthetic data by the Model for training the other model.

- "Complementary Material" means the accompanying source code and scripts used
to define, run, load, benchmark or evaluate the Model, and used to prepare data
for training or evaluation, if any. This includes any accompanying
documentation, tutorials, examples, etc, if any.

- "Distribution" means any transmission, reproduction, publication or other
sharing of the Model or Derivatives of the Model to a third party, including
providing the Model as a hosted service made available by electronic or other
remote means - e.g. API-based or web access.

- “Use” includes accessing and utilizing a Model or Derivates of a Model,  which
may also include creating content, fine-tuning, updating, running, training,
evaluating and/or re-parametrizing such Model or Derivates of a Model.

- "Contribution" means any work of authorship, including the original version of
the Model and any modifications or additions to that Model or Derivatives of the
Model thereof, that is intentionally submitted to Licensor for inclusion in the
Model.

- "Contributor" means Licensor and any individual or Legal Entity on behalf of
whom a Contribution has been received by Licensor and subsequently incorporated
within the Model.

2. Grant of License.

Subject to the terms and conditions of this License, each Contributor hereby
grants to You a time-unlimited, worldwide, non-exclusive, no-charge, royalty-
free license to use, make, have made, reproduce, prepare derivatives of the
model, publicly display, publicly perform, sublicense, offer to sell, sell,
import and otherwise transfer or distribute the model and derivatives of the
model.

3. Redistribution

You may reproduce and distribute copies of the model or derivatives of the model
in any medium, with or without modifications, provided that You meet the
following conditions: (a) You must give any other recipients of the model or
derivatives of the model a copy of this License; and (b) You must retain all
copyright notices in any redistribution of the model or derivatives of the
model, excluding those notices that do not pertain to any part of a derivative
of the model; and (c) You must include the use-based restrictions in section 4
as a condition precedent to effect any type of legal agreement (e.g. a license)
governing the use and/or distribution of the model or its Derivatives, and give
such notice to any subsequent Third Party recipients;

4. Use-based Restrictions.

You can only use the Model in compliance with the following conditions:

(a) You must comply with applicable laws and regulations.

(b) You must not use the model to intentionally recreate material from the
training data, whether protected by intellectual property rights or as personal
data

(c) Neither the name of the National library nor the names of creators or
publishers of training data may be used to endorse or promote products derived
from this model without specific prior written permission.

(d) You must not use the Model or its outputs, to provide end-user services
whose primary purpose is to summarize, restate, copy, or otherwise replace
services for access to the press publications licensed as training data, unless you have a separate agreement with the
copyright holders. This includes, but is not limited to, services that provide
users with functional substitutes for access to the original press content.

5. Outputs.

Except as set forth herein, Licensor claims no rights in the Output You generate
with a model. You are accountable for the Output You generate and its subsequent
uses. No use of the Output may contravene any provision as stated in this
License, hereunder section 4 on use-based restrictions.

6. Disclaimer of Warranty.

Unless required by applicable law or agreed to in writing, Licensor provides the
Work (and each Contributor provides its Contributions) on an "AS IS" BASIS,
WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied,
including, without limitation, any warranties or conditions of TITLE, NON-
INFRINGEMENT, MERCHANTABILITY, or FITNESS FOR A PARTICULAR PURPOSE. You are
solely responsible for determining the appropriateness of using or
redistributing the Work and assume any risks associated with Your exercise of
permissions under this License. The Licensor makes no representations or
warranties that the Model or its Output will be free from factual inaccuracies,
biases, or potential misinterpretation of the underlying training data. You are
solely responsible for ensuring that any use of the Model adheres to applicable
legal and ethical standards.

7. Limitation of Liability.

In no event and under no legal theory, whether in tort (including negligence),
contract, or otherwise, unless required by applicable law (such as deliberate
and grossly negligent acts) or agreed to in writing, shall any Contributor be
liable to You for damages, including any direct, indirect, special, incidental,
or consequential damages of any character arising as a result of this License or
out of the use or inability to use the Work (including but not limited to
damages for loss of goodwill, work stoppage, computer failure or malfunction, or
any and all other commercial damages or losses), even if such Contributor has
been advised of the possibility of such damages.

8. Accepting Warranty or Additional Liability.

While redistributing the Work or Derivative Works thereof, You may choose to
offer, and charge a fee for, acceptance of support, warranty, indemnity, or
other liability obligations and/or rights consistent with this License. However,
in accepting such obligations, You may act only on Your own behalf and on Your
sole responsibility, not on behalf of any other Contributor, and only if You
agree to indemnify, defend, and hold each Contributor harmless for any liability
incurred by, or claims asserted against, such Contributor by reason of your
accepting any such warranty or additional liability.

9. Term and Termination.

The term of this Agreement will commence upon your acceptance of this Agreement
and will continue in full force and effect until terminated in accordance with
the terms and conditions herein. Licensor may terminate this Agreement if you
are in breach of any term or condition of this Agreement. Upon termination of
this Agreement, you shall cease use of the licensed model. Section 7 shall
survive the termination of this Agreement. Termination of the agreement does not
affect your continued rights to use parts of the model the licensed model was
based on (if warm trained) under its original license.

10. Governing Law and Jurisdiction.

This Agreement will be governed and construed under the laws of Norway. The Oslo
District Court shall have exclusive jurisdiction of any dispute arising out of
this Agreement.

```

### `LICENSE_FAQ.pdf` (verbatim, truncated)
Source: https://huggingface.co/NbAiLab/borealis-embed-212m/blob/main/LICENSE_FAQ.pdf

```text
%PDF-1.7
%����
1 0 obj
<</Type/Catalog/Pages 2 0 R/Lang(en) /StructTreeRoot 28 0 R/Outlines 22 0 R/MarkInfo<</Marked true>>/Metadata 86 0 R/ViewerPreferences 87 0 R>>
endobj
2 0 obj
<</Type/Pages/Count 2/Kids[ 3 0 R 17 0 R] >>
endobj
3 0 obj
<</Type/Page/Parent 2 0 R/Resources<</Font<</F1 5 0 R/F2 12 0 R/F3 14 0 R>>/ExtGState<</GS10 10 0 R/GS11 11 0 R>>/ProcSet[/PDF/Text/ImageB/ImageC/ImageI] >>/Annots[ 16 0 R] /MediaBox[ 0 0 595.25 842] /Contents 4 0 R/Group<</Type/Group/S/Transparency/CS/DeviceRGB>>/Tabs/S/StructParents 0>>
endobj
4 0 obj
<</Filter/FlateDecode/Length 3105>>
stream
x��\[o�8~���Gk0�E�F-
/�6-f�ә�(�<8�$��V6v:���ěH[��h,ɔxxn��E�f����͛ٯ�~y%�.vw�d��~��������迗	J�?J�(��*G$�hF����ŗ������������n6���K"�	*�<*�Uet�e�>~�It�g���)nN?^^|}�$��<��g��i�>i1�ś$}_�1��ӷsB�'��\�^�sL�'N�z�!�,�')������9��8L��xלc\�yrM�$��7���ݜ����?./�/�uy�|#6�ҬD��pK�h��D����Ȕ$>S�i���$!�$C("cQ�P�%��>��l�f1�.�<��l���,c�6_���^]�#aО-b9F��������Y�o��o�a���b\Njm�(&���a����pE��6�l��_Z����P�/MrD��}Q�y�kCl�I�I�3��H�G�7�����/9R���n+!{C�^��jD�aTz�39M�2�n�����qE���g���si����\�e�{����y�����87���d�@��݂�h=B-e}�#�)�T7�d��/�U�z,1�R��M'�pC½IwfRx��uh�j��G�-��ٴ�ՈOd�0�`p��UyG� �&��N:�5�ny��2��I4[��׾R<�?lu, ;HZ��Ǎ�y:�f^�(�Τ�D�pR����BI�6����Mi�|��o ��}\05��^p |A�
L.�i@��?��E�mOq
��W�@�Xb�����/ƃ��z#�iJ͑[Эz�揄��}�ju���������t�}i�-Ƣ(IP����R�H�>
����ڄ�V����t�a�Dm'����dW=��|��JH� �ey?��"���5�1�뛅&	�n�ٶ|��V�)�듄�i�rs�0d%!ƢQ�p���;oPJ���8.%~W¶@��w#4��i�rVFԡS�V���- ��à��$�����}�19f@�mҔb�H�x�{@�n�j�n��|5@��>;>�6����^��+��j�Z���є��.�����j�ɂN�k���
�>jjK���py*<ox��dT�o���=?о
���"�vʑ�N���~P���E� �A�H5R0�s�*�S#<Y�8C��>Ȉ�?�3>�[�C�HA@u2a8tpPR��PJt�V.���Iʡ��)5�[5��_V���U��ʊssIc�?�"sq�$6�=��^s%�6zl�
���
:�0�I�Y��vo
��񒧸,3/Sm�83Z-�K���)c<u1�Ѕs�U�"$9u!h5';2�����:�Sy�]@��#ɼD)�
0�g"S�Nò��Ӷ�@�#A��텆�Y� �v���Y	h�+A���S�T�ߨ����K�f'!���=� �W��E���Ы�o] ~�US�إ�8��F���jL�����q#k��w�V.Rj�=+ޏ��iΑ�;r;n��\�������'�Q�G7K���5۵����mog�L١,���!t��uKJ�����JG�a�/�O�b����~{˺Qp= v�LHV������h��٫�L���헏2S���Q�uf�#V>����dZhO�X��iUL�.z<�]�m��'���c� �L�md0 ��ɀi�uǙ.sld�ɣ��j5�i�܂�&���"�%����)Vp'�j�	�G���9<w��6�*�e��[C\���6�43K���}d�H9��	�b;��.y���#��K�[.I~���1�s=<��`���K]� |��qZ�.��C�X�� ���q���F�Dm�R%U���QP1�c	���;�y����K�0#h�8g����Y"���즳ִ<Mg�B��q+eq�[.@i��*������9��(��M�>)P�G���qFy��`=ܖ�M-���*e��q��kl�F�z�J�.��-p�Jo�k��X��fGhwcT�Z:��Og�]�C����%�33>��s�d)ܥa��wقe���jWJ�Bg����ʈ.uk��?�J�q�ot�["��#�>��Y��r������Τ���-*�ѵi��%��.6�b���<�-b[���)�Y����B`��[TB=k
����?�BU?���BǴZK|R6��ݴ#3p>{����m�zx���D Φ�����>j��Fj�|����2����M�
�,�NP@�� ��Su'D���)�(:����`@x���0���ka�Ӫ� �{�d��G"[dW��fH&�g~���p����\�Gy��)`��8CT� ���� ��f���<18��>vyn��S��2�_ cug���ۯ����x���ii��7��̿�:�ߟ*�~s-fzQ�L�`Hi@	Bn�.�/�����0!�4�NZP&p����*���*��0�0ڗ��ř{��.��zؠ��'�'�e��;}�?24"#�m'�ΣQ�l�yA�o���y�򎣞2���S���柎L�ڕ����w[ڣ�y��jw�,V���B�O��"��)#��xp���vT��Nƣ��ٹKU±�:Z_�-
�s����f_h4V�(�kc5���ѹo��"M�%-��4��1X8�ˊ��4t�0LsˆR��g�\�o��u����!X���U����[���^Ey��P~������Uધ���>6����pX,�׫���>����ק������nqx�w��/�~�C]��(&8�/����d�1|լ���xb8A9̵���m�,췔l�/��!Hw�n{s�����${����5G�⚃�����<q�3�ٌ'�^
���?؟����3�L��:����L������[n�5{\zo�`
����O�<Q������U����c�g�}k
h���|t����,(j�V�_DuE��8u̱��x}����͛&?`Ե�I���tv��3���l$C��"%���߮)����+�?\���ơf���W�;�=�ܶQjw;��۰=�"�B�I���:e�
endstream
endobj
5 0 obj
<</Type/Font/Subtype/Type0/BaseFont/BCDEEE+AptosDisplay/Encoding/Identity-H/DescendantFonts 6 0 R/ToUnicode 78 0 R>>
endobj
6 0 obj
[ 7 0 R] 
endobj
7 0 obj
<</BaseFont/BCDEEE+AptosDisplay/Subtype/CIDFontType2/Type/Font/CIDToGIDMap/Identity/DW 1000/CIDSystemInfo 8 0 R/FontDescriptor 9 0 R/W 80 0 R>>
endobj
8 0 obj
<</Ordering(Identity) /Registry(Adobe) /Supplement 0>>
endobj
9 0 obj
<</Type/FontDescriptor/FontName/BCDEEE+AptosDisplay/Flags 32/ItalicAngle 0/Ascent 939/Descent -282/CapHeight 939/AvgWidth 540/MaxWidth 1672/FontWeight 400/XHeight 250/StemV 54/FontBBox[ -503 -282 1169 939] /FontFile2 79 0 R>>
endobj
10 0 obj
<</Type/ExtGState/BM/Normal/ca 1>>
endobj
11 0 obj
<</Type/ExtGState/BM/Normal/CA 1>>
endobj
12 0 obj
<</Type/Font/Subtype/TrueType/Name/F2/BaseFont/BCDFEE+AptosDisplay/Encoding/WinAnsiEncoding/FontDescriptor 13 0 R/FirstChar 32/LastChar 121/Widths 81 0 R>>
endobj
13 0 obj
<</Type/FontDescriptor/FontName/BCDFEE+AptosDisplay/Flags 32/ItalicAngle 0/Ascent 939/Descent -282/CapHeight 939/AvgWidth 540/MaxWidth 1672/FontWeight 400/XHeight 250/StemV 54/FontBBox[ -503 -282 1169 939] /FontFile2 79 0 R>>
endobj
14 0 obj
<</Type/Font/Subtype/TrueType/Name/F3/BaseFont/BCDGEE+ArialMT/Encoding/WinAnsiEncoding/FontDescriptor 15 0 R/FirstChar 32/LastChar 121/Widths 82 0 R>>
endobj
15 0 obj
<</Type/FontDescriptor/FontName/BCDGEE+ArialMT/Flags 32/ItalicAngle 0/Ascent 905/Descent -210/CapHeight 728/AvgWidth 441/MaxWidth 2665/FontWeight 400/XHeight 250/Leading 33/StemV 44/FontBBox[ -665 -210 2000 728] /FontFile2 83 0 R>>
endobj
16 0 obj
<</Subtype/Link/Rect[ 295.42 460.4 303.81 474.95] /BS<</W 0>>/F 4/Dest[ 3 0 R/XYZ 68 82 0] /StructParent 1>>
endobj
17 0 obj
<</Type/Page/Parent 2 0 R/Resources<</Font<</F3 14 0 R/F4 19 0 R/F2 12 0 R>>/ExtGState<</GS10 10 0 R/GS11 11 0 R>>/ProcSet[/PDF/Text/ImageB/ImageC/ImageI] >>/MediaBox[ 0 0 595.25 842] /Contents 18 0 R/Group<</Type/Group/S/Transparency/CS/DeviceRGB>>/Tabs/S/StructParents 2>>
endobj
18 0 obj
<</Filter/FlateDecode/Length 4105>>
stream
x��]�o7�n���~��f�o�.i/Hq�.�"�Y�����fm���o�%9Crf�V���+i�����ۻ�m��7�|���${����M2��^�z1�����w/�?�ϲ4���m�dI��ҼJ�2O>m��~�Kr{~������?�D�����L��e�H�,m�*i�,]4�嶿��[�%7]���f�*��W�g�f�����m��b�̫���E9� ���y�/ܪ�� ��4���Ǽ��>�GѥN��������ߝ������{�qx����A�����>�kr�����=�}~�%˫*�1��4o�ǩE�V�@{9ť�|7W�GoA��W���,��2\�V�(ƛ+�m�����^q�<00�\�8<.B;��`�X����"M_��J#�e��y���$}@�b��5��j`Oϼ�o�85?;}Ų�x�����gHfo�7��˂��'fE�
�51զ��qvh�{[�����G�"KEAӔ\�����r�n��dâf��M�<ϴ"R�td"����UTy��
2P���g��92vߘc�(�2��5��a�\���_����$*u�����m�mS!�&d
2ʦ\���S=ٟ�Ɛ��܂��^ZO��+�	@��q�w�b�sQ���@d�iV7��&1���G�$xj�9����`�eD �1�y���vnp����C4�� n�7�݀} �՝����|�Ѻ(5�H���'�vp��a�ȝGhhڱcD�n�/�^(L��"����fB�[)��[��[���B0j�j���ѓՠ� u�B�(��]�{ޅ��ڈ� 1[�����lK9�����e�e���:�1��¬��%Flcb�<�Q9����"�o�r!a9nD��W%;���Y��l���\����޹�ػ��
�0%I��:��<c��sp�66�����J�q�l��o�)��ǗI�&ĉRuۦa)EP~*��"-�����E�КC�܁ݘ�9� Aa㵔�}�_�L���Ll1��y[6�U=�<j�`�� ����S��X��e��G M��#!�=Y]��"ht^|�qMνY¥u��t��G�ʸ���q��j����aM���{w:�p���hȂ*o����[m|�B����Q���.s�hXs*�r2b��3H1�,�]$f�+���%eX��(b�!�qo=
|�e���ח;� ����~�FSJ@P�H� 2�͋DBE��*"�.Ң��72�`Z�@�1h����{#Î���" ���_�%}�{gr��r�~Di|��9U��邉����1�A�@�A��q ˺�������|�H޶�U>o������B��J^ؽ�a@�&�����̸�I&�^��dDTi��?��?�"ו�,��G����ƕ]AN�3�p�w��]���ךX?��%��*�EZr+��	4	V�H��Û���8�2S#�3>�=9���2���j܎�x��e9O�����i�
eH%�>��i���b'/1CѪ�#�D�DL��Q�.SQ
��q'�&x#LƬY+o��ݙx�I�ĖȪ�SA%|Ff��i4zD�+��(!�$��\��y/�*&V�oB��0z������]�G4�^��rڈ����r�z@Kcd� `y �N��`����L7�	ɺ�Dɺ�j(e�@Qy*��<��x�ڪ���U�CAR\as��#Ⱥ�hza\嵎�jo�>t�(XÆ��֡8����o�s�AL4�{��@~��Q]�f#oSA�К�����AT6݃�4 l��s�T�J�3ߒ���?�`z�ےD��oA����P�p�օTt���0�I(P���	u ND�K�(���n�q� �E���l�F�>w(v�0����y��w�O��e��C�b�Շ��E8GO�fROĴ� ���3-r�������!��GyĖ�R&,���Z�gOW6j��ð�����l!<���N.�F�+��r��Y��|U�*�Db#��t�?����Q�>�|�%!�o |q��Ɲ��2'"o�v�:&��/G<�z�^E �,�f��o���O#\�'�l|A
��ȍ	1n܌- !=B�e�
��Wzy��s�!���9����2����RmM���Z�#�ʒ�
�_t����"�d͐��h�(�"�^�@@1o=H������0(��U�d\��Gr�r��.�
Ի��!$���(S�Y{���{��N$G@O�L�#5m���F�H��o�fo�-Nmâ��H��b48�.e��� �������Q�暤�� �Pt��0�"S;s@���Y�϶�ʮ,�%�ȉaL���	�@Ė�"�;�ژ�/�d�a�@T����dY�IUO�q�'Jߕ���黨����	�����l�HEզU�5�[����`��� JC��pq;D)��Ls�/���@�A�g���F0�$�Pj��e�����s����T����A�޴�ކ�����@1lt� �'q�2R(��[g�H���`w(����=U�5�8��v�;. ����qįBd_���l�c�SG�R�{�ڪ�V<�V�P��'� ����&!��9�~1�&+�ON����R(�������,$Vo��6�CP�ܣ�dQg3WF��/uݤ"��5z&���9ם�꫞���u����Y��A^�؋�>��r[���i�vK�_���M<����&eKIw���eL��x�ojCM���]�*�snJ�����.>X�_g�h����G��1x��0�c�SaGź�I5��W�h�����{�7��'����OGU�U[���n��	��%����3G%����;C�
x�Eg�Ľ}e7V�u!a�j7M��/}^H��c�C�B�͐��#d�>�
�C# L�T�5�&�|�Q�����J����H��Td~d����b#eY+`b:�=���*KZ1.�/TU�m�
���Cu���]�+�o�9�w �|w������Hf	bn�jٌ�D[o��g��S\7�@m�F_�e�0W�c>��F����+;�n�8�Xݛ��N�H�U�����P��(��"n�S���	I�M+�T�ܸ1��D.�r���� s��~�ѴA0��ţvѤ�j$��R��9�j6��(���+��ш�!�80���}O) NoDD��A|
�"�	�Hϳ2�=��5�����1l�y&IY��טq���8�Sq�m$C� �}򺒝[#Uv��}�+�'>@c����ťH5�5�rq�������"���/���I�*�O�p�,$ �.��N�ᆿj�����OLd�o�sb2�lޜ�l�W��(j���<5I����Ly�gۻ��6�tC��E���\�G�_�^�?������խԅ��<���M����:\���[:��yl�<������b�[ot�}�M��P�������|�#��A/+t����Û?�w���f*�\�a�+�Z��'�壹��oGo�0UV�e{��L�ũ�;S��c�Nu��h��OI?[_�1}��2s+�yG�?F�`3=nи¾�H\T���]�^�:B|�r&����~�	��l�jz�"w��jr'���B������A49%�ǜK,18>X��%�'�+A�/��9~�$P����g9yo�8���]�l�c��p�j�%Rޠ9�=�i�h/��]���2s{-�㐘���r���D�Q�2]!�%�a���Vd�`�����8�[l/�v��[���hu,<,�D�ʼ���6?y+�k�����SY��¯�lǝd)|6!�1Z�F>Ag	M#��S��A��\��PPm��F��!΁�0��W@���F�ѥ!_P�L�Q�70|�-,�~'w�3�AO�>�w�0[�F�Զ��D�E�٨�/F���[�ޣY��gK�/3��~��M^�[t�e���l��B����{ƒ�؈���:VTȈ��-X�؇��C1<�L����B���Nus�?A�t)ק<��O��`����.,�fl��K���{S��@�~���e�Bz�����Fz��c�����&,f�@��I%��5Z�
endstream
endobj
19 0 obj
<</Type/Font/Subtype/TrueType/Name/F4/BaseFont/BCDHEE+Calibri/Encoding/WinAnsiEncoding/FontDescriptor 20 0 R/FirstChar 32/LastChar 32/Widths 84 0 R>>
endobj
20 0 obj
<</Type/FontDescriptor/FontName/BCDHEE+Calibri/Flags 32/ItalicAngle 0/Ascent 952/Descent -250/CapHeight 750/AvgWidth 521/MaxWidth 1743/FontWeight 400/XHeight 250/StemV 52/FontBBox[ -503 -250 1240 750] /FontFile2 85 0 R>>
endobj
21 0 obj
<</Author(�� O l a u s   I n g s k o g   B e r g s t r � m) /Creator(Microsoft Word) /CreationDate(D:20260521053528-07'00') /ModDate(D:20260521053528-07'00') >>
endobj
22 0 obj
<</Type/Outlines/First 23 0 R/Last 27 0 R>>
endobj
23 0 obj
<</Title(What licenses apply to the use of the model?) /Parent 22 0 R/Dest[ 3 0 R/XYZ 68 660 0] /Next 24 0 R>>
endobj
24 0 obj
<</Title(What kind of license is the NB-license?) /Parent 22 0 R/Dest[ 3 0 R/XYZ 68 538 0] /Prev 23 0 R/Next 25 0 R>>
endobj
25 0 obj
<</Title(What are the demands for use of the NB-license?) /Parent 22 0 R/Dest[ 3 0 R/XYZ 68 300 0] /Prev 24 0 R/Next 26 0 R>>
endobj
26 0 obj
<</Title(What are the use-based restrictions of the license?) /Parent 22 0 R/Dest[ 3 0 R/XYZ 68 164 0] /Prev 25 0 R/Next 27 0 R>>
endobj
27 0 obj
<</Title(Can I lose the license to use the model in original or derivative form?) /Parent 22 0 R/Dest[ 17 0 R/XYZ 68 246 0] /Prev 26 0 R>>
endobj
35 0 obj
<</Type/ObjStm/N 49/First 370/Filter/FlateDecode/Length 876>>
stream
x��VMo�H���=�8�P�6-��M;��=(ά�ƖE��7��z��l�8�f��'��1T����@\x2%�d*�EI� ��L�����&k���%��s��㑜�"�ry�CV��Ԩ4��T�l�����[.*#Ĝ��W����UĦ06l������Ŧ7�͚���y����aǃ�8����@vJm)�N<a�+]xr�,`�ߥ@8��f'�
�Ф5B �v��F�<>� b�6�$x�T�"�\V�ꕺL��fj��V�:��oQ���iѿ[Ǎ:���/R�KJ�3{�����.� |<D1!�z
c�w㎇��!�xH���U�a�$�Dj���0S�o��&���"o����n~2�UW�z;�Ӈ0�f���yIC�M.���t�z@a
����m����:;yqI�S�i*��>����䭒B�h��_����#iT�t�u�����/�tv��+1�(�J�+�s���8}�.N;�Ȅ1�oGat�d`l�e`|&�L'B���9ԬL�I�����'��i�~2%��N� �)�F
���jY�!8�W�p"ĊT�48B���qO<8��Ń^<x��Ŋ���xxxxxxA�� =b�KX��ghYj֮��!M�CC�;0���qh��� �g'���ҽ�_�����=y�S'T��/WP�i��y\��4ַ����>�5�U�wu��4�P���߻~�w����϶��i��	�V�b��^}�]�������OV��]�-�׫����+�P[v�F�_-��8�̧�޶���M��k;�Bҷ>�1$O�G�4��wۄu������������i���q��'�L;��)}�����Ͼ:A�?
endstream
endobj
78 0 obj
<</Filter/FlateDecode/Length 317>>
stream
x�]�Mn� ����e��l��&�e)uɋ��N��8E�1�d���$����O�<f��ͮ����Î�G{���i�X�g�	˨T�]	�b�I|q;O�F�#)K�|zqrv���O�D�w+�*}������^�����)�**���v��&X�l�ו�����q����0b�0�N���H��U���WE@�}�N���,��w�iΪ@|�@ZH����H��E�t�#�1�#�#�S�R���t�����1�Yt����`|m�bU#=cP�3!aP�� e���C��4�3k}�q����q���W�ф�����
endstream
endobj
79 0 obj
<</Filter/FlateDecode/Length 10060/Length1 23940>>
stream
x��|y|׹�93�l˶�`�m��b�����&��m�`K�-[#��,�0���(������L�B�fk�כn��]�MooB������i����wΌd�q�$�����ќ9�w����!�0B(*2ml-*n��~��	�ݭm��Z�?�@�s��X��'�r��ЌC���2��t�g����t�?���sn�#Y�P�( ����}qC.�@(��~oͽ���u���a@��D/�[��~�o�'�L����n����-��P������ܚ�� x�i��e��ي��Ō�wڞ;�/w T�SX�����Ϡb�������2�b���a�z矺OoO^�w��B����������kݸ�EE�S ��S��Bq��ч��<�|�~N`�J���+5�&�%�F2Y3�ɑJ^"�KN�O�2�e�L�1�q�9�l��V�Cϣ��ET�L	��2�^�WI˾\<�}���t�<�P�WI�^�4���r᫟��\
-:.�Z��������>�Rf������Ѽ�
��_��eҞ��~J�/�ӂ�i�ٿ}u�15(�ݏt�4/S�<�y��?��Vz��'��E{��S�������-뫷Y��a�f�d��'����q�.0�zzٿ��}z����O�d�_��?	��J"O��$�R��F��Q��U�q�yݼn^7�������Y/|����%O�w�峮a^A�_d�˾����S�n^7�|�׾b�o~����ȷ��[�t�1}����9q�R��� �Bըգ�mFvx�B#�Q�z/f�טp����j
��B�-�I��@�?a�#��R+8Qz5�G�«��AEx�O����:��S`����,�P�����z�' �4���a#^��q%n���� �kj����ۿ�[Go���=�w���������t���zmVK߽}�֮-��͛��Z��6nX����~횺�ZM|\>O���W����x|4
�A�ꠒ7����C���Q[��ә����)(˫%7oX"f@�`-�hl�76wvp��n:	#m�z�����
2�m�:#�b�kh?�];e�>2�炨)��#6�M��6��w�A�>�c���6�W!����Z�Hsk #wQ�z�l�_�R��#�u���4b���z��w��� gḠ"O����q�>[�t��0���u��|1�B��� �����P�	j�츤O<��q��Luw�y<�:.q��(CF� �p��1X����ٗL��Y�}HA�T�1�,qL#2PB&�(�E�8c�@�`L%�����%h�h��3������Z˘��&�)Τf�� #� lFO�q"��-t�"�3e_��Z$�Q�$c��1���� z����wv<�F��� QE����qf�Q?���`��q����M�l^-n4�v��l�y�|�]\�ޖ�7���<��Muc�|�:�8�0t��G�k*�Mټz���@�6�!�&�;��m�&�����	4�gؼq,��+�JЛB��۪�	����*�J�Q���*�3D���k����E�hj����5�;h��A��*{\�� ^fb�vm0�l����M[ H�2�@��7���'��}@���ԘcV�r����tD��C$�`��笠e4ת�fg'Y���P[�V=h�d
� v6g1g��qX���|�Dv��Cb>���E�t�{��S����T옾���OL��}� ��[�,x����E�AM4o|"����y@�,��R:�	�&w���:rw��
E_	���:t����l�����.�i��zR��k���Cc�� �0�u�/º�@��`���t'����ۀ4�G�	�6q�f��F!zt�\PO��'�E�n�(O�~x��VX�H e����6��u���}£�C�A��A,��0�7�z�Ǩ�m`DB��mtm�K�C�e��uf a�.Aq�-zHe	�7�B���R��" Yk��|Gm������8jj<�(���̀H��#���~A�q|�2ob�~�FXE�g-����~���d2��$�@��QC����A�&�l��2m�y��z�4;b0q�дK�E]���_���~���T偡�2�A�Vq&� �������@Hq��[���lT&q;�H����'w����M�#���6�	y%DVP�1Q��LN�
���I �z*B�p<�()�dNI>Y��.��G��t�E|�HyP�J)�l��~��*�RH���
���LO[ �:%�1���a���� f╸N������@A�_�I� ��k�t�-�a�~)y�闎3X	ٞ$#M�}��m7j�2Z������qԶC$5�uȳef�2��Q�b�2F�IL*#�T��@tRN���a��!�j�U�g#�����s$T�N�� ���17�yF�@����I$BՆO�*��
�K��`���V�څpSvD��%��`_];&5���"|.����1-*����\��V��9l4C���� RGn)��(UO��zѦq�'�Qdd��G1��8V�X�-�Nꪤ�4 ��T�c�A� &�2H����/���%2���=�։�Ϩ��&�a�ʉ�'��!�:�PM�/do�#P�����s�q"F1t��b��L�{e$%������Ґ��Nm���DS/��$��)7�ȝMTG�w���^b��(�یg�sV5��l�v�UqZe�I. ;��<D_cf�Y�����@���r�\|�K����:�gW���b��������np�&�\*�hǨz�9=�]\a���c�"�^�[A	�,~iv<yˋ�`�0~�4G�C�
n���U7�G�P�r\�D\�c`;�ɛԦ�&S8?���)F��΁w���:��1�Dy]�R��& 5�D�-�R#^������xҋ�e�h�+�	�lBX��I9f�89A8A���Ea���a��"A�UtT��(��,kͅ���a�悰vS�em�1�m[Рm]ֶ,k�>�mZ�i7ί�n���v���vݼ����6����>�����5�am]^X[����F�V�k�t���ua�I��vwY��kWpG�˹"��9��rNX[�k�jG��m�찶t�e풜�ڒ���8�1��E��0�� _�.\�M��r��gu�皴s٬Y]��Zn94�s��s��蚝��d��٥�*��,˨ܒej"�LҞ1kYFgZEj{J��=լ1'V���L�n�9�,�=�"�]Y�hO2Ǜfd��P��0�23fbM&9���Fm�Ƌ�pKcPմ%��ZI�Aš j���1���؝w��U���[;.��p�d��;�e�s2"�ш�B�R�h�1�M>�(6�y	\jG;��4>if&�W��Rÿ��'��P���:�Oy&J�h�9�#+��E��jE6�G��P{� �5�Q'P@��� } �Ê!�w �{�n�L��zX�A1� ��!���b"�-г��>��8�0*�ﹶ�8:�o�^�7 %�4T��LY3��y�\Y|�=^����MKÌ�T_�y�8�*cJjfŢ�;Rt)ys�K�J�3f�+�6�����.1��*f�#3J�Bɾ���hQnnqqh5�����&�XQYֲ�m��쭷�j�^���>z�����"r�'{���-���5e�6v4�=�g�ɺ��X�C~�';P�x�mJ���
��(��cEQI
pi�%X���4������[n�l�i���򪏞�#�������"Fŏ��"V��y6���f0�;7!����q��T��,�G�MI���Y���p1��
��):Q�R+�y�bQ5�Ғb�0���q����z�s��P�_�~�ݛ�z��n�}���k�87+s��]��:ftv��{�m5[
�î�?���2M	�9(E�
�P��BjЯ��˔.I�dd�0�bFzF//Ib�z%��#G��W��t�S	��̧�7��?u�������v���^�K��/��3}����޿��������߂�u�J�dnB������8[w�Ŵ�����X���o��q#�g����J��$����0"��յ֤a�Y�Z� ��j:��(�jl�KR����O����/\X*
-Z%���쬏��}��5V~���e���2�U��FP�`��Gz�r���ۏ^�1G^u��"����?�
�^^
VHD�!� �!�s栄$b�׊��ŋ��[��+�Ö���Q��Rg�3�y�W"��q�Cu���5o/�q�J�O���+��ÇC�y��sf�s���B�/hj�4fޏ�"�
�~��k�W�G�����������E���I���>lz��A��Q�K���!fď�,4�C�W�W��'�z*�(��BnP�p��b��jS%J@3L�	XE�QI�z�$�$���O���7�����	y�	�{�]�ž���HgJɊTz}2R�+mJ�ХTT����H�-�H;�w�03R��
Poy)�,�m�m�)��i��Y�������T���~l��jI]��k��E̚�[-Ρ��9c��#�F�k_e�;׶��o?#�i!�5�T	JA�y���FX3RY��yJp���K�Q����t_�:�p����-�
^����ԍ�����v�y��U�����6�n��m�{��w��Ĭ�,�Q)�L�8�����V�����	�/{\/�s}�.{H9�3vh�N��6�Af����ν%4|C���q���&נ��]�NȞ/$"!+��i�f)6'Q�$$"%�~Ux�k��C�|�dBщ����[����O���>�s=�ѳG��޿�j���d���gd!ɾ�(�a ">d�Ԋ�I����H�ce�I?�2����_x37,x�n��0��?�G�׿/u��w}���?_M^��L�����f�|���I��J���A��Φ(��x�`�i
-���/-)]����'rπGJ���Y���]EW��k.m��,��o)=x�R ]� �5�F�����r�5�
�������ե�y+V���ȏ+(@�
!%G��+�j
d�
Z�y�j��\TüȾC"��!s�b��,��I�J�5���|�\~������к����޸,��8X��7�w�t��/��X��}����o��Ʀ�C�A�ٳ�T��n�r���Y׾?�������t�Y�bnJK��-�VVV�-��)Wg�iS�[Otv���y|��r�pz�.'~vն��٠���|������ְ
����@�_,F�7x�R���L�.���o8�U[�{x!�����K��8�l�u���ޠ^��a�|=i�/�
ɬW$�l̡g���EK�.*��d�\/���/\XNn�Gld��{\��a�yGh)8ZJ��C߆cY����ʢŒ����䜓�*X$WqUqS�=0��lج��Ƿ?�O�j����j���5�QH䗴��tHzZ� ��H 5����I��Z������;-2�u����}�#���������9Y:��{��� iR2���K2?f]�5O��V����������e��kk�f���>�^9Vi����F��ݫ�p�(WQ_P|�>��5>����T��XH	=��_h��}�}��A�fB��D��+̤��Q��b_ߋ�����OۆKK�m�}%%>�Ϋ�����]o��՝���>��;�u�&t���8)˦�$%�$�Pq��n��K<`�~��cw���p��~᜹�a��x	N����1��@踼�LS7�^����J�o>��܎��C��Sf�}��SB\�x�D<�Q�ֈ.O+��KϬw5��+5�~�P����և��Z�ߠEh�)5_�H�?'-W�t3�B\t�ʤ�UHG%���x�M�8�>��d��L�C
���gշ�l���S8���2�a���egwwvz��,�����;���=�k�����8[M�j]n�p��}eռ2�̬�Bg��VG�Ԁ���A>W$%%�(B��E�����!9���r1T~鿥�����KQ� ��>��o\'!C�-�>{����B���GwKq��n��n������j�����x:�G����5��:+�׋�U�!�L���
r�"�ب��v�$ǇNq
N{4t2ϯ؅׋�j�4�:�H�HHP*E<�$)v(�V�R^.bR&1�����Bw�l�|4t6_��i�Z���fg_/�:
��y�} �O|9ϔ�/�Bf=3d�EO�4h5��P>���	��[��O�3��[|r���yc=~�7S����Wwlj8z���m���k����?"��ƀ���\T�����0o���
vCx�� {�&z�*�0$���[����(��/�ec�c℠��h����O�y2w=��=�/�6������o�zv��V��ݴ��n�a�6�o�~�u��o\��9�q�X���3�~���C�ICv��Jf�	�3(qӊ�8Ύ��D�3��ȸ,;�H�A�V���o*9� Y%��=[�JV�d��:���8N��"�ʢ�i��b���v��{�춵�z�����|W���%w5}M���Ꙃ%}��3e�k�l�.��o|�\Q�c�;����*�'v5�\%=�Q!{�
x�9�L9�D|�'���無G�n}th�-���o�2��{G��柺e���#-��y�P�~�o{3P�)i4�2{|*	٭�� ����_K��L-\Z_��t�Z|ڇ�o��^�����euue��D�=�&x�'����>�����	�tV� p@�Kȑ+�+���Z��������F��������{Ѷ��T�,�m(��/+���g��J��5+]M�}û������!~q������	�0Ŀ`�1�pQ�C������f��_|���)����`J�%2`70ny.�0�/CI����X��9;��﨓���ڠ֜MN`7lvu9��y"�_��1��I6�'�b �"1�*`J�`Uw��
ֽ)��(~��:Y�	��_��O���_�ϭ��C���,o�7�/����4}�r>�%�������e�����.���;+�tƔ�?WyU�mR9LKP�b��b�rM,�Y1�*�wJy�E-%R9��D���Y�O)şR�?G�����?*?P~�Z��Yn���f�J�9(�OW┓��/TV�,_J��9ˎ��B~���@�� ��ϥIm�����a�dk�6���:�-�����Cj+b`����K�D����NBFy��� y&h��X��{�6��ˏK��	~�.~R����a���D��!��q��Q�z��fP�z��f�Lu�Ԗ����\�6����Q"A=*�U(U�C��r��I�Ԗ�$��hQb��Nd%�+��Ц�,��A�Q�)��B�zP�x��ŧ��q��&����)��rX{�#\��%�z�Ep{ݽ>��-x�ﳻ]��j��k�����\��k�l�B������	�����q�8w/��{�^����^�j�9�����8/�8�����x���[G��n��*����~/�v�z'��!�e�	~����/7����x�ݦ�����Z��"0�
z	�"	��B�8�=EN��	E��k7��:�
A6ψ@��W��P�5�����9��&؀�>�w�l�|�W�Q�,���g��|n�w�p����ow�Z�FT#D�ü``+�{�n��|��m�;m.U3�kw�@F����Ҋ�(��w%���7Jp�}�0�O�[�| �8�V�Cd�aw�%
T����>�9��j�%O���qؽ����NP��}0�%����9��絁c ;�Me����*�P��"Jw���,	q?���o�k�nP�8`����u;�a"����ډD�J�|�{�FE��r��S��τQ�)o?���$}�.��H#�^����P��JY���s{�����GZl}~/�1ih�M�.Z�lcIY�� x�9��[mN^�`���>���PGs;=�8*����=�X&�Vș�~�ɏs����"�xb8�Ȋh�`�YP��|Q��Fptdd��I!5zE����m�[|`.H�6��� ���-�S2CD�ܻ]�n�}gs�ج1���Ӹ����c��;ɬQ\˨�ہ���$�M�U�{��p�����EU�"�HA��y � ��~��3Y��+!��� ��w���<F�Ľ��� Mc��Ҍ������l#���n��o�˂��w��}<�=�8T���Z�Y����w/��X5��5#vh�P!̬F(j��>�s^ڳ���CP[)d���9��8��Q` 3��\K/�B�������j@��d��<�^���{h�f� ���`����K�O�(B��qK��#Tm;��|0�E��J��~�^x��	��ă �ESp��.�zrC]x*�-B�P=X�m@�P¬-�:��z��uDK/F�����bvR;x%ks�U��M�e��Ŋ���섶Vb�>˧�uS˸�z��(�|Tb�$Z$9>�#�4lf+}z� y�?�Ad���(��L8�S��v�E��u
����	I�O�4��g�*�Ţ'���O�0bE�F\��|	�p��/E=L]퀾����0ά�(r�1��O�vB�P��m1��P�uPm��+m�\�P^DHo�Bu�%ڣ�����C��.�{®��.?Ʈ�,�����xф��T[�O�I$�����R�	:VZ�2 ���a"�I�r��Z�By�R>��1ِd?7�iV��V��$��� ��z���ɫ�4E��HRO�Wl�?�6BTv/�7�.z��+LH��lYy�C5G`k(��ă�d�裿�%�p��6I֎H[8IN[�6�T�J'Q��S�H�";)����:���G�~�8�шWy�D��>io"Xx��$����~0LK!��dZ���$z��0��hd?�J;@,��� ؽQ��I�Ryh̊^�@� 3����F��c��Y��/��IV��a�qq�E�b�����Es���Dl59�p�n����#��2�?�����t_�I�/�hD��Q:S%ciX�A�'�,r����鞬q��|�_ O��=�L�q�"_T��'���w��$��	'�,��$�,>J/r��.<"��a*������?ɫl�.n��IgN�;=�*�&#YR��O�'ϧ��x�uI�����Hf&��OwI��������q� �l�=���+�j#͂���[�� �i�G�{��������ғ��c���Jm�����	�K�b����R����v;�uzIᒊ�E�8����Wɕ.&�>ǈ�߻��SɕBY�9�d���,*�(\�������>;�Nb�N^|+�R�e�"K�e�s�s�#�#�[#�l��ܐ�@��+'������ZD5����o�tZ/A���݅�!4�UX��0�Ya9b��F����G9�'-�3֡\�㬓���a�w���CƐ��Y�F�x�h �����`��O����W�D�{I�����A=�ȷ�G�cP?�.A��.�F�A�7�c%��8��N��6�P7c�6��[p ���q���/ oO㧡}?�����~�B~M��@�3����o�o����B�6�����:�~�qa�e�P�1	P'��wͤ2���2��g
�.e*�^ά���Yu3�u+��&f3�f��nt�X����j�z��� s �#̽P�y ��wp�,	Faǯ�9/M�8��C��'�B�~5�@�%��P����J!5DE�S�]~<�{������/u�]u���E.5ȥ��Iϸ�WZ��p-2�]_��_�I��?n�M� *{��c!
X�"����(c%*xU�EO��H9�Ϳv�Ml��m�����_��^2������8܁':�8��7�;{�)�
����S�k�;�;?� V�?�
endstream
endobj
80 0 obj
[ 0[ 471]  1[ 580]  26[ 583]  28[ 656]  62[ 509]  73[ 235]  98[ 681]  134[ 695]  174[ 886]  205[ 489]  230[ 519]  232[ 493]  238[ 519]  244[ 494]  267[ 283 439]  275[ 506]  278[ 210]  295[ 447]  299[ 244]  305[ 800 506]  314[ 513]  341[ 519]  344[ 310]  348[ 463]  357[ 304]  362[ 506]  381[ 433]  389[ 433]  985[ 193]  998[ 486]  1009[ 349] ] 
endobj
81 0 obj
[ 193 0 0 0 0 0 0 0 0 0 0 0 0 349 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 486 0 0 583 656 0 0 0 0 0 235 0 0 0 0 681 0 0 0 0 0 0 0 0 886 0 0 0 0 0 0 0 0 0 489 519 493 519 494 283 439 506 210 0 447 244 800 506 513 519 0 310 463 304 506 433 0 0 433] 
endobj
82 0 obj
[ 278 0 0 0 0 0 0 0 333 333 0 0 278 333 278 278 556 556 556 0 556 0 0 0 0 0 278 0 0 0 0 0 0 667 667 0 0 0 611 0 0 278 0 0 0 0 722 0 667 0 0 667 611 0 0 944 0 667 0 278 0 278 0 0 0 556 556 500 556 556 278 556 556 222 222 500 222 833 556 556 556 556 333 500 278 556 500 722 500 500] 
endobj
83 0 obj
<</Filter/FlateDecode/Length 38832/Length1 93532>>
stream
x��}|T�����{ﾓ�y'�wY� �Dr��� !f1��/	�T�Z��Z��
�K�y����WE#�X[�
*>?y�Z|&�?sw7@������k���=wϜ33gfΜ{���  �� ��srr���R@Z���yyS��7w���@?m�f����ѻ �5 ��EmW,��H���e �vŲ�=���W,Q vnlmiZxfޭb_� �oł��lO�`~H��U�w�%�09iي��Kn$�w߱�麶�u6�LAyey˪&�Ml��a�ߕM�[�.|Ha��ʶ��B�a��˷]���@�\��� ���|�o�~|�_�#px�ݡ�9}��گv�]!�qfM�<��I�3�L��v}u�5�?�K0��N��Ƞ­ b*�K����d#�`��y؁#L�o`M0��"	��pF��u�� �L/S�/%�E�H�,�g�D:U �P_�G��g
�RD%Z0��=\ �Vs��̗ ���
�0�(b�G�q�~
��B���P�X���`��z?��v� �c�al{@ ��2��&il�������GZ�����v��}��p'�s�(Et�=B��;>�9�V�i%b�$"-E\G����ЃX�n����r����6Y����n�oA>u���#��m�1��R�_����S�������"�����Ab�� ���l��w������ߣkb��;�@h�Q�X܌Ab�� 1�Ab�� 1�Ab�� 1��?�_¢�����%1��d˿[�� 1�O��޿�?�����Ah�z� �B5L���|��\�������ɉ���4�_���i�(���B��
�Q�
*�sp��Q3܆�̠�'\k�}py^�����Ǻ6OA����F�,�`�4l&�f�øۯ����'H�`���#�-�i��ro���V0J>�¾��20�w��"�����u����|���B�����5��g�߳b�� 1�Ab���Ah�	�`f���s�Q3�!�����\�j��A\�`'tBC��k�����\iSVN�~���l}��ە@%����^�л|�C�0	Ƈ6���|���K���ص'Μ��֣�]�׿q�"��uE�R��_��Qg-V�xٞ����V
����aý#F��=&7o���P0��5V����r�Ӫ.�>cf���sj��^Z�wY���������]�w<y=��Ǽm����گZٶ���˖.Y�zŢ�u��έ�9�D-�tqQ�Ă	������3j���a�dqv)άA�����Ԕ���g�Z�&�AF	��pW6*��Q<�)SF�	��)h�,�<_FSu1�|I%����T$��A��J�[�z��J�̛U����n������:�Q�mȻ\�@�Hk-W4ҨTh�״*˱����]�b9:�d-�i���:��M���A�hC��wy���.�h,��i�V=�����r�F��HY�{��R-ޫ�@�>�&�i}e1�ܮt�8�#(ÂF�u�{aS}�ƚ||��-�Ro8�v6��'�խ;���i���)ڶYu�ֺx��aؖfW6*q�;ЈUs����id-���Y�����%�K��.u��4��h0�zWgF��:J����Ҋn_SyfGf_ߕ�*��׌�!�Æ툋�0V۹L�@���✫�=`Y�5rOE�Дf5�s�&�e�'���`+m!��Ś��1 O�弽&f�n%�@p������H��-�8��d�հ>�k^�6|8wC�S�q��7r�5A�v��
4T�m�|s��.��UX��?�.�W`����O����`�&y.��Gk�7�ѓ�����=�x9%��u�FR�/�-���9�Y�ꔊ@cĶU5�����"��XV�4�Q�k�)��y�Ϊ	���t�^4�+��Tjr�p�3�\�`�`�4o����"jj����˟��5�Pa�C�j�������N��x��s)e�ŕ���`���>����ʸ �_�(�=O��}�;G���@T���@c�)�/p+�;�CEh�h�:N0��v�Vy�m�J&���5���`�8��� :�_v�O�����^��]ׂs�VWMcrJ;�d�����3��G�}k}M]'%�����1��z�*�R�Ky!�(<UM�I����G�뵂^�盃�2c��@s�����@} ��A!\�F�,3���a�"�F��y�^����+�Ё��:՜�NT
```

### Model card: License section (verbatim)

```text
The license of this model is an adaptation of the Apache 2.0 license with
additional use-based restrictions. In particular, users of the model are
required to refrain from intentionally using the model to recreate data the
model has been trained on. The license also requires users not to use the model
or its output to provide end-user services whose primary purpose is to give
access to licensed press publications in the training data.

For more information, see the [LICENSE](./LICENSE) and the [License FAQ](./LICENSE_FAQ.pdf).
```

## Family `joeygambino/joyai-echo-ltx23-echovid-ltxaud-surgical`

- Representative repo: https://huggingface.co/joeygambino/joyai-echo-ltx23-echoVid-ltxAud-surgical (1,035 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: https://huggingface.co/Lightricks/LTX-2/blob/main/LICENSE.txt
- Gated: no

### `LICENSE` (verbatim)
Source: https://huggingface.co/joeygambino/joyai-echo-ltx23-echoVid-ltxAud-surgical/blob/main/LICENSE

```text
                         LTX-2 Community License Agreement
                           License date: January 5, 2026


By using or distributing any portion or element of LTX-2, you agree
to be bound by this Agreement.

   1. Definitions.

      "Agreement" means the terms and conditions for the license, use,
      reproduction, and distribution of LTX-2 and the Complementary
      Materials, as specified in this document.

      "Control" means the direct or indirect ownership of fifty percent
      (50%) or more of the voting securities or other ownership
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
      required to contact Licensor. Any commercial use of LTX-2 or
      Derivatives of LTX-2 by the Commercial Entities not in accordance
      with this Agreement and/or the Commercial Use Agreement is strictly
      prohibited and shall be deemed a material breach of this Agreement.
      Such material breach will be subject, in addition to any license
      fees owed to Licensor for the period such Commercial Entity used
      LTX-2 (as will be determined by Licensor), to liquidated damages,
      which will be paid to Licensor immediately upon demand, in an
      amount equal to double the amount that would otherwise have been
      paid by you for the relevant period of time. Such amount reflects
      a reasonable estimation of the losses and administrative costs
      incurred due to such breach. You agree and understand that this
      remedy does not limit the Licensor's right to pursue other remedies
      available at law or equity.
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

## Family `bigscience/bloomz-1b7`

- Representative repo: https://huggingface.co/bigscience/bloomz-1b7 (1,034 downloads)
- Other repos: none
- HF license tags in family: bigscience-bloom-rail-1.0
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `argosa/d-fine-seg`

- Representative repo: https://huggingface.co/ArgoSA/D-FINE-seg (1,026 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: https://github.com/ArgoHA/D-FINE-seg#license
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

### Model card: License section (verbatim)

```text
- The code and the COCO-pretrained checkpoints (detection, instance segmentation, person keypoints) are Apache-2.0.
- The Cityscapes semantic-segmentation checkpoints (`dfine_sem_*_cityscapes.pt`) are derivative works of the [Cityscapes dataset](https://www.cityscapes-dataset.com/) and inherit its [terms of use](https://www.cityscapes-dataset.com/license/): non-commercial purposes only (academic research, teaching, scientific publications, personal experimentation), no commercial gain. Train on your own data and the resulting model is yours to ship - the code stays Apache-2.0 (no AGPL).
```

## Family `metric-ai/armenian-text-embeddings-1`

- Representative repo: https://huggingface.co/Metric-AI/armenian-text-embeddings-1 (1,026 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

