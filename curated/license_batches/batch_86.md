# License batch 86 (2026-12-16)

> For each model family below, classify into tiers A-E per 03_license_tiers.md (strict policy: debatable cases take the more conservative tier with a treatment_note). For each, output YAML: family, license_name, tier, conditions (list: mau_cap, attribution, naming_restriction, aup, maas_restriction, region_exclusion, output_use_restriction, copyleft_scope, non_commercial), the verbatim clause (<= 2 sentences) driving each condition, effective use-case verdicts (internal_tool, saas, on_device, finetune_redistribute, api_resale: allowed / conditional / prohibited / unclear), treatment_note, and confidence. Mark anything ambiguous E.

## Family `avaturn-live/avtr-1`

- Representative repo: https://huggingface.co/avaturn-live/avtr-1 (3,210 downloads)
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

## Family `nvidia/nemotron-cascade`

- Representative repo: https://huggingface.co/nvidia/Nemotron-Cascade-14B-Thinking (3,198 downloads)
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

## Family `salesforce/instructblip-vicuna`

- Representative repo: https://huggingface.co/Salesforce/instructblip-vicuna-7b (3,178 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `deepseek-ai/deepseek-vl2-small`

- Representative repo: https://huggingface.co/deepseek-ai/deepseek-vl2-small (3,170 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: https://github.com/deepseek-ai/DeepSeek-LLM/blob/HEAD/LICENSE-MODEL
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `suparious/fp-image-to-video-flux.1-hv`

- Representative repo: https://huggingface.co/Suparious/FP-image-to-video-FLUX.1-HV-bf16 (3,163 downloads)
- Other repos: none
- HF license tags in family: openrail
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `mukaj/fin-mpnet`

- Representative repo: https://huggingface.co/mukaj/fin-mpnet-base (3,126 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `ceia-research/lumi`

- Representative repo: https://huggingface.co/ceia-research/lumi-4b (3,110 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `drivendata/pasketti-phonetic`

- Representative repo: https://huggingface.co/drivendata/pasketti-phonetic (3,081 downloads)
- Other repos: none
- HF license tags in family: bigcode-openrail-m
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `open-athena/marin-mochi`

- Representative repo: https://huggingface.co/open-athena/Marin-Mochi-535B-A23B (3,076 downloads)
- Other repos: none
- HF license tags in family: openmdw-1.1
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

### `LICENSE` (verbatim)
Source: https://huggingface.co/open-athena/Marin-Mochi-535B-A23B/blob/main/LICENSE

```text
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
OpenMDW 1.1. See [LICENSE](LICENSE) for the complete text.

We release our tools to the public with the intent that they are used safely, ethically, and responsibly. They are meant to contribute to the public's understanding of science, and aid in its advancement. By using this Marin model, you agree to comply with all applicable law.
```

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

