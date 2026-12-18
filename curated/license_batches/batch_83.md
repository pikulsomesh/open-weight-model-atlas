# License batch 83 (2026-12-18)

> For each model family below, classify into tiers A-E per 03_license_tiers.md (strict policy: debatable cases take the more conservative tier with a treatment_note). For each, output YAML: family, license_name, tier, conditions (list: mau_cap, attribution, naming_restriction, aup, maas_restriction, region_exclusion, output_use_restriction, copyleft_scope, non_commercial), the verbatim clause (<= 2 sentences) driving each condition, effective use-case verdicts (internal_tool, saas, on_device, finetune_redistribute, api_resale: allowed / conditional / prohibited / unclear), treatment_note, and confidence. Mark anything ambiguous E.

## Family `avaturn-live/avtr-1`

- Representative repo: https://huggingface.co/avaturn-live/avtr-1 (3,820 downloads)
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

## Family `abakanai/minimax-h3-hybrid`

- Representative repo: https://huggingface.co/abakanai/Minimax_h3_hybrid (3,793 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/LICENSE
- Gated: no

### `LICENSE` (verbatim)
Source: https://huggingface.co/abakanai/Minimax_h3_hybrid/blob/main/LICENSE

```text
MiniMax H3 COMMUNITY LICENSE AGREEMENT
MiniMax H3 release date/License date: August 2, 2026.
The scope of this License Agreement (this “Agreement”) is expressly limited to the “Applicable Territory” as defined below.
By clicking to accept, or by using, reproducing, modifying, distributing, running, or displaying any portion or element of the MiniMax H3 Works (including through any Hosted Services) in any manner, you acknowledge and accept the terms of this Agreement, and this Agreement shall take immediate effect upon the occurrence of such act.
I.  Definitions
1. “Acceptable Use Policy” means the policy published by MiniMax in Exhibit A.
2. “Agreement” means the terms and conditions set forth herein that govern the use, reproduction, distribution, modification, running, and display of the MiniMax H3 Works or any portion or element thereof.
3. “Applicable Territory” means worldwide, excluding the Excluded Territories.
4. “Documentation” means the specifications, manuals, and documentation concerning MiniMax H3 that are publicly released by MiniMax.
5. “Excluded Territories” means the European Union, the United Kingdom, the Republic of Korea and the United States of America.  
6. “MiniMax H3” means the video generation model, together with its software and algorithms, including trained model weights, parameters (including optimizer states), machine-learning model code, inference-supporting code, and other elements thereof made publicly available by Us, as released at https://huggingface.co/MiniMaxAI/MiniMax-H3.
7. “MiniMax H3 Works” means (i) the Materials, (ii) the Model Derivatives, and (iii) all derivatives thereof.
8. “Hosted Services” means hosted services provided via application programming interfaces (APIs), web access, or any other electronic or remote means.
9. “Licensee,” “you,” or “your” means the natural or legal person exercising rights and/or using the MiniMax H3 Works for any purpose in any field of use under this Agreement.
10. “Materials” means, collectively, MiniMax H3 and the Documentation (and any portion thereof), in each case as made available by MiniMax under this Agreement and proprietary to MiniMax.
11. “Model Derivatives” means all of the following: (i) any modification of MiniMax H3 or any Model Derivative thereof; (ii) any work based on MiniMax H3 or any Model Derivative thereof; or (iii) any other machine learning model created by transferring the patterns of the weights, parameters, operational patterns, or Outputs of MiniMax H3 or any Model Derivative thereof to another model, such that the latter model exhibits behavior similar to MiniMax H3 or its Model Derivatives, including by distillation methods, methods using intermediate data representations, or methods based on training using synthetic-data Outputs generated by MiniMax H3 or its Model Derivatives. For the avoidance of doubt, Outputs are not deemed Model Derivatives.
12. “Output” means any result of operating or otherwise using MiniMax H3 or any Model Derivatives (including through Hosted Services).
13. “Third Party” means any natural or legal person that is not under common control with us or with you.
14. “Including” means “including but not limited to.”
15. “We,” “Us”  or  “MiniMax” means Nanonoble Pte. Ltd..
II.  Grant of Rights
Solely within the Applicable Territory, we grant you a non-exclusive, non-transferable, royalty-free, limited license to use, reproduce, distribute, create derivative works (including Model Derivatives), and modify the Materials in accordance with the terms of this Agreement and the Acceptable Use Policy, based on the intellectual property and other rights owned by MiniMax that are embodied in or used by the Materials. You shall not violate (or encourage or permit any person to violate) any term of this Agreement or the Acceptable Use Policy.
We will continuously evaluate the applicable laws, regulations and compliance requirements for the Excluded Territories. In the meantime, should any person in such Excluded Territories be interested in deploying our models, you are welcome to contact us about obtaining a license, which will be granted based on robust controls and guardrails for purposes of complying with the laws, regulations and compliance requirements of the Excluded Territories.
III.  Distribution and Redistribution
Subject to and conditioned on your continuing compliance with this Agreement, including its territorial restrictions and the Acceptable Use Policy, and solely within the Applicable Territory, you may distribute or make available the MiniMax H3 Works to Third Parties within the Applicable Territory; provided, that all of the following conditions are met:
1. You must provide a copy of this Agreement to all such Third Parties who receive the MiniMax H3 Works or use your products or services related thereto;
2. You must cause any modified files to carry prominent notices stating that you have modified such files;
3. You are encouraged to:
  a. display a notice on any product or service developed using MiniMax H3 indicating that the product or service is “Powered by MiniMax H3”; 
  b. add an AI-generation identifier to files produced using generative AI models including MiniMax H3; and
  c. publish at least one technical blog post or a public statement describing your experience using MiniMax H3 Works;
4. All distributions to Third Parties (other than through Hosted Services) must be accompanied by a “NOTICE” text file containing the following notice:
  “MiniMax H3 is licensed under the MiniMax H3 Community License Agreement, Copyright © 2026 MiniMax. All Rights Reserved.”
You may add your own copyright notices on your modifications; except as provided in this Section and in Section V, however, you may not impose additional or different terms and conditions on the use, reproduction, or distribution of your modifications or of any aggregate Model Derivatives, and your use, reproduction, modification, distribution, running, and display of the work must otherwise comply with the terms and conditions of this Agreement (including the provisions concerning the Applicable Territory). If you receive the MiniMax H3 Works from a Licensee as part of an integrated end-user product, the provisions of Section III of this Agreement do not apply to you, but Section V and Exhibit A remain applicable.
IV.  Additional Commercial Terms
1. You shall obtain a separate, prior written authorization from MiniMax by contacting api@minimax.io with the subject line “MiniMax H3 licensing - authorization request”, if your commercial products and services generate more than 20 million US dollars (or equivalent in other currencies) in yearly revenue.
2. You shall prominently display “MiniMax H3”on the user interface of commercial product or service that uses MiniMax H3 or MiniMax H3 Works.
V. Use Restrictions
1. Your use of the MiniMax H3 Works must comply with applicable laws and regulations (including trade-compliance laws and regulations) and must comply with the Acceptable Use Policy for the MiniMax H3 Works, which is incorporated into this Agreement by reference. 
2. Before providing access to the MiniMax H3 Works or any product, service, or Hosted Service incorporating them, you must bind each recipient or user to enforceable terms at least as protective as the use restrictions in this Section V and Exhibit A, and you must notify each recipient or user that those restrictions apply.
3. You may not use the MiniMax H3 Works or any of their Outputs or results to improve any other artificial intelligence model (other than MiniMax H3 or its Model Derivatives).
4. You may not use, reproduce, modify, distribute, or display the MiniMax H3 Works or any of their Outputs or results outside the Applicable Territory. Any such use outside the Applicable Territory is not authorized by this Agreement.
5. If you provide or make available to any Third Party a product, service, or Hosted Service that permits the generation of Outputs using MiniMax H3 or any Model Derivative, you must, before making that product or service available and throughout its operation, implement, maintain, test, and periodically review reasonable and proportionate technical and organizational safeguards designed to prevent and mitigate access, uses, and Outputs that violate this Section V or Exhibit A, including uses or Outputs that infringe, misappropriate, or otherwise violate any Third Party’s intellectual-property or other rights. You must not knowingly disable, materially weaken, or permit the circumvention of those safeguards. You must maintain a reasonably accessible mechanism for reporting suspected violations. Upon receiving a good-faith report or otherwise obtaining actual knowledge of a violation, you must promptly investigate and take reasonable steps within your control to stop or mitigate the violation, including removing or disabling access to offending content or services and suspending or terminating repeat violators where appropriate. You are responsible for implementing and enforcing these requirements with respect to your products, services, systems, users, and downstream recipients.
VI.  Intellectual Property
1. Subject to MiniMax’s rights in the MiniMax H3 Works (and the intellectual property therein), and to your compliance with the terms and conditions of this Agreement, as between you and MiniMax, you will own the derivative works and modifications of the Materials that you have created or had created, as well as any Model Derivatives.
2. Except for the limited license expressly granted in this paragraph, no trademark license is granted under this Agreement; with respect to MiniMax H3 Works, the Licensee may not use any name or mark owned by or associated with MiniMax or any of its affiliates, except as reasonably and customarily necessary to describe and distribute the MiniMax H3 Works. MiniMax hereby grants you a license to use the “MiniMax H3” mark (the “Mark”) within the Applicable Territory solely for the purpose of complying with Section III.3; provided, that you comply with all applicable trademark-protection laws. All goodwill arising from your use of the Mark shall inure to the benefit of MiniMax.
3. If you bring or assert any suit or other legal proceeding (including a cross-claim or counterclaim in any action) against us or any other natural or legal person alleging that the Materials, any Output, or any portion of the foregoing infringes any intellectual property right or other right owned by you or for which you can obtain a license, all licenses granted to you under this Agreement will terminate as of the date such suit or proceeding is filed. You shall defend, indemnify, and hold us harmless against any Third-Party claim arising out of or related to the use or distribution of the MiniMax H3 Works by you or by any Third Party.
4. MiniMax claims no rights over the Outputs you generate. You and your users are entirely responsible for the Outputs and any subsequent use thereof.
VII.  Disclaimers and Limitations of Liability
1. We have no obligation to support, update, provide training for, or develop any further version of the MiniMax H3 Works, or to grant any license with respect thereto.
2. UNLESS AND ONLY TO THE EXTENT REQUIRED BY APPLICABLE LAW, THE MINIMAX H3 WORKS AND ANY OUTPUT AND RESULTS THEREFROM ARE PROVIDED “AS IS” WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES OF ANY KIND INCLUDING ANY WARRANTIES OF TITLE, MERCHANTABILITY, NONINFRINGEMENT, COURSE OF DEALING, USAGE OF TRADE, OR FITNESS FOR A PARTICULAR PURPOSE. YOU ARE SOLELY RESPONSIBLE FOR DETERMINING THE APPROPRIATENESS OF USING, REPRODUCING, MODIFYING, PERFORMING, DISPLAYING OR DISTRIBUTING ANY OF THE MINIMAX H3 WORKS OR OUTPUTS AND ASSUME ANY AND ALL RISKS ASSOCIATED WITH YOUR OR A THIRD PARTY’S USE OR DISTRIBUTION OF ANY OF THE MINIMAX H3 WORKS OR OUTPUTS AND YOUR EXERCISE OF RIGHTS AND PERMISSIONS UNDER THIS AGREEMENT.
3. TO THE FULLEST EXTENT PERMITTED BY APPLICABLE LAW, IN NO EVENT SHALL MINIMAX OR ITS AFFILIATES BE LIABLE UNDER ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, TORT, NEGLIGENCE, PRODUCTS LIABILITY, OR OTHERWISE, FOR ANY DAMAGES, INCLUDING ANY DIRECT, INDIRECT, SPECIAL, INCIDENTAL, EXEMPLARY, CONSEQUENTIAL OR PUNITIVE DAMAGES, OR LOST PROFITS OF ANY KIND ARISING FROM THIS AGREEMENT OR RELATED TO ANY OF THE MINIMAX H3 WORKS OR OUTPUTS, EVEN IF MINIMAX OR ITS AFFILIATES HAVE BEEN ADVISED OF THE POSSIBILITY OF ANY OF THE FOREGOING.
VIII.  Term and Termination
1. This Agreement is effective from the moment you accept this Agreement or begin accessing the Materials, and, subject to your compliance with its terms and conditions, will remain in effect until terminated as provided herein.
2. If you breach any term or condition of this Agreement, we have the right to terminate this Agreement. Upon termination, you must immediately cease accessing, using, and distributing the MiniMax H3 Works; delete or destroy all copies within your possession or control; and notify each downstream recipient that your authorization has ended. The obligations in the preceding sentence and Sections VI.1, VI.3, VII, and IX survive termination.
IX.  Governing Law and Jurisdiction
1. This Agreement, and any dispute arising out of or related to this Agreement, shall be governed by the laws of the Hong Kong Special Administrative Region of the People’s Republic of China, without regard to its conflict-of-laws rules. The United Nations Convention on Contracts for the International Sale of Goods does not apply to this Agreement.
2. Any dispute arising out of or related to this Agreement shall be subject to the exclusive jurisdiction of the courts of the Hong Kong Special Administrative Region of the People’s Republic of China with competent jurisdiction. Both MiniMax and the Licensee hereby consent to the exclusive jurisdiction of such courts for any such dispute.
Additional Note: Please note that the encoder of MiniMax H3 uses Qwen3-VL-32B, which is licensed under Apache 2.0 License: https://github.com/QwenLM/Qwen3-VL/blob/main/LICENSE.

Exhibit A — Acceptable Use Policy
MiniMax reserves the right to update this Acceptable Use Policy from time to time. 
Last revised: August 2, 2026.
MiniMax is committed to promoting the safe and fair use of its tools and features, including MiniMax H3. You agree not to use MiniMax H3, any Model Derivatives, or any Output in any of the following ways:
1. Use outside the Applicable Territory;
2. Use in any manner that violates any applicable national, federal, state, local, or international law, regulation, or other legal requirement, or that infringes, misappropriates, or otherwise violates any Third Party’s intellectual-property or other proprietary rights, including through unauthorized reproduction, distribution, public display, public performance, or creation of derivative works;
3. Use in any manner that may harm yourself or others;
4. Use to repurpose or distribute the Outputs of MiniMax H3 or any Model Derivatives in order to harm yourself or others;
5. Use to circumvent or bypass any safety guardrails or safeguards we have implemented;
6. Use in any manner that exploits or harms, or intends to exploit or harm, minors;
7. Use to generate or disseminate verifiably false information and/or content for the purpose of harming others or influencing elections;
8. Use to manufacture or facilitate false online engagement, including fake reviews and other means of false online engagement;
9. Use to intentionally defame, disparage, or otherwise harass others;
10. Use to generate and/or disseminate malware (including ransomware) or any other content intended to damage electronic systems;
11. Use to generate or disseminate personally identifiable information for the purpose of harming others;
12. Use to generate or disseminate information (including images, code, posts, or articles) in or to any public environment (including via bot tweets or similar means) without clearly and prominently disclosing that such information and/or content is machine-generated;
13. Use to impersonate another person without that person’s consent, authorization, or lawful right to do so;
14. Use to make high-risk automated decisions in critical domains that affect individual safety, rights, or well-being (such as law enforcement, immigration, healthcare or medical services, critical-infrastructure management, product-safety components, essential services, credit, employment, housing, education, social scoring, or insurance);
15. Use in any manner that violates or disregards the social, ethical, or moral standards of other countries or regions;
16. Use to carry out, assist, threaten, incite, plan, advocate for, or encourage violent extremism or terrorism;
17. Use for any purpose intended to discriminate against, or harm, individuals or groups based on protected characteristics or categories, online or offline social behavior, or known or predicted personality traits;
18. Use to intentionally exploit the vulnerabilities of specific populations based on age, social, physical, or psychological characteristics, so as to materially distort the behavior of a member of that group in a manner that causes, or is likely to cause, physical or psychological harm to that person or to others;
19. Use for military purposes;
20. Use to engage in any unauthorized or unlicensed professional activity, including but not limited to financial, legal, medical or healthcare, or other professional practice.

```

### `NOTICE` (verbatim)
Source: https://huggingface.co/abakanai/Minimax_h3_hybrid/blob/main/NOTICE

```text
MiniMax H3 is licensed under the MiniMax H3 Community License Agreement, Copyright © 2026 MiniMax. All Rights Reserved.

Modified files in this repository contain community-created mixed-precision NVFP4/INT8 ConvRot conversions of the MiniMax H3 Ref2VA Pruned diffusion weights. The modifications and associated Blackwell benchmarking were produced independently by abakanai and are not an official MiniMax release.

```

### Model card: License section (verbatim)

```text
The MiniMax H3 diffusion weights and derivatives are governed by the **[MiniMax H3 Community License Agreement](https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/LICENSE)**, not Apache-2.0. The license contains territorial restrictions, an Acceptable Use Policy, redistribution requirements, and additional commercial terms. In particular, the defined applicable territory excludes the European Union, the United Kingdom, the Republic of Korea, and the United States of America. Read the full [`LICENSE`](./LICENSE) and [`NOTICE`](./NOTICE) before downloading, using, or redistributing these files.

The separately distributed Qwen3-VL-32B encoder is licensed under Apache-2.0 by its respective authors.
```

## Family `sinkinai/hassaku-hentai`

- Representative repo: https://huggingface.co/sinkinai/hassaku-hentai (3,792 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `stanford-oval/churro`

- Representative repo: https://huggingface.co/stanford-oval/churro-3B (3,766 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: LICENSE
- Gated: no

### `LICENSE` (verbatim)
Source: https://huggingface.co/stanford-oval/churro-3B/blob/main/LICENSE

```text
Qwen RESEARCH LICENSE AGREEMENT

Qwen RESEARCH LICENSE AGREEMENT Release Date: September 19, 2024

By clicking to agree or by using or distributing any portion or element of the Qwen Materials, you will be deemed to have recognized and accepted the content of this Agreement, which is effective immediately.

1. Definitions
    a. This Qwen RESEARCH LICENSE AGREEMENT (this "Agreement") shall mean the terms and conditions for use, reproduction, distribution and modification of the Materials as defined by this Agreement.
    b. "We" (or "Us") shall mean Alibaba Cloud.
    c. "You" (or "Your") shall mean a natural person or legal entity exercising the rights granted by this Agreement and/or using the Materials for any purpose and in any field of use.
    d. "Third Parties" shall mean individuals or legal entities that are not under common control with us or you.
    e. "Qwen" shall mean the large language models, and software and algorithms, consisting of trained model weights, parameters (including optimizer states), machine-learning model code, inference-enabling code, training-enabling code, fine-tuning enabling code and other elements of the foregoing distributed by us.
    f. "Materials" shall mean, collectively, Alibaba Cloud's proprietary Qwen and Documentation (and any portion thereof) made available under this Agreement.
    g. "Source" form shall mean the preferred form for making modifications, including but not limited to model source code, documentation source, and configuration files.
    h. "Object" form shall mean any form resulting from mechanical transformation or translation of a Source form, including but not limited to compiled object code, generated documentation, and conversions to other media types.
    i. "Non-Commercial" shall mean for research or evaluation purposes only.

2. Grant of Rights
    a. You are granted a non-exclusive, worldwide, non-transferable and royalty-free limited license under Alibaba Cloud's intellectual property or other rights owned by us embodied in the Materials to use, reproduce, distribute, copy, create derivative works of, and make modifications to the Materials FOR NON-COMMERCIAL PURPOSES ONLY. 
    b. If you are commercially using the Materials, you shall request a license from us.

3. Redistribution
You may distribute copies or make the Materials, or derivative works thereof, available as part of a product or service that contains any of them, with or without modifications, and in Source or Object form, provided that you meet the following conditions:
    a. You shall give any other recipients of the Materials or derivative works a copy of this Agreement;
    b. You shall cause any modified files to carry prominent notices stating that you changed the files;
    c. You shall retain in all copies of the Materials that you distribute the following attribution notices within a "Notice" text file distributed as a part of such copies: "Qwen is licensed under the Qwen RESEARCH LICENSE AGREEMENT, Copyright (c) Alibaba Cloud. All Rights Reserved."; and
    d. You may add your own copyright statement to your modifications and may provide additional or different license terms and conditions for use, reproduction, or distribution of your modifications, or for any such derivative works as a whole, provided your use, reproduction, and distribution of the work otherwise complies with the terms and conditions of this Agreement.

4. Rules of use
    a. The Materials may be subject to export controls or restrictions in China, the United States or other countries or regions. You shall comply with applicable laws and regulations in your use of the Materials.
    b. If you use the Materials or any outputs or results therefrom to create, train, fine-tune, or improve an AI model that is distributed or made available, you shall prominently display “Built with Qwen” or “Improved using Qwen” in the related product documentation.

5. Intellectual Property
    a. We retain ownership of all intellectual property rights in and to the Materials and derivatives made by or for us. Conditioned upon compliance with the terms and conditions of this Agreement, with respect to any derivative works and modifications of the Materials that are made by you, you are and will be the owner of such derivative works and modifications.
    b. No trademark license is granted to use the trade names, trademarks, service marks, or product names of us, except as required to fulfill notice requirements under this Agreement or as required for reasonable and customary use in describing and redistributing the Materials.
    c. If you commence a lawsuit or other proceedings (including a cross-claim or counterclaim in a lawsuit) against us or any entity alleging that the Materials or any output therefrom, or any part of the foregoing, infringe any intellectual property or other right owned or licensable by you, then all licenses granted to you under this Agreement shall terminate as of the date such lawsuit or other proceeding is commenced or brought.

6. Disclaimer of Warranty and Limitation of Liability
    a. We are not obligated to support, update, provide training for, or develop any further version of the Qwen Materials or to grant any license thereto.
    b. THE MATERIALS ARE PROVIDED "AS IS" WITHOUT ANY EXPRESS OR IMPLIED WARRANTY OF ANY KIND INCLUDING WARRANTIES OF MERCHANTABILITY, NONINFRINGEMENT, OR FITNESS FOR A PARTICULAR PURPOSE. WE MAKE NO WARRANTY AND ASSUME NO RESPONSIBILITY FOR THE SAFETY OR STABILITY OF THE MATERIALS AND ANY OUTPUT THEREFROM.
    c. IN NO EVENT SHALL WE BE LIABLE TO YOU FOR ANY DAMAGES, INCLUDING, BUT NOT LIMITED TO ANY DIRECT, OR INDIRECT, SPECIAL OR CONSEQUENTIAL DAMAGES ARISING FROM YOUR USE OR INABILITY TO USE THE MATERIALS OR ANY OUTPUT OF IT, NO MATTER HOW IT’S CAUSED.
    d. You will defend, indemnify and hold harmless us from and against any claim by any third party arising out of or related to your use or distribution of the Materials.

7. Survival and Termination.
    a. The term of this Agreement shall commence upon your acceptance of this Agreement or access to the Materials and will continue in full force and effect until terminated in accordance with the terms and conditions herein.
    b. We may terminate this Agreement if you breach any of the terms or conditions of this Agreement. Upon termination of this Agreement, you must delete and cease use of the Materials. Sections 6 and 8 shall survive the termination of this Agreement.

8. Governing Law and Jurisdiction.
    a. This Agreement and any dispute arising out of or relating to it will be governed by the laws of China, without regard to conflict of law principles, and the UN Convention on Contracts for the International Sale of Goods does not apply to this Agreement.
    b. The People's Courts in Hangzhou City shall have exclusive jurisdiction over any dispute arising out of this Agreement.

9. Other Terms and Conditions.
    a. Any arrangements, understandings, or agreements regarding the Material not stated herein are separate from and independent of the terms and conditions of this Agreement. You shall request a separate license from us, if you use the Materials in ways not expressly agreed to in this Agreement. 
    b. We shall not be bound by any additional or different terms or conditions communicated by you unless expressly agreed.
```

## Family `bilgem-ai/bilge-embedding`

- Representative repo: https://huggingface.co/BILGEM-AI/Bilge-embedding-1B (3,745 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: LICENSE
- Gated: yes

### `LICENSE` (verbatim)
Source: https://huggingface.co/BILGEM-AI/Bilge-embedding-1B/blob/main/LICENSE

```text
TÜBİTAK BİLGE COMMUNITY LICENSE AGREEMENT

Version: 1.0
Last Modified: December 10, 2026

Copyright © 2026 TÜBİTAK BİLGEM

This Bilge Community License Agreement (the “Agreement”), executed between
signatories of the Agreement (the “Licensee”) and TÜBİTAK BİLGEM (“Licensor”),
granted rights regarding use, reproduction, and distribution of the Tübitak
Bilge models, including their trained weights and parameters (the “Model”) to
the Licensee as per terms and conditions of this Agreement.

The Agreement consists of two parts:

A)  the Apache License Terms and Conditions, Version 2.0, reproduced in full in
    Part II below, which is the base license and grant of rights for the Model;
    and

B)  the Additional Terms set out in Part I below, which supplement the Apache
    License Terms and Conditions, Version 2.0.

By using, reproducing, modifying, or distributing the Model, Licensee agrees to
be bound by both Part I and Part II. To the extent any Additional Terms in Part
I would conflict with a mandatory term of the Apache License Terms and
Conditions, Version 2.0, the Apache License Terms and Conditions prevails, and
the Additional Term applies only to the maximum extent permitted by the Apache
License Terms and Conditions.

For clarity, since this Agreement adds terms to the Apache License, Version 2.0,
the Model is distributed as an open-weights model and is not designated as
“Apache-2.0” for SPDX or packaging purposes. The applicable identifier is
“bilge-community-1.0”.

PART I – ADDITIONAL TERMS (BILGE)

1.  NAMING

The name “Tübitak Bilge”, the prefix “Tübitak Bilge-”, and the official Tübitak
Bilge version-naming scheme, including variant suffixes such as “-Base”,
“-Instruct”, “-Chat”, “-Coder”, “-VL”, and “-Embedding”, are reserved to
Licensor.

If you distribute a model that is derived from, fine-tuned from, or otherwise
based on the Model, you must name the derived model beginning with your own
distinctive name or organization name. The term “Tübitak Bilge” may appear only
in a secondary position, following your own distinctive name. Derived-model
names must not be constructed so as to be confused with, or to imply that they
are, an official Tübitak Bilge release. Guidance and examples are provided in
the accompanying trademark and naming policy (TRADEMARK.md).

2.  ATTRIBUTION

Any distribution of the Model or of a derived model, and any publicly available
product or service that uses the Model or a derived model (whether or not the
weights themselves are distributed), must prominently display the notice “Built
with Bilge”, together with a link to https://bilge.gov.tr/license, in the model
card, the accompanying documentation, or the “about” or equivalent page of the
product or service.

The Turkish-language equivalent notice, “Bilge ile geliştirilmiştir”, may be
used in addition to or in place of the English notice.

3.  NO ENDORSEMENT

Conditions specified under the heading “Additional Terms”, permit nominative use
only, that is, use that truthfully identifies the origin of the Model. They do
not permit any use that suggests endorsement, sponsorship, certification,
accreditation, security clearance, support, affiliation, or partnership with
TÜBİTAK or TÜBİTAK BİLGEM, or that otherwise misrepresents the relationship
between Licensee and Licensor. Licensee shall not state or imply that any
Derivative Work has been approved, tested, certified or validated by TÜBİTAK or
TÜBİTAK BİLGEM.

4.  TRADEMARK

“Tübitak Bilge” is used as a trademark by TÜBİTAK BİLGEM. Neither this License
nor the Apache License Terms and Conditions, Version 2.0 reproduced below grants
you any right to use the “Tübitak Bilge” trademark, except for the nominative
use and the attribution notice expressly required by Sections 1 and 2 above.
This Section supplements Section 6 (Trademarks) of the Apache License Terms and
Conditions, Version 2.0.

5.  OWNERSHIP

For the avoidance of doubt, TÜBİTAK BİLGEM is an affiliated research center of
the Scientific and Technological Research Council of Türkiye (TÜBİTAK). All
intellectual property rights, copyrights, and ownership related to the Model
ultimately vest in and belong to the legal entity of TÜBİTAK. TÜBİTAK BİLGEM is
authorized to license and manage the rights in the Model on behalf of TÜBİTAK.
All rights not expressly granted under this Agreement are reserved to Licensor.
No right or licence is granted by implication, estoppel or otherwise.

6.  GRANT OF LICENSE

Subject to the terms and conditions of this Agreement, Licensor hereby grants to
Licensee a perpetual, worldwide, non-exclusive, no-charge, royalty-free,
irrevocable (except as expressly provided in the Agreement) license in the Model
to use, reproduce, prepare Derivative Works of, distribute, make available and
sublicense such Derivative Works, in Source or Object form, including for the
purpose of developing, training, modifying, and distributing new models based on
or developed using the Model, in each case subject to the terms and conditions
of both Part I and II of this Agreement.

7.  OUTPUTS

Outputs means the content generated by the Model or a Derivative Work in
response to an input, including text, embeddings, vectors, code, structured
data, images and audio. Licensee may use Outputs for any legal purpose. Licensor
makes no representation that Outputs are protectable by intellectual property
law, that any rights subsist in them, or that they are free of third-party
rights. Outputs are not, and must not be presented as, statements, positions,
advice or determinations of TÜBİTAK or TÜBİTAK BİLGEM. Because of the
statistical nature of the Model, identical or similar inputs may produce
different Outputs, and different users may obtain identical or similar Outputs.
Licensee obtains no exclusivity in any Output. Where Outputs are made available
to natural persons, Licensee must, to the extent required by applicable law,
disclose that the content is artificially generated or manipulated. Licensee may
use Outputs to train, fine-tune or improve any model, including a model that
competes with the Model.

8.  ACCEPTABLE USE

Licensee must not use, prompt, or intentionally manipulate the Model — including
by attempting to circumvent or disable its safety behavior — to generate, or to
facilitate the generation of, content that:

a)  is unlawful, or promotes, facilitates, or incites illegal activity;

b)  promotes or incites hatred, violence, terrorism, harassment, threats, or
    discrimination against any individual or group;

c)  denies, distorts, or trivializes documented atrocities, war crimes, or
    crimes against humanity;

d)  is defamatory, abusive, obscene, or gratuitously profane;

e)  constitutes malware or otherwise facilitates attacks on the security or
    integrity of any system.

f)  infringes the intellectual property rights, trade secrets or personal data
    rights of any third party.

This Section restricts deliberate attempts to drive the Model to produce such
content. Any breach of this Section automatically terminates the rights granted
to you under this License.

Licensor may revise this policy. Such policy applies to Licensee’s use of the
Model from the date of its publication, but does not apply retroactively to
Derivative Works already released by the Licensee.

9.  INDEMNIFICATION

Licensee shall indemnify, defend, and hold harmless Licensor and its affiliates,
officers, employees, and agents from and against any and all claims, actions,
liabilities, damages, losses, costs, and expenses (including reasonable legal
fees) arising out of or relating to (i) Licensee’s use or misuse of the Model;
(ii) Licensee’s breach of this Agreement or any applicable law; (iii) any
modification, distribution, or Derivative Work of the Model made by Licensee; or
(iv) any claim that Licensee’s use of the Model or any output, product, or
service developed using the Model infringes or violates any third-party rights.

10. GOVERNING LAW AND JURISDICTION

This License is governed by and construed in accordance with the laws of the
Republic of Türkiye, without regard to its conflict-of-law principles. The
United Nations Convention on Contracts for the International Sale of Goods does
not apply to this License. The courts and execution offices of Ankara, Türkiye
shall have exclusive jurisdiction over any dispute arising out of or in
connection with this License.

11. TERM AND TERMINATION

License right granted hereunder shall become effective on the date on which
Licensee first accepts this Agreement or accesses or uses the Model (the
“Effective Date”) and shall remain in effect perpetually unless terminated
earlier in accordance with the Agreement.

Licensor may suspend or terminate Licensee’s rights to use the Model if
Licensee:

(i) breaches any of the obligations arising from the Agreement or any applicable
    Additional Terms;

(ii) uses the Model for any unlawful purpose or in violation of applicable law
     or third-party rights;

(iii) reverse engineers, decompiles, disassembles, or otherwise attempts to
      derive the Model’s underlying source code, architecture, parameters, or
      components, except to the extent expressly permitted by the Agreement;

(iv) circumvents or interferes with the Model’s security measures, integrity, or
     operation, or accesses the Model without authorization;

(v) modifies, redistributes, or exploits the Model in a manner not permitted
    under the Agreement; or

(vi) uses the Model in a manner that poses a material security, legal, or
     operational risk to Licensor or any third party.

Licensor may also discontinue or restrict access to a particular version of the
Model upon developing or releasing a new version.

Where reasonably practicable, Licensor shall notify Licensee of the relevant
breach and allow Licensee 15 days to remedy it. Licensor may suspend or
terminate access immediately where the breach is incurable, involves unlawful
conduct, or presents an imminent security or legal risk.

Upon termination, Licensee shall cease the activities authorized under the
terminated license, discontinue access to and use of the Model, and delete or
destroy copies of the Model in its possession or control. Termination shall not
affect accrued rights or obligations or any rights that survive termination by
their nature. Nothing in this Section shall restrict rights granted under Apache
License 2.0 or any other applicable license that cannot lawfully be revoked or
restricted.

In the event of any conflict, inconsistency or difference in interpretation
between the Turkish and English versions of this text, the English version shall
prevail.

PART II – APACHE LICENSE, VERSION 2.0

Apache License

Version 2.0, January 2004
http://www.apache.org/licenses/

TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

1.  Definitions.

  “License” shall mean the terms and conditions for use, reproduction, and
  distribution as defined by Sections 1 through 9 of this document.

  “Licensor” shall mean the copyright owner or entity authorized by the
  copyright owner that is granting the License.

  “Legal Entity” shall mean the union of the acting entity and all other
  entities that control, are controlled by, or are under common control with
  that entity. For the purposes of this definition, “control” means (i) the
  power, direct or indirect, to cause the direction or management of such
  entity, whether by contract or otherwise, or (ii) ownership of fifty percent
  (50%) or more of the outstanding shares, or (iii) beneficial ownership of such
  entity.

  “You” (or “Your”) shall mean an individual or Legal Entity exercising
  permissions granted by this License.

  “Source” form shall mean the preferred form for making modifications,
  including but not limited to software source code, documentation source, and
  configuration files.

  “Object” form shall mean any form resulting from mechanical transformation or
  translation of a Source form, including but not limited to compiled object
  code, generated documentation, and conversions to other media types.

  “Work” shall mean the work of authorship, whether in Source or Object form,
  made available under the License, as indicated by a copyright notice that is
  included in or attached to the work (an example is provided in the Appendix
  below).

  “Derivative Works” shall mean any work, whether in Source or Object form, that
  is based on (or derived from) the Work and for which the editorial revisions,
  annotations, elaborations, or other modifications represent, as a whole, an
  original work of authorship. For the purposes of this License, Derivative
  Works shall not include works that remain separable from, or merely link (or
  bind by name) to the interfaces of, the Work and Derivative Works thereof.

  “Contribution” shall mean any work of authorship, including the original
  version of the Work and any modifications or additions to that Work or
  Derivative Works thereof, that is intentionally submitted to Licensor for
  inclusion in the Work by the copyright owner or by an individual or Legal
  Entity authorized to submit on behalf of the copyright owner. For the purposes
  of this definition, “submitted” means any form of electronic, verbal, or
  written communication sent to the Licensor or its representatives, including
  but not limited to communication on electronic mailing lists, source code
  control systems, and issue tracking systems that are managed by, or on behalf
  of, the Licensor for the purpose of discussing and improving the Work, but
  excluding communication that is conspicuously marked or otherwise designated
  in writing by the copyright owner as “Not a Contribution.”

  “Contributor” shall mean Licensor and any individual or Legal Entity on behalf
  of whom a Contribution has been received by Licensor and subsequently
  incorporated within the Work.

2.  Grant of Copyright License. Subject to the terms and conditions of this
    License, each Contributor hereby grants to You a perpetual, worldwide,
    non-exclusive, no-charge, royalty-free, irrevocable copyright license to
    reproduce, prepare Derivative Works of, publicly display, publicly perform,
    sublicense, and distribute the Work and such Derivative Works in Source or
    Object form.

3.  Grant of Patent License. Subject to the terms and conditions of this
    License, each Contributor hereby grants to You a perpetual, worldwide,
    non-exclusive, no-charge, royalty-free, irrevocable (except as stated in
    this section) patent license to make, have made, use, offer to sell, sell,
    import, and otherwise transfer the Work, where such license applies only to
    those patent claims licensable by such Contributor that are necessarily
    infringed by their Contribution(s) alone or by combination of their
    Contribution(s) with the Work to which such Contribution(s) was submitted.
    If You institute patent litigation against any entity (including a
    cross-claim or counterclaim in a lawsuit) alleging that the Work or a
    Contribution incorporated within the Work constitutes direct or contributory
    patent infringement, then any patent licenses granted to You under this
    License for that Work shall terminate as of the date such litigation is
    filed.

4.  Redistribution. You may reproduce and distribute copies of the Work or
    Derivative Works thereof in any medium, with or without modifications, and
    in Source or Object form, provided that You meet the following conditions:

a)  You must give any other recipients of the Work or Derivative Works a copy of
    this License; and

b)  You must cause any modified files to carry prominent notices stating that
    You changed the files; and

c)  You must retain, in the Source form of any Derivative Works that You
    distribute, all copyright, patent, trademark, and attribution notices from
    the Source form of the Work, excluding those notices that do not pertain to
    any part of the Derivative Works; and

d)  If the Work includes a “NOTICE” text file as part of its distribution, then
    any Derivative Works that You distribute must include a readable copy of the
    attribution notices contained within such NOTICE file, excluding those
    notices that do not pertain to any part of the Derivative Works, in at least
    one of the following places: within a NOTICE text file distributed as part
    of the Derivative Works; within the Source form or documentation, if
    provided along with the Derivative Works; or, within a display generated by
    the Derivative Works, if and wherever such third-party notices normally
    appear. The contents of the NOTICE file are for informational purposes only
    and do not modify the License. You may add Your own attribution notices
    within Derivative Works that You distribute, alongside or as an addendum to
    the NOTICE text from the Work, provided that such additional attribution
    notices cannot be construed as modifying the License.

  You may add Your own copyright statement to Your modifications and may provide
  additional or different license terms and conditions for use, reproduction, or
  distribution of Your modifications, or for any such Derivative Works as a
  whole, provided Your use, reproduction, and distribution of the Work otherwise
  complies with the conditions stated in this License.

5.  Submission of Contributions. Unless You explicitly state otherwise, any
    Contribution intentionally submitted for inclusion in the Work by You to the
    Licensor shall be under the terms and conditions of this License, without
    any additional terms or conditions. Notwithstanding the above, nothing
    herein shall supersede or modify the terms of any separate license agreement
    you may have executed with Licensor regarding such Contributions.

6.  Trademarks. This License does not grant permission to use the trade names,
    trademarks, service marks, or product names of the Licensor, except as
    required for reasonable and customary use in describing the origin of the
    Work and reproducing the content of the NOTICE file.

7.  Disclaimer of Warranty. Unless required by applicable law or agreed to in
    writing, Licensor provides the Work (and each Contributor provides its
    Contributions) on an “AS IS” BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY
    KIND, either express or implied, including, without limitation, any
    warranties or conditions of TITLE, NON-INFRINGEMENT, MERCHANTABILITY, or
    FITNESS FOR A PARTICULAR PURPOSE. You are solely responsible for determining
    the appropriateness of using or redistributing the Work and assume any risks
    associated with Your exercise of permissions under this License.

8.  Limitation of Liability. In no event and under no legal theory, whether in
    tort (including negligence), contract, or otherwise, unless required by
    applicable law (such as deliberate and grossly negligent acts) or agreed to
    in writing, shall any Contributor be liable to You for damages, including
    any direct, indirect, special, incidental, or consequential damages of any
    character arising as a result of this License or out of the use or inability
    to use the Work (including but not limited to damages for loss of goodwill,
    work stoppage, computer failure or malfunction, or any and all other
    commercial damages or losses), even if such Contributor has been advised of
    the possibility of such damages.

9.  Accepting Warranty or Additional Liability. While redistributing the Work or
    Derivative Works thereof, You may choose to offer, and charge a fee for,
    acceptance of support, warranty, indemnity, or other liability obligations
    and/or rights consistent with this License. However, in accepting such
    obligations, You may act only on Your own behalf and on Your sole
    responsibility, not on behalf of any other Contributor, and only if You
    agree to indemnify, defend, and hold each Contributor harmless for any
    liability incurred by, or claims asserted against, such Contributor by
    reason of your accepting any such warranty or additional liability.

END OF TERMS AND CONDITIONS

APPENDIX: How to apply the Apache License to your work.

  To apply the Apache License to your work, attach the following boilerplate
  notice, with the fields enclosed by brackets “[]” replaced with your own
  identifying information. (Don’t include the brackets!) The text should be
  enclosed in the appropriate comment syntax for the file format. We also
  recommend that a file or class name and description of purpose be included on
  the same “printed page” as the copyright notice for easier identification
  within third-party archives.

  Copyright [yyyy] [name of copyright owner]

  Licensed under the Apache License, Version 2.0 (the “License”); you may not
  use this file except in compliance with the License. You may obtain a copy of
  the License at

  http://www.apache.org/licenses/LICENSE-2.0

  Unless required by applicable law or agreed to in writing, software
  distributed under the License is distributed on an “AS IS” BASIS, WITHOUT
  WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied. See the
  License for the specific language governing permissions and limitations under
  the License.

```

### `NOTICE`: NOT FETCHED (gated or missing; set HF_TOKEN and accept the terms)
Link: https://huggingface.co/BILGEM-AI/Bilge-embedding-1B/blob/main/NOTICE

### Model card: License section (verbatim)

```text
This model is provided under the **Bilge Community License** (identifier: `bilge-community-1.0`), which incorporates the Apache License, Version 2.0 together with additional terms. See the [LICENSE](LICENSE) file for the full text, the [NOTICE](NOTICE) file for attribution notices, and [TRADEMARK.md](TRADEMARK.md) for the Bilge trademark and naming policy.

Built with Bilge. Attribution and naming policy: https://bilge.gov.tr/license
```

## Family `nvidia/nv-reason-ct`

- Representative repo: https://huggingface.co/nvidia/NV-Reason-CT (3,745 downloads)
- Other repos: none
- HF license tags in family: openmdw-1.1
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

### `LICENSE` (verbatim)
Source: https://huggingface.co/nvidia/NV-Reason-CT/blob/main/LICENSE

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
Use of this model is governed by the [OpenMDW-1.1 License](https://github.com/OpenMDW/OpenMDW/blob/main/1.1/LICENSE.OpenMDW-1.1).

### Deployment Geography

Global

### Use Case

Radiologists, medical students, and medical researchers would be expected to
use this model for chest and abdominal CT report generation, question
answering, and reviewable AI-generated reasoning analyses in research and
educational settings.

**Important Medical AI Considerations:**
This model is designed for research and educational purposes only and should
not be used for clinical diagnosis or treatment decisions. All outputs should
be reviewed by qualified medical professionals. Generated reasoning is
reviewable model output and is not guaranteed to represent the model's internal
computation. It is intended to support medical education and research, not
replace clinical judgment.
```

## Family `bigscience/bloom-1b7`

- Representative repo: https://huggingface.co/bigscience/bloom-1b7 (3,646 downloads)
- Other repos: none
- HF license tags in family: bigscience-bloom-rail-1.0
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `jhgan/ko-sbert-multitask`

- Representative repo: https://huggingface.co/jhgan/ko-sbert-multitask (3,640 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `tencentarc/versecrafter`

- Representative repo: https://huggingface.co/TencentARC/VerseCrafter (3,638 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: LICENSE
- Gated: no

### `LICENSE` (verbatim)
Source: https://huggingface.co/TencentARC/VerseCrafter/blob/main/LICENSE

```text
Tencent is pleased to support the community by making VerseCrafter available.

Copyright (C)  2025 Tencent.  All rights reserved. 

The open-source software and/or models included in this distribution may have been modified by Tencent (“Tencent Modifications”). All Tencent Modifications are Copyright (C) Tencent.

VerseCrafter is licensed under License Term of VerseCrafter, except for the third-party components listed below, which remain licensed under their respective original terms. VerseCrafter does not impose any additional restrictions beyond those specified in the original licenses of these third-party components. Users are required to comply with all applicable terms and conditions of the original licenses and to ensure that the use of these third-party components conforms to all relevant laws and regulations.

For the avoidance of doubt, VerseCrafter refers solely to  inference code, parameters, and weights made publicly available by Tencent in accordance with License Term of VerseCrafter. 

Terms of License Term of VerseCrafter:
--------------------------------------------------------------------
Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the "Software"), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, and /or sublicense copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:

- You agree to use the VerseCrafter only for academic purposes, and refrain from using it for any commercial or production purposes under any circumstances.

- VerseCrafter IS NOT INTENDED FOR USE WITHIN THE EUROPEAN UNION. IN THE EVENT OF ANY CONFLICT, THIS CLAUSE SHALL PREVAIL.

- The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.



Dependencies and Licenses:

This open-source project, VerseCrafter, builds upon the following open-source models and/or software components, each of which remains licensed under its original license. Certain models or software may include modifications made by Tencent (“Tencent Modifications”), which are Copyright (C) Tencent.

In case you believe there have been errors in the attribution below, you may submit the concerns to us for review and correction.

Open Model Licensed under the  Apache-2.0:
--------------------------------------------------------------------
1. Wan-AI/Wan2.1-T2V-14B
Copyright (c) 2025 Wan Team

Terms of the Apache-2.0：
--------------------------------------------------------------------
Apache License
                       Version 2.0, January 2004
                    http://www.apache.org/licenses/
TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

Definitions.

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

Grant of Copyright License. Subject to the terms and conditions of this License, each Contributor hereby grants to You a perpetual, worldwide, non-exclusive, no-charge, royalty-free, irrevocable copyright license to reproduce, prepare Derivative Works of, publicly display, publicly perform, sublicense, and distribute the Work and such Derivative Works in Source or Object form.

Grant of Patent License. Subject to the terms and conditions of this License, each Contributor hereby grants to You a perpetual, worldwide, non-exclusive, no-charge, royalty-free, irrevocable (except as stated in this section) patent license to make, have made, use, offer to sell, sell, import, and otherwise transfer the Work, where such license applies only to those patent claims licensable by such Contributor that are necessarily infringed by their Contribution(s) alone or by combination of their Contribution(s) with the Work to which such Contribution(s) was submitted. If You institute patent litigation against any entity (including a cross-claim or counterclaim in a lawsuit) alleging that the Work or a Contribution incorporated within the Work constitutes direct or contributory patent infringement, then any patent licenses granted to You under this License for that Work shall terminate as of the date such litigation is filed.

Redistribution. You may reproduce and distribute copies of the Work or Derivative Works thereof in any medium, with or without modifications, and in Source or Object form, provided that You meet the following conditions:

(a) You must give any other recipients of the Work or Derivative Works a copy of this License; and (b) You must cause any modified files to carry prominent notices stating that You changed the files; and (c) You must retain, in the Source form of any Derivative Works that You distribute, all copyright, patent, trademark, and attribution notices from the Source form of the Work, excluding those notices that do not pertain to any part of the Derivative Works; and (d) If the Work includes a "NOTICE" text file as part of its distribution, then any Derivative Works that You distribute must include a readable copy of the attribution notices contained within such NOTICE file, excluding those notices that do not pertain to any part of the Derivative Works, in at least one of the following places: within a NOTICE text file distributed as part of the Derivative Works; within the Source form or documentation, if provided along with the Derivative Works; or, within a display generated by the Derivative Works, if and wherever such third-party notices normally appear. The contents of the NOTICE file are for informational purposes only and do not modify the License. You may add Your own attribution notices within Derivative Works that You distribute, alongside or as an addendum to the NOTICE text from the Work, provided that such additional attribution notices cannot be construed as modifying the License. You may add Your own copyright statement to Your modifications and may provide additional or different license terms and conditions for use, reproduction, or distribution of Your modifications, or for any such Derivative Works as a whole, provided Your use, reproduction, and distribution of the Work otherwise complies with the conditions stated in this License.

Submission of Contributions. Unless You explicitly state otherwise, any Contribution intentionally submitted for inclusion in the Work by You to the Licensor shall be under the terms and conditions of this License, without any additional terms or conditions. Notwithstanding the above, nothing herein shall supersede or modify the terms of any separate license agreement you may have executed with Licensor regarding such Contributions.

Trademarks. This License does not grant permission to use the trade names, trademarks, service marks, or product names of the Licensor, except as required for reasonable and customary use in describing the origin of the Work and reproducing the content of the NOTICE file.

Disclaimer of Warranty. Unless required by applicable law or agreed to in writing, Licensor provides the Work (and each Contributor provides its Contributions) on an "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied, including, without limitation, any warranties or conditions of TITLE, NON-INFRINGEMENT, MERCHANTABILITY, or FITNESS FOR A PARTICULAR PURPOSE. You are solely responsible for determining the appropriateness of using or redistributing the Work and assume any risks associated with Your exercise of permissions under this License.

Limitation of Liability. In no event and under no legal theory, whether in tort (including negligence), contract, or otherwise, unless required by applicable law (such as deliberate and grossly negligent acts) or agreed to in writing, shall any Contributor be liable to You for damages, including any direct, indirect, special, incidental, or consequential damages of any character arising as a result of this License or out of the use or inability to use the Work (including but not limited to damages for loss of goodwill, work stoppage, computer failure or malfunction, or any and all other commercial damages or losses), even if such Contributor has been advised of the possibility of such damages.

Accepting Warranty or Additional Liability. While redistributing the Work or Derivative Works thereof, You may choose to offer, and charge a fee for, acceptance of support, warranty, indemnity, or other liability obligations and/or rights consistent with this License. However, in accepting such obligations, You may act only on Your own behalf and on Your sole responsibility, not on behalf of any other Contributor, and only if You agree to indemnify, defend, and hold each Contributor harmless for any liability incurred by, or claims asserted against, such Contributor by reason of your accepting any such warranty or additional liability.

END OF TERMS AND CONDITIONS

```

### Model card: License section (verbatim)

```text
This project is released under the [VerseCrafter License](LICENSE). It is intended for **academic/research purposes only** and commercial use is not permitted.
```

## Family `inferact/kimi-k3-dspark`

- Representative repo: https://huggingface.co/Inferact/Kimi-K3-DSpark (3,625 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

### `LICENSE` (verbatim)
Source: https://huggingface.co/Inferact/Kimi-K3-DSpark/blob/main/LICENSE

```text
Kimi K3 License

Copyright (c) 2026 Moonshot AI

Permission is hereby granted, free of charge, to any person (the "Licensee")
obtaining a copy of this software — including the model weights, parameters,
configuration files, inference and training code, and associated documentation
(collectively, the "Software") — to deal in the Software without restriction.
This includes, without limitation, the rights to use, copy, modify, merge,
publish, distribute, sublicense, and/or sell copies of the Software; to run,
deploy, fine-tune, or otherwise modify the Software and create derivative works
from it; and to permit persons to whom the Software is furnished to do so, in
each case subject to the following conditions:

1. The above copyright notice and this permission notice shall be included in
all copies or substantial portions of the Software. Licensee's use of the
Software must comply with applicable laws and regulations.

2. "Model as a Service" means giving a third party access to language model
inference or fine-tuning (e.g., via API) in a manner that allows such third
party to exercise meaningful control over the inputs, parameters, or training
data. This does not include (a) end-user products with model capabilities solely
embedded within specific features or harnesses, or (b) mere relaying of requests
to models hosted by others.

If the Licensee or any of its affiliates operates a Model as a Service business,
and the aggregate revenue of the Licensee and its affiliates exceeds 20 million
US dollars (or the equivalent in other currencies) in total over any consecutive
12 months, the Licensee must enter into a separate agreement with Moonshot AI
before using the Software or its derivative works for any commercial purpose. 

3. If the Software (or any derivative works thereof) is used for any of the
Licensee's commercial products or services that have more than 100 million
monthly active users, or more than 20 million US dollars (or equivalent in other
currencies) in monthly revenue, "Kimi K3" must be prominently displayed on the
user interface of such product or service.

4. The requirements set forth in Sections 2 and 3 do not apply to: (a) internal
use of the Software, defined as any use that does not make the Software, its
outputs, or its underlying capabilities available to third parties; or (b) any
use of the Software accessed through Moonshot AI's official products or
certified inference partners.

5. THE SOFTWARE AND ANY OUTPUT AND RESULTS THEREFROM ARE PROVIDED ON AN “AS IS”
BASIS, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT
LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE
AND NONINFRINGEMENT. IN NO EVENT SHALL MOONSHOT AI OR ITS AFFILIATES OR
COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER
IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN
CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.

For any questions regarding this license, please contact <license@moonshot.ai>.
```

