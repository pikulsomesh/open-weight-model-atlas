# License batch 51 (2027-01-02)

> For each model family below, classify into tiers A-E per 03_license_tiers.md (strict policy: debatable cases take the more conservative tier with a treatment_note). For each, output YAML: family, license_name, tier, conditions (list: mau_cap, attribution, naming_restriction, aup, maas_restriction, region_exclusion, output_use_restriction, copyleft_scope, non_commercial), the verbatim clause (<= 2 sentences) driving each condition, effective use-case verdicts (internal_tool, saas, on_device, finetune_redistribute, api_resale: allowed / conditional / prohibited / unclear), treatment_note, and confidence. Mark anything ambiguous E.

## Family `m4-ai/orca-2.0-tau`

- Representative repo: https://huggingface.co/M4-ai/Orca-2.0-Tau-1.8B (2,748 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `mbzuai/swiftformer-xs`

- Representative repo: https://huggingface.co/MBZUAI/swiftformer-xs (2,728 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `tiantiaf/wavlm-large-age-sex`

- Representative repo: https://huggingface.co/tiantiaf/wavlm-large-age-sex (2,701 downloads)
- Other repos: none
- HF license tags in family: openrail
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `aiml-tuda/llavaguard-v1.2`

- Representative repo: https://huggingface.co/AIML-TUDA/LlavaGuard-v1.2-7B-OV-hf (2,686 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `armgpt/armeniangpt-1.0`

- Representative repo: https://huggingface.co/ArmGPT/ArmenianGPT-1.0-3B (2,681 downloads)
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

## Family `digiplay/absolutereality-v1.8.1`

- Representative repo: https://huggingface.co/digiplay/AbsoluteReality_v1.8.1 (2,641 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `skywork/skyreels-v2-df`

- Representative repo: https://huggingface.co/Skywork/SkyReels-V2-DF-14B-720P (1,877 downloads)
- Other repos: Skywork/SkyReels-V2-DF-1.3B-540P, Skywork/SkyReels-V2-DF-14B-540P
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: LICENSE
- Gated: no

### `LICENSE` (verbatim)
Source: https://huggingface.co/Skywork/SkyReels-V2-DF-14B-720P/blob/main/LICENSE

```text
---
language:
  - en
  - zh
license: other
tasks:
  - video-generation

---

<!-- markdownlint-disable first-line-h1 -->
<!-- markdownlint-disable html -->

# <span id="Terms">声明与协议/Terms and Conditions</span>

## 声明

我们在此声明，不要利用Skywork模型进行任何危害国家社会安全或违法的活动。另外，我们也要求使用者不要将 Skywork 模型用于未经适当安全审查和备案的互联网服务。我们希望所有的使用者都能遵守这个原则，确保科技的发展能在规范和合法的环境下进行。

我们已经尽我们所能，来确保模型训练过程中使用的数据的合规性。然而，尽管我们已经做出了巨大的努力，但由于模型和数据的复杂性，仍有可能存在一些无法预见的问题。因此，如果由于使用skywork开源模型而导致的任何问题，包括但不限于数据安全问题、公共舆论风险，或模型被误导、滥用、传播或不当利用所带来的任何风险和问题，我们将不承担任何责任。

We hereby declare that the Skywork model should not be used for any activities that pose a threat to national or societal security or engage in unlawful actions. Additionally, we request users not to deploy the Skywork model for internet services without appropriate security reviews and records. We hope that all users will adhere to this principle to ensure that technological advancements occur in a regulated and lawful environment.

We have done our utmost to ensure the compliance of the data used during the model's training process. However, despite our extensive efforts, due to the complexity of the model and data, there may still be unpredictable risks and issues. Therefore, if any problems arise as a result of using the Skywork open-source model, including but not limited to data security issues, public opinion risks, or any risks and problems arising from the model being misled, abused, disseminated, or improperly utilized, we will not assume any responsibility.

## 协议

社区使用Skywork模型需要遵循[《Skywork 模型社区许可协议》](https://github.com/SkyworkAI/Skywork/blob/main/Skywork%20模型社区许可协议.pdf)。Skywork模型支持商业用途，如果您计划将Skywork模型或其衍生品用于商业目的，无需再次申请， 但请您仔细阅读[《Skywork 模型社区许可协议》](https://github.com/SkyworkAI/Skywork/blob/main/Skywork%20模型社区许可协议.pdf)并严格遵守相关条款。 


The community usage of Skywork model requires [Skywork Community License](https://github.com/SkyworkAI/Skywork/blob/main/Skywork%20Community%20License.pdf). The Skywork model supports commercial use. If you plan to use the Skywork model or its derivatives for commercial purposes, you must abide by terms and conditions within [Skywork Community License](https://github.com/SkyworkAI/Skywork/blob/main/Skywork%20Community%20License.pdf).

  

[《Skywork 模型社区许可协议》》]:https://github.com/SkyworkAI/Skywork/blob/main/Skywork%20模型社区许可协议.pdf


[skywork-opensource@kunlun-inc.com]: mailto:skywork-opensource@kunlun-inc.com
```

## Family `dreamlike-art/dreamlike-photoreal-2.0`

- Representative repo: https://huggingface.co/dreamlike-art/dreamlike-photoreal-2.0 (2,630 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

### `LICENSE.md` (verbatim)
Source: https://huggingface.co/dreamlike-art/dreamlike-photoreal-2.0/blob/main/LICENSE.md

```text
Copyright (c) 2023 Dreamlike Tech Ltd.

contact@dreamlike.art

Modified CreativeML Open RAIL-M
dated January 3, 2022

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
- **You are free to host the model card and files (Without any actual inference or finetuning) on both commercial and non-commercial websites/apps/etc.  Please state the full model name (Dreamlike Photoreal 2.0) and include the license as well as a link to the model card (https://huggingface.co/dreamlike-art/dreamlike-photoreal-2.0)**  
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
- To generate NFTs
```

### Model card: License section (verbatim)

```text
This model is licesed under a **modified** CreativeML OpenRAIL-M license.

- **You are not allowed to host, finetune, or do inference with the model or its derivatives on websites/apps/etc. If you want to, please email us at contact@dreamlike.art**
- **You are free to host the model card and files (Without any actual inference or finetuning) on both commercial and non-commercial websites/apps/etc.  Please state the full model name (Dreamlike Photoreal 2.0) and include the license as well as a link to the model card (https://huggingface.co/dreamlike-art/dreamlike-photoreal-2.0)**  
- **You are free to use the outputs (images) of the model for commercial purposes in teams of 10 or less**
- You can't use the model to deliberately produce nor share illegal or harmful outputs or content
- The authors claims no rights on the outputs you generate, you are free to use them and are accountable for their use which must not go against the provisions set in the license
- You may re-distribute the weights. If you do, please be aware you have to include the same use restrictions as the ones in the license and share a copy of the **modified** CreativeML OpenRAIL-M to all your users (please read the license entirely and carefully) Please read the full license here: https://huggingface.co/dreamlike-art/dreamlike-photoreal-2.0/blob/main/LICENSE.md
```

## Family `rasa/labse`

- Representative repo: https://huggingface.co/rasa/LaBSE (2,567 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `gsai-ml/llada-v`

- Representative repo: https://huggingface.co/GSAI-ML/LLaDA-V (2,557 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

