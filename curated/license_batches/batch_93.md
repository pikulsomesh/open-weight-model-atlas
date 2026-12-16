# License batch 93 (2026-12-16)

> For each model family below, classify into tiers A-E per 03_license_tiers.md (strict policy: debatable cases take the more conservative tier with a treatment_note). For each, output YAML: family, license_name, tier, conditions (list: mau_cap, attribution, naming_restriction, aup, maas_restriction, region_exclusion, output_use_restriction, copyleft_scope, non_commercial), the verbatim clause (<= 2 sentences) driving each condition, effective use-case verdicts (internal_tool, saas, on_device, finetune_redistribute, api_resale: allowed / conditional / prohibited / unclear), treatment_note, and confidence. Mark anything ambiguous E.

## Family `hotshotco/hotshot-xl`

- Representative repo: https://huggingface.co/hotshotco/Hotshot-XL (2,407 downloads)
- Other repos: none
- HF license tags in family: openrail++
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

### `LICENSE.md` (verbatim)
Source: https://huggingface.co/hotshotco/Hotshot-XL/blob/main/LICENSE.md

```text
Copyright (c) 2023 Natural Synthetics
CreativeML Open RAIL++-M License dated Oct 03, 2023

Section I: PREAMBLE
Multimodal generative models are being widely adopted and used, and have the potential to transform the way artists, among other individuals, conceive and benefit from AI or ML technologies as a tool for content creation.
Notwithstanding the current and potential benefits that these artifacts can bring to society at large, there are also concerns about potential misuses of them, either due to their technical limitations or ethical considerations.
In short, this license strives for both the open and responsible downstream use of the accompanying model. When it comes to the open character, we took inspiration from open source permissive licenses regarding the grant of IP rights. Referring to the downstream responsible use, we added use-based restrictions not permitting the use of the model in very specific scenarios, in order for the licensor to be able to enforce the license in case potential misuses of the Model may occur. At the same time, we strive to promote open and responsible research on generative models for art and content generation.
Even though downstream derivative versions of the model could be released under different licensing terms, the latter will always have to include - at minimum - the same use-based restrictions as the ones in the original license (this license). We believe in the intersection between open and responsible AI development; thus, this agreement aims to strike a balance between both in order to enable responsible open-science in the field of AI.
This CreativeML Open RAIL++-M License governs the use of the model (and its derivatives) and is informed by the model card associated with the model.
NOW THEREFORE, You and Licensor agree as follows:
Definitions
"License" means the terms and conditions for use, reproduction, and Distribution as defined in this document.
"Data" means a collection of information and/or content extracted from the dataset used with the Model, including to train, pretrain, or otherwise evaluate the Model. The Data is not licensed under this License.
"Output" means the results of operating a Model as embodied in informational content resulting therefrom.
"Model" means any accompanying machine-learning based assemblies (including checkpoints), consisting of learnt weights, parameters (including optimizer states), corresponding to the model architecture as embodied in the Complementary Material, that have been trained or tuned, in whole or in part on the Data, using the Complementary Material.
"Derivatives of the Model" means all modifications to the Model, works based on the Model, or any other model which is created or initialized by transfer of patterns of the weights, parameters, activations or output of the Model, to the other model, in order to cause the other model to perform similarly to the Model, including - but not limited to - distillation methods entailing the use of intermediate data representations or methods based on the generation of synthetic data by the Model for training the other model.
"Complementary Material" means the accompanying source code and scripts used to define, run, load, benchmark or evaluate the Model, and used to prepare data for training or evaluation, if any. This includes any accompanying documentation, tutorials, examples, etc, if any.
"Distribution" means any transmission, reproduction, publication or other sharing of the Model or Derivatives of the Model to a third party, including providing the Model as a hosted service made available by electronic or other remote means - e.g. API-based or web access.
"Licensor" means the copyright owner or entity authorized by the copyright owner that is granting the License, including the persons or entities that may have rights in the Model and/or distributing the Model.
"You" (or "Your") means an individual or Legal Entity exercising permissions granted by this License and/or making use of the Model for whichever purpose and in any field of use, including usage of the Model in an end-use application - e.g. chatbot, translator, image generator.
"Third Parties" means individuals or legal entities that are not under common control with Licensor or You.
"Contribution" means any work of authorship, including the original version of the Model and any modifications or additions to that Model or Derivatives of the Model thereof, that is intentionally submitted to Licensor for inclusion in the Model by the copyright owner or by an individual or Legal Entity authorized to submit on behalf of the copyright owner. For the purposes of this definition, "submitted" means any form of electronic, verbal, or written communication sent to the Licensor or its representatives, including but not limited to communication on electronic mailing lists, source code control systems, and issue tracking systems that are managed by, or on behalf of, the Licensor for the purpose of discussing and improving the Model, but excluding communication that is conspicuously marked or otherwise designated in writing by the copyright owner as "Not a Contribution."
"Contributor" means Licensor and any individual or Legal Entity on behalf of whom a Contribution has been received by Licensor and subsequently incorporated within the Model.

Section II: INTELLECTUAL PROPERTY RIGHTS
Both copyright and patent grants apply to the Model, Derivatives of the Model and Complementary Material. The Model and Derivatives of the Model are subject to additional terms as described in 

Section III.
Grant of Copyright License. Subject to the terms and conditions of this License, each Contributor hereby grants to You a perpetual, worldwide, non-exclusive, no-charge, royalty-free, irrevocable copyright license to reproduce, prepare, publicly display, publicly perform, sublicense, and distribute the Complementary Material, the Model, and Derivatives of the Model.
Grant of Patent License. Subject to the terms and conditions of this License and where and as applicable, each Contributor hereby grants to You a perpetual, worldwide, non-exclusive, no-charge, royalty-free, irrevocable (except as stated in this paragraph) patent license to make, have made, use, offer to sell, sell, import, and otherwise transfer the Model and the Complementary Material, where such license applies only to those patent claims licensable by such Contributor that are necessarily infringed by their Contribution(s) alone or by combination of their Contribution(s) with the Model to which such Contribution(s) was submitted. If You institute patent litigation against any entity (including a cross-claim or counterclaim in a lawsuit) alleging that the Model and/or Complementary Material or a Contribution incorporated within the Model and/or Complementary Material constitutes direct or contributory patent infringement, then any patent licenses granted to You under this License for the Model and/or Work shall terminate as of the date such litigation is asserted or filed.
Section III: CONDITIONS OF USAGE, DISTRIBUTION AND REDISTRIBUTION
Distribution and Redistribution. You may host for Third Party remote access purposes (e.g. software-as-a-service), reproduce and distribute copies of the Model or Derivatives of the Model thereof in any medium, with or without modifications, provided that You meet the following conditions: Use-based restrictions as referenced in paragraph 5 MUST be included as an enforceable provision by You in any type of legal agreement (e.g. a license) governing the use and/or distribution of the Model or Derivatives of the Model, and You shall give notice to subsequent users You Distribute to, that the Model or Derivatives of the Model are subject to paragraph 5. This provision does not apply to the use of Complementary Material. You must give any Third Party recipients of the Model or Derivatives of the Model a copy of this License; You must cause any modified files to carry prominent notices stating that You changed the files; You must retain all copyright, patent, trademark, and attribution notices excluding those notices that do not pertain to any part of the Model, Derivatives of the Model. You may add Your own copyright statement to Your modifications and may provide additional or different license terms and conditions - respecting paragraph 4.a. - for use, reproduction, or Distribution of Your modifications, or for any such Derivatives of the Model as a whole, provided Your use, reproduction, and Distribution of the Model otherwise complies with the conditions stated in this License.
Use-based restrictions. The restrictions set forth in Attachment A are considered Use-based restrictions. Therefore You cannot use the Model and the Derivatives of the Model for the specified restricted uses. You may use the Model subject to this License, including only for lawful purposes and in accordance with the License. Use may include creating any content with, finetuning, updating, running, training, evaluating and/or reparametrizing the Model. You shall require all of Your users who use the Model or a Derivative of the Model to comply with the terms of this paragraph (paragraph 5).
The Output You Generate. Except as set forth herein, Licensor claims no rights in the Output You generate using the Model. You are accountable for the Output you generate and its subsequent uses. No use of the output can contravene any provision as stated in the License.

Section IV: OTHER PROVISIONS
Updates and Runtime Restrictions. To the maximum extent permitted by law, Licensor reserves the right to restrict (remotely or otherwise) usage of the Model in violation of this License.
Trademarks and related. Nothing in this License permits You to make use of Licensors’ trademarks, trade names, logos or to otherwise suggest endorsement or misrepresent the relationship between the parties; and any rights not expressly granted herein are reserved by the Licensors.
Disclaimer of Warranty. Unless required by applicable law or agreed to in writing, Licensor provides the Model and the Complementary Material (and each Contributor provides its Contributions) on an "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied, including, without limitation, any warranties or conditions of TITLE, NON-INFRINGEMENT, MERCHANTABILITY, or FITNESS FOR A PARTICULAR PURPOSE. You are solely responsible for determining the appropriateness of using or redistributing the Model, Derivatives of the Model, and the Complementary Material and assume any risks associated with Your exercise of permissions under this License.
Limitation of Liability. In no event and under no legal theory, whether in tort (including negligence), contract, or otherwise, unless required by applicable law (such as deliberate and grossly negligent acts) or agreed to in writing, shall any Contributor be liable to You for damages, including any direct, indirect, special, incidental, or consequential damages of any character arising as a result of this License or out of the use or inability to use the Model and the Complementary Material (including but not limited to damages for loss of goodwill, work stoppage, computer failure or malfunction, or any and all other commercial damages or losses), even if such Contributor has been advised of the possibility of such damages.
Accepting Warranty or Additional Liability. While redistributing the Model, Derivatives of the Model and the Complementary Material thereof, You may choose to offer, and charge a fee for, acceptance of support, warranty, indemnity, or other liability obligations and/or rights consistent with this License. However, in accepting such obligations, You may act only on Your own behalf and on Your sole responsibility, not on behalf of any other Contributor, and only if You agree to indemnify, defend, and hold each Contributor harmless for any liability incurred by, or claims asserted against, such Contributor by reason of your accepting any such warranty or additional liability.
If any provision of this License is held to be invalid, illegal or unenforceable, the remaining provisions shall be unaffected thereby and remain valid as if such provision had not been set forth herein.

END OF TERMS AND CONDITIONS

Attachment A
Use Restrictions
You agree not to use the Model or Derivatives of the Model:
In any way that violates any applicable national, federal, state, local or international law or regulation;
For the purpose of exploiting, harming or attempting to exploit or harm minors in any way;
To generate or disseminate verifiably false information and/or content with the purpose of harming others;
To generate or disseminate personal identifiable information that can be used to harm an individual;
To defame, disparage or otherwise harass others;
For fully automated decision making that adversely impacts an individual’s legal rights or otherwise creates or modifies a binding, enforceable obligation;
For any use intended to or which has the effect of discriminating against or harming individuals or groups based on online or offline social behavior or known or predicted personal or personality characteristics;
To exploit any of the vulnerabilities of a specific group of persons based on their age, social, physical or mental characteristics, in order to materially distort the behavior of a person pertaining to that group in a manner that causes or is likely to cause that person or another person physical or psychological harm;
For any use intended to or which has the effect of discriminating against individuals or groups based on legally protected characteristics or categories;
To provide medical advice and medical results interpretation;
To generate or disseminate information for the purpose to be used for administration of justice, law enforcement, immigration or asylum processes, such as predicting an individual will commit fraud/crime commitment (e.g. by text profiling, drawing causal relationships between assertions made in documents, indiscriminate and arbitrarily-targeted use).

```

## Family `denaya/indosbert-large`

- Representative repo: https://huggingface.co/denaya/indoSBERT-large (2,371 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `kblueleaf/tipov2`

- Representative repo: https://huggingface.co/KBlueLeaf/TIPOv2-1B-A200M (2,351 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

### Model card: License section (verbatim)

```text
Released under **Kohaku License 1.0**.
```

## Family `tiiuae/falcon-h1-tiny-multilingual`

- Representative repo: https://huggingface.co/tiiuae/Falcon-H1-Tiny-Multilingual-100M-Instruct (2,328 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: https://falconllm.tii.ae/falcon-terms-and-conditions.html
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `armgpt/armeniangpt-1.0`

- Representative repo: https://huggingface.co/ArmGPT/ArmenianGPT-1.0-3B (2,299 downloads)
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

## Family `arcee-ai/llama-3.1-supernova-lite`

- Representative repo: https://huggingface.co/arcee-ai/Llama-3.1-SuperNova-Lite (2,262 downloads)
- Other repos: none
- HF license tags in family: llama3
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `nvidia/minitron`

- Representative repo: https://huggingface.co/nvidia/Minitron-4B-Base (2,259 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: https://developer.download.nvidia.com/licenses/nvidia-open-model-license-agreement-june-2024.pdf
- Gated: no

### `LICENSE` (verbatim)
Source: https://huggingface.co/nvidia/Minitron-4B-Base/blob/main/LICENSE

```text

```

### `NOTICE` (verbatim)
Source: https://huggingface.co/nvidia/Minitron-4B-Base/blob/main/NOTICE

```text
Copyright (c) 2024 NVIDIA CORPORATION & AFFILIATES. All rights reserved.
 
NVIDIA CORPORATION, its affiliates and licensors retain all intellectual property and proprietary rights in and to this material, related documentation and any modifications thereto. Any use, reproduction, disclosure or distribution of this material and related documentation without an express license agreement from NVIDIA CORPORATION or its affiliates is strictly prohibited.
```

### Model card: License section (verbatim)

```text
Minitron-4B-Base is released under the [NVIDIA Open Model License Agreement](https://developer.download.nvidia.com/licenses/nvidia-open-model-license-agreement-june-2024.pdf).
```

## Family `nvidia/nvidia-nemotronlabs-ai-for-media-sports-tennis`

- Representative repo: https://huggingface.co/nvidia/NVIDIA-NemotronLabs-AI-for-Media-Sports-Tennis (2,235 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: https://openmdw.ai/license/1-1/
- Gated: no

### `LICENSE` (verbatim)
Source: https://huggingface.co/nvidia/NVIDIA-NemotronLabs-AI-for-Media-Sports-Tennis/blob/main/LICENSE

```text
Copyright (c) 2026 NVIDIA CORPORATION & AFFILIATES. All rights reserved.


OpenMDW License Agreement, version 1.1 (OpenMDW-1.1)

By exercising rights granted to you under this agreement, you accept and agree
to its terms.

As used in this agreement, "Model Materials" means the materials provided to
you under this agreement, consisting of: (1) one or more machine learning
models (including architecture and parameters); and (2) all related artifacts
(including associated data, documentation and software) that are provided to
you hereunder.

Subject to your compliance with this agreement, permission is hereby granted,
free of charge, to deal in the Model Materials without restriction, including
under all copyright, patent, database, and trade secret rights included or
embodied therein.

If you distribute any portion of the Model Materials, you shall retain in your
distribution (1) a copy of this agreement, and (2) all copyright notices and
other notices of origin included in the Model Materials that are applicable to
your distribution.

If you file, maintain, or voluntarily participate in a lawsuit against any
person or entity asserting that the Model Materials directly or indirectly
infringe any patent or copyright, then all rights and grants made to you
hereunder are terminated, unless that lawsuit was in response to a
corresponding lawsuit first brought against you.

This agreement does not impose any restrictions or obligations with respect to
any use, modification, or sharing of any outputs generated by using the Model
Materials.

THE MODEL MATERIALS ARE PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS
OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE, TITLE, NONINFRINGEMENT, ACCURACY, OR THE
ABSENCE OF LATENT OR OTHER DEFECTS OR ERRORS, WHETHER OR NOT DISCOVERABLE, ALL
TO THE GREATEST EXTENT PERMISSIBLE UNDER APPLICABLE LAW.

YOU ARE SOLELY RESPONSIBLE FOR (1) CLEARING RIGHTS OF OTHER PERSONS THAT MAY
APPLY TO THE MODEL MATERIALS OR ANY USE THEREOF, INCLUDING WITHOUT LIMITATION
ANY PERSON'S COPYRIGHTS OR OTHER RIGHTS INCLUDED OR EMBODIED IN THE MODEL
MATERIALS; (2) OBTAINING ANY NECESSARY CONSENTS, PERMISSIONS OR OTHER RIGHTS
REQUIRED FOR ANY USE OF THE MODEL MATERIALS; OR (3) PERFORMING ANY DUE
DILIGENCE OR UNDERTAKING ANY OTHER INVESTIGATIONS INTO THE MODEL MATERIALS OR
ANYTHING INCORPORATED OR EMBODIED THEREIN.

IN NO EVENT SHALL THE PROVIDERS OF THE MODEL MATERIALS BE LIABLE FOR ANY CLAIM,
DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR
OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE MODEL MATERIALS, THE
USE THEREOF OR OTHER DEALINGS THEREIN.

```

### Model card: License section (verbatim)

```text
Governing Terms: Use of this model is governed by the [OpenMDW License Agreement v1.1 (OpenMDW-1.1)](https://openmdw.ai/license/1-1/)<br>
```

## Family `nvidia/qwen2.5-vl`

- Representative repo: https://huggingface.co/nvidia/Qwen2.5-VL-7B-Surg-CholecT50 (2,234 downloads)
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

## Family `webbrain-one/webbrain-lingloop`

- Representative repo: https://huggingface.co/webbrain-one/WebBrain-LingLoop-8B-A1.3B (2,233 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

