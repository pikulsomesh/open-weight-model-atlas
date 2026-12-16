# License batch 83 (2026-12-16)

> For each model family below, classify into tiers A-E per 03_license_tiers.md (strict policy: debatable cases take the more conservative tier with a treatment_note). For each, output YAML: family, license_name, tier, conditions (list: mau_cap, attribution, naming_restriction, aup, maas_restriction, region_exclusion, output_use_restriction, copyleft_scope, non_commercial), the verbatim clause (<= 2 sentences) driving each condition, effective use-case verdicts (internal_tool, saas, on_device, finetune_redistribute, api_resale: allowed / conditional / prohibited / unclear), treatment_note, and confidence. Mark anything ambiguous E.

## Family `sinkinai/hassaku-hentai`

- Representative repo: https://huggingface.co/sinkinai/hassaku-hentai (3,771 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `mikeyandfriends/pixelwave-flux.1-dev-03`

- Representative repo: https://huggingface.co/mikeyandfriends/PixelWave_FLUX.1-dev_03 (3,762 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: https://huggingface.co/black-forest-labs/FLUX.1-dev/blob/main/LICENSE.md
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `tiiuae/falcon-h1r`

- Representative repo: https://huggingface.co/tiiuae/Falcon-H1R-7B (3,621 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: https://falconllm.tii.ae/falcon-terms-and-conditions.html
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `nvidia/omni-dreams-models`

- Representative repo: https://huggingface.co/nvidia/omni-dreams-models (3,612 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
- Gated: yes

### `LICENSE` (verbatim)
Source: https://huggingface.co/nvidia/omni-dreams-models/blob/main/LICENSE

```text
NVIDIA Open Model License Agreement

Last Modified: October 24, 2025

This NVIDIA Open Model License Agreement (the “Agreement”) is a legal agreement between the Legal Entity You represent, or if no entity is identified, You and NVIDIA Corporation and its Affiliates (“NVIDIA”) and governs Your use of the Models that NVIDIA provides to You under this Agreement. NVIDIA and You are each a “party” and collectively the “parties.”

NVIDIA models released under this Agreement are intended to be used permissively and enable the further development of AI technologies. Subject to the terms of this Agreement, NVIDIA confirms that:

  - Models are commercially usable.

  - You are free to create and distribute Derivative Models.

  - NVIDIA does not claim ownership to any outputs generated using the Models or Derivative Models.

By using, reproducing, modifying, distributing, performing or displaying any portion or element of the Model or Derivative Model, or otherwise accepting the terms of this Agreement, you agree to be bound by this Agreement.

1. Definitions. The following definitions apply to this Agreement:

1.1. "Derivative Model" means all (a) modifications to the Model, (b) works based on the Model, and (c) any other derivative works of the Model. An output is not a Derivative Model.

1.2. "Legal Entity" means the union of the acting entity and all other entities that control, are controlled by, or are under common control with that entity. For the purposes of this definition, "control" means (a) the power, direct or indirect, to cause the direction or management of such entity, whether by contract or otherwise, or (b) ownership of fifty percent (50%) or more of the outstanding shares, or (c) beneficial ownership of such entity.

1.3. “Model” means the machine learning model, software, checkpoints, learnt weights, algorithms, parameters, configuration files and documentation shared under this Agreement.

1.4. "NVIDIA Cosmos Model" means a multimodal Model shared under this Agreement

1.5. "Special-Purpose Model" means a Model that is only competent in a narrow set of purpose-specific tasks and should not be used for unintended or general-purpose applications

1.6. “You” or “Your” means an individual or Legal Entity exercising permissions granted by this Agreement.

2. Conditions for Use, License Grant, AI Ethics and IP Ownership.

2.1. Conditions for Use. The Model and any Derivative Model are subject to additional terms as described in Section 2 and Section 3 of this Agreement and govern Your use. If You institute copyright or patent litigation against any entity (including a cross-claim or counterclaim in a lawsuit) alleging that the Model or a Derivative Model constitutes direct or contributory copyright or patent infringement, then any licenses granted to You under this Agreement for that Model or Derivative Model will terminate as of the date such litigation is filed. If You bypass, disable, reduce the efficacy of, or circumvent any technical limitation, safety guardrail or associated safety guardrail hyperparameter, encryption, security, digital rights management, or authentication mechanism (collectively “Guardrail”) contained in the Model without a substantially similar Guardrail appropriate for your use case, your rights under this Agreement will automatically terminate. NVIDIA may indicate in relevant documentation that a Model is a Special-Purpose Model. NVIDIA may update this Agreement to comply with legal and regulatory requirements at any time and You agree to either comply with any updated license or cease Your copying, use, and distribution of the Model and any Derivative Model.

2.2. License Grant. The rights granted herein are explicitly conditioned on Your full compliance with the terms of this Agreement. Subject to the terms and conditions of this Agreement, NVIDIA hereby grants to You a perpetual, worldwide, non-exclusive, no-charge, royalty-free, revocable (as stated in Section 2.1) license to publicly perform, publicly display, reproduce, use, create derivative works of, make, have made, sell, offer for sale, distribute (through multiple tiers of distribution) and import the Model.

2.3. AI Ethics. Use of the Models under the Agreement must be consistent with NVIDIA’s Trustworthy AI terms found at https://www.nvidia.com/en-us/agreements/trustworthy-ai/terms/.

2.4. NVIDIA owns the Model and any Derivative Models created by NVIDIA. Subject to NVIDIA’s underlying ownership rights in the Model or its Derivative Models, You are and will be the owner of Your Derivative Models. NVIDIA claims no ownership rights in outputs. You are responsible for outputs and their subsequent uses. Except as expressly granted in this Agreement, (a) NVIDIA reserves all rights, interests and remedies in connection with the Model and (b) no other license or right is granted to you by implication, estoppel or otherwise.

3. Redistribution. You may reproduce and distribute copies of the Model or Derivative Models thereof in any medium, with or without modifications, provided that You meet the following conditions:

3.1. If you distribute the Model, You must give any other recipients of the Model a copy of this Agreement and include the following attribution notice within a “Notice” text file with such copies: “Licensed by NVIDIA Corporation under the NVIDIA Open Model License”;

3.2. If you distribute or make available a NVIDIA Cosmos Model, or a product or service (including an AI model) that contains or uses a NVIDIA Cosmos Model, use a NVIDIA Cosmos Model to create a Derivative Model, or use a NVIDIA Cosmos Model or its outputs to create, train, fine tune, or otherwise improve an AI model, you will include “Built on NVIDIA Cosmos” on a related website, user interface, blogpost, about page, or product documentation; and

3.3. You may add Your own copyright statement to Your modifications and may provide additional or different license terms and conditions for use, reproduction, or distribution of Your modifications, or for any such Derivative Models as a whole, provided Your use, reproduction, and distribution of the Model otherwise complies with the conditions stated in this Agreement.

4. Separate Components. The Models may include or be distributed with components provided with separate legal notices or terms that accompany the components, such as an Open Source Software License or other third-party license. The components are subject to the applicable other licenses, including any proprietary notices, disclaimers, requirements and extended use rights; except that this Agreement will prevail regarding the use of third-party Open Source Software License, unless a third-party Open Source Software License requires its license terms to prevail. “Open Source Software License” means any software, data or documentation subject to any license identified as an open source license by the Open Source Initiative (https://opensource.org), Free Software Foundation (https://www.fsf.org) or other similar open source organization or listed by the Software Package Data Exchange (SPDX) Workgroup under the Linux Foundation (https://www.spdx.org).

5. Trademarks. This Agreement does not grant permission to use the trade names, trademarks, service marks, or product names of NVIDIA, except as required for reasonable and customary use in describing the origin of the Model and reproducing the content of the “Notice” text file.

6. Disclaimer of Warranty. Unless required by applicable law or agreed to in writing, NVIDIA provides the Model on an “AS IS” BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied, including, without limitation, any warranties or conditions of TITLE, NON-INFRINGEMENT, MERCHANTABILITY, or FITNESS FOR A PARTICULAR PURPOSE. You are solely responsible for reviewing Model documentation, including any Special-Purpose Model limitations, and determining the appropriateness of using or redistributing the Model, Derivative Models and outputs. You assume any risks associated with Your exercise of permissions under this Agreement.

7. Limitation of Liability. In no event and under no legal theory, whether in tort (including negligence), contract, or otherwise, unless required by applicable law (such as deliberate and grossly negligent acts) or agreed to in writing, will NVIDIA be liable to You for damages, including any direct, indirect, special, incidental, or consequential damages of any character arising as a result of this Agreement or out of the use or inability to use the Model, Derivative Models or outputs (including but not limited to damages for loss of goodwill, work stoppage, computer failure or malfunction, or any and all other commercial damages or losses), even if NVIDIA has been advised of the possibility of such damages.

8. Indemnity. You will indemnify and hold harmless NVIDIA from and against any claim by any third party arising out of or related to your use or distribution of the Model, Derivative Models or outputs.

9. Feedback. NVIDIA appreciates your feedback, and You agree that NVIDIA may use it without restriction or compensation to You.

10. Governing Law. This Agreement will be governed in all respects by the laws of the United States and the laws of the State of Delaware, without regard to conflict of laws principles or the United Nations Convention on Contracts for the International Sale of Goods. The state and federal courts residing in Santa Clara County, California will have exclusive jurisdiction over any dispute or claim arising out of or related to this Agreement, and the parties irrevocably consent to personal jurisdiction and venue in those courts; except that, either party may apply for injunctive remedies or an equivalent type of urgent legal relief in any jurisdiction.

11. Trade and Compliance. You agree to comply with all applicable export, import, trade and economic sanctions laws and regulations, as amended, including without limitation U.S. Export Administration Regulations and Office of Foreign Assets Control regulations. These laws include restrictions on destinations, end-users and end-use.

Version Release Date: October 24, 2025

```

### Model card: License section (verbatim)

```text
Governing Download Terms: Use of the model is governed by the [NVIDIA Open Model License Agreement](https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/).
```

## Family `avaturn-live/avtr-1`

- Representative repo: https://huggingface.co/avaturn-live/avtr-1 (3,605 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: LICENSE
- Gated: yes

### `LICENSE` (verbatim)
Source: https://huggingface.co/avaturn-live/avtr-1/blob/main/LICENSE

```text
# **AVTR-1**

## *Community License Agreement*

| Licensor | Goodsize Inc. |
| :---- | :---- |
| **Model** | AVTR-1 |
| **License date** | May 20, 2026 |
| **Repository** | https://github.com/avaturn-live/avtr-1 |
| **Contact** | hello@avaturn.me |

*By using or distributing any portion or element of AVTR-1, you agree to be bound by this Agreement.*

# **1\. Definitions**

**"Agreement"** means the terms and conditions for the license, use, reproduction, and distribution of AVTR-1 and the Complementary Materials, as specified in this document.

**"Control"** means the direct or indirect ownership of more than fifty percent (50%) of the voting securities or other ownership interests, or the power to direct the management and policies of such Entity through voting rights, contract, or otherwise.

**"Data"** means a collection of information and/or content extracted from the dataset used with AVTR-1, including to train, pretrain, or otherwise evaluate AVTR-1. The Data is not licensed under this Agreement.

**"Derivatives of AVTR-1"** means all modifications to AVTR-1, works based on AVTR-1, or any other model which is created or initialized by transfer of patterns of the weights, parameters, activations or output of AVTR-1, to the other model, in order to cause the other model to perform similarly to AVTR-1, including — but not limited to — distillation methods entailing the use of intermediate data representations or methods based on the generation of synthetic data by AVTR-1 for training the other model. For clarity, Derivatives of AVTR-1 include: (i) any fine-tuned or adapted weights, parameters, or checkpoints derived from AVTR-1; (ii) derivative model architectures that incorporate or are based upon AVTR-1's architecture; and (iii) any modified or extended versions of the Complementary Materials. All intellectual property rights in Derivatives of AVTR-1 shall be subject to the terms of this Agreement, and you may not claim exclusive ownership rights in any Derivatives of AVTR-1 that would restrict the rights granted herein.

**"Entity"** means any individual, corporation, partnership, limited liability company, or other legal entity. For purposes of this Agreement, an Entity shall be deemed to include, on an aggregative basis, all subsidiaries, affiliates, and other companies under common Control with such Entity. When determining whether an Entity meets any threshold under this Agreement (including revenue thresholds), all subsidiaries, affiliates, and companies under common Control shall be considered collectively.

**"Harm"** includes but is not limited to physical, mental, psychological, financial and reputational damage, pain, or loss.

**"Licensor or Goodsize Inc."** means the owner that is granting the license under this Agreement. For the purposes of this Agreement, the Licensor is Goodsize Inc.

**"AVTR-1"** means the large language models, text/image/video/audio/3D generation models, and multimodal large language models and their software and algorithms, including trained model weights, parameters (including optimizer states), machine-learning model code, inference-enabling code, training-enabling code, fine-tuning enabling code, accompanying source code, scripts, documentation, tutorials, examples, and all other elements of the foregoing distributed and made publicly available by Goodsize Inc. (including, for example, at https://github.com/avaturn-live/avtr-1) for the AVTR-1 model released on May 20, 2026\. This license is applicable to all AVTR-1 versions released since May 20, 2026, and all future releases of AVTR-1 under this license.

**"Output"** means the results of operating AVTR-1 as embodied in informational content resulting therefrom.

**"you (or your)"** means an individual or legal Entity licensing AVTR-1 in accordance with this Agreement and/or making use of AVTR-1 for whichever purpose and in any field of use, including usage of AVTR-1 in an end-use application — e.g. chatbot, translator, image generator.

# **2\. Grant of License**

Subject to the terms and conditions of this Agreement, you are granted a non-exclusive, worldwide, non-transferable and royalty-free limited license under Licensor's intellectual property or other rights owned by Licensor embodied in AVTR-1 to use, reproduce, prepare, distribute, publicly display, publicly perform, sublicense, copy, create derivative works of, and make modifications to AVTR-1, for any purpose, subject to the restrictions set forth in Attachment A; provided however, that Entities with annual revenues of at least $10,000,000 (the “Commercial Entities”) are required to obtain a paid commercial use license in order to use AVTR-1 and Derivatives of AVTR-1, subject to the terms and provisions of a different license (the “Commercial Use Agreement”), as will be provided by the Licensor. Commercial Entities interested in such a commercial license are required to contact Licensor (https://avaturn.live/model/licensing). Any commercial use of AVTR-1 or Derivatives of AVTR-1 by the Commercial Entities not in accordance with this Agreement and/or the Commercial Use Agreement is strictly prohibited and shall be deemed a material breach of this Agreement. Such material breach will be subject, in addition to any license fees owed to Licensor for the period such Commercial Entity used AVTR-1 (as will be determined by Licensor), to liquidated damages, which will be paid to Licensor immediately upon demand, in an amount equal to double the amount that would otherwise have been paid by you for the relevant period of time. Such amount reflects a reasonable estimation of the losses and administrative costs incurred due to such breach. You agree and understand that this remedy does not limit the Licensor's right to pursue other remedies available at law or equity.

# **3\. Distribution and Redistribution**

You may host for third parties remote access purposes (e.g. software-as-a-service), reproduce and distribute copies of AVTR-1 or Derivatives of AVTR-1 thereof in any medium, with or without modifications, provided that you meet the following conditions:

**(a)** Use-based restrictions as referenced in paragraph 4 and all provisions of Attachment A MUST be included as an enforceable provision by you in any type of legal agreement (e.g. a license) governing the use and/or distribution of AVTR-1 or Derivatives of AVTR-1, and you shall give notice to subsequent users you distribute to, that AVTR-1 or Derivatives of AVTR-1 are subject to paragraph 4 and Attachment A in their entirety, including all use restrictions and acceptable use policies;

**(b)** You must provide any third party recipients of AVTR-1 or Derivatives of AVTR-1 a copy of this Agreement, including all attachments and use policies. Any Derivative of AVTR-1 (as defined in Section 1, including but not limited to fine-tuned weights, modified training code, models trained on Outputs, or any other derivative) must be distributed exclusively under the terms of this Agreement with a complete copy of this license included;

**(c)** You must cause any modified files to carry prominent notices stating that you changed the files;

**(d)** You must retain all copyright, patent, trademark, and attribution notices excluding those notices that do not pertain to any part of AVTR-1, Derivatives of AVTR-1.

You may add your own copyright statement to your modifications and may provide additional or different license terms and conditions — respecting paragraph 3(a) — for use, reproduction, or distribution of your modifications, or for any such Derivatives of AVTR-1 as a whole, provided your use, reproduction, and distribution of AVTR-1 otherwise complies with the conditions stated in this Agreement, and you provide a complete copy of this Agreement with any such use, reproduction and distribution of AVTR-1 and any Derivatives thereof.

# **4\. Use-based Restrictions**

The restrictions set forth in Attachment A are considered Use-based restrictions. Therefore, you cannot use AVTR-1 and the Derivatives of AVTR-1 in violation of the specified restricted uses. You may use AVTR-1 subject to this Agreement, including only for lawful purposes and in accordance with the Agreement. “Use” may include creating any content with, fine-tuning, updating, running, training, evaluating and/or re-parametrizing AVTR-1. You shall require all of your users who use AVTR-1 or a Derivative of AVTR-1 to comply with the terms of this paragraph 4\.

# **5\. The Output You Generate**

Except as set forth herein, Licensor claims no rights in the Output you generate using AVTR-1. You are accountable for input you insert into AVTR-1, the Output you generate and its subsequent uses. No use of the Output can contravene any provision as stated in the Agreement.

# **6\. Updates and Runtime Restrictions**

To the maximum extent permitted by law, Licensor reserves the right to restrict (remotely or otherwise) usage of AVTR-1 in violation of this Agreement, update AVTR-1 through electronic means, or modify the Output of AVTR-1 based on updates. You shall undertake reasonable efforts to use the latest version of AVTR-1. Any use of the non-current version of AVTR-1 is done solely at your risk.

# **7\. Export Controls and Sanctions Compliance**

You acknowledge that AVTR-1, Derivatives of AVTR-1 may be subject to export control laws and regulations, including but not limited to the U.S. Export Administration Regulations and sanctions programs administered by the Office of Foreign Assets Control (OFAC). You represent and warrant that you and any users of AVTR-1 are not (i) located in, organized under the laws of, or ordinarily resident in any country or territory subject to comprehensive sanctions; (ii) identified on any U.S. government restricted party list, including the Specially Designated Nationals and Blocked Persons List; or (iii) otherwise prohibited from receiving AVTR-1 under applicable law. You shall not export, re-export, or transfer AVTR-1, directly or indirectly, in violation of any applicable export control or sanctions laws or regulations. You agree to comply with all applicable trade control laws and shall indemnify and hold Licensor harmless from any claims arising from your failure to comply with such laws.

# **8\. Trademarks and Related**

Nothing in this Agreement permits you to make use of Licensor's trademarks, trade names, logos or to otherwise suggest endorsement or misrepresent the relationship between the parties; and any rights not expressly granted herein are reserved by the Licensor.

# **9\. Disclaimer of Warranty**

Unless required by applicable law or agreed to in writing, Licensor provides AVTR-1 on an “AS IS” BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied, including, without limitation, any warranties or conditions of TITLE, NON-INFRINGEMENT, MERCHANTABILITY, or FITNESS FOR A PARTICULAR PURPOSE. You are solely responsible for determining the appropriateness of using or redistributing AVTR-1 and Derivatives of AVTR-1 and assume any risks associated with your exercise of permissions under this Agreement.

# **10\. Limitation of Liability**

In no event and under no legal theory, whether in tort (including negligence), contract, or otherwise, unless required by applicable law (such as deliberate and grossly negligent acts) or agreed to in writing, shall Licensor be liable to you for damages, including any direct, indirect, special, incidental, or consequential damages of any character arising as a result of this Agreement or out of the use or inability to use AVTR-1 (including but not limited to damages for loss of goodwill, work stoppage, computer failure or malfunction, or any and all other commercial damages or losses), even if Licensor has been advised of the possibility of such damages.

# **11\. Accepting Warranty or Additional Liability**

While redistributing AVTR-1 and Derivatives of AVTR-1, you may, provided you do not violate the terms of this Agreement, choose to offer and charge a fee for, acceptance of support, warranty, indemnity, or other liability obligations. However, in accepting such obligations, you may act only on your own behalf and on your sole responsibility, not on behalf of Licensor, and only if you agree to indemnify, defend, and hold Licensor harmless for any liability incurred by, or claims asserted against Licensor, by reason of your accepting any such warranty or additional liability.

# **12\. Governing Law**

This Agreement and all relations, disputes, claims and other matters arising hereunder (including non-contractual disputes or claims) will be governed exclusively by, and construed exclusively in accordance with, the laws of the State of New York. To the extent permitted by law, choice of laws rules and the United Nations Convention on Contracts for the International Sale of Goods will not apply. For the purposes of adjudicating any action or proceeding to enforce the terms of this Agreement, you hereby irrevocably consent to the exclusive jurisdiction of, and venue in, the federal and state courts located in the County of New York within the State of New York. The prevailing party in any claim or dispute between the parties under this Agreement will be entitled to reimbursement of its reasonable attorneys' fees and costs. You hereby waive the right to a trial by jury, to participate in a class or representative action (including in arbitration), or to combine individual proceedings in court or in arbitration without the consent of all parties.

# **13\. Term and Termination**

This Agreement is effective upon your acceptance and continues until terminated. Licensor may terminate this Agreement immediately upon written notice to you if you breach any provision of this Agreement, including but not limited to violations of the use restrictions in Attachment A or unauthorized commercial use. Upon termination: (a) all rights granted to you under this Agreement will immediately cease; (b) you must immediately cease all use of AVTR-1 and Derivatives of AVTR-1; (c) you must delete or destroy all copies of AVTR-1 and Derivatives of AVTR-1 in your possession or control; and (d) you must notify any third parties to whom you distributed AVTR-1 or Derivatives of AVTR-1 of the termination. Sections 8–13, and Section 15 shall survive termination of this Agreement. Termination does not relieve you of any obligations incurred prior to termination, including payment obligations under Section 2\. In addition, if You commence a lawsuit or other proceedings (including a cross-claim or counterclaim in a lawsuit) against Licensor or any person or entity alleging that AVTR-1 or any Output, or any portion of any of the foregoing, infringe any intellectual property or other right owned or licensable by you, then all licenses granted to you under this Agreement shall terminate as of the date such lawsuit or other proceeding is filed.

# **14\. Disputes and Arbitration**

All disputes arising in connection with this Agreement shall be finally settled by arbitration under the Rules of Arbitration of the International Chamber of Commerce (“ICC Rules”), by one (1) arbitrator appointed in accordance with the ICC Rules. The seat of arbitration shall be New York, NY, USA, and the proceedings shall be conducted in English. The arbitrator shall be empowered to grant any relief that a court could grant. Judgment on the arbitration award may be entered by any court having jurisdiction thereof. Each party waives its right to a trial by jury and to participate in any class or representative action.

# **15\. Severability**

If any provision of this Agreement is held to be invalid, illegal or unenforceable, the remaining provisions shall be unaffected thereby and remain valid as if such provision had not been set forth herein.

*END OF TERMS AND CONDITIONS*

# **Attachment A**

## *Use Restrictions*

When using the Outputs, AVTR-1 and any Derivatives thereof, you will comply with the Acceptable Use Policy. In addition, you agree not to use the Outputs, AVTR-1 or its Derivatives in any of the following ways:

**1\.** In any way that violates any applicable national, federal, state, local or international law or regulation;

**2\.** For the purpose of exploiting, Harming or attempting to exploit or Harm minors in any way;

**3\.** To generate or disseminate false information and/or content with the purpose of Harming others;

**4\.** To generate or disseminate personal identifiable information that can be used to Harm an individual;

**5\.** To generate or disseminate information and/or content (e.g. images, code, posts, articles), and place the information and/or content in any context (e.g. bot generating tweets) without expressly and intelligibly disclaiming that the information and/or content is machine generated;

**6\.** To defame, disparage or otherwise harass others;

**7\.** To impersonate or attempt to impersonate (e.g. deepfakes) others without their consent;

**8\.** For fully automated decision making that adversely impacts an individual's legal rights or otherwise creates or modifies a binding, enforceable obligation;

**9\.** For any use intended to or which has the effect of discriminating against or Harming individuals or groups based on online or offline social behavior or known or predicted personal or personality characteristics;

**10\.** To exploit any of the vulnerabilities of a specific group of persons based on their age, social, physical or mental characteristics, in order to materially distort the behavior of a person pertaining to that group in a manner that causes or is likely to cause that person or another person physical or psychological Harm;

**11\.** For any use intended to or which has the effect of discriminating against individuals or groups based on legally protected characteristics or categories;

**12\.** To provide medical advice and medical results interpretation;

**13\.** To generate or disseminate information for the purpose to be used for administration of justice, law enforcement, immigration or asylum processes, such as predicting an individual will commit fraud/crime commitment (e.g. by text profiling, drawing causal relationships between assertions made in documents, indiscriminate and arbitrarily-targeted use);

**14\.** To generate and/or disseminate malware (including — but not limited to — ransomware) or any other content to be used for the purpose of harming electronic systems;

**15\.** To engage in, promote, incite, or facilitate discrimination or other unlawful or harmful conduct in the provision of employment, employment benefits, credit, housing, or other essential goods and services;

**16\.** To engage in, promote, incite, or facilitate the harassment, abuse, threatening, or bullying of individuals or groups of individuals;

**17\.** For military, warfare, nuclear industries or applications, weapons development, or any use in connection with activities that may cause death, personal injury, or severe physical or environmental damage;

**18\.** For commercial use only: To train, improve, or fine-tune any other machine learning model, artificial intelligence system, or competing model, except for Derivatives of AVTR-1 as expressly permitted under this Agreement;

**19\.** To circumvent, disable, or interfere with any technical limitations, safety features, content filters, or use restrictions implemented in AVTR-1 by Licensor;

**20\.** To use AVTR-1 or Derivatives of AVTR-1 in any product, service, or application that directly competes with Licensor's commercial products or services, or is designed to replace or substitute Licensor's offerings in the market, without obtaining a separate commercial license from Licensor.

*Copyright (c) 2026 Goodsize Inc. License date: May 20, 2026\. Contact: hello@avaturn.me.*
```

### Model card: License section (verbatim)

```text
AVTR-1 model weights and avatar assets are released under the **AVTR-1
Community License** — see [LICENSE](LICENSE). Bundled third-party components
(HuBERT, MODNet, grid_sample plugin) are Apache-2.0 — see
[THIRD-PARTY-NOTICES.md](THIRD-PARTY-NOTICES.md).

### Non-commercial dependency

The pipeline uses InsightFace's pretrained SCRFD detector and 2D106 landmark
model, which are licensed for **non-commercial research use only**. To use
AVTR-1 commercially you must either obtain a commercial license from
InsightFace (deepinsight@gmail.com) or replace these models with
permissively-licensed alternatives (e.g., MediaPipe). A future release will
do this swap.

### Commercial use (once InsightFace is replaced)

The AVTR-1 Community License permits commercial use by entities below
**USD 10,000,000** in annual revenue, subject to Attachment A of the
LICENSE. Entities at or above that threshold require a **Commercial Use
Agreement** (hello@avaturn.me).

The **Avaturn Streamer** (in the GitHub repo's `src/avaturn_live_streamer/`)
is separately licensed under the PolyForm Noncommercial License 1.0.0 and
is not included in this HF repo; commercial use of the Streamer requires a
separate Streamer Commercial License regardless of revenue.

### Acceptable use

Use of AVTR-1 is subject to the Use Restrictions in Attachment A of the
[LICENSE](LICENSE), which prohibit (among other things) generating
non-consensual deepfakes, harassment, harm to minors, and use in fully
automated legal-rights decisions.
```

## Family `warmbloodaban/anything-to-real-characters`

- Representative repo: https://huggingface.co/WarmBloodAban/Anything_to_Real_Characters (3,603 downloads)
- Other repos: none
- HF license tags in family: artistic-2.0
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `baselabs/groundhog-1`

- Representative repo: https://huggingface.co/baselabs/groundhog-1 (3,587 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: LICENSE
- Gated: no

### `LICENSE` (verbatim)
Source: https://huggingface.co/baselabs/groundhog-1/blob/main/LICENSE

```text
This repository contains a modified version of a third-party model.
- Baseten's modifications are licensed under the MIT License below.
- The underlying base model is licensed under the Apache License,
  Version 2.0 (https://www.apache.org/licenses/LICENSE-2.0). Your use of the
  model is also subject to that license. See NOTICE for attribution.

MIT License

Copyright (c) 2026 Baseten Labs, Inc.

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

```

### `NOTICE` (verbatim)
Source: https://huggingface.co/baselabs/groundhog-1/blob/main/NOTICE

```text
groundhog-1
Copyright (c) 2026 Baseten Labs, Inc.

The model weights in this repository are a modified version of Gemma 4 26B A4B
IT (https://huggingface.co/google/gemma-4-26B-A4B-it), made available by
Google LLC under the Apache License, Version 2.0. Baseten modified the weights
by further training. The Apache License, Version 2.0 is available at
https://www.apache.org/licenses/LICENSE-2.0. Baseten's modifications are
licensed under the MIT License (see LICENSE). Gemma is a trademark of Google
LLC; this model is not affiliated with or endorsed by Google.

```

### Model card: License section (verbatim)

```text
groundhog-1 is fine-tuned by Baseten from [Gemma 4 26B A4B IT](https://huggingface.co/google/gemma-4-26B-A4B-it), which is licensed under the [Apache License 2.0](https://www.apache.org/licenses/LICENSE-2.0). Baseten's modifications are released under the MIT License. Use of the model is subject to both licenses; see [LICENSE](LICENSE) and [NOTICE](NOTICE).
```

## Family `drivendata/pasketti-phonetic`

- Representative repo: https://huggingface.co/drivendata/pasketti-phonetic (3,560 downloads)
- Other repos: none
- HF license tags in family: bigcode-openrail-m
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `nvidia/nemotron-cascade`

- Representative repo: https://huggingface.co/nvidia/Nemotron-Cascade-14B-Thinking (3,549 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

### Model card: License section (verbatim)

```text
Your use of this model is governed by the [NVIDIA Open Model License](https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/).
```

## Family `nllg/detikzify-v2`

- Representative repo: https://huggingface.co/nllg/detikzify-v2-8b (3,529 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

