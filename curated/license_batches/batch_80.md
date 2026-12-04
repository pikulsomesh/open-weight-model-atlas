# License batch 80 (2026-12-04)

> For each model family below, classify into tiers A-E per 03_license_tiers.md (strict policy: debatable cases take the more conservative tier with a treatment_note). For each, output YAML: family, license_name, tier, conditions (list: mau_cap, attribution, naming_restriction, aup, maas_restriction, region_exclusion, output_use_restriction, copyleft_scope, non_commercial), the verbatim clause (<= 2 sentences) driving each condition, effective use-case verdicts (internal_tool, saas, on_device, finetune_redistribute, api_resale: allowed / conditional / prohibited / unclear), treatment_note, and confidence. Mark anything ambiguous E.

## Family `nvidia/minimax-m3-dspark`

- Representative repo: https://huggingface.co/nvidia/MiniMax-M3-DSpark (2,314 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

### Model card: License section (verbatim)

```text
Governing Terms: Use of this model is governed by the [NVIDIA Open Model License](https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/).

**ADDITIONAL INFORMATION** : [MiniMax Community License](https://huggingface.co/MiniMaxAI/MiniMax-M3/blob/main/LICENSE). **MiniMax-M3** .
```

## Family `foduucom/stockmarket-pattern-detection-yolov8`

- Representative repo: https://huggingface.co/foduucom/stockmarket-pattern-detection-yolov8 (2,309 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `iapp/openthai2.1-asr-streaming-20261202`

- Representative repo: https://huggingface.co/iapp/OpenThai2.1-ASR-Streaming-20261202 (2,275 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: LICENSE
- Gated: no

### `LICENSE` (verbatim)
Source: https://huggingface.co/iapp/OpenThai2.1-ASR-Streaming-20261202/blob/main/LICENSE

```text
# OpenThai Community License

Version 1.0 — 2 December 2026

Licensor: iApp Technology Co., Ltd., 80/359 Moo 3, Soi Klong Luang 26, Phahonyothin Road, Klong Nueng, Klong Luang, Pathum Thani 12120, Thailand ("iApp").

## In short (this summary is not part of the License)

- Anyone may use, copy, change and share the Model for research, teaching, personal use and testing, at no charge.
- Individuals and organisations whose whole group earns **USD 10 million a year or less** may also use it commercially, at no charge.
- An organisation whose whole group earns **more than USD 10 million a year** needs an Enterprise License from iApp before it uses the Model commercially.
- Keep the notices, say what you changed, and pass the Model on under this same License.
- No warranty.

## 1. Definitions

"License" means this document.

"Model" means the model weights and parameters, configuration, tokenizer, code and documentation that iApp makes available under this License, in any format.

"Derivative" means any model or other work that is based on the Model, including a fine-tuned, quantised, converted, pruned, merged or distilled version of it. A model trained mainly on Outputs in order to reproduce the Model's abilities is a Derivative.

"Output" means text, timestamps and any other data produced by running the Model or a Derivative on an input. An Output is not a Derivative.

"You" means the person or legal entity exercising rights under this License. If You act for an employer or another entity, "You" also means that entity, and You confirm that You may bind it.

"Affiliate" means any entity that controls You, is controlled by You, or is under common control with You, where "control" means owning more than fifty percent of the voting interests or otherwise directing the entity's management.

"Annual Revenue" means the total revenue from all sources of You and all Your Affiliates together during the twelve months before the day in question, converted to United States dollars at a published exchange rate. For a government body, a public institution, a non-profit organisation or any other organisation that is funded mainly by a budget rather than by revenue, Annual Revenue means its total budget or its total expenditure for those twelve months, whichever is larger.

"Large Enterprise" means a person or entity whose Annual Revenue is more than ten million United States dollars (USD 10,000,000).

"Commercial Use" means any use of the Model or a Derivative in or for a business, trade or other activity carried on for revenue or commercial advantage. It includes use inside any organisation's own operations, including those of a government body, a public institution or a non-profit organisation, and use in a product or service offered to others, whether or not a fee is charged for it. A use that is Non-Commercial Use is not Commercial Use.

"Non-Commercial Use" means use for research, teaching, personal purposes, or evaluation and testing that does not serve production work. Evaluation and testing by a Large Enterprise is Non-Commercial Use for at most ninety (90) days from its first use of the Model.

"Enterprise License" means a separate written agreement with iApp that permits use beyond this License.

## 2. Copyright licence

Subject to this License, iApp grants You a perpetual, worldwide, non-exclusive, no-charge, royalty-free licence to use, reproduce, modify, prepare Derivatives of, publicly display, publicly perform and distribute the Model and Derivatives. iApp may end this licence only as Section 10 provides.

## 3. Patent licence

Subject to this License, iApp grants You a perpetual, worldwide, non-exclusive, no-charge, royalty-free patent licence to make, use, offer to sell, sell, import and otherwise transfer the Model, limited to patent claims that iApp can license and that the Model necessarily infringes. If You start patent litigation against anyone (including a cross-claim or counterclaim) alleging that the Model infringes a patent, the patent licences granted to You for the Model end on the day the litigation is filed.

## 4. Commercial use and the revenue threshold

4.1 Non-Commercial Use is permitted to everyone.

4.2 Commercial Use is permitted, at no charge, to any person or entity that is not a Large Enterprise.

4.3 A Large Enterprise must hold an Enterprise License before any Commercial Use of the Model or a Derivative.

4.4 If Your Annual Revenue rises above the threshold while You use the Model or a Derivative commercially, You must, within ninety (90) days, either obtain an Enterprise License or stop Commercial Use.

4.5 Running the Model or a Derivative for one Large Enterprise, inside its systems or in a deployment dedicated to it, is Commercial Use by that Large Enterprise, whoever operates it. Offering Your own product or service to many customers is Your use, even when some customers are Large Enterprises.

4.6 This License places no restriction on Outputs that were produced in compliance with it. iApp claims no rights in Outputs.

4.7 Enterprise License enquiries: sale@iapp.co.th.

## 5. Redistribution

You may distribute the Model or Derivatives, changed or unchanged, in any format, if You meet all of these conditions:

(a) You give every recipient a copy of this License.

(b) Every recipient receives the Model or Derivative under this License. You may add terms for Your own additions, but they may not remove, weaken or contradict any part of this License, in particular Section 4.

(c) You keep all copyright, patent, trademark, attribution and third-party notices that came with the Model, including the contents of any NOTICE file.

(d) A Derivative carries a clear statement that You changed the Model, and its documentation says: "Built on [name of the Model] by iApp Technology, released under the OpenThai Community License 1.0."

A person who only uses a service that You host does not receive the Model.

## 6. Third-party materials

The Model may contain or be built on materials from others, such as a base model. Those materials are named in the NOTICE file with their own licences. Those licences continue to govern the unmodified third-party materials, and nothing here limits rights they give You.

## 7. Names and marks

This License gives no right to use the names "OpenThai", "Chinda" or "iApp", or any logo of iApp, except to state the origin of the Model as Section 5(d) requires. You may not suggest that iApp endorses Your Derivative, product or service.

## 8. Lawful use

You are responsible for Your use of the Model and of Outputs, including compliance with the laws that apply to recording, transcribing and processing speech and personal data.

## 9. No warranty; limitation of liability

Unless the law requires otherwise or iApp has agreed in writing, the Model is provided "AS IS", WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, express or implied, including warranties of title, non-infringement, merchantability, accuracy and fitness for a particular purpose. You alone decide whether the Model is suitable for Your use and You bear the risks of using it.

To the fullest extent the law allows, iApp and its contributors are not liable to You for any direct, indirect, special, incidental or consequential damages arising from this License or from the use of, or inability to use, the Model or Outputs, even if told that such damages were possible.

## 10. Termination

10.1 If You breach this License and do not cure the breach within thirty (30) days after iApp notifies You, Your rights under it end.

10.2 When Your rights end, You must stop using and distributing the Model and Derivatives. Recipients who received them from You keep their rights as long as they comply with this License.

10.3 Sections 1, 4.6, 6, 7, 8, 9, 10 and 11 survive termination.

## 11. General

11.1 iApp may publish new versions of this License. You may keep using the Model under the version it was released under.

11.2 This License is governed by the laws of Thailand, and the courts of Thailand have jurisdiction over disputes arising from it.

11.3 If any part of this License cannot be enforced, the rest remains in force. A failure by iApp to enforce a right is not a waiver of it.

11.4 Nothing in this License stops You and iApp from making a separate agreement.

```

### `LICENSE-Apache-2.0` (verbatim)
Source: https://huggingface.co/iapp/OpenThai2.1-ASR-Streaming-20261202/blob/main/LICENSE-Apache-2.0

```text
                                 Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

      "License" shall mean the terms and conditions for use, reproduction,
      and distribution as defined by Sections 1 through 9 of this document.

      "Licensor" shall mean the copyright owner or entity authorized by
      the copyright owner that is granting the License.

      "Legal Entity" shall mean the union of the acting entity and all
      other entities that control, are controlled by, or are under common
      control with that entity. For the purposes of this definition,
      "control" means (i) the power, direct or indirect, to cause the
      direction or management of such entity, whether by contract or
      otherwise, or (ii) ownership of fifty percent (50%) or more of the
      outstanding shares, or (iii) beneficial ownership of such entity.

      "You" (or "Your") shall mean an individual or Legal Entity
      exercising permissions granted by this License.

      "Source" form shall mean the preferred form for making modifications,
      including but not limited to software source code, documentation
      source, and configuration files.

      "Object" form shall mean any form resulting from mechanical
      transformation or translation of a Source form, including but
      not limited to compiled object code, generated documentation,
      and conversions to other media types.

      "Work" shall mean the work of authorship, whether in Source or
      Object form, made available under the License, as indicated by a
      copyright notice that is included in or attached to the work
      (an example is provided in the Appendix below).

      "Derivative Works" shall mean any work, whether in Source or Object
      form, that is based on (or derived from) the Work and for which the
      editorial revisions, annotations, elaborations, or other modifications
      represent, as a whole, an original work of authorship. For the purposes
      of this License, Derivative Works shall not include works that remain
      separable from, or merely link (or bind by name) to the interfaces of,
      the Work and Derivative Works thereof.

      "Contribution" shall mean any work of authorship, including
      the original version of the Work and any modifications or additions
      to that Work or Derivative Works thereof, that is intentionally
      submitted to Licensor for inclusion in the Work by the copyright owner
      or by an individual or Legal Entity authorized to submit on behalf of
      the copyright owner. For the purposes of this definition, "submitted"
      means any form of electronic, verbal, or written communication sent
      to the Licensor or its representatives, including but not limited to
      communication on electronic mailing lists, source code control systems,
      and issue tracking systems that are managed by, or on behalf of, the
      Licensor for the purpose of discussing and improving the Work, but
      excluding communication that is conspicuously marked or otherwise
      designated in writing by the copyright owner as "Not a Contribution."

      "Contributor" shall mean Licensor and any individual or Legal Entity
      on behalf of whom a Contribution has been received by Licensor and
      subsequently incorporated within the Work.

   2. Grant of Copyright License. Subject to the terms and conditions of
      this License, each Contributor hereby grants to You a perpetual,
      worldwide, non-exclusive, no-charge, royalty-free, irrevocable
      copyright license to reproduce, prepare Derivative Works of,
      publicly display, publicly perform, sublicense, and distribute the
      Work and such Derivative Works in Source or Object form.

   3. Grant of Patent License. Subject to the terms and conditions of
      this License, each Contributor hereby grants to You a perpetual,
      worldwide, non-exclusive, no-charge, royalty-free, irrevocable
      (except as stated in this section) patent license to make, have made,
      use, offer to sell, sell, import, and otherwise transfer the Work,
      where such license applies only to those patent claims licensable
      by such Contributor that are necessarily infringed by their
      Contribution(s) alone or by combination of their Contribution(s)
      with the Work to which such Contribution(s) was submitted. If You
      institute patent litigation against any entity (including a
      cross-claim or counterclaim in a lawsuit) alleging that the Work
      or a Contribution incorporated within the Work constitutes direct
      or contributory patent infringement, then any patent licenses
      granted to You under this License for that Work shall terminate
      as of the date such litigation is filed.

   4. Redistribution. You may reproduce and distribute copies of the
      Work or Derivative Works thereof in any medium, with or without
      modifications, and in Source or Object form, provided that You
      meet the following conditions:

      (a) You must give any other recipients of the Work or
          Derivative Works a copy of this License; and

      (b) You must cause any modified files to carry prominent notices
          stating that You changed the files; and

      (c) You must retain, in the Source form of any Derivative Works
          that You distribute, all copyright, patent, trademark, and
          attribution notices from the Source form of the Work,
          excluding those notices that do not pertain to any part of
          the Derivative Works; and

      (d) If the Work includes a "NOTICE" text file as part of its
          distribution, then any Derivative Works that You distribute must
          include a readable copy of the attribution notices contained
          within such NOTICE file, excluding those notices that do not
          pertain to any part of the Derivative Works, in at least one
          of the following places: within a NOTICE text file distributed
          as part of the Derivative Works; within the Source form or
          documentation, if provided along with the Derivative Works; or,
          within a display generated by the Derivative Works, if and
          wherever such third-party notices normally appear. The contents
          of the NOTICE file are for informational purposes only and
          do not modify the License. You may add Your own attribution
          notices within Derivative Works that You distribute, alongside
          or as an addendum to the NOTICE text from the Work, provided
          that such additional attribution notices cannot be construed
          as modifying the License.

      You may add Your own copyright statement to Your modifications and
      may provide additional or different license terms and conditions
      for use, reproduction, or distribution of Your modifications, or
      for any such Derivative Works as a whole, provided Your use,
      reproduction, and distribution of the Work otherwise complies with
      the conditions stated in this License.

   5. Submission of Contributions. Unless You explicitly state otherwise,
      any Contribution intentionally submitted for inclusion in the Work
      by You to the Licensor shall be under the terms and conditions of
      this License, without any additional terms or conditions.
      Notwithstanding the above, nothing herein shall supersede or modify
      the terms of any separate license agreement you may have executed
      with Licensor regarding such Contributions.

   6. Trademarks. This License does not grant permission to use the trade
      names, trademarks, service marks, or product names of the Licensor,
      except as required for reasonable and customary use in describing the
      origin of the Work and reproducing the content of the NOTICE file.

   7. Disclaimer of Warranty. Unless required by applicable law or
      agreed to in writing, Licensor provides the Work (and each
      Contributor provides its Contributions) on an "AS IS" BASIS,
      WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or
      implied, including, without limitation, any warranties or conditions
      of TITLE, NON-INFRINGEMENT, MERCHANTABILITY, or FITNESS FOR A
      PARTICULAR PURPOSE. You are solely responsible for determining the
      appropriateness of using or redistributing the Work and assume any
      risks associated with Your exercise of permissions under this License.

   8. Limitation of Liability. In no event and under no legal theory,
      whether in tort (including negligence), contract, or otherwise,
      unless required by applicable law (such as deliberate and grossly
      negligent acts) or agreed to in writing, shall any Contributor be
      liable to You for damages, including any direct, indirect, special,
      incidental, or consequential damages of any character arising as a
      result of this License or out of the use or inability to use the
      Work (including but not limited to damages for loss of goodwill,
      work stoppage, computer failure or malfunction, or any and all
      other commercial damages or losses), even if such Contributor
      has been advised of the possibility of such damages.

   9. Accepting Warranty or Additional Liability. While redistributing
      the Work or Derivative Works thereof, You may choose to offer,
      and charge a fee for, acceptance of support, warranty, indemnity,
      or other liability obligations and/or rights consistent with this
      License. However, in accepting such obligations, You may act only
      on Your own behalf and on Your sole responsibility, not on behalf
      of any other Contributor, and only if You agree to indemnify,
      defend, and hold each Contributor harmless for any liability
      incurred by, or claims asserted against, such Contributor by reason
      of your accepting any such warranty or additional liability.

   END OF TERMS AND CONDITIONS

   APPENDIX: How to apply the Apache License to your work.

      To apply the Apache License to your work, attach the following
      boilerplate notice, with the fields enclosed by brackets "[]"
      replaced with your own identifying information. (Don't include
      the brackets!)  The text should be enclosed in the appropriate
      comment syntax for the file format. We also recommend that a
      file or class name and description of purpose be included on the
      same "printed page" as the copyright notice for easier
      identification within third-party archives.

   Copyright [yyyy] [name of copyright owner]

   Licensed under the Apache License, Version 2.0 (the "License");
   you may not use this file except in compliance with the License.
   You may obtain a copy of the License at

       http://www.apache.org/licenses/LICENSE-2.0

   Unless required by applicable law or agreed to in writing, software
   distributed under the License is distributed on an "AS IS" BASIS,
   WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
   See the License for the specific language governing permissions and
   limitations under the License.
```

### `LICENSE-OpenMDW-1.1` (verbatim)
Source: https://huggingface.co/iapp/OpenThai2.1-ASR-Streaming-20261202/blob/main/LICENSE-OpenMDW-1.1

```text
OpenMDW License Agreement, version 1.1 (OpenMDW-1.1)

By exercising rights granted to you under this agreement, you accept and
agree to its terms.

As used in this agreement, "Model Materials" means the materials provided
to you under this agreement, consisting of: (1) one or more machine
learning models (including architecture and parameters); and (2) all
related artifacts (including associated data, documentation and software)
that are provided to you hereunder.

Subject to your compliance with this agreement, permission is hereby
granted, free of charge, to deal in the Model Materials without
restriction, including under all copyright, patent, database, and trade
secret rights included or embodied therein.

If you distribute any portion of the Model Materials, you shall retain in
your distribution (1) a copy of this agreement, and (2) all copyright
notices and other notices of origin included in the Model Materials that
are applicable to your distribution.

If you file, maintain, or voluntarily participate in a lawsuit against any
person or entity asserting that the Model Materials directly or indirectly
infringe any patent or copyright, then all rights and grants made to you
hereunder are terminated, unless that lawsuit was in response to a
corresponding lawsuit first brought against you.

This agreement does not impose any restrictions or obligations with
respect to any use, modification, or sharing of any outputs generated by
using the Model Materials.

THE MODEL MATERIALS ARE PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND,
EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF
MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE, TITLE, NONINFRINGEMENT,
ACCURACY, OR THE ABSENCE OF LATENT OR OTHER DEFECTS OR ERRORS, WHETHER OR
NOT DISCOVERABLE, ALL TO THE GREATEST EXTENT PERMISSIBLE UNDER APPLICABLE
LAW.

YOU ARE SOLELY RESPONSIBLE FOR (1) CLEARING RIGHTS OF OTHER PERSONS THAT
MAY APPLY TO THE MODEL MATERIALS OR ANY USE THEREOF, INCLUDING WITHOUT
LIMITATION ANY PERSON'S COPYRIGHTS OR OTHER RIGHTS INCLUDED OR EMBODIED IN
THE MODEL MATERIALS; (2) OBTAINING ANY NECESSARY CONSENTS, PERMISSIONS OR
OTHER RIGHTS REQUIRED FOR ANY USE OF THE MODEL MATERIALS; OR (3)
PERFORMING ANY DUE DILIGENCE OR UNDERTAKING ANY OTHER INVESTIGATIONS INTO
THE MODEL MATERIALS OR ANYTHING INCORPORATED OR EMBODIED THEREIN.

IN NO EVENT SHALL THE PROVIDERS OF THE MODEL MATERIALS BE LIABLE FOR ANY
CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT
OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE MODEL
MATERIALS, THE USE THEREOF OR OTHER DEALINGS THEREIN.

```

## Family `nvidia/real-time-re-use`

- Representative repo: https://huggingface.co/nvidia/Real-time_RE-USE (2,255 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

### Model card: License section (verbatim)

```text
This model is released under the [NVIDIA One-Way Noncommercial License (NSCLv1)](https://github.com/NVlabs/HMAR/blob/main/LICENSE).
```

## Family `deepseek-community/deepseek-vl`

- Representative repo: https://huggingface.co/deepseek-community/deepseek-vl-1.3b-chat (2,253 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: LICENSE
- Gated: no

### `LICENSE` (verbatim)
Source: https://huggingface.co/deepseek-community/deepseek-vl-1.3b-chat/blob/main/LICENSE

```text
DEEPSEEK LICENSE AGREEMENT

Version 1.0, 23 October 2023

Copyright (c) 2023 DeepSeek

Section I: PREAMBLE

Large generative models are being widely adopted and used, and have the potential to transform the way individuals conceive and benefit from AI or ML technologies.

Notwithstanding the current and potential benefits that these artifacts can bring to society at large, there are also concerns about potential misuses of them, either due to their technical limitations or ethical considerations.

In short, this license strives for both the open and responsible downstream use of the accompanying model. When it comes to the open character, we took inspiration from open source permissive licenses regarding the grant of IP rights. Referring to the downstream responsible use, we added use-based restrictions not permitting the use of the model in very specific scenarios, in order for the licensor to be able to enforce the license in case potential misuses of the Model may occur. At the same time, we strive to promote open and responsible research on generative models for content generation.

Even though downstream derivative versions of the model could be released under different licensing terms, the latter will always have to include - at minimum - the same use-based restrictions as the ones in the original license (this license). We believe in the intersection between open and responsible AI development; thus, this agreement aims to strike a balance between both in order to enable responsible open-science in the field of AI.

This License governs the use of the model (and its derivatives) and is informed by the model card associated with the model.

NOW THEREFORE, You and DeepSeek agree as follows:

1. Definitions
"License" means the terms and conditions for use, reproduction, and Distribution as defined in this document.
"Data" means a collection of information and/or content extracted from the dataset used with the Model, including to train, pretrain, or otherwise evaluate the Model. The Data is not licensed under this License.
"Output" means the results of operating a Model as embodied in informational content resulting therefrom.
"Model" means any accompanying machine-learning based assemblies (including checkpoints), consisting of learnt weights, parameters (including optimizer states), corresponding to the model architecture as embodied in the Complementary Material, that have been trained or tuned, in whole or in part on the Data, using the Complementary Material.
"Derivatives of the Model" means all modifications to the Model, works based on the Model, or any other model which is created or initialized by transfer of patterns of the weights, parameters, activations or output of the Model, to the other model, in order to cause the other model to perform similarly to the Model, including - but not limited to - distillation methods entailing the use of intermediate data representations or methods based on the generation of synthetic data by the Model for training the other model.
"Complementary Material" means the accompanying source code and scripts used to define, run, load, benchmark or evaluate the Model, and used to prepare data for training or evaluation, if any. This includes any accompanying documentation, tutorials, examples, etc, if any.
"Distribution" means any transmission, reproduction, publication or other sharing of the Model or Derivatives of the Model to a third party, including providing the Model as a hosted service made available by electronic or other remote means - e.g. API-based or web access.
"DeepSeek" (or "we") means Beijing DeepSeek Artificial Intelligence Fundamental Technology Research Co., Ltd., Hangzhou DeepSeek Artificial Intelligence Fundamental Technology Research Co., Ltd. and/or any of their affiliates.
"You" (or "Your") means an individual or Legal Entity exercising permissions granted by this License and/or making use of the Model for whichever purpose and in any field of use, including usage of the Model in an end-use application - e.g. chatbot, translator, etc.
"Third Parties" means individuals or legal entities that are not under common control with DeepSeek or You.

Section II: INTELLECTUAL PROPERTY RIGHTS

Both copyright and patent grants apply to the Model, Derivatives of the Model and Complementary Material. The Model and Derivatives of the Model are subject to additional terms as described in Section III.

2. Grant of Copyright License. Subject to the terms and conditions of this License, DeepSeek hereby grants to You a perpetual, worldwide, non-exclusive, no-charge, royalty-free, irrevocable copyright license to reproduce, prepare, publicly display, publicly perform, sublicense, and distribute the Complementary Material, the Model, and Derivatives of the Model.

3. Grant of Patent License. Subject to the terms and conditions of this License and where and as applicable, DeepSeek hereby grants to You a perpetual, worldwide, non-exclusive, no-charge, royalty-free, irrevocable (except as stated in this paragraph) patent license to make, have made, use, offer to sell, sell, import, and otherwise transfer the Model and the Complementary Material, where such license applies only to those patent claims licensable by DeepSeek that are necessarily infringed by its contribution(s). If You institute patent litigation against any entity (including a cross-claim or counterclaim in a lawsuit) alleging that the Model and/or Complementary Material constitutes direct or contributory patent infringement, then any patent licenses granted to You under this License for the Model and/or works shall terminate as of the date such litigation is asserted or filed.


Section III: CONDITIONS OF USAGE, DISTRIBUTION AND REDISTRIBUTION

4. Distribution and Redistribution. You may host for Third Party remote access purposes (e.g. software-as-a-service), reproduce and distribute copies of the Model or Derivatives of the Model thereof in any medium, with or without modifications, provided that You meet the following conditions:
a. Use-based restrictions as referenced in paragraph 5 MUST be included as an enforceable provision by You in any type of legal agreement (e.g. a license) governing the use and/or distribution of the Model or Derivatives of the Model, and You shall give notice to subsequent users You Distribute to, that the Model or Derivatives of the Model are subject to paragraph 5. This provision does not apply to the use of Complementary Material.
b. You must give any Third Party recipients of the Model or Derivatives of the Model a copy of this License;
c. You must cause any modified files to carry prominent notices stating that You changed the files;
d. You must retain all copyright, patent, trademark, and attribution notices excluding those notices that do not pertain to any part of the Model, Derivatives of the Model.
e. You may add Your own copyright statement to Your modifications and may provide additional or different license terms and conditions - respecting paragraph 4.a. – for use, reproduction, or Distribution of Your modifications, or for any such Derivatives of the Model as a whole, provided Your use, reproduction, and Distribution of the Model otherwise complies with the conditions stated in this License.

5. Use-based restrictions. The restrictions set forth in Attachment A are considered Use-based restrictions. Therefore You cannot use the Model and the Derivatives of the Model for the specified restricted uses. You may use the Model subject to this License, including only for lawful purposes and in accordance with the License. Use may include creating any content with, finetuning, updating, running, training, evaluating and/or reparametrizing the Model. You shall require all of Your users who use the Model or a Derivative of the Model to comply with the terms of this paragraph (paragraph 5).

6. The Output You Generate. Except as set forth herein, DeepSeek claims no rights in the Output You generate using the Model. You are accountable for the Output you generate and its subsequent uses. No use of the output can contravene any provision as stated in the License.

Section IV: OTHER PROVISIONS

7. Updates and Runtime Restrictions. To the maximum extent permitted by law, DeepSeek reserves the right to restrict (remotely or otherwise) usage of the Model in violation of this License.

8. Trademarks and related. Nothing in this License permits You to make use of DeepSeek’ trademarks, trade names, logos or to otherwise suggest endorsement or misrepresent the relationship between the parties; and any rights not expressly granted herein are reserved by DeepSeek.

9. Personal information, IP rights and related. This Model may contain personal information and works with IP rights. You commit to complying with applicable laws and regulations in the handling of personal information and the use of such works. Please note that DeepSeek's license granted to you to use the Model does not imply that you have obtained a legitimate basis for processing the related information or works. As an independent personal information processor and IP rights user, you need to ensure full compliance with relevant legal and regulatory requirements when handling personal information and works with IP rights that may be contained in the Model, and are willing to assume solely any risks and consequences that may arise from that.

10. Disclaimer of Warranty. Unless required by applicable law or agreed to in writing, DeepSeek provides the Model and the Complementary Material on an "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied, including, without limitation, any warranties or conditions of TITLE, NON-INFRINGEMENT, MERCHANTABILITY, or FITNESS FOR A PARTICULAR PURPOSE. You are solely responsible for determining the appropriateness of using or redistributing the Model, Derivatives of the Model, and the Complementary Material and assume any risks associated with Your exercise of permissions under this License.

11. Limitation of Liability. In no event and under no legal theory, whether in tort (including negligence), contract, or otherwise, unless required by applicable law (such as deliberate and grossly negligent acts) or agreed to in writing, shall DeepSeek be liable to You for damages, including any direct, indirect, special, incidental, or consequential damages of any character arising as a result of this License or out of the use or inability to use the Model and the Complementary Material (including but not limited to damages for loss of goodwill, work stoppage, computer failure or malfunction, or any and all other commercial damages or losses), even if DeepSeek has been advised of the possibility of such damages.

12. Accepting Warranty or Additional Liability. While redistributing the Model, Derivatives of the Model and the Complementary Material thereof, You may choose to offer, and charge a fee for, acceptance of support, warranty, indemnity, or other liability obligations and/or rights consistent with this License. However, in accepting such obligations, You may act only on Your own behalf and on Your sole responsibility, not on behalf of DeepSeek, and only if You agree to indemnify, defend, and hold DeepSeek harmless for any liability incurred by, or claims asserted against, DeepSeek by reason of your accepting any such warranty or additional liability.

13. If any provision of this License is held to be invalid, illegal or unenforceable, the remaining provisions shall be unaffected thereby and remain valid as if such provision had not been set forth herein.

14. Governing Law and Jurisdiction. This agreement will be governed and construed under PRC laws without regard to choice of law principles, and the UN Convention on Contracts for the International Sale of Goods does not apply to this agreement. The courts located in the domicile of Hangzhou DeepSeek Artificial Intelligence Fundamental Technology Research Co., Ltd. shall have exclusive jurisdiction of any dispute arising out of this agreement.

END OF TERMS AND CONDITIONS

Attachment A

Use Restrictions

You agree not to use the Model or Derivatives of the Model:

-	In any way that violates any applicable national or international law or regulation or infringes upon the lawful rights and interests of any third party;
-	For military use in any way;
-	For the purpose of exploiting, harming or attempting to exploit or harm minors in any way;
-	To generate or disseminate verifiably false information and/or content with the purpose of harming others;
-	To generate or disseminate inappropriate content subject to applicable regulatory requirements;
-	To generate or disseminate personal identifiable information without due authorization or for unreasonable use;
-	To defame, disparage or otherwise harass others;
-	For fully automated decision making that adversely impacts an individual’s legal rights or otherwise creates or modifies a binding, enforceable obligation;
-	For any use intended to or which has the effect of discriminating against or harming individuals or groups based on online or offline social behavior or known or predicted personal or personality characteristics;
-	To exploit any of the vulnerabilities of a specific group of persons based on their age, social, physical or mental characteristics, in order to materially distort the behavior of a person pertaining to that group in a manner that causes or is likely to cause that person or another person physical or psychological harm;
-	For any use intended to or which has the effect of discriminating against individuals or groups based on legally protected characteristics or categories.

```

## Family `nvidia/nvidia-nemotronlabs-ai-for-media-sports-tennis`

- Representative repo: https://huggingface.co/nvidia/NVIDIA-NemotronLabs-AI-for-Media-Sports-Tennis (2,244 downloads)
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

## Family `tiger-lab/mantis`

- Representative repo: https://huggingface.co/TIGER-Lab/Mantis-8B-siglip-llama3 (1,657 downloads)
- Other repos: TIGER-Lab/Mantis-8B-Idefics2, TIGER-Lab/Mantis-8B-Fuyu, TIGER-Lab/Mantis-8B-clip-llama3
- HF license tags in family: apache-2.0, cc-by-nc-4.0, llama3
- Current atlas tier (pre-audit): A, D, E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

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

## Family `declare-lab/tangoflux`

- Representative repo: https://huggingface.co/declare-lab/TangoFlux (2,233 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

### `LICENSE.md` (verbatim)
Source: https://huggingface.co/declare-lab/TangoFlux/blob/main/LICENSE.md

```text
# LICENSE

## 1. Model & License Summary

This repository contains **TangoFlux** (the “Model”) created for **non-commercial, research-only** purposes under the **UK data copyright exemption**. The Model is subject to:

1. The **Stability AI Community License Agreement**, provided in the file ʼʼʼSTABILITY_AI_COMMUNITY_LICENSE.mdʼʼʼ.  
2. The **WavCaps** license requirement: **only academic uses** are permitted for data sourced from WavCaps.  
3. The **original licenses** of the datasets used in training.

By using or distributing this Model, you **agree** to adhere to all applicable licenses and restrictions, as summarized below.

---

## 2. Stability AI Community License Requirements

- You must comply with the **Stability AI Community License Agreement** (the “Agreement”) for any usage, distribution, or modification of this Model.
- **Non-Commercial Use**: This Model is for research and academic purposes only. Any commercial usage requires registering with Stability AI or obtaining a separate commercial license.
- **Attribution & Notice**:  
  - Retain the notice:  
    ʼʼʼ
    This Stability AI Model is licensed under the Stability AI Community License, Copyright © Stability AI Ltd. All Rights Reserved.
    ʼʼʼ
  - Clearly display “Powered by Stability AI” if you build upon or showcase this Model.
- **Disclaimer & Liability**: This Model is provided **“AS IS”** with **no warranties**. Neither we nor Stability AI will be liable for any claim or damages related to Model use.

See ʼʼʼSTABILITY_AI_COMMUNITY_LICENSE.mdʼʼʼ for the full text.

---

## 3. WavCaps & Dataset Usage

- **Academic-Only for WavCaps**: By accessing any WavCaps-sourced data (including audio clips via provided links), you agree to use them **strictly for non-commercial, academic research** in accordance with WavCaps’ terms.
- **WavCaps Audio**: Each WavCaps audio subset has its own license terms. **You** are responsible for reviewing and complying with those licenses, including attribution requirements on your end.

---

## 4. UK Data Copyright Exemption

This Model was developed under the **UK data copyright exemption for non-commercial research**. Distribution or use outside these bounds must **not** violate that exemption or infringe on any underlying dataset’s license.

---

## 5. Further Information

- **Stability AI License Terms**: <https://stability.ai/community-license>  
- **WavCaps License**: <https://github.com/XinhaoMei/WavCaps?tab=readme-ov-file#license>

---

**End of License**.

```

### Model card: License section (verbatim)

```text
The TangoFlux checkpoints are for non-commercial research use only. They are subject to the [Stable Audio Open’s license](https://huggingface.co/stabilityai/stable-audio-open-1.0/blob/main/LICENSE.md), [WavCap’s license](https://github.com/XinhaoMei/WavCaps?tab=readme-ov-file#license), and the original licenses accompanying each training dataset.

This Stability AI Model is licensed under the Stability AI Community License, Copyright © Stability AI Ltd. All Rights Reserved
```

## Family `tiiuae/falcon-h1-tiny-tool-calling`

- Representative repo: https://huggingface.co/tiiuae/Falcon-H1-Tiny-Tool-Calling-90M (2,213 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: https://falconllm.tii.ae/falcon-terms-and-conditions.html
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

