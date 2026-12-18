# License batch 91 (2026-12-18)

> For each model family below, classify into tiers A-E per 03_license_tiers.md (strict policy: debatable cases take the more conservative tier with a treatment_note). For each, output YAML: family, license_name, tier, conditions (list: mau_cap, attribution, naming_restriction, aup, maas_restriction, region_exclusion, output_use_restriction, copyleft_scope, non_commercial), the verbatim clause (<= 2 sentences) driving each condition, effective use-case verdicts (internal_tool, saas, on_device, finetune_redistribute, api_resale: allowed / conditional / prohibited / unclear), treatment_note, and confidence. Mark anything ambiguous E.

## Family `demo-leaderboard/gpt2-demo`

- Representative repo: https://huggingface.co/demo-leaderboard/gpt2-demo (2,682 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `internlm/internlm2-5-1`

- Representative repo: https://huggingface.co/internlm/internlm2_5-1_8b-chat (2,657 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `shinoharahare/waifu-inpaint-xl`

- Representative repo: https://huggingface.co/ShinoharaHare/Waifu-Inpaint-XL (2,646 downloads)
- Other repos: none
- HF license tags in family: openrail++
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: yes

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `google/pegasus-cnn-dailymail`

- Representative repo: https://huggingface.co/google/pegasus-cnn_dailymail (2,645 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `opi-pg/qra`

- Representative repo: https://huggingface.co/OPI-PG/Qra-1b (1,355 downloads)
- Other repos: OPI-PG/Qra-7b
- HF license tags in family: apache-2.0, llama2
- Current atlas tier (pre-audit): A, E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `unsloth/gemma`

- Representative repo: https://huggingface.co/unsloth/gemma-2b (2,632 downloads)
- Other repos: none
- HF license tags in family: apache-2.0
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `bigscience/bloom-7b1`

- Representative repo: https://huggingface.co/bigscience/bloom-7b1 (2,626 downloads)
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

## Family `tiantiaf/whisper-large-v3-narrow-accent`

- Representative repo: https://huggingface.co/tiantiaf/whisper-large-v3-narrow-accent (2,582 downloads)
- Other repos: none
- HF license tags in family: openrail
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `acon96/home-functiongemma`

- Representative repo: https://huggingface.co/acon96/Home-FunctionGemma-270m (2,560 downloads)
- Other repos: none
- HF license tags in family: gemma
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

### Model card: License section (verbatim)

```text
The model is licensed under the Gemma license as it is a fine-tuning of the FunctionGemma model.
```

## Family `armgpt/armeniangpt-1.0`

- Representative repo: https://huggingface.co/ArmGPT/ArmenianGPT-1.0-3B (2,559 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: LICENSE
- Gated: no

### `LICENSE` (verbatim)
Source: https://huggingface.co/ArmGPT/ArmenianGPT-1.0-3B/blob/main/LICENSE

```text
### **ArmenianGPT Model License Agreement**

**Version: 1.0**

#### **Preamble**
This License Agreement (hereinafter "Agreement") is a legally binding agreement between you, as the "User," and the project author, Aleksandr Baghramyan, as the "Licensor." It sets forth the terms and conditions governing the use of the ArmenianGPT model, its components, and related materials (hereinafter "Model").

By downloading, installing, or using the Model in any way, you unconditionally accept the terms of this Agreement and agree to be bound by all of its provisions. If you do not agree with any provision of this Agreement, you are not authorized to use the Model or any Derivative Work based on it.

#### **1. Definitions**

*   **"Model"**: The ArmenianGPT language model with all its components, including but not limited to, its architecture, weights, associated source code, and documentation.
*   **"Derivative Work"**: Any work created based on or derived from the Model, including modifications, translations, adaptations (fine-tuning), retraining, or any change made to its architecture.
*   **"Output Data"**: Any content, text, data, or information created (generated) as a result of using the Model.
*   **"Distribute"**: To make the Model or its Derivative Works available to any third party in any way, including by sale, transfer, sublicensing, or provision through a network service (e.g., an API).
*   **"Non-Commercial Use"**: The use of the Model exclusively for Personal Use or Academic Research.
*   **"Personal Use"**: Use of the Model by a natural person solely for personal study, experimentation, or for projects that do not, directly or indirectly, pursue any financial or other business benefit.
*   **"Academic Research"**: Research conducted within an accredited educational or scientific institution, the results of which are not intended for the creation of a commercial product and which is not funded by any commercial organization for the purpose of achieving its commercial objectives.
*   **"Commercial Use"**: Is considered any use that falls outside the scope of "Non-Commercial Use." It includes, but is not limited to, any use of the Model or its Output Data intended to generate direct or indirect financial gain, revenue, or other commercial advantage, including the creation of products or services, optimization of internal business processes, cost reduction, or any other use by a commercial organization.

#### **2. Grant of License**

Subject to your full compliance with the terms of this Agreement, the Licensor grants the User a limited, non-exclusive, non-transferable, and revocable license to use the Model solely for **Non-Commercial Purposes**.

#### **3. Restrictions and Obligations**

All rights not expressly granted to the User in this Agreement are reserved in their entirety by the Licensor. The User shall:
*   a) **Strictly adhere to usage prohibitions.** It is prohibited to use the Model or its Output Data:
    *   i. To conduct or facilitate any activity prohibited by law.
    *   ii. To create or disseminate content that contains or promotes hate speech, discrimination, violence, or threats.
    *   iii. To create materials intended for self-harm, terrorism, or other dangerous activities that threaten public safety.
    *   iv. To knowingly create and spread disinformation or fake news that could cause public harm.
    *   v. To violate an individual's right to privacy or personal or family secrets.
*   b) **Absolute prohibition on high-risk applications.** The User acknowledges that the Model may make mistakes and provide inaccurate, misleading, or biased information. Therefore, **it is strictly prohibited to rely on the Model's Output Data or to use the Model in any high-risk situation** where its error or inaccuracy could lead to death, bodily injury, serious health problems, significant financial or material damage, or severe environmental harm. Such areas include, but are not limited to, the following:
    *   Medical diagnosis, treatment prescription, or any form of medical advice.
    *   Legal, financial, or investment advice.
    *   Emergency management, disaster response, or any safety-related application.
    *   Control of vehicles (including autonomous vehicles) or critical infrastructure.
*   c) **Do not use Output Data to train other models.** It is strictly prohibited to use the Output Data to train, fine-tune, or improve any other machine learning model without the prior written consent of the Licensor.
*   d) **Do not provide hosting services.** It is prohibited to provide hosting, API, or similar services to third parties based on the Model.
*   e) **Do not develop competing foundational models.** It is prohibited to use the Model, its components, or any Derivative Work created from it to develop or train a new foundational or general-purpose language model intended to be a direct substitute for or competitor to the ArmenianGPT project. This restriction does not prohibit the creation of specialized applications or tools based on the Model that are not new foundational models.
*   f) **Ensure compliance with data licenses.** The User acknowledges that the data used to train the Model may contain copyrighted materials belonging to third parties. The User bears **sole and complete responsibility** for ensuring that their use case complies with the license terms of the original sources of such materials.
*   g) **Provide proper attribution.** For any public Non-Commercial Use of the Model (e.g., in a scientific publication, public demonstration), the User must provide proper attribution, stating: "Created with the ArmenianGPT model (by Aleksandr Baghramyan)" or "Powered by ArmenianGPT by Aleksandr Baghramyan."

#### **4. Absolute Prohibition of Commercial Use**

Any Commercial Use of the Model is **strictly prohibited** without a separate, written commercial license granted by the Licensor. It is hereby clarified that any use by a commercial organization, **including, but not limited to, internal evaluation, testing, or research**, is considered Commercial Use and requires separate licensing.

For inquiries regarding a commercial license, please contact Baghramyan@pm.me.

#### **5. Distribution Terms**

*   a) **Share-Alike.** Any permitted Distribution of the Model or any of its Derivative Works must be done exclusively under the terms of this Agreement. You may not offer or impose any additional or different terms that restrict the recipient's rights as provided under this Agreement.
*   b) **Provision of the Agreement.** When Distributing the Model or its Derivative Works, you must provide each recipient with an unmodified copy of this Agreement.
*   c) **Notice of Changes.** You must provide a clear notice of all significant modifications you have made to the Model.

#### **6. Termination**

The rights granted to you under this Agreement will terminate automatically if you breach any of its provisions. Upon termination, the User must immediately cease all use of the **Model and any Derivative Works created from it** and destroy all copies and components of the **Model, as well as all of its Derivative Works,** in their possession.

#### **7. Disclaimer of Warranties, Assumption of Risk, and Limitation of Liability**

*   a) **Assumption and Acknowledgment of Risk.** The User hereby confirms full awareness and acceptance that the Model is probabilistic by nature and may generate inaccurate, misleading, biased, or even harmful information. The User bears **sole and complete responsibility** for independently verifying the accuracy, completeness, and appropriateness of any information provided by the Model before relying on it. The Licensor shall not be held liable for any damages arising from the User's use of or reliance on the Output Data.
*   b) **Disclaimer of Warranties.** THE MODEL IS PROVIDED "AS IS" AND "AS AVAILABLE" WITHOUT ANY WARRANTY OF ANY KIND, EITHER EXPRESS OR IMPLIED, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE, AND NON-INFRINGEMENT OF THIRD-PARTY RIGHTS.
*   c) **Limitation of Liability.** IN NO EVENT SHALL THE LICENSOR BE LIABLE FOR ANY DIRECT, INDIRECT, SPECIAL, INCIDENTAL, OR CONSEQUENTIAL DAMAGES (INCLUDING LOST PROFITS, LOSS OF DATA, OR BUSINESS INTERRUPTION) ARISING OUT OF THE USE OR INABILITY TO USE THE MODEL, REGARDLESS OF WHETHER THE LICENSOR HAS BEEN ADVISED OF THE POSSIBILITY OF SUCH DAMAGES.

#### **8. Final Provisions**

*   a) **Right to Audit.** The Licensor reserves the right, upon reasonable prior notice, to audit the User's use of the Model to confirm compliance with the terms of this Agreement. The User agrees to fully cooperate with any such audit.
*   b) **Indemnification.** The User agrees to defend, indemnify, and hold harmless the Licensor from and against any and all claims, damages, liabilities, and expenses (including reasonable attorneys' fees) arising from the User's use of the Model or breach of any provision of this Agreement.
*   c) **Governing Law and Jurisdiction.** This Agreement and all relations connected herewith shall be governed by and construed in accordance with the laws of the Republic of Armenia, without regard to its conflict of law principles. Any dispute, controversy, or claim arising out of or in connection with this Agreement shall be subject to the exclusive jurisdiction of and finally settled by the competent courts of the Republic of Armenia.
*   d) **Severability.** If any provision of this Agreement is held by a court of competent jurisdiction to be invalid or unenforceable, that provision shall be modified and interpreted so as to best accomplish the objectives of the original provision to the fullest extent permitted by law, and the remaining provisions of this Agreement shall remain in full force and effect.
*   e) **Entire Agreement.** This Agreement constitutes the entire agreement between the parties and supersedes all prior oral or written understandings or agreements concerning the Model.
```

