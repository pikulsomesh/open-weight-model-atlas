# License batch 55 (2026-12-23)

> For each model family below, classify into tiers A-E per 03_license_tiers.md (strict policy: debatable cases take the more conservative tier with a treatment_note). For each, output YAML: family, license_name, tier, conditions (list: mau_cap, attribution, naming_restriction, aup, maas_restriction, region_exclusion, output_use_restriction, copyleft_scope, non_commercial), the verbatim clause (<= 2 sentences) driving each condition, effective use-case verdicts (internal_tool, saas, on_device, finetune_redistribute, api_resale: allowed / conditional / prohibited / unclear), treatment_note, and confidence. Mark anything ambiguous E.

## Family `ceia-research/lumi`

- Representative repo: https://huggingface.co/ceia-research/lumi-4b (1,832 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `datalab-to/lift`

- Representative repo: https://huggingface.co/datalab-to/lift (1,821 downloads)
- Other repos: none
- HF license tags in family: openrail
- Current atlas tier (pre-audit): E
- Card license_link: LICENSE
- Gated: no

### `LICENSE` (verbatim)
Source: https://huggingface.co/datalab-to/lift/blob/main/LICENSE

```text
                   AI PUBS OPEN RAIL-M LICENSE (MODIFIED)

Version 0.1, March 2, 2023 (Modified)
http://licenses.ai/

PLEASE READ THESE TERMS CAREFULLY BEFORE USING THE MODEL OR A DERIVATIVE WORKS OF THE MODEL MADE AVAILABLE IN CONNECTION WITH THESE TERMS.  BY DOWNLOADING, REPRODUCING, DISTRIBUTING OR USING THE MODEL OR A DERIVATIVE WORK OF THE MODEL IN ANY MANNER, YOU (“YOU”) AGREE TO BE BOUND BY THESE TERMS (THE “AGREEMENT”) TO THE EXCLUSION OF ALL OTHER TERMS. YOU REPRESENT AND WARRANT THAT YOU HAVE THE AUTHORITY TO ENTER INTO THIS AGREEMENT; IF YOU ARE ENTERING INTO THIS AGREEMENT ON BEHALF OF AN ORGANIZATION OR ENTITY, REFERENCES TO AND “YOU” IN THIS AGREEMENT, REFER TO THAT ORGANIZATION OR ENTITY. IF YOU DO NOT AGREE TO ALL OF THE FOLLOWING, YOU MAY NOT DOWNLOAD, REPRODUCE, DISTRIBUTE OR USE THE MODEL OR A DERIVATIVE WORK OF THE MODEL IN ANY MANNER.
 Section  I:  PREAMBLE
This OpenRAIL-M License, as modified, is generally applicable to any machine-learning Model.
The “Open” nomenclature indicates that the licensed Model is be freely accessible to downstream and other users.  The “RAIL” nomenclature indicates that there are use restrictions prohibiting the use of the Model. These restrictions are intended to avoid potential misuse. This License specifies that the  use restrictions in the original License must apply to such derivatives.
NOW THEREFORE, You and Licensor agree as follows:
1. Definitions
(a) “Complementary Material” means the applicable source code and scripts used to define, run, load, benchmark or evaluate the Model, and used to prepare data for training or evaluation, if any. This includes any accompanying documentation, tutorials, examples, and any related information, if any. Complementary Material is not licensed under this License.
(b) "Contribution" means any work, including the original version of the Model and any modifications or additions to that Model or Derivatives of the Model thereof, that is intentionally submitted to Licensor for inclusion in the Model by the rights owner or by an individual or legal entity authorized to submit on behalf of the rights owner. For the purposes of this definition, “submitted” means any form of electronic, verbal, or written communication sent to the Licensor or its representatives, including but not limited to communication on electronic mailing lists, source code control systems, and issue tracking systems that are managed by, or on behalf of, the Licensor for the purpose of discussing and improving the Model, but excluding communication that is conspicuously marked or otherwise designated in writing by the rights owner as "Not a Contribution."
(c) "Contributor"  means Licensor and any individual or legal entity on behalf of whom a Contribution has been received by Licensor and subsequently incorporated within the Model.
(d) “Data” means a collection of information and/or content extracted from the dataset used with the Model, including to train, pretrain, or otherwise evaluate the Model. The Data is not licensed under this License.
(e) “Derivatives of the Model” means all modifications to the Model, works based on the Model, or any other model which is created or initialized by transfer of patterns of the weights, parameters, activations or output of the Model, to the other model, in order to cause the other model to perform similarly to the Model, including - but not limited to - distillation methods entailing the use of intermediate data representations or methods based on the generation of synthetic data by the Model for training the other model.
(f) “Distribution” means any transmission, reproduction, publication, distribution, or other sharing of the Model or Derivatives of the Model to a third party, including providing the Model as a hosted service made available by electronic or other remote means, including but not limited to API-based or web access.
(g) “Harm” includes but is not limited to physical, mental, psychological, financial and reputational damage, pain, or loss
(h) "License" means the terms and conditions for use, reproduction, and Distribution as defined in this document.
(i) “Licensor” means the rights owner or entity authorized by the rights owner that is granting the License, including the persons or entities that may have rights in the Model and/or distributing the Model.
(j) “Model” means any accompanying machine-learning based assemblies (including checkpoints), consisting of learnt weights, parameters (including optimizer states), corresponding to the model architecture as embodied in the Complementary Material, that have been trained or tuned, in whole or in part on the Data, using the Complementary Material.
(k) “Output” means the results of operating a Model as embodied in informational content resulting therefrom.
(l) “Third Parties” means individuals or legal entities that are not under common control with Licensor or You.
(m) "You" (or "Your")  means an individual or legal entity exercising permissions granted by this License and/or making use of the Model for whichever purpose and in any field of use, including usage of the Model in an end-use application, including but not limited to a chatbot, translator, or image generator.
                                              Section II:   INTELLECTUAL PROPERTY RIGHTS
Both copyright and patent grants may apply to the Model and Derivatives of the Model. The Model and Derivatives of the Model are subject to additional terms as described in Section III, which shall govern the use of the Model and Derivatives of the Model even in the event Section II is held unenforceable.
2. Grant of Copyright License. Subject to the terms and conditions of this License, each Contributor hereby grants to You a perpetual, worldwide, non-exclusive, no-charge, royalty-free, irrevocable copyright license to reproduce, prepare, publicly display, publicly perform, sublicense, and distribute the Model and Derivatives of the Model.
3. Grant of Patent License. Subject to the terms and conditions of this License and where and as applicable, each Contributor hereby grants to You a perpetual, worldwide, non-exclusive, no-charge, royalty-free, irrevocable (except as stated in this paragraph) patent license to make, have made, use, offer to sell, sell, import, and otherwise transfer the Model and/or Derivatives of the Model where such license applies only to those patent claims licensable by such Contributor that are necessarily infringed by their Contribution(s) alone or by combination of their Contribution(s) with the Model or Derivatives of the Model to which such Contribution(s) was submitted. If You institute patent litigation against any entity (including a cross-claim or counterclaim in a lawsuit) alleging that the Model or Derivative of the Model and/or a Contribution incorporated within the Model or Derivative of the Model constitutes direct or contributory patent infringement, then any patent licenses granted to You under this License for the Model and/or Derivative of the Model shall terminate as of the date such litigation is asserted or filed.
Section III: CONDITIONS OF USAGE, DISTRIBUTION AND REDISTRIBUTION
4. Distribution and Redistribution. You may host the Model or Derivatives of the Model for remote access by Third Parties, including but not limited to  software-as-a-service, reproduce,  or Distribute copies of the Model or Derivatives of the Model thereof in any medium, with or without modifications, provided that You meet the conditions in this Section III:
(a) Use-based restrictions in paragraph 5 MUST be included as an enforceable provision by You in any type of legal agreement (for example, a license) governing the use and/or distribution of the Model or Derivatives of the Model, and You shall give notice to subsequent users You Distribute to, that the Model and Derivatives of the Model are subject to paragraph 5;
(b) You must give any Third Party recipients of the Model or Derivatives of the Model a copy of this License;
(c) You must cause any modified files to carry prominent notices stating that You changed the files; and
(d) You must retain all copyright, patent, trademark, and attribution notices excluding those notices that do not pertain to any part of the Model or  Derivatives of the Model.
You may add Your own copyright statement to Your modifications and may provide additional or different license terms and conditions, consistent with paragraph 4.a., for use, reproduction, or Distribution of Your modifications, or for any such Derivatives of the Model as a whole, provided Your use, reproduction, and Distribution of the Model otherwise complies with the conditions stated in this License.
5. Use-based restrictions. The restrictions set forth in Attachment A are considered Use-based restrictions. Accordingly, You cannot use the Model or the Derivatives of the Model in violation of such restrictions. You may use the Model subject to this License, including only for lawful purposes and in accordance with the License. Use may include creating any content with, fine-tuning, updating, running, training, evaluating and/or re-parametrizing the Model. You shall require all of Your users who use the Model or a Derivative of the Model to comply with the terms of this paragraph 5.
6.  The Output You Generate. Except as set forth herein, Licensor claims no rights in the Output You generate using the Model. You are solely responsible for the Output you generate and its subsequent uses. No use of the Output can contravene any provision as stated in the License.
7.  Attribution.  In connection with any Output, or use of Distribution of any Model or Derivatives of the Model, You agree to give appropriate credit and attribution to Licensor, provide a link to the original Model or Derivatives of the Model, provide a copy of this License, and identify any changes You have made to the Model or Derivatives of the Model (collectively, the “Attribution”).  The Attribution must not suggest endorsement by any Licensor.
8.  Share-a-Like.  As a condition to the license and authorizations herein, You agree to apply this License (to the exclusion of all others) to any and all copies of the Model, Derivatives of the Model, any changes or improvements to the Model or Derivatives of the Model, and to the Output and any derivatives, changes or improvements to or of the Output.
Section IV: OTHER PROVISIONS
9. Updates and Runtime Restrictions. To the maximum extent permitted by law, Licensor reserves the right to restrict (remotely or otherwise) usage of the Model in violation of this License, update the Model through electronic means, or cause modification to the Output resulting from updates to the Model based.
10. Trademarks and related. Nothing in this License permits You to make use of Licensors’ trademarks, trade names, logos or to otherwise suggest endorsement or misrepresent the relationship between the parties; and any rights not expressly granted herein are reserved by the Licensors.
11. Disclaimer of Warranty. Unless required by applicable law or agreed to in writing, Licensor provides the Model (and each Contributor provides its Contributions) on an "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied, including, without limitation, any warranties or conditions of TITLE, NON-INFRINGEMENT, MERCHANTABILITY, or FITNESS FOR A PARTICULAR PURPOSE. You are solely responsible for determining the appropriateness of using or redistributing the Model and Derivatives of the Model, and assume any risks associated with Your exercise of permissions under this License.
12. Limitation of Liability. In no event and under no legal theory, whether in tort (including negligence), contract, or otherwise, unless required by applicable law (such as deliberate and grossly negligent acts) or agreed to in writing, shall any Contributor be liable to You for damages, including any direct, indirect, special, incidental, or consequential damages of any character arising as a result of this License or out of the use or inability to use the Model (including but not limited to damages for loss of goodwill, work stoppage, computer failure or malfunction, or any and all other commercial damages or losses), even if such Contributor has been advised of the possibility of such damages.
13. Accepting Warranty or Additional Liability. While Distributing the Model or Derivatives of the Model, You may choose to charge a fee in exchange for support, warranty, indemnity, or other obligations and/or rights consistent with this License. However, in accepting such obligations, You may act only on Your own behalf and on Your sole responsibility, not on behalf of any other Contributor or Licensor, and only if You agree to indemnify, defend, and hold each Contributor and the Licensor harmless for any liability incurred by, or claims asserted against, such Contributor or Licensor by reason of your accepting any such warranty or additional liability.
14. If any provision of this License is held to be invalid, illegal or unenforceable, the remaining provisions shall be unaffected thereby and remain valid as if such provision had not been set forth herein.
END OF TERMS AND CONDITIONS

Attachment A
USE RESTRICTIONS
As conditions to the Licenses set forth in this Agreement, You agree not to use, reproduce, modify, create or Distribute the Model, Derivatives of the Model, or Output (collectively, “Use”)  in any of the following ways:
1. Legal:
(a) In any way that violates any applicable national, federal, state, local or international law or regulation; or
(b) to directly or indirectly infringe or misappropriate any third party intellectual property rights (including those of Licensor or any Contributor)
2. Commercial:
(a) for any purpose if You (your employer, or the entity you are affiliated with) generated more than five million US Dollars ($5,000,000) in gross revenue in the prior year, except where Your Use is limited to personal use or research purposes;
(b) for any purpose if You (your employer, or the entity you are affiliated with) has raised more than five million US dollars ($5,000,000) in total equity or debt funding from any source, except where Your Use is limited to personal use or research purposes; or
(c)  for any purpose if You (your employer, or the entity you are affiliated with) provides or otherwise makes available any product or service that competes with any product or service offered by or made available by Licensor or any of its affiliates.
Commercial and broader use licenses may be available from Licensor at the following URL: https://www.datalab.to/
```

## Family `techwolf/context-skill-extraction`

- Representative repo: https://huggingface.co/TechWolf/ConTeXT-Skill-Extraction-base (1,807 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `lysandre/tiny-vit-random`

- Representative repo: https://huggingface.co/lysandre/tiny-vit-random (1,772 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `tencent/songprep`

- Representative repo: https://huggingface.co/tencent/SongPrep-7B (1,745 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

### `LICENSE` (verbatim, truncated)
Source: https://huggingface.co/tencent/SongPrep-7B/blob/main/LICENSE

```text
Tencent is pleased to support the open source community by making SongPrep available.

Copyright (C) 2025 Tencent.  All rights reserved. The below components in this distribution may have been modified by Tencent ("Tencent Modifications"). All Tencent Modifications are Copyright (C) Tencent.

SongPrep is licensed under the License Terms of SongPrep except for the third-party components listed below, which is licensed under different terms. SongPrep does not impose any additional limitations beyond what is outlined in the respective licenses of these third-party components. Users must comply with all terms and conditions of original licenses of these third-party components and must ensure that the usage of the third party components adheres to all relevant laws and regulations. 

In case you believe there have been errors in the attribution below, you may submit the concerns to us for review and correction. 

For avoidance of doubts, SongPrep refers to the inference-enabling code, parameters and weights made publicly available by Tencent in accordance with the License Terms of SongPrep.

License Terms of SongPrep:
--------------------------------------------------------------------
Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the "Software"), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:

- You agree to use the SongPrep only for academic purposes, and refrain from using it for any commercial or production purposes under any circumstances.

- The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.


--------------------------------------------------------------------
The SongPrep parameters and weights were fine-tuned based on the following models licensed under Apache-2.0:

1.Qwen2-7B
Copyright 2024 Alibaba Cloud.

Terms of the Apache-2.0:
--------------------------------------------------------------------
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
   Copyright 2024 Alibaba Cloud
   Licensed under the Apache License, Version 2.0 (the "License");
   you may not use this file except in compliance with the License.
   You may obtain a copy of the License at
       http://www.apache.org/licenses/LICENSE-2.0
   Unless required by applicable law or agreed to in writing, software
   distributed under the License is distributed on an "AS IS" BASIS,
   WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
   See the License for the specific language governing permissions and
   limitations under the License.

--------------------------------------------------------------------
The SongPrep is built on and with the aid of the following open source projects. Credits are given to these projects.

Open Source Software Licensed under the Apache-2.0:
--------------------------------------------------------------------
1. huggingface-hub
Copyright 2023 The HuggingFace Team. All rights reserved.

2. transformers
Copyright 2018- The Hugging Face team. All rights reserved.

Terms of the Apache-2.0:
--------------------------------------------------------------------
Apache License
Version 2.0, January 2004
http://www.apache.org/licenses/

TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

1. Definitions.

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

2. Grant of Copyright License. Subject to the terms and conditions of this License, each Contributor hereby grants to You a perpetual, worldwide, non-exclusive, no-charge, royalty-free, irrevocable copyright license to reproduce, prepare Derivative Works of, publicly display, publicly perform, sublicense, and distribute the Work and such Derivative Works in Source or Object form.

3. Grant of Patent License. Subject to the terms and conditions of this License, each Contributor hereby grants to You a perpetual, worldwide, non-exclusive, no-charge, royalty-free, irrevocable (except as stated in this section) patent license to make, have made, use, offer to sell, sell, import, and otherwise transfer the Work, where such license applies only to those patent claims licensable by such Contributor that are necessarily infringed by their Contribution(s) alone or by combination of their Contribution(s) with the Work to which such Contribution(s) was submitted. If You institute patent litigation against any entity (including a cross-claim or counterclaim in a lawsuit) alleging that the Work or a Contribution incorporated within the Work constitutes direct or contributory patent infringement, then any patent licenses granted to You under this License for that Work shall terminate as of the date such litigation is filed.

4. Redistribution. You may reproduce and distribute copies of the Work or Derivative Works thereof in any medium, with or without modifications, and in Source or Object form, provided that You meet the following conditions:

You must give any other recipients of the Work or Derivative Works a copy of this License; and
You must cause any modified files to carry prominent notices stating that You changed the files; and
You must retain, in the Source form of any Derivative Works that You distribute, all copyright, patent, trademark, and attribution notices from the Source form of the Work, excluding those notices that do not pertain to any part of the Derivative Works; and
If the Work includes a "NOTICE" text file as part of its distribution, then any Derivative Works that You distribute must include a readable copy of the attribution notices contained within such NOTICE file, excluding those notices that do not pertain to any part of the Derivative Works, in at least one of the following places: within a NOTICE text file distributed as part of the Derivative Works; within the Source form or documentation, if provided along with the Derivative Works; or, within a display generated by the Derivative Works, if and wherever such third-party notices normally appear. The contents of the NOTICE file are for informational purposes only and do not modify the License. You may add Your own attribution notices within Derivative Works that You distribute, alongside or as an addendum to the NOTICE text from the Work, provided that such additional attribution notices cannot be construed as modifying the License.
You may add Your own copyright statement to Your modifications and may provide additional or different license terms and conditions for use, reproduction, or distribution of Your modifications, or for any such Derivative Works as a whole, provided Your use, reproduction, and distribution of the Work otherwise complies with the conditions stated in this License.

5. Submission of Contributions. Unless You explicitly state otherwise, any Contribution intentionally submitted for inclusion in the Work by You to the Licensor shall be under the terms and conditions of this License, without any additional terms or conditions. Notwithstanding the above, nothing herein shall supersede or modify the terms of any separate license agreement you may have executed with Licensor regarding such Contributions.

6. Trademarks. This License does not grant permission to use the trade names, trademarks, service marks, or product names of the Licensor, except as required for reasonable and customary use in describing the origin of the Work and reproducing the content of the NOTICE file.

7. Disclaimer of Warranty. Unless required by applicable law or agreed to in writing, Licensor provides the Work (and each Contributor provides its Contributions) on an "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied, including, without limitation, any warranties or conditions of TITLE, NON-INFRINGEMENT, MERCHANTABILITY, or FITNESS FOR A PARTICULAR PURPOSE. You are solely responsible for determining the appropriateness of using or redistributing the Work and assume any risks associated with Your exercise of permissions under this License.

8. Limitation of Liability. In no event and under no legal theory, whether in tort (including negligence), contract, or otherwise, unless required by applicable law (such as deliberate and grossly negligent acts) or agreed to in writing, shall any Contributor be liable to You for damages, including any direct, indirect, special, incidental, or consequential damages of any character arising as a result of this License or out of the use or inability to use the Work (including but not limited to damages for loss of goodwill, work stoppage, computer failure or malfunction, or any and all other commercial damages or losses), even if such Contributor has been advised of the possibility of such damages.

9. Accepting Warranty or Additional Liability. While redistributing the Work or Derivative Works thereof, You may choose to offer, and charge a fee for, acceptance of support, warranty, indemnity, or other liability obligations and/or rights consistent with this License. However, in accepting such obligations, You may act only on Your own behalf and on Your sole responsibility, not on behalf of any other Contributor, and only if You agree to indemnify, defend, and hold each Contributor harmless for any liability incurred by, or claims asserted against, such Contributor by reason of your accepting any such warranty or additional liability.

END OF TERMS AND CONDITIONS





Open Source Software Licensed under the BSD-2-Clause:
--------------------------------------------------------------------
1. torchaudio
Copyright (c) 2017 Facebook Inc. (Soumith Chintala),
All rights reserved.
Terms of the BSD-2-Clause:
--------------------------------------------------------------------

Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met:

1. Redistributions of source code must retain the above copyright notice, this list of conditions and the following disclaimer.
2. Redistributions in binary form must reproduce the above copyright notice, this list of conditions and the following disclaimer in the documentation and/or other materials provided with the distribution.
THIS SOFTWARE IS PROVIDED BY THE COPYRIGHT HOLDERS AND CONTRIBUTORS "AS IS" AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR
```

### Model card: License section (verbatim)

```text
The code and weights in this repository is released in the [LICENSE](LICENSE)  file.
```

## Family `inclusionai/vilasr`

- Representative repo: https://huggingface.co/inclusionAI/ViLaSR (1,743 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `kazars24/trocr`

- Representative repo: https://huggingface.co/kazars24/trocr-base-handwritten-ru (1,731 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `inflatebot/mn`

- Representative repo: https://huggingface.co/inflatebot/MN-12B-Mag-Mell-R1 (1,708 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `iapp/openthai2.1-asr-offline-20261212`

- Representative repo: https://huggingface.co/iapp/OpenThai2.1-ASR-Offline-20261212 (1,704 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: LICENSE
- Gated: no

### `LICENSE` (verbatim)
Source: https://huggingface.co/iapp/OpenThai2.1-ASR-Offline-20261212/blob/main/LICENSE

```text
# OpenThai Community License

Version 1.1 — 10 December 2026

Licensor: iApp Technology Co., Ltd., 80/359 Moo 3, Soi Klong Luang 26, Phahonyothin Road, Klong Nueng, Klong Luang, Pathum Thani 12120, Thailand ("iApp").

## In short (this summary is not part of the License)

- Anyone may use, copy, change and share the Model for research, teaching, personal use and testing, at no charge. Non-commercial evaluation and testing are also permitted. Large Enterprises may evaluate and test the Model on a non-commercial basis for up to ninety (90) days from their first use.
- Individuals and organisations whose combined Annual Revenue, including the Annual Revenue of their Affiliates, is **USD 10 million a year or less** may also use it commercially, at no charge.
- A Large Enterprise whose Annual Revenue, including the Annual Revenue of its Affiliates, exceeds **USD 10 million a year** must obtain an Enterprise License from iApp before using the Model commercially. The ninety (90)-day period under Section 4.4 applies only if Your Annual Revenue rises above this threshold while You are already using the Model commercially.
- Keep the notices, say what you changed, and pass the Model on under this same License, subject to any applicable third-party licences.
- No warranty.

## 1. Definitions

"License" means this document.

"Model" means the model weights and parameters, configuration, tokenizer, code and documentation that iApp makes available under this License, in any format.

"Derivative" means any model or other work that is based on the Model, including a fine-tuned, quantised, converted, pruned, merged or distilled version of it. A model trained mainly on Outputs in order to reproduce the Model's abilities is a Derivative.

"Output" means text, timestamps and any other data produced by running the Model or a Derivative on an input. An Output is not a Derivative.

"You" means the person or legal entity exercising rights under this License. If You act for an employer or another entity, "You" also means that entity, and You represent and warrant that You are duly authorised to act on behalf of and bind that entity to this License.

"Affiliate" means any entity that controls You, is controlled by You, or is under common control with You, where "control" means owning more than fifty percent of the voting interests or otherwise directing the entity's management.

"Annual Revenue" means the gross revenue from all sources of You and all Your Affiliates together during the twelve months before the day in question, converted to United States dollars at an exchange rate published by the Bank of Thailand on the last business day of those twelve months, calculated on a consolidated basis and excluding transactions between You and Your Affiliates. For the avoidance of doubt, Annual Revenue shall be calculated before deduction of expenses and costs. For a government body, a public institution, a non-profit organisation or any other organisation that is funded mainly by a budget rather than by revenue, Annual Revenue means its total budget or its total expenditure for those twelve months, whichever is larger.

"Large Enterprise" means a person or entity whose Annual Revenue is more than ten million United States dollars (USD 10,000,000).

"Commercial Use" means any use of the Model or a Derivative in or for a business, trade or other activity carried on for revenue or commercial advantage. It includes use inside any organisation's own operations, including those of a government body, a public institution or a non-profit organisation, and use in a product or service offered to others, whether or not a fee is charged for it. A use that is Non-Commercial Use is not Commercial Use.

"Non-Commercial Use" means use for research, teaching, personal purposes, or evaluation and testing that does not serve production work or support any business or commercial activity. Evaluation and testing by a Large Enterprise is Non-Commercial Use for at most ninety (90) days from its first use of the Model. For the purposes of this definition, the ninety (90)-day period shall commence on the first use of the Model by You or any of Your Affiliates and shall not restart by reason of any subsequent use by another Affiliate or any update, modification, replacement or Derivative of the same Model. Upon expiry of such period, any continued evaluation or testing by a Large Enterprise shall constitute Commercial Use for the purposes of this License.

"Enterprise License" means a separate written agreement with iApp that permits use beyond this License.

## 2. Copyright licence

Subject to this License, iApp grants You a perpetual, worldwide, non-exclusive, no-charge, royalty-free licence to use, reproduce, modify, prepare Derivatives of, publicly display, publicly perform and distribute the Model and Derivatives, but only to the extent that iApp owns or is authorised to license the relevant rights in the Model. iApp may end this licence only as Section 10 provides.

Except for the rights expressly granted under this License, iApp reserves all rights in and to the Model to the extent owned or controlled by iApp. No rights are granted by implication, estoppel or otherwise.

## 3. Patent licence

Subject to this License, iApp grants You a perpetual, worldwide, non-exclusive, no-charge, royalty-free patent licence to make, use, offer to sell, sell, import and otherwise transfer the Model, limited to patent claims that iApp can license and that the Model necessarily infringes. If You start patent litigation against anyone alleging that the Model infringes a patent, the patent licences granted to You for the Model end on the day the litigation is filed. For the avoidance of doubt, the termination of the patent licences under this paragraph shall not apply to any cross-claim or counterclaim brought solely in defence of a patent infringement claim first brought against You.

## 4. Commercial use and the revenue threshold

4.1 Non-Commercial Use is permitted to everyone.

4.2 Commercial Use is permitted, at no charge, to any person or entity that is not a Large Enterprise.

4.3 Subject to Section 4.4, a Large Enterprise must enter into and maintain a valid Enterprise License with iApp before any Commercial Use of the Model or a Derivative.

4.4 If Your Annual Revenue rises above the threshold while You use the Model or a Derivative commercially, You may continue such Commercial Use for a period not exceeding ninety (90) days from the date on which Your Annual Revenue first exceeds the threshold. If You have not entered into an Enterprise License by the expiry of such period, You must immediately cease all Commercial Use of the Model and any Derivative.

4.5 Running the Model or a Derivative for one Large Enterprise, inside its systems or in a deployment dedicated to it, is Commercial Use by that Large Enterprise, whoever operates it. Offering Your own product or service to many customers is Your use, even when some customers are Large Enterprises.

4.6 This License places no restriction on Outputs that were produced in compliance with it. iApp claims no rights in Outputs as between iApp and You. For the avoidance of doubt, nothing in this Section shall be construed as granting You any rights in third-party materials, personal data or other materials incorporated into or reflected in any Output, or as relieving You of any obligation to comply with applicable laws.

4.7 Enterprise License enquiries: sale@iapp.co.th.

4.8 You shall maintain records reasonably sufficient to verify Your Annual Revenue and, upon iApp's reasonable written request, provide a written certification and supporting documentation reasonably necessary to verify whether You meet the requirements for Commercial Use under this License.

Any information provided under this Section shall be treated as confidential by iApp and used solely for the purpose of verifying Your eligibility under this License, except where disclosure is required by applicable law.

## 5. Redistribution

You may distribute the Model or Derivatives, changed or unchanged, in any format, if You meet all of these conditions:

(a) You give every recipient a copy of this License and any applicable third-party licences and notices accompanying the Model or Derivative.

(b) Every recipient receives the Model or Derivative under this License, subject to the applicable third-party licences as set out in Section 6. You may add terms for Your own additions, but they may not remove, weaken or contradict any part of this License, in particular Section 4. Nothing in this Section shall restrict any rights granted to recipients under the applicable third-party licences in respect of the relevant third-party materials.

(c) You keep all copyright, patent, trademark, attribution and third-party notices that came with the Model, including the contents of any NOTICE file.

(d) A Derivative carries a clear statement that You changed the Model, and its documentation says: "Based on [name of the Model] made available by iApp Technology Co., Ltd. under the OpenThai Community License 1.1. Modified by [name of the party making the modifications]."

A person who only uses a service that You host does not receive the Model or any Derivative solely by reason of using such service, provided that no copy of the Model or Derivative is made available to such person.

## 6. Third-party materials

The Model may contain or be built on materials from others, such as a base model. Those materials are identified in the NOTICE file together with their own applicable licences. Those licences continue to govern the relevant third-party materials and any modifications or derivative works thereof, to the extent required by the applicable third-party licences, and nothing here limits rights they give You.

## 7. Names and marks

This License gives no right to use the names "OpenThai", "Chinda" or "iApp", or any logo of iApp, except to state the origin of the Model as Section 5(d) requires. You may not suggest that iApp endorses Your Derivative, product or service.

## 8. Lawful use

You are responsible for Your use of the Model and of Outputs, including compliance with the laws that apply to recording, transcribing and processing speech and personal data. You shall ensure that You have all rights, permissions and lawful bases required to submit any input to the Model and to use or distribute any Output. Nothing in this License shall exclude or transfer any obligation imposed on iApp or You under applicable law. Where iApp processes Personal Data on Your behalf in connection with a separate service, the parties shall enter into a separate data processing agreement where required by applicable law.

## 9. No warranty; limitation of liability

Unless the law requires otherwise or iApp has agreed in writing, the Model is provided "AS IS", WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, express or implied, including warranties of title, non-infringement, merchantability, accuracy and fitness for a particular purpose. You alone decide whether the Model is suitable for Your use and You bear the risks of using it.

To the fullest extent the law allows, iApp and its contributors are not liable to You for any direct, indirect, special, incidental or consequential damages arising from this License or from the use of, or inability to use, the Model or Outputs, even if told that such damages were possible. Nothing in this Section shall exclude or limit any liability to the extent that such exclusion or limitation is prohibited by applicable law, including liability arising from fraud or gross negligence under Section 373 of the Thai Civil and Commercial Code.

## 10. Termination

10.1 If You breach this License and do not cure the breach within thirty (30) days after iApp notifies You, Your rights under it end. Notwithstanding the foregoing, iApp may immediately suspend Your rights to use or distribute the Model or any Derivative by written notice where reasonably necessary to prevent continued unauthorised Commercial Use or distribution, or where the breach is incapable of remedy.

10.2 When Your rights end, You must stop using and distributing the Model and Derivatives and promptly delete or destroy all copies of the Model and Derivatives in Your possession or control, including copies stored in Your systems or backups, to the extent reasonably practicable, except to the extent that retention is required by applicable law. Recipients who received them from You in accordance with this License keep their rights as long as they comply with this License.

10.3 Sections 1, 4.6, 6, 7, 8, 9, 10 and 11 survive termination.

## 11. General

11.1 iApp may publish new versions of this License. You may keep using the Model under the version it was released under.

11.2 This License is governed by the laws of Thailand, and the courts of Thailand have jurisdiction over disputes arising from it.

11.3 If any part of this License cannot be enforced, the rest remains in force. A failure by iApp to enforce a right is not a waiver of it.

11.4 Nothing in this License stops You and iApp from making a separate agreement. In the event of any conflict between this License and such separate agreement, the terms of the separate agreement shall prevail solely to the extent of such conflict and in respect of the Model or use expressly covered by that separate agreement.

```

### `NOTICE` (verbatim)
Source: https://huggingface.co/iapp/OpenThai2.1-ASR-Offline-20261212/blob/main/NOTICE

```text
OpenThai2.1 ASR Offline
Copyright 2026 iApp Technology Co., Ltd.

Released under the OpenThai Community License, version 1.1 (see LICENSE).
Enterprise License enquiries: sale@iapp.co.th

This model was developed from openai/whisper-large-v3-turbo (https://huggingface.co/openai/whisper-large-v3-turbo),
through a public Thai fine-tune of it released under the MIT License, which names no copyright holder. The MIT terms
below continue to apply to the parts of these weights that come from those models, and nothing in the OpenThai
Community License limits the rights the MIT License gives.

--------------------------------------------------------------------------------
openai/whisper-large-v3-turbo

MIT License

Copyright (c) 2022 OpenAI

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

--------------------------------------------------------------------------------
The public Thai fine-tune of whisper-large-v3-turbo used as the starting point

Released under the MIT License, whose terms are the same as above.

--------------------------------------------------------------------------------
Other software

Hugging Face Transformers (https://github.com/huggingface/transformers), Apache License 2.0: used to train and run
the model; not redistributed here.

--------------------------------------------------------------------------------
Public datasets used in training

LOTUSDIS, NECTEC (https://github.com/CAI-NECTEC/LOTUSDIS): CC BY-SA 4.0
GigaSpeech 2, SpeechColab (https://github.com/SpeechColab/GigaSpeech2): as published by SpeechColab
Thai Dialect Corpus and Porjai, Chulalongkorn University SLSCU and CMKL (https://github.com/SLSCU/thai-dialect-corpus): CC BY-SA 4.0
THAI-SER, VISTEC and depa (https://github.com/vistec-AI/dataset-releases): CC BY-SA 4.0
Thai Elderly Speech, Data Wow and VISAI (https://github.com/VISAI-DATAWOW/Thai-Elderly-Speech-dataset): CC BY-SA 4.0
Gowajee, Chulalongkorn University (https://github.com/ekapolc/gowajee_corpus): MIT
Common Voice (Thai), Mozilla (https://commonvoice.mozilla.org): CC0
Typhoon Isan dataset, Typhoon (https://huggingface.co/datasets/typhoon-ai/thai-dialect-isan-dataset): CC BY 4.0
FLEURS, Google (https://huggingface.co/datasets/google/fleurs): CC BY 4.0
YODAS, ESPnet (https://huggingface.co/datasets/espnet/yodas): CC BY 3.0
LibriSpeech, OpenSLR 12 (https://www.openslr.org/12): CC BY 4.0

No training audio and no training transcripts are redistributed here.

```

## Family `kblueleaf/tipov2`

- Representative repo: https://huggingface.co/KBlueLeaf/TIPOv2-1B-A200M (1,693 downloads)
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

