# License batch 41 (2026-12-01)

> For each model family below, classify into tiers A-E per 03_license_tiers.md (strict policy: debatable cases take the more conservative tier with a treatment_note). For each, output YAML: family, license_name, tier, conditions (list: mau_cap, attribution, naming_restriction, aup, maas_restriction, region_exclusion, output_use_restriction, copyleft_scope, non_commercial), the verbatim clause (<= 2 sentences) driving each condition, effective use-case verdicts (internal_tool, saas, on_device, finetune_redistribute, api_resale: allowed / conditional / prohibited / unclear), treatment_note, and confidence. Mark anything ambiguous E.

## Family `facebook/mask2former-swin-large-cityscapes-semantic`

- Representative repo: https://huggingface.co/facebook/mask2former-swin-large-cityscapes-semantic (16,474 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `nvidia/segformer-b0-finetuned-cityscapes-1024-1024`

- Representative repo: https://huggingface.co/nvidia/segformer-b0-finetuned-cityscapes-1024-1024 (16,261 downloads)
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

## Family `botp/stable-diffusion-v1-5`

- Representative repo: https://huggingface.co/botp/stable-diffusion-v1-5 (16,137 downloads)
- Other repos: none
- HF license tags in family: creativeml-openrail-m
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `gronlp/gpt2-small-dutch`

- Representative repo: https://huggingface.co/GroNLP/gpt2-small-dutch (15,800 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `monadical-labs/minecraft-skin-generator-sdxl`

- Representative repo: https://huggingface.co/monadical-labs/minecraft-skin-generator-sdxl (15,742 downloads)
- Other repos: none
- HF license tags in family: openrail
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `alimama-creative/flux.1-turbo-alpha`

- Representative repo: https://huggingface.co/alimama-creative/FLUX.1-Turbo-Alpha (15,690 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: https://huggingface.co/black-forest-labs/FLUX.1-dev/blob/main/LICENSE.md
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `themistoai/mistoline`

- Representative repo: https://huggingface.co/TheMistoAI/MistoLine (15,636 downloads)
- Other repos: none
- HF license tags in family: openrail++
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

### `LICENSE.md` (verbatim)
Source: https://huggingface.co/TheMistoAI/MistoLine/blob/main/LICENSE.md

```text
Copyright (c) 2024 TheMisto.ai Inc. License dated April 11, 2024
Section I: PREAMBLE Multimodal generative models are being widely adopted and used, and have the potential to transform the way artists, among other individuals, conceive and benefit from AI or ML technologies as a tool for content creation. Notwithstanding the current and potential benefits that these artifacts can bring to society at large, there are also concerns about potential misuses of them, either due to their technical limitations or ethical considerations. In short, this license strives for both the open and responsible downstream use of the accompanying model. When it comes to the open character, we took inspiration from open source permissive licenses regarding the grant of IP rights. Referring to the downstream responsible use, we added use-based restrictions not permitting the use of the model in very specific scenarios, in order for the licensor to be able to enforce the license in case potential misuses of the Model may occur. At the same time, we strive to promote open and responsible research on generative models for art and content generation. Even though downstream derivative versions of the model could be released under different licensing terms, the latter will always have to include - at minimum - the same use-based restrictions as the ones in the original license (this license). We believe in the intersection between open and responsible AI development; thus, this agreement aims to strike a balance between both in order to enable responsible open-science in the field of AI. This CreativeML Open RAIL++-M License governs the use of the model (and its derivatives) and is informed by the model card associated with the model. NOW THEREFORE, You and Licensor agree as follows: Definitions "License" means the terms and conditions for use, reproduction, and Distribution as defined in this document. "Data" means a collection of information and/or content extracted from the dataset used with the Model, including to train, pretrain, or otherwise evaluate the Model. The Data is not licensed under this License. "Output" means the results of operating a Model as embodied in informational content resulting therefrom. "Model" means any accompanying machine-learning based assemblies (including checkpoints), consisting of learnt weights, parameters (including optimizer states), corresponding to the model architecture as embodied in the Complementary Material, that have been trained or tuned, in whole or in part on the Data, using the Complementary Material. "Derivatives of the Model" means all modifications to the Model, works based on the Model, or any other model which is created or initialized by transfer of patterns of the weights, parameters, activations or output of the Model, to the other model, in order to cause the other model to perform similarly to the Model, including - but not limited to - distillation methods entailing the use of intermediate data representations or methods based on the generation of synthetic data by the Model for training the other model. "Complementary Material" means the accompanying source code and scripts used to define, run, load, benchmark or evaluate the Model, and used to prepare data for training or evaluation, if any. This includes any accompanying documentation, tutorials, examples, etc, if any. "Distribution" means any transmission, reproduction, publication or other sharing of the Model or Derivatives of the Model to a third party, including providing the Model as a hosted service made available by electronic or other remote means - e.g. API-based or web access. "Licensor" means the copyright owner or entity authorized by the copyright owner that is granting the License, including the persons or entities that may have rights in the Model and/or distributing the Model. "You" (or "Your") means an individual or Legal Entity exercising permissions granted by this License and/or making use of the Model for whichever purpose and in any field of use, including usage of the Model in an end-use application - e.g. chatbot, translator, image generator. "Third Parties" means individuals or legal entities that are not under common control with Licensor or You. "Contribution" means any work of authorship, including the original version of the Model and any modifications or additions to that Model or Derivatives of the Model thereof, that is intentionally submitted to Licensor for inclusion in the Model by the copyright owner or by an individual or Legal Entity authorized to submit on behalf of the copyright owner. For the purposes of this definition, "submitted" means any form of electronic, verbal, or written communication sent to the Licensor or its representatives, including but not limited to communication on electronic mailing lists, source code control systems, and issue tracking systems that are managed by, or on behalf of, the Licensor for the purpose of discussing and improving the Model, but excluding communication that is conspicuously marked or otherwise designated in writing by the copyright owner as "Not a Contribution." "Contributor" means Licensor and any individual or Legal Entity on behalf of whom a Contribution has been received by Licensor and subsequently incorporated within the Model.
Section II: INTELLECTUAL PROPERTY RIGHTS Both copyright and patent grants apply to the Model, Derivatives of the Model and Complementary Material. The Model and Derivatives of the Model are subject to additional terms as described in Section III. Grant of Copyright License. Subject to the terms and conditions of this License, each Contributor hereby grants to You a perpetual, worldwide, non-exclusive, no-charge, royalty-free, irrevocable copyright license to reproduce, prepare, publicly display, publicly perform, sublicense, and distribute the Complementary Material, the Model, and Derivatives of the Model. Grant of Patent License. Subject to the terms and conditions of this License and where and as applicable, each Contributor hereby grants to You a perpetual, worldwide, non-exclusive, no-charge, royalty-free, irrevocable (except as stated in this paragraph) patent license to make, have made, use, offer to sell, sell, import, and otherwise transfer the Model and the Complementary Material, where such license applies only to those patent claims licensable by such Contributor that are necessarily infringed by their Contribution(s) alone or by combination of their Contribution(s) with the Model to which such Contribution(s) was submitted. If You institute patent litigation against any entity (including a cross-claim or counterclaim in a lawsuit) alleging that the Model and/or Complementary Material or a Contribution incorporated within the Model and/or Complementary Material constitutes direct or contributory patent infringement, then any patent licenses granted to You under this License for the Model and/or Work shall terminate as of the date such litigation is asserted or filed. Section III: CONDITIONS OF USAGE, DISTRIBUTION AND REDISTRIBUTION Distribution and Redistribution. You may host for Third Party remote access purposes (e.g. software-as-a-service), reproduce and distribute copies of the Model or Derivatives of the Model thereof in any medium, with or without modifications, provided that You meet the following conditions: Use-based restrictions as referenced in paragraph 5 MUST be included as an enforceable provision by You in any type of legal agreement (e.g. a license) governing the use and/or distribution of the Model or Derivatives of the Model, and You shall give notice to subsequent users You Distribute to, that the Model or Derivatives of the Model are subject to paragraph 5. This provision does not apply to the use of Complementary Material. You must give any Third Party recipients of the Model or Derivatives of the Model a copy of this License; You must cause any modified files to carry prominent notices stating that You changed the files; You must retain all copyright, patent, trademark, and attribution notices excluding those notices that do not pertain to any part of the Model, Derivatives of the Model. You may add Your own copyright statement to Your modifications and may provide additional or different license terms and conditions - respecting paragraph 4.a. - for use, reproduction, or Distribution of Your modifications, or for any such Derivatives of the Model as a whole, provided Your use, reproduction, and Distribution of the Model otherwise complies with the conditions stated in this License. Use-based restrictions. The restrictions set forth in Attachment A are considered Use-based restrictions. Therefore You cannot use the Model and the Derivatives of the Model for the specified restricted uses. You may use the Model subject to this License, including only for lawful purposes and in accordance with the License. Use may include creating any content with, finetuning, updating, running, training, evaluating and/or reparametrizing the Model. You shall require all of Your users who use the Model or a Derivative of the Model to comply with the terms of this paragraph (paragraph 5). The Output You Generate. Except as set forth herein, Licensor claims no rights in the Output You generate using the Model. You are accountable for the Output you generate and its subsequent uses. No use of the output can contravene any provision as stated in the License.
Section IV: OTHER PROVISIONS Updates and Runtime Restrictions. To the maximum extent permitted by law, Licensor reserves the right to restrict (remotely or otherwise) usage of the Model in violation of this License. Trademarks and related. Nothing in this License permits You to make use of Licensors' trademarks, trade names, logos or to otherwise suggest endorsement or misrepresent the relationship between the parties; and any rights not expressly granted herein are reserved by the Licensors. Disclaimer of Warranty. Unless required by applicable law or agreed to in writing, Licensor provides the Model and the Complementary Material (and each Contributor provides its Contributions) on an "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied, including, without limitation, any warranties or conditions of TITLE, NON-INFRINGEMENT, MERCHANTABILITY, or FITNESS FOR A PARTICULAR PURPOSE. You are solely responsible for determining the appropriateness of using or redistributing the Model, Derivatives of the Model, and the Complementary Material and assume any risks associated with Your exercise of permissions under this License. Limitation of Liability. In no event and under no legal theory, whether in tort (including negligence), contract, or otherwise, unless required by applicable law (such as deliberate and grossly negligent acts) or agreed to in writing, shall any Contributor be liable to You for damages, including any direct, indirect, special, incidental, or consequential damages of any character arising as a result of this License or out of the use or inability to use the Model and the Complementary Material (including but not limited to damages for loss of goodwill, work stoppage, computer failure or malfunction, or any and all other commercial damages or losses), even if such Contributor has been advised of the possibility of such damages. Accepting Warranty or Additional Liability. While redistributing the Model, Derivatives of the Model and the Complementary Material thereof, You may choose to offer, and charge a fee for, acceptance of support, warranty, indemnity, or other liability obligations and/or rights consistent with this License. However, in accepting such obligations, You may act only on Your own behalf and on Your sole responsibility, not on behalf of any other Contributor, and only if You agree to indemnify, defend, and hold each Contributor harmless for any liability incurred by, or claims asserted against, such Contributor by reason of your accepting any such warranty or additional liability. If any provision of this License is held to be invalid, illegal or unenforceable, the remaining provisions shall be unaffected thereby and remain valid as if such provision had not been set forth herein.
END OF TERMS AND CONDITIONS
Attachment A Use Restrictions You agree not to use the Model or Derivatives of the Model: In any way that violates any applicable national, federal, state, local or international law or regulation; For the purpose of exploiting, harming or attempting to exploit or harm minors in any way; To generate or disseminate verifiably false information and/or content with the purpose of harming others; To generate or disseminate personal identifiable information that can be used to harm an individual; To defame, disparage or otherwise harass others; For fully automated decision making that adversely impacts an individual's legal rights or otherwise creates or modifies a binding, enforceable obligation; For any use intended to or which has the effect of discriminating against or harming individuals or groups based on online or offline social behavior or known or predicted personal or personality characteristics; To exploit any of the vulnerabilities of a specific group of persons based on their age, social, physical or mental characteristics, in order to materially distort the behavior of a person pertaining to that group in a manner that causes or is likely to cause that person or another person physical or psychological harm; For any use intended to or which has the effect of discriminating against individuals or groups based on legally protected characteristics or categories; To provide medical advice and medical results interpretation; To generate or disseminate information for the purpose to be used for administration of justice, law enforcement, immigration or asylum processes, such as predicting an individual will commit fraud/crime commitment (e.g. by text profiling, drawing causal relationships between assertions made in documents, indiscriminate and arbitrarily-targeted use).
```

## Family `tencent/hy4-flash`

- Representative repo: https://huggingface.co/tencent/Hy4-flash (15,579 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: https://huggingface.co/tencent/Hy4-flash/blob/main/LICENSE
- Gated: no

### `LICENSE` (verbatim)
Source: https://huggingface.co/tencent/Hy4-flash/blob/main/LICENSE

```text
                       Tencent Hy License, Version 1.0

   This License is derived from the Apache License, Version 2.0
   (http://www.apache.org/licenses/LICENSE-2.0), with modifications, mainly
   the additional commercial terms for large Model-as-a-Service ("MaaS")
   businesses in Section 10. This License is not the Apache License,
   Version 2.0, and is not endorsed by or affiliated with the Apache
   Software Foundation.

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

      "License" shall mean the terms and conditions for use, reproduction,
      and distribution as defined by Sections 1 through 10 of this document.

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
      (an example is provided in the Appendix below). For the avoidance
      of doubt, the Work includes the model weights, parameters,
      configuration files, inference and training code, and documentation
      made available by Licensor under this License.

      "Derivative Works" shall mean any work, whether in Source or Object
      form, that is based on (or derived from) the Work and for which the
      editorial revisions, annotations, elaborations, or other modifications
      represent, as a whole, an original work of authorship. For the purposes
      of this License, Derivative Works shall not include works that remain
      separable from, or merely link (or bind by name) to the interfaces of,
      the Work and Derivative Works thereof. For the avoidance of doubt,
      Derivative Works include any fine-tuned, quantized, distilled, merged,
      pruned, or otherwise modified versions of the model weights.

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
      the conditions stated in this License. Notwithstanding the
      foregoing, any license terms You provide for the Work or any
      Derivative Works must not remove, limit, or conflict with Section 10,
      and Section 10 shall continue to apply to every recipient of the
      Work or any Derivative Works.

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

   10. Additional Commercial Terms.

      10.1 MaaS. "MaaS" means giving third parties remote access to model
           inference or fine-tuning (e.g., via API), allowing them to
           submit inputs or specify parameters or training data. This
           excludes (i) end-user products with model capabilities confined
           to specific features or workflows, without general-purpose
           model access, or (ii) merely relaying requests to an
           independently operated third-party model service.

      10.2 Separate License Required. Notwithstanding Sections 2 and 3,
           and except as provided in Section 10.3, if You operate a MaaS
           business, You must obtain a separate written license to use the
           Work or any Derivative Works from Licensor (including by email),
           in either of the following cases:

           (a) if Your aggregate worldwide gross revenue exceeds
               US$50 million (or the equivalent in other currencies) in
               any consecutive 12-month period, whether or not such
               revenue is derived from the Work or any Derivative Works,
               before using (or continuing to use) the Work or any
               Derivative Works; or

           (b) before using the Work or any Derivative Works in or for any
               product or service provided by You that has more than
               100 million monthly active users in any calendar month.

      10.3 Internal Use. Section 10.2 does not apply to Your use of the
           Work or any Derivative Works solely for internal purposes,
           provided that neither the Work, any Derivative Works, nor their
           outputs are made available to third parties.

      10.4 Contact. For licensing requests or questions, please contact
           hy_partners@tencent.com.

   END OF TERMS AND CONDITIONS

   APPENDIX: How to apply the Tencent Hy License to your work.

      To apply this License to a Derivative Work, attach the following
      notice, with the fields enclosed by brackets "[]" replaced with your
      own identifying information. (Don't include the brackets!)

      Copyright [yyyy] [name of copyright owner]

      Licensed under the Tencent Hy License, Version 1.0 (the "License"),
      which is based on the Apache License, Version 2.0, with additional
      commercial terms. You may not use this file except in compliance
      with the License. You may obtain a copy of the License in the
      LICENSE file distributed with this work.

      Unless required by applicable law or agreed to in writing, software
      distributed under the License is distributed on an "AS IS" BASIS,
      WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or
      implied. See the License for the specific language governing
      permissions and limitations under the License.

```

### Model card: License section (verbatim)

```text
Hy4 flash is released under the **Tencent Hy License**. See [LICENSE](https://huggingface.co/tencent/Hy4-flash/blob/main/LICENSE) for details.
```

## Family `playgroundai/playground-v2.5-1024px-aesthetic`

- Representative repo: https://huggingface.co/playgroundai/playground-v2.5-1024px-aesthetic (15,539 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: https://huggingface.co/playgroundai/playground-v2.5-1024px-aesthetic/blob/main/LICENSE.md
- Gated: no

### `LICENSE.md` (verbatim)
Source: https://huggingface.co/playgroundai/playground-v2.5-1024px-aesthetic/blob/main/LICENSE.md

```text
# Playground v2.5 Community License

**Release Date:** February 27, 2024

“Agreement” means the terms and conditions for use, reproduction, distribution and modification of the Playground Materials set forth herein.

“Documentation” means the specifications, manuals and documentation accompanying Playground v2.5 distributed by Playground at [https://huggingface.co/playgroundai/playground-v2.5-1024px-aesthetic](https://huggingface.co/playgroundai/playground-v2.5-1024px-aesthetic) or other authorized channel.

“Licensee” or “you” means you, or your employer or any other person or entity (if you are entering into this Agreement on such person or entity’s behalf), of the age required under applicable laws, rules or regulations to provide legal consent and that has legal authority to bind your employer or such other person or entity if you are entering in this Agreement on their behalf.

“Playground v2.5” means the diffusion-based text-to-image generative models and software and algorithms, including checkpoints, trained model weights, and other elements of the foregoing distributed by Playground at [https://huggingface.co/playgroundai/playground-v2.5-1024px-aesthetic](https://huggingface.co/playgroundai/playground-v2.5-1024px-aesthetic) or other authorized channel.

“Playground Materials” means, collectively, Playground v2.5 and related Documentation (and any portion thereof) made available under this Agreement.

“Playground” or “we” means Mighty Computing, Inc. dba Playground AI<sup>TM</sup>.

By using or distributing any portion or element of the Playground Materials, you agree to be bound by this Agreement.

## 1. License Rights and Redistribution.

### a. Grant of Rights.
You are granted a non-exclusive, worldwide, non-transferable and royalty-free limited license under Playground’s intellectual property or other rights owned by Playground embodied in the Playground Materials to use, reproduce, distribute, copy, create derivative works of, and make modifications to the Playground Materials. Subject to the restrictions herein, this permissive license is available for free for research and commercial use (by an entity or individual).

### b. Redistribution and Use.
i. If you distribute or make the Playground Materials, or any derivative works thereof, available to any third party, you shall provide a copy of this Agreement to such third party.

ii. If you receive Playground Materials, or any derivative works thereof, from an authorized Licensee as part of an integrated end user product, then Section 2 of this Agreement will not apply to you.

iii. You must retain in all copies of the Playground Materials that you distribute the following attribution notice within a “Notice” text file distributed as a part of such copies: “Playground v2.5 is licensed under the Playground v2.5 Community License.”

iv. Your use of the Playground Materials must comply with applicable laws and regulations (including trade compliance laws and regulations) and adhere to the Use Restrictions set forth in Attachment A. You shall require all of your users who use Playground v2.5 or any derivative works thereof, to comply with the terms of this section and the restrictions in Attachment A.

v. You will not use the Playground Materials or any output or results of the Playground Materials to improve any other text-to-image generative model (excluding Playground v2.5 or derivative works thereof). Fine-tuning Playground v2.5 is expressly permitted as a derivative work.

## 2. Additional Commercial Terms.
If, at any time, (a) image generation or image editing is a core business or product of Licensee’s and (b) the total monthly unique users (MUU) of the products or services made available by or for Licensee, or Licensee’s affiliates, for such products or services is greater than 1 million MUUs in the preceding calendar month, then immediately thereafter you must request a license from Playground. Playground may grant this license to you in its sole discretion and you are not authorized to exercise any of the rights under this Agreement unless or until Playground otherwise expressly grants you such rights as a Licensee.

## 3. Disclaimer of Warranty.
UNLESS REQUIRED BY APPLICABLE LAW, THE PLAYGROUND MATERIALS AND ANY OUTPUT AND RESULTS THEREFROM ARE PROVIDED ON AN “AS IS” BASIS, WITHOUT WARRANTIES OF ANY KIND, EITHER EXPRESS OR IMPLIED, INCLUDING, WITHOUT LIMITATION, ANY WARRANTIES OF TITLE, NON-INFRINGEMENT, MERCHANTABILITY, OR FITNESS FOR A PARTICULAR PURPOSE. YOU ARE SOLELY RESPONSIBLE FOR DETERMINING THE APPROPRIATENESS OF USING OR REDISTRIBUTING THE PLAYGROUND MATERIALS AND ASSUME ANY RISKS ASSOCIATED WITH YOUR USE OF THE PLAYGROUND MATERIALS AND ANY OUTPUT AND RESULTS.

## 4. Limitation of Liability.
IN NO EVENT WILL PLAYGROUND OR ITS AFFILIATES BE LIABLE UNDER ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, TORT, NEGLIGENCE, PRODUCTS LIABILITY, OR OTHERWISE, ARISING OUT OF THIS AGREEMENT, FOR ANY LOST PROFITS OR ANY INDIRECT, SPECIAL, CONSEQUENTIAL, INCIDENTAL, EXEMPLARY OR PUNITIVE DAMAGES, EVEN IF PLAYGROUND OR ITS AFFILIATES HAVE BEEN ADVISED OF THE POSSIBILITY OF ANY OF THE FOREGOING.

## 5. Intellectual Property.

a. No trademark licenses are granted under this Agreement, and in connection with the Playground Materials, neither Playground nor Licensee may use any name or mark owned by or associated with the other or any of its affiliates, except as required for reasonable and customary use in describing and redistributing the Playground Materials.

b. Subject to Playground’s ownership of Playground Materials and derivatives made by or for Playground, with respect to any derivative works and modifications of the Playground Materials that are made by you, as between you and Playground, you are and will be the owner of such derivative works and modifications.

c. If you institute litigation or other proceedings against Playground or any entity (including a cross-claim or counterclaim in a lawsuit) alleging that the Playground Materials or Playground v2.5 outputs or results, or any portion of any of the foregoing, constitutes infringement of intellectual property or other rights owned or licensable by you, then any licenses granted to you under this Agreement shall terminate as of the date such litigation or claim is filed or instituted. You will indemnify and hold harmless Playground from and against any claim by any third party arising out of or related to your use or distribution of the Playground Materials.

## 6. Term and Termination.
The term of this Agreement will commence upon your acceptance of this Agreement or access to the Playground Materials and will continue in full force and effect until terminated in accordance with the terms and conditions herein. Playground may terminate this Agreement if you are in breach of any term or condition of this Agreement. Upon termination of this Agreement, you shall delete and cease use of the Playground Materials. Sections 3, 4 and 7 shall survive the termination of this Agreement.

## 7. Governing Law and Jurisdiction.
This Agreement will be governed and construed under the laws of the State of California without regard to choice of law principles, and the UN Convention on Contracts for the International Sale of Goods does not apply to this Agreement. The courts of California shall have exclusive jurisdiction of any dispute arising out of this Agreement.


**Attachment A - Use Restrictions**

You agree not to use Playground v2.5 or any derivative works thereof:

<ol type="a">
    <li>In any way that violates any applicable national, federal, state, local or international law or regulation;</li>
    <li>For the purpose of exploiting, harming or attempting to exploit or harm minors in any way;</li>
    <li>To generate or disseminate verifiably false information and/or content with the purpose of harming others;</li>
    <li>To generate or disseminate personal identifiable information that can be used to harm an individual;</li>  
    <li>To defame, disparage or otherwise harass others;</li>
    <li>For fully automated decision making that adversely impacts an individual’s legal rights or otherwise creates or modifies a binding, enforceable obligation;</li>
    <li>For any use intended to or which has the effect of discriminating against or harming individuals or groups based on online or offline social behavior or known or predicted personal or personality characteristics;</li>  
    <li>To exploit any of the vulnerabilities of a specific group of persons based on their age, social, physical or mental characteristics, in order to materially distort the behavior of a person pertaining to that group in a manner that causes or is likely to cause that person or another person physical or psychological harm;</li>
    <li>For any use intended to or which has the effect of discriminating against individuals or groups based on legally protected characteristics or categories;</li>
    <li>To provide medical advice and medical results interpretation;</li>
    <li>To generate or disseminate information for the purpose to be used for administration of justice, law enforcement, immigration or asylum processes, such as predicting an individual will commit fraud/crime commitment (e.g. by text profiling, drawing causal relationships between assertions made in documents, indiscriminate and arbitrarily-targeted use).</li>
</ol>

```

## Family `baidu/ernie-5.5-flash`

- Representative repo: https://huggingface.co/baidu/ERNIE-5.5-Flash-Base (6,904 downloads)
- Other repos: baidu/ERNIE-5.5-Flash-Preview, baidu/ERNIE-5.5-Flash-Preview-BF16, baidu/ERNIE-5.5-Flash-Preview-FP8
- HF license tags in family: apache-2.0, other
- Current atlas tier (pre-audit): A, E
- Card license_link: LICENSE
- Gated: no

### `LICENSE` (verbatim, truncated)
Source: https://huggingface.co/baidu/ERNIE-5.5-Flash-Base/blob/main/LICENSE

```text
ERNIE 5.5 Flash Base Model License Agreement v1.0
License version: v1.0
Release date: November 5, 2026
Applicable model: ERNIE 5.5 Flash Base Model
Copyright © 2026 Baidu. All Rights Reserved.
By downloading, accessing, using, copying, modifying, distributing, or otherwise exercising rights under this Agreement, you acknowledge that you have read and accepted this Agreement. If you accept this Agreement or use the Licensed Materials on behalf of an employer or another organization, you must have authority to bind that organization; references to "you" then include that organization.

1. DEFINITIONS
1.1 " ERNIE," "Licensor," "we," or "us" means the applicable entity or entities within the Baidu corporate group that own intellectual property or other rights embodied in, or implicated by the use of, the Licensed Materials.
1.2 "You" or "Operator" means a natural person, legal entity, or other lawfully established organization using the Licensed Materials or Derivative Models, or exercising rights under this Agreement.
1.3 "Model" means ERNIE 5.5 Flash Base Model, limited to the specific version that Licensor expressly identifies through its official release channels as subject to this Agreement.
1.4 "Licensed Materials" means model weights, parameters, configurations, tokenizers or other processors, and accompanying code, documentation, or other materials actually provided by Licensor under this Agreement. Unreleased training code, data, inference code, or other materials do not become deliverables through this definition. Components separately identified as governed by another license remain subject to their respective licenses.
1.5 "Derivative Models" means models or adapters formed directly or indirectly from the Model through one or more of the following processes:
(a) Continued training, fine-tuning, quantization, pruning, merging, or other modification of the Model, or training adapters to adjust the Model's behavior; or
(b) Transferring knowledge or capabilities from the Model's weights, parameters, intermediate representations, or Outputs to another model through distillation, knowledge transfer, training on synthetic data, or similar methods.
Subsequent models or adapters obtained by applying any of these processes to models or adapters previously obtained through these processes are also included. Outputs themselves are not Derivative Models merely because they were generated by a model.
1.6 "Outputs" means text, images, audio, video, code, or other results generated by operating the Model or a Derivative Model.
1.7 "Annual Revenue of Related Products or Services" means the aggregate revenue recognized under applicable accounting standards by the same Operator from all related products or services that use, incorporate, or rely on the Licensed Materials or Derivative Models, during the consecutive 12 months preceding any assessment time. This amount is assessed continuously during use and is not limited to a calendar year; the same revenue is not counted twice. If a related product or service also uses other models, technologies, or components, its entire revenue is included, rather than only the portion attributable to ERNIE. Funding, valuation, and profit are not substitutes for revenue. Taxes collected on behalf of authorities are excluded, and refunds, discounts, and other revenue adjustments are reflected under applicable accounting standards. Amounts denominated in other currencies are converted to US dollars using publicly available, verifiable average exchange rates for the corresponding period, applying a consistent conversion method and retaining reasonable supporting records. For the avoidance of doubt, where the Operator is affiliated with one or more other entities, all entities under common control with the Operator shall be deemed one single entity for the purposes of calculating the Annual Revenue of Related Products or Services, and the revenue of all such entities shall be aggregated with the Operator’s without exception. For purposes of this provision, an entity is under common control with the Operator where the Operator directly or indirectly holds more than 50% of the equity interests or voting rights in such entity, or such entity and the Operator are directly or indirectly under the same control (including through common management or other similar arrangements). The parties acknowledge that the purpose of this provision is to prevent artificial fragmentation of revenue to avoid the thresholds in Section 4.
1.8 "Commercial Use" means use of the Licensed Materials or Derivative Models primarily directed toward commercial advantage or monetary compensation, including commercial products or services, commercially operated hosting or API services, commercial training or fine-tuning services, actual business operations, and production of content or deliverables for commercial advantage. Classification depends on the actual purpose and manner of use, not solely on whether the Operator is a for-profit organization.
1.9 "Non-Commercial Use" means use that is not Commercial Use, including academic research, education, evaluation, and personal experimentation not primarily directed toward commercial advantage or monetary compensation.
1.10 "Third Party" means a natural person, legal entity, or other organization other than Licensor and you.
1.11 "Territory" means all geographical areas worldwide other than the European Union, the United Kingdom and South Korea.
1.12 "Acceptable Use Policy" means the policy in Exhibit A, which forms part of this Agreement.
2. GRANT OF RIGHTS
Subject to your compliance with this Agreement and the Acceptable Use Policy in Exhibit A, Licensor grants you, solely within the Territory, a non-exclusive, non-transferable license, under intellectual property and other relevant rights that Licensor is entitled to grant and that are embodied in, or implicated by permitted use of, the Licensed Materials, to use, run, reproduce, and modify the Licensed Materials, conduct continued training and fine-tuning, create Derivative Models, and distribute or make the Licensed Materials and Derivative Models available to Third Parties under Section 3.
The non-transferability of this license does not restrict distribution expressly permitted under Section 3. Recipients may independently obtain corresponding rights by accepting and complying with this Agreement. A distributor's separate commercial authorization does not automatically cover recipients unless that written authorization expressly provides otherwise.
Uses under Sections 4.1 and 4.2 are free of model license charges. Commercial Use under Section 4.3 requires separate prior written authorization; an application or notice does not constitute that authorization. Rights not expressly granted remain with their respective rightsholders. This Agreement does not grant third-party rights that Licensor is not entitled to grant.
3. DISTRIBUTION AND ATTRIBUTION
3.1 You may distribute or make the Licensed Materials and Derivative Models available to Third Parties solely within the Territory, subject to this Agreement and the following obligations:
(a) Provide recipients with a copy of this Agreement, including Exhibit A, and retain applicable copyright, license, and other rights notices contained in the Licensed Materials.
(b) Prominently and reasonably identify modified files, either in the relevant files or in accompanying change records.
(c) If the original release includes a NOTICE file, preserve a readable copy of notices relevant to the distributed portions.
(d) Do not remove, replace, or diminish this Agreement's application to the original Licensed Materials and the rights they contain, waive recipients' licensing or attribution obligations on Licensor's behalf, or grant rights beyond those you are authorized to grant.
3.2 For any commercial product or service using the Licensed Materials or Derivative Models, you must clearly and prominently display the following exact wording in at least one readily accessible location on the relevant user interface, official website, about page, or product documentation:
Powered by ERNIE
For APIs, backend services, or model deliveries without an end-user interface, prominent display in developer, API, or delivery documentation is sufficient. Internal business use may satisfy this requirement through the internal interface or relevant internal documentation. This provision does not require branding in every individual Output.
3.3 Section 3.2 also applies to Commercial Use covered by written authorization under Section 4.3. Non-Commercial Use does not require that branding, but remains subject to applicable copyright, license, and distribution notice obligations under Section 3.1.
3.4 Each recipient must independently assess its actual use and applicable revenue under Section 1.7 to determine the commercial conditions that apply. You may establish separate license terms for your own additions, but those terms must not exclude or diminish this Agreement's application to the original Licensed Materials and related rights.
4. COMMERCIAL CONDITIONS
4.1 Non-Commercial Use.
You may use the Licensed Materials and Derivative Models for Non-Commercial Use free of charge, without a commercial-use notice or separate commercial authorization, and without this Agreement's commercial revenue threshold applying. Section 3.1 and other general provisions of this Agreement remain applicable.
4.2 Commercial Use with Annual Revenue of Related Products or Services at or below US$50 million.
Subject to this Agreement, you may use the Licensed Materials and Derivative Models commercially without a model license charge, provided that you fulfill the attribution obligations under Section 3.2 and send a one-time use notice.
For the same Operator using the same Model version commercially, only one notice is required, before the first such Commercial Use. It must identify the Operator, Model name and version, related products or services and their purposes, and valid contact information. Once the notice is sent, qualifying Commercial Use may proceed under this Agreement without awaiting Licensor's reply, acknowledgment, or approval. That notice does not constitute the written commercial authorization required under Section 4.3. Subsequent additions of products or services using that version do not require another notice under this Section, but their related revenue remains aggregated under Section 1.7. Annual Revenue of Related Products or Services exactly equal to US$50 million falls within this Section. For the avoidance of doubt, entities deemed one single entity under Section 1.7 shall be regarded as the same Operator for purposes of this notice requirement, and one joint notice is sufficient.
Send the notice to Baidu_ERNIE@baidu.com. Other than the one-time notice expressly required here, this Agreement does not require separate commercial approval for each qualifying model call, training activity, or other use under this Section.
4.3 Commercial Use with Annual Revenue of Related Products or Services above US$50 million.
(a) If Annual Revenue of Related Products or Services already exceeds US$50 million when you intend to start Commercial Use, you must obtain Licensor's separate written commercial authorization before starting that use.
(b) If revenue grows during use and will exceed US$50 million, contact Licensor in advance and obtain separate written commercial authorization before the threshold is exceeded. From the time the threshold is exceeded, affected Commercial Use lacking written authorization must be suspended until that authorization takes effect. A use notice, application, pending reply, or ongoing negotiation does not confer above-threshold commercial rights.
(c) Send commercial authorization applications to Baidu_ERNIE@baidu.com. Written authorization must identify the authorized entities, Model versions, purposes, term, and other applicable conditions. Any fees and amounts are determined by separate written agreement.
(d) Authorized Commercial Use must continue to display "Powered by ERNIE" under Section 3.2. Use lawfully conducted while Section 4.2 applied does not automatically incur retroactive license charges merely because the threshold is subsequently exceeded.
4.4 This Section applies equally to the Model and Derivative Models. Revenue must be assessed continuously under Section 1.7, and you must retain records reasonably sufficient to determine whether the threshold is exceeded. Hosting, API services, fine-tuning, product integration, and model delivery are assessed under these same conditions.
4.5 Verification. Upon Licensor’s written request, and no more than once per calendar year per Operator (or more frequently if Licensor has reasonable grounds to suspect a material breach of this Agreement), an Operator whose Annual Revenue of Related Products or Services equals or exceeds US$50 million shall: (a) provide a written compliance statement certifying that its use of the Licensed Materials and Derivative Models complies with this Agreement, including its revenue classification under Section 1.7; and (b) provide such other reasonable information as Licensor may request to verify that classification. Any information provided under this Section 4.5 shall be treated as confidential, used solely for verification purposes, and destroyed upon the earlier of the end of verification or twelve (12) months thereafter. An Operator whose Commercial Use is below the US$50 million threshold may be asked for a brief written confirmation of the applicable revenue classification, which shall not constitute a waiver of any right of Licensor.
5. RULES OF USE
5.1 Your use and distribution of the Licensed Materials and Derivative Models must comply with applicable laws, including applicable trade-compliance laws, and with the Acceptable Use Policy in Exhibit A. You must neither breach these requirements nor encourage or permit others to do so. Respect third-party intellectual property, privacy and other lawful rights. You are responsible for your inputs, Outputs and actual use.
5.2 Agreements governing use or distribution of the Licensed Materials or Derivative Models must incorporate the restrictions in Sections 5.1 and 5.3 and Exhibit A as enforceable terms. Notify subsequent recipients or users that these restrictions apply.
5.3 The Licensed Materials, Derivative Models and their Outputs must not be used, reproduced, modified, distributed or displayed outside the Territory. Those activities outside the Territory fall beyond the rights granted here and are not authorized by this Agreement.
5.4 You must not use misleading attribution, descriptions, or other representations to cause others to believe that your products, services, or activities are provided, operated, certified, or endorsed by Licensor.
5.5 You may not use the Licensed Materials, any Derivative Model, or any of their Outputs or results to improve any other artificial intelligence model or machine-learning system other than the Model or its Derivative Models. For the avoidance of doubt, this Section 5.5 does not prohibit the creation or use of Derivative Models in accordance with this Agreement.
5.6 If you provide or make available to any Third Party a product, service, or hosted service that permits the generation of Outputs using the Model or any Derivative Model, you must, before making that product or service available and throughout its operation, implement, maintain, test, and periodically review reasonable and proportionate technical and organizational safeguards designed to prevent and mitigate access, uses, and Outputs that violate this Agreement or Exhibit A, including uses or Outputs that infringe, misappropriate, or otherwise violate any Third Party’s intellectual-property or other rights. You must not knowingly disable, materially weaken, or permit the circumvention of those safeguards. You must maintain a reasonably accessible mechanism for reporting suspected violations; upon receiving a good-faith report or otherwise obtaining actual knowledge of a violation, you must promptly investigate and take reasonable steps within your control to stop or mitigate the violation, including removing or disabling access to offending content or services and suspending or terminating repeat violators where appropriate. You are responsible for implementing and enforcing these requirements with respect to your products, services, systems, users, and downstream recipients.
6. INTELLECTUAL PROPERTY AND OUTPUTS
6.1 Licensor and other relevant rightsholders retain rights in the original Licensed Materials and their intellectual property. No ownership of those rights is transferred to you beyond the licenses expressly granted here.
6.2 Subject to rights in the original Licensed Materials and this Agreement, you retain rights you lawfully hold in your additions, modifications, Derivative Models, and other newly created work.
6.3 Licensor grants you limited permission to use the wording "Powered by ERNIE" only to the extent necessary to fulfill Section 3.2. This Agreement grants no other trademark, logo, or branding rights and implies no endorsement or warranty by Licensor.
6.4 Licensor does not claim ownership through this Agreement of input data or Outputs in which you lawfully hold rights. This does not guarantee that any input, Output, or new work qualifies for intellectual-property protection or excuse responsibility for third-party rights or actual use.
6.5 Materials separately identified as governed by third-party licenses remain subject to those licenses and notices. This Agreement does not replace them.
6.6 If you bring or assert any suit or other legal proceeding (including a cross-claim or counterclaim in any action) against Licensor or any other natural or legal person, alleging that the Licensed Materials, any Derivative Model, any Output, or any portion of the foregoing infringes any intellectual property right or other right owned by you or for which you can obtain a license, all licenses granted to you under this Agreement will terminate automatically as of the date such suit or proceeding is filed.
You shall defend, indemnify, and hold harmless Licensor and its affiliates against any Third-Party claim arising out of or related to (i) the use, reproduction, modification, or distribution of the Licensed Materials or Derivative Models by you or by any Third Party, or (ii) your additions, modifications, or combination of the Licensed Materials or Derivative Models, in each case to the extent such claim arises from your conduct or the conduct of any Third Party to whom you made the Licensed Materials or Derivative Models available. Section 8.4 (no retroactive invalidation of previously lawful use) shall continue to apply to any use lawfully made before the effective date of any termination under this Section 6.6.
7. DISCLAIMERS AND LIMITATIONS OF LIABILITY
7.1 Except as required by applicable law or separately agreed in writing, the Licensed Materials and Outputs are provided "AS IS," without express or implied warranties of accuracy, completeness, availability, merchantability, fitness for a particular purpose, or non-infringement. You must assess the suitability and risks of your intended use.
7.2 To the extent permitted by applicable law, Licensor and its affiliates are not liable for indirect, incidental, special, or consequential losses arising from this Agreement or the use or inability to use the Licensed Materials, Derivative Models, or Outputs, including lost profits, revenue, business opportunities, or data. Liabilities that applicable law does not allow to be excluded or limited remain unaffected.
7.3 This Agreement does not commit Licensor to provide hosted inference, computing resources, training, deployment, updates, maintenance, technical support, or future versions. Such services or support require separate agreement.
8. EFFECTIVENESS, TERM, AND TERMINATION
8.1 This Agreement takes effect for you upon your acceptance or initial use of the Licensed Materials and continues until terminated under this Section.
8.2 If you breach this Agreement, including the Acceptable Use Policy in Exhibit A, Licensor may terminate the affected license by written notice. This provision does not make unauthorized use lawful before a termination notice or provide a transitional period for Commercial Use lacking authorization under Section 4.3.
8.3 Following termination, cease affected use, copying, and distribution and delete or destroy affected copies of the Licensed Materials and Derivative Models. Copies that must be retained by law may be kept only for that statutory purpose and not used without authorization. You shall promptly notify each recipient or user to whom you made the Licensed Materials or Derivative Models available that your authorization under this Agreement has been terminated, and shall not make any further copies or distributions of the Licensed Materials or Derivative Models. Each recipient must independently assess its own compliance status and, where applicable, its own rights under this Agreement.
8.4 Termination does not retroactively invalidate previously lawful use or automatically terminate independent licenses held by compliant recipients. Provisions relating to intellectual property, limitation of liability, dispute resolution, and any other provisions that by their nature are intended to survive, shall survive the termination of this Agreement.
9. GOVERNING LAW, JURISDICTION, AND OTHER TERMS
9.1 The law governing this Agreement and related disputes is the law of the Hong Kong Special Administrative Region of the People's Republic of China, excluding its conflict-of-laws rules. The United Nations Convention on Contracts for the International Sale of Goods is excluded from this Agreement.
9.2 All disputes arising from or connected with this Agreement must be brought exclusively before a competent court in the Hong Kong Special Administrative Region of the People's Republic of China. Licensor and you each submit to that court's exclusive jurisdiction and agree to Hong Kong as the venue for those proceedings.
9.3 If a provision is unenforceable, the remaining provisions continue to the extent permitted by law.
9.4 A separately executed commercial authorization applies only to the entities, Model versions, purposes, and term it expressly covers. Provisions of this Agreement not expressly modified by that written authorization continue to apply.
9.5 The applicable license version is the license file associated with the Model version obtained. Later amendments must identify their effective scope and do not automatically rewrite previously lawfully obtained rights merely through a website change.
Use notices and commercial authorization: Baidu_ERNIE@baidu.com

EXHIBIT A: ACCEPTABLE USE POLICY
Last revised: November 6, 2026
Licensor may revise this policy periodically. Section 9.5 governs the effective scope of any update. Defined terms retain the meanings given in the Agreement.
To support safe and fair use, you agree not to use, or permit others to use, the Model or Derivative Models to:
1. Use the Model or Derivative Models beyond the Territory.
2. Act contrary to applicable national, regional, local or international laws or regulations.
3. Cause harm to yourself or other people.
4. Repurpose or circulate Outputs to cause harm to yourself or others.
5. Defeat, remove or evade safeguards put in place by Licensor.
6. Exploit or harm minors, or attempt either activity, by any means.
7. Create or spread demonstrably false material with the aim of harming people or influencing an election.
8. Fabricate online engagement or help others do so, including through fake reviews.
9. Deliberately defame, disparage or otherwise harass people.
10. Create or circulate malicious software, including ransomware, or other material intended to damage electronic systems.
11. Produce or disclose personally identifying information to cause harm.
12. Publish or circulate generated material in a public setting without clear, prominent identification of its machine-generated origin. This includes code, posts, articles and material published through automated accounts.
13. Impersonate a person without consent, authorization or a lawful entitlement.
14. Make high-stakes automated decisions affecting personal safety, rights or wellbeing, including in law enforcement, migration, healthcare, critical-infrastructure management, product safety components, essential services, credit, employment, housing, education, social scoring or insurance.
15. Use the Model in a way that violates or disrespects another country's or region's social ethics or moral standards.
16. Carry out, facilitate, threaten, incite, plan, promote or encourage violent extremism or terrorism.
17. Intentionally discriminate against or harm people or groups on the basis of protected characte
```

### Model card: License section (verbatim)

```text
ERNIE-5.5-Flash-Base is provided under the ERNIE 5.5 Flash Base Model License Agreement v1.0. See [LICENSE](https://huggingface.co/baidu/ERNIE-5.5-Flash-Base/blob/main/LICENSE) for details. Copyright © 2026 Baidu. All Rights Reserved.
```

