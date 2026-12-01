# License batch 50 (2026-12-01)

> For each model family below, classify into tiers A-E per 03_license_tiers.md (strict policy: debatable cases take the more conservative tier with a treatment_note). For each, output YAML: family, license_name, tier, conditions (list: mau_cap, attribution, naming_restriction, aup, maas_restriction, region_exclusion, output_use_restriction, copyleft_scope, non_commercial), the verbatim clause (<= 2 sentences) driving each condition, effective use-case verdicts (internal_tool, saas, on_device, finetune_redistribute, api_resale: allowed / conditional / prohibited / unclear), treatment_note, and confidence. Mark anything ambiguous E.

## Family `tencent/wemm-embedding`

- Representative repo: https://huggingface.co/tencent/WeMM-Embedding-2B (9,131 downloads)
- Other repos: tencent/WeMM-Embedding-9B, tencent/WeMM-Embedding-4B
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: https://huggingface.co/tencent/WeMM-Embedding-2B/blob/main/LICENSE
- Gated: no

### `LICENSE` (verbatim)
Source: https://huggingface.co/tencent/WeMM-Embedding-2B/blob/main/LICENSE

```text
Tencent is pleased to support the open source community by making WeMM-Embedding-2B available.

Copyright (C) 2026 Tencent.  All rights reserved. 

The open-source software and/or models included in this distribution may have been modified by Tencent (“Tencent Modifications”). All Tencent Modifications are Copyright (C) Tencent.

WeMM-Embedding-2B is licensed under Apache-2.0, except for the third-party components listed below, which remain licensed under their respective original terms. WeMM-Embedding-2B does not impose any additional restrictions beyond those specified in the original licenses of these third-party components. Users are required to comply with all applicable terms and conditions of the original licenses and to ensure that the use of these third-party components conforms to all relevant laws and regulations.

For the avoidance of doubt, WeMM-Embedding-2B refers to code, parameters, and weights made publicly available by Tencent in accordance with Apache-2.0. 

Terms of Apache-2.0:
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


Dependencies and Licenses:

This open-source project, WeMM-Embedding-2B, builds upon the following open-source models and/or software components, each of which remains licensed under its original license. Certain models or software may include modifications made by Tencent (“Tencent Modifications”), which are Copyright (C) Tencent.

In case you believe there have been errors in the attribution below, you may submit the concerns to us for review and correction.


Open Source Model Licensed under the  Apache-2.0:
--------------------------------------------------------------------
1. Qwen3.5-2B
Copyright 2026 Alibaba Cloud
Please note this model has been modified by Tencent in this distribution.

 

Terms of the  Apache-2.0：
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

### Model card: License section (verbatim)

```text
WeMM-Embedding-2B, including the code, model parameters, and weights made publicly
available by Tencent, is licensed under the [Apache License 2.0](https://huggingface.co/tencent/WeMM-Embedding-2B/blob/main/LICENSE).
Third-party components remain subject to their respective original licenses.
```

## Family `jetjodh/sam3`

- Representative repo: https://huggingface.co/jetjodh/sam3 (13,006 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

### `LICENSE` (verbatim)
Source: https://huggingface.co/jetjodh/sam3/blob/main/LICENSE

```text
SAM License
Last Updated: November 19, 2025

“Agreement” means the terms and conditions for use, reproduction, distribution and modification of the SAM Materials set forth herein.


“SAM Materials” means, collectively, Documentation and the models, software and algorithms, including machine-learning model code, trained model weights, inference-enabling code, training-enabling code, fine-tuning enabling code, and other elements of the foregoing distributed by Meta and made available under this Agreement.

“Documentation” means the specifications, manuals and documentation accompanying
SAM Materials distributed by Meta.


“Licensee” or “you” means you, or your employer or any other person or entity (if you are entering into this Agreement on such person or entity’s behalf), of the age required under applicable laws, rules or regulations to provide legal consent and that has legal authority to bind your employer or such other person or entity if you are entering in this Agreement on their behalf.


“Meta” or “we” means Meta Platforms Ireland Limited (if you are located in or, if you are an entity, your principal place of business is in the EEA or Switzerland) or Meta Platforms, Inc. (if you are located outside of the EEA or Switzerland).


“Sanctions” means any economic or trade sanctions or restrictions administered or enforced by the United States (including the Office of Foreign Assets Control of the U.S. Department of the Treasury (“OFAC”), the U.S. Department of State and the U.S. Department of Commerce), the United Nations, the European Union, or the United Kingdom.


“Trade Controls” means any of the following: Sanctions and applicable export and import controls.

By using or distributing any portion or element of the SAM Materials, you agree to be bound by this Agreement.


1. License Rights and Redistribution.


a. Grant of Rights. You are granted a non-exclusive, worldwide, non-transferable and royalty-free limited license under Meta’s intellectual property or other rights owned by Meta embodied in the SAM Materials to use, reproduce, distribute, copy, create derivative works of, and make modifications to the SAM Materials.

b. Redistribution and Use.
i. Distribution of SAM Materials, and any derivative works thereof, are subject to the terms of this Agreement. If you distribute or make the SAM Materials, or any derivative works thereof, available to a third party, you may only do so under the terms of this Agreement and you shall provide a copy of this Agreement with any such SAM Materials.


ii.  If you submit for publication the results of research you perform on, using, or otherwise in connection with SAM Materials, you must acknowledge the use of SAM Materials in your publication.


iii. Your use of the SAM Materials must comply with applicable laws and regulations, including Trade Control Laws and applicable privacy and data protection laws.
iv. Your use of the SAM Materials will not involve or encourage others to reverse engineer, decompile or discover the underlying components of the SAM Materials.
v. You are not the target of Trade Controls and your use of SAM Materials must comply with Trade Controls. You agree not to use, or permit others to use, SAM Materials for any activities subject to the International Traffic in Arms Regulations (ITAR) or end uses prohibited by Trade Controls, including those related to military or warfare purposes, nuclear industries or applications, espionage, or the development or use of guns or illegal weapons.
2. User Support. Your use of the SAM Materials is done at your own discretion; Meta does not process any information nor provide any service in relation to such use.  Meta is under no obligation to provide any support services for the SAM Materials. Any support provided is “as is”, “with all faults”, and without warranty of any kind.


3. Disclaimer of Warranty. UNLESS REQUIRED BY APPLICABLE LAW, THE SAM MATERIALS AND ANY OUTPUT AND RESULTS THEREFROM ARE PROVIDED ON AN “AS IS” BASIS, WITHOUT WARRANTIES OF ANY KIND, AND META DISCLAIMS ALL WARRANTIES OF ANY KIND, BOTH EXPRESS AND IMPLIED, INCLUDING, WITHOUT LIMITATION, ANY WARRANTIES OF TITLE, NON-INFRINGEMENT, MERCHANTABILITY, OR FITNESS FOR A PARTICULAR PURPOSE. YOU ARE SOLELY RESPONSIBLE FOR DETERMINING THE APPROPRIATENESS OF USING OR REDISTRIBUTING THE SAM MATERIALS AND ASSUME ANY RISKS ASSOCIATED WITH YOUR USE OF THE SAM MATERIALS AND ANY OUTPUT AND RESULTS.

4. Limitation of Liability. IN NO EVENT WILL META OR ITS AFFILIATES BE LIABLE UNDER ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, TORT, NEGLIGENCE, PRODUCTS LIABILITY, OR OTHERWISE, ARISING OUT OF THIS AGREEMENT, FOR ANY LOST PROFITS OR ANY DIRECT OR INDIRECT, SPECIAL, CONSEQUENTIAL, INCIDENTAL, EXEMPLARY OR PUNITIVE DAMAGES, EVEN IF META OR ITS AFFILIATES HAVE BEEN ADVISED OF THE POSSIBILITY OF ANY OF THE FOREGOING.

5. Intellectual Property.


a. Subject to Meta’s ownership of SAM Materials and derivatives made by or for Meta, with respect to any derivative works and modifications of the SAM Materials that are made by you, as between you and Meta, you are and will be the owner of such derivative works and modifications.

b. If you institute litigation or other proceedings against Meta or any entity (including a cross-claim or counterclaim in a lawsuit) alleging that the SAM Materials, outputs or results, or any portion of any of the foregoing, constitutes infringement of intellectual property or other rights owned or licensable by you, then any licenses granted to you under this Agreement shall terminate as of the date such litigation or claim is filed or instituted. You will indemnify and hold harmless Meta from and against any claim by any third party arising out of or related to your use or distribution of the SAM Materials.

6. Term and Termination. The term of this Agreement will commence upon your acceptance of this Agreement or access to the SAM Materials and will continue in full force and effect until terminated in accordance with the terms and conditions herein. Meta may terminate this Agreement if you are in breach of any term or condition of this Agreement. Upon termination of this Agreement, you shall delete and cease use of the SAM Materials. Sections 3, 4 and 7 shall survive the termination of this Agreement.

7. Governing Law and Jurisdiction. This Agreement will be governed and construed under the laws of the State of California without regard to choice of law principles, and the UN Convention on Contracts for the International Sale of Goods does not apply to this Agreement. The courts of California shall have exclusive jurisdiction of any dispute arising out of this Agreement.


8. Modifications and Amendments. Meta may modify this Agreement from time to time; provided that they are similar in spirit to the current version of the Agreement, but may differ in detail to address new problems or concerns. All such changes will be effective immediately. Your continued use of the SAM Materials after any modification to this Agreement constitutes your agreement to such modification. Except as provided in this Agreement, no modification or addition to any provision of this Agreement will be binding unless it is in writing and signed by an authorized representative of both you and Meta.
```

## Family `nvidia/mit-b5`

- Representative repo: https://huggingface.co/nvidia/mit-b5 (12,932 downloads)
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

## Family `baidu/ernie-5.5-flash`

- Representative repo: https://huggingface.co/baidu/ERNIE-5.5-Flash-Base (6,904 downloads)
- Other repos: baidu/ERNIE-5.5-Flash-Preview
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

## Family `shakker-labs/flux.1-dev-controlnet-union-pro`

- Representative repo: https://huggingface.co/Shakker-Labs/FLUX.1-dev-ControlNet-Union-Pro (12,758 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: https://huggingface.co/black-forest-labs/FLUX.1-dev/blob/main/LICENSE.md
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `segmind/tiny-sd`

- Representative repo: https://huggingface.co/segmind/tiny-sd (12,720 downloads)
- Other repos: none
- HF license tags in family: creativeml-openrail-m
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `inclusionai/duo-1.0-distill-quant`

- Representative repo: https://huggingface.co/inclusionAI/Duo-1.0-distill-quant (12,634 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: LICENSE
- Gated: no

### `LICENSE` (verbatim)
Source: https://huggingface.co/inclusionAI/Duo-1.0-distill-quant/blob/main/LICENSE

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
Source: https://huggingface.co/inclusionAI/Duo-1.0-distill-quant/blob/main/NOTICE

```text
MiniMax H3 is licensed under the MiniMax H3 Community License Agreement,
Copyright © 2026 MiniMax. All Rights Reserved.

```

### Model card: License section (verbatim)

```text
These weights were initialized from MiniMax H3 and subsequently trained by the Duo team. See [LICENSE](./LICENSE) and [NOTICE](./NOTICE) for the applicable terms.
```

## Family `sdadas/stella-pl-retrieval`

- Representative repo: https://huggingface.co/sdadas/stella-pl-retrieval-8k (12,580 downloads)
- Other repos: none
- HF license tags in family: gemma
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `openbmb/minicpm-llama3-v-2-5`

- Representative repo: https://huggingface.co/openbmb/MiniCPM-Llama3-V-2_5 (12,554 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

### Model card: License section (verbatim)

```text
#### Model License
* The code in this repo is released under the [Apache-2.0](https://github.com/OpenBMB/MiniCPM/blob/main/LICENSE) License. 
* The usage of MiniCPM-V series model weights must strictly follow [MiniCPM Model License.md](https://github.com/OpenBMB/MiniCPM/blob/main/MiniCPM%20Model%20License.md).
* The models and weights of MiniCPM are completely free for academic research. after filling out a ["questionnaire"](https://modelbest.feishu.cn/share/base/form/shrcnpV5ZT9EJ6xYjh3Kx0J6v8g) for registration, are also available for free commercial use.



#### Statement
* As an LLM, MiniCPM-Llama3-V 2.5 generates contents by learning a large mount of texts, but it cannot comprehend, express personal opinions or make value judgement. Anything generated by MiniCPM-Llama3-V 2.5 does not represent the views and positions of the model developers
* We will not be liable for any problems arising from the use of the MinCPM-V open Source model, including but not limited to data security issues, risk of public opinion, or any risks and problems arising from the misdirection, misuse, dissemination or misuse of the model.
```

## Family `openchat/openchat-3.6`

- Representative repo: https://huggingface.co/openchat/openchat-3.6-8b-20240522 (12,488 downloads)
- Other repos: none
- HF license tags in family: llama3
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

