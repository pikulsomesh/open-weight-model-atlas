# License batch 58 (2026-12-18)

> For each model family below, classify into tiers A-E per 03_license_tiers.md (strict policy: debatable cases take the more conservative tier with a treatment_note). For each, output YAML: family, license_name, tier, conditions (list: mau_cap, attribution, naming_restriction, aup, maas_restriction, region_exclusion, output_use_restriction, copyleft_scope, non_commercial), the verbatim clause (<= 2 sentences) driving each condition, effective use-case verdicts (internal_tool, saas, on_device, finetune_redistribute, api_resale: allowed / conditional / prohibited / unclear), treatment_note, and confidence. Mark anything ambiguous E.

## Family `fastino/glide`

- Representative repo: https://huggingface.co/fastino/GLiDE-2B (8,915 downloads)
- Other repos: fastino/GLiDE-9B, fastino/GLiDE-0.8B
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: https://huggingface.co/fastino/GLiDE-2B/blob/main/LICENSE
- Gated: no

### `LICENSE` (verbatim)
Source: https://huggingface.co/fastino/GLiDE-2B/blob/main/LICENSE

```text
Fastino Community License

Copyright (c) 2026 Fastino Inc.

GLiDE is a modified version of Qwen3.5-2B, developed by Alibaba Cloud and licensed under the Apache License, Version 2.0. Qwen3.5-2B and any other third-party components included with the Software remain subject to their original licenses, and nothing in this license limits any rights granted under those licenses. This license applies only to the modifications, model weights, and other contributions made by Fastino Inc.

This license applies to versions of the Software first released by Fastino Inc. on or after September 30, 2026.

Permission is hereby granted, free of charge, to any person obtaining a copy of the GLiDE model, including its weights and associated software and documentation (the "Software"), to deal in the Software, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or provide copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:

1. The above copyright notice and this permission notice, together with a copy of the Apache License, Version 2.0 and all copyright and NOTICE files accompanying Qwen3.5-2B, shall be included in all copies or substantial portions of the Software.

2. If the Software (or any Derivative Work thereof) is used in Production for any Commercial Use by an entity whose Annual Revenue exceeds 10,000,000 US dollars (or the equivalent in other currencies), such entity shall obtain a separate written commercial agreement from Fastino Inc. by contacting hello@fastino.ai with the subject line "GLiDE licensing: commercial agreement request".

3. Annual Revenue is measured over the preceding twelve (12) months and reassessed at the end of each fiscal quarter. An entity that first exceeds the threshold in Section 2 while already using the Software in Production may continue such use for ninety (90) days after the end of the quarter in which the threshold was exceeded, during which it shall request a commercial agreement. If no commercial agreement is in place at the end of that period, the entity's right to use the Software in Production for Commercial Use terminates.

4. If the Software (or any Derivative Work thereof) is used for any Commercial Use, you shall prominently display "Built with Fastino GLiDE" on a related website, user interface, about page, or product documentation.

5. If you create, distribute, or otherwise make available any Derivative Work:

   a. you shall include a copy of this license with such Derivative Work;

   b. you shall distribute such Derivative Work only under the terms of this license, and any recipient or user of such Derivative Work shall be bound by Sections 2 through 4 as a condition of its use; and

   c. Sections 2 through 4 shall apply to any use of a Derivative Work, regardless of whether such Derivative Work was created, modified, or hosted by you or by a third party.

6. For purposes of this license:

   a. "Commercial Use" means any use of the Software or any Derivative Work that is primarily intended for commercial advantage or monetary compensation, including without limitation: (i) offering products or services to third parties for a fee which utilize, incorporate, or rely on the Software or its Derivative Works; (ii) the commercial use of APIs provided by or for the Software or its Derivative Works, whether in a cloud-based, hosted, or other similar environment; and (iii) the use of the Software or its Derivative Works in the internal operations of a for-profit entity.

   b. "Production" means any deployment of the Software or a Derivative Work that serves end users, customers, or employees, or supports business operations, whether offered for a fee or free of charge, including internal tools and customer-facing services. Production does not include evaluation, testing, benchmarking, or research, or a pilot lasting no more than ninety (90) days that does not serve paying customers.

   c. "Annual Revenue" means the aggregate, consolidated gross revenue of an entity and all of its Affiliates over the preceding twelve (12) months.

   d. "Affiliate" means any entity that directly or indirectly controls, is controlled by, or is under common control with another entity, where "control" means ownership of more than fifty percent (50%) of the voting interests of an entity or the power to direct its management and policies.

   e. "Derivative Work" means any modification of, or work based on, the Software, including without limitation fine-tuned, instruction-tuned, merged, quantized, or pruned versions of its model weights, and any model distilled using its model weights.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.

```

### `NOTICE` (verbatim)
Source: https://huggingface.co/fastino/GLiDE-2B/blob/main/NOTICE

```text
GLiDE
Developed by Fastino Inc.
https://fastino.ai
https://huggingface.co/fastino/GLiDE-2B

GLiDE 2B is a modified version of Qwen3.5-2B developed by Alibaba Cloud.
Fastino modified the base model for decision modeling. Fastino contributions
are subject to the Fastino Community License in LICENSE.

Qwen3.5-2B: Copyright 2026 Alibaba Cloud.
The original upstream license is preserved in licenses/Qwen3.5-2B-LICENSE.
Qwen and other third-party components remain subject to their original licenses.

```

### Model card: License section (verbatim)

```text
GLiDE’s Fastino contributions are licensed under the <a href="https://huggingface.co/fastino/GLiDE-2B/blob/main/LICENSE" target="_blank" rel="noopener noreferrer">Fastino Community License</a>. Third-party components retain their original licenses; see the <a href="https://huggingface.co/fastino/GLiDE-2B/blob/main/NOTICE" target="_blank" rel="noopener noreferrer">NOTICE</a> for attribution.
```

## Family `stabilityai/stablelm-zephyr`

- Representative repo: https://huggingface.co/stabilityai/stablelm-zephyr-3b (12,486 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

### `LICENSE.md` (verbatim)
Source: https://huggingface.co/stabilityai/stablelm-zephyr-3b/blob/main/LICENSE.md

```text
STABILITY AI COMMUNITY LICENSE AGREEMENT
	
Last Updated: July 5, 2024

1. INTRODUCTION

This Agreement applies to any individual person or entity (“You”, “Your” or “Licensee”) that uses or distributes any portion or element of the Stability AI Materials  or Derivative Works thereof for any Research & Non-Commercial or Commercial purpose. Capitalized terms not otherwise defined herein are defined in Section V below.

This Agreement is intended to allow research, non-commercial, and limited commercial uses of the Models free of charge. In order to ensure that certain limited commercial uses of the Models continue to be allowed, this Agreement  preserves free access to the Models for people or organizations  generating annual revenue of less than US $1,000,000 (or local currency equivalent).  

By clicking “I Accept”  or by using or distributing or using any portion or element of the Stability Materials or Derivative Works, You agree that You have read, understood and are bound by the terms of this Agreement. If You are acting on behalf of a company, organization or other entity, then “You” includes you and that entity, and You agree that You: (i) are an authorized representative of such entity with the authority to bind such entity to this Agreement, and (ii) You agree to the terms of this Agreement on that entity’s behalf. 

2. RESEARCH & NON-COMMERCIAL USE LICENSE

Subject to the terms of this Agreement, Stability AI grants You a non-exclusive, worldwide, non-transferable, non-sublicensable, revocable and royalty-free limited license under Stability AI’s intellectual property or other rights owned by Stability AI embodied in the Stability AI Materials to use, reproduce, distribute, and create Derivative Works of, and make modifications to, the Stability AI Materials for any Research or Non-Commercial Purpose. “Research Purpose” means academic or scientific advancement, and in each case, is not primarily intended for commercial advantage or monetary compensation to You or others. “Non-Commercial Purpose” means any purpose other than a Research Purpose that is not primarily intended for commercial advantage or monetary compensation to You or others, such as personal use (i.e., hobbyist) or evaluation and testing.  

3. COMMERCIAL USE LICENSE

Subject to the terms of this Agreement (including the remainder of this Section III), Stability AI grants You a non-exclusive, worldwide, non-transferable, non-sublicensable, revocable and royalty-free limited license under Stability AI’s intellectual property or other rights owned by Stability AI embodied in the Stability AI Materials to use, reproduce, distribute, and create Derivative Works of, and make modifications to, the Stability AI Materials for any Commercial Purpose. “Commercial Purpose” means any purpose other than a Research Purpose or Non-Commercial Purpose that is primarily intended for commercial advantage or monetary compensation to You or others, including but not limited to, (i) creating, modifying, or distributing Your product or service, including via a hosted service or application programming interface, and (ii) for Your business’s or organization’s internal operations. 
If You are using or distributing the Stability AI Materials for a Commercial Purpose, You must register with Stability AI at (https://stability.ai/community-license). If at any time You or Your Affiliate(s), either individually or in aggregate, generate more than USD $1,000,000 in annual revenue (or the equivalent thereof in Your local currency), regardless of whether that revenue is generated directly or indirectly from the Stability AI Materials or Derivative Works, any licenses granted to You under this Agreement shall terminate as of such date. You must request a license from Stability AI at (https://stability.ai/enterprise) , which Stability AI may grant to You in its sole discretion. If you receive Stability AI Materials, or any Derivative Works thereof, from a Licensee as part of an integrated end user product, then Section III of this Agreement will not apply to you.

4. GENERAL TERMS

Your Research, Non-Commercial, and Commercial License(s) under this Agreement are subject to the following terms.
a.  Distribution & Attribution. If You distribute or make available the Stability AI Materials or a Derivative Work to a third party, or a product or service that uses any portion of them, You shall: (i) provide a copy of this Agreement to that third party, (ii) retain the following attribution notice within a "Notice" text file distributed as a part of such copies: "This Stability AI Model is licensed under the Stability AI Community License, Copyright ©  Stability AI Ltd. All Rights Reserved”, and (iii) prominently display “Powered by Stability AI” on a related website, user interface, blogpost, about page, or product documentation.  If You create a Derivative Work, You may add your own attribution notice(s) to the “Notice” text file included with that Derivative Work, provided that You clearly indicate which attributions apply to the Stability AI Materials and state in the “Notice” text file that You changed the Stability AI Materials and how it was modified.
b.  Use Restrictions. Your use of the Stability AI Materials and Derivative Works, including any output or results of the Stability AI Materials or Derivative Works, must comply with applicable laws and regulations (including Trade Control Laws and equivalent regulations) and adhere to the Documentation and Stability AI’s AUP, which is hereby incorporated by reference. Furthermore, You will not use the Stability AI Materials or Derivative Works, or any output or results of the Stability AI Materials or Derivative Works, to create or improve any foundational generative AI model (excluding the Models or Derivative Works). 
c.  Intellectual Property. 
(i) Trademark License.  No trademark licenses are granted under this Agreement, and in connection with the Stability AI Materials or Derivative Works, You may not use any name or mark owned by or associated with Stability AI or any of its Affiliates, except as required under Section IV(a) herein.
(ii)  Ownership of Derivative Works.  As between You and Stability AI, You are the owner of Derivative Works You create, subject to Stability AI’s ownership of the Stability AI Materials and any Derivative Works made by or for Stability AI.
(iii)  Ownership of Outputs. As between You and Stability AI, You own any outputs generated from the Models or Derivative Works to the extent permitted by applicable law. 
(iv)  Disputes.  If You or Your Affiliate(s) institute litigation or other proceedings against Stability AI (including a cross-claim or counterclaim in a lawsuit) alleging that the Stability AI Materials, Derivative Works or associated outputs or results, or any portion of any of the foregoing, constitutes infringement of intellectual property or other rights owned or licensable by You, then any licenses granted to You under this Agreement shall terminate as of the date such litigation or claim is filed or instituted. You will indemnify and hold harmless Stability AI from and against any claim by any third party arising out of or related to Your use or distribution of the Stability AI Materials or Derivative Works in violation of this Agreement.
(v)  Feedback.  From time to time, You may provide Stability AI with verbal and/or written suggestions, comments or other feedback related to Stability AI’s existing or prospective technology, products or services (collectively, “Feedback”). You are not obligated to provide Stability AI with Feedback, but to the extent that You do, You hereby grant Stability AI a perpetual, irrevocable, royalty-free, fully-paid, sub-licensable, transferable, non-exclusive, worldwide right and license to exploit the Feedback in any manner without restriction. Your Feedback is provided “AS IS” and You make no warranties whatsoever about any Feedback.
d.  Disclaimer Of Warranty. UNLESS REQUIRED BY APPLICABLE LAW, THE STABILITY AI MATERIALS AND ANY OUTPUT AND RESULTS THEREFROM ARE PROVIDED ON AN "AS IS" BASIS, WITHOUT WARRANTIES OF ANY KIND, EITHER EXPRESS OR IMPLIED, INCLUDING, WITHOUT LIMITATION, ANY WARRANTIES OF TITLE, NON-INFRINGEMENT, MERCHANTABILITY, OR FITNESS FOR A PARTICULAR PURPOSE. YOU ARE SOLELY RESPONSIBLE FOR DETERMINING THE APPROPRIATENESS OR LAWFULNESS OF USING OR REDISTRIBUTING THE STABILITY AI MATERIALS, DERIVATIVE WORKS OR ANY OUTPUT OR RESULTS AND ASSUME ANY RISKS ASSOCIATED WITH YOUR USE OF THE STABILITY AI MATERIALS, DERIVATIVE WORKS AND ANY OUTPUT AND RESULTS.
e.  Limitation Of Liability. IN NO EVENT WILL STABILITY AI OR ITS AFFILIATES BE LIABLE UNDER ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, TORT, NEGLIGENCE, PRODUCTS LIABILITY, OR OTHERWISE, ARISING OUT OF THIS AGREEMENT, FOR ANY LOST PROFITS OR ANY DIRECT, INDIRECT, SPECIAL, CONSEQUENTIAL, INCIDENTAL, EXEMPLARY OR PUNITIVE DAMAGES, EVEN IF STABILITY AI OR ITS AFFILIATES HAVE BEEN ADVISED OF THE POSSIBILITY OF ANY OF THE FOREGOING.
f.  Term And Termination. The term of this Agreement will commence upon Your acceptance of this Agreement or access to the Stability AI Materials and will continue in full force and effect until terminated in accordance with the terms and conditions herein. Stability AI may terminate this Agreement if You are in breach of any term or condition of this Agreement. Upon termination of this Agreement, You shall delete and cease use of any Stability AI Materials or Derivative Works. Section IV(d), (e), and (g) shall survive the termination of this Agreement.
g.  Governing Law.  This Agreement will be governed by and constructed in accordance with the laws of the United States and the State of California without regard to choice of law principles, and the UN Convention on Contracts for International Sale of Goods does not apply to this Agreement.

5. DEFINITIONS 

“Affiliate(s)” means any entity that directly or indirectly controls, is controlled by, or is under common control with the subject entity; for purposes of this definition, “control” means direct or indirect ownership or control of more than 50% of the voting interests of the subject entity.

"Agreement" means this Stability AI Community License Agreement.

“AUP” means the Stability AI Acceptable Use Policy available at (https://stability.ai/use-policy), as may be updated from time to time.

"Derivative Work(s)” means (a) any derivative work of the Stability AI Materials as recognized by U.S. copyright laws and (b) any modifications to a Model, and any other model created which is based on or derived from the Model or the Model’s output, including “fine tune” and “low-rank adaptation” models derived from a Model or a Model’s output, but do not include the output of any Model.

“Documentation” means any specifications, manuals, documentation, and other written information provided by Stability AI related to the Software or Models.

“Model(s)" means, collectively, Stability AI’s proprietary models and algorithms, including machine-learning models, trained model weights and other elements of the foregoing listed on Stability’s Core Models Webpage available at (https://stability.ai/core-models), as may be updated from time to time.

"Stability AI" or "we" means Stability AI Ltd. and its Affiliates.

"Software" means Stability AI’s proprietary software made available under this Agreement now or in the future.

“Stability AI Materials” means, collectively, Stability’s proprietary Models, Software and Documentation (and any portion or combination thereof) made available under this Agreement. 

“Trade Control Laws” means any applicable U.S. and non-U.S. export control and trade sanctions laws and regulations.
```

## Family `deepmount00/llama-3`

- Representative repo: https://huggingface.co/DeepMount00/Llama-3-8b-Ita (12,370 downloads)
- Other repos: none
- HF license tags in family: llama3
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `lykon/absolutereality`

- Representative repo: https://huggingface.co/Lykon/AbsoluteReality (12,346 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `tencent/wemm-embedding`

- Representative repo: https://huggingface.co/tencent/WeMM-Embedding-2B (8,446 downloads)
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

## Family `sd2-community/stable-diffusion-2-inpainting`

- Representative repo: https://huggingface.co/sd2-community/stable-diffusion-2-inpainting (12,227 downloads)
- Other repos: none
- HF license tags in family: openrail++
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `phaimodellab/phai-m1`

- Representative repo: https://huggingface.co/PhaiModelLab/Phai-M1 (12,172 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

### `LICENSE` (verbatim, truncated)
Source: https://huggingface.co/PhaiModelLab/Phai-M1/blob/main/LICENSE

```text
                  LTX-2.x Community License Agreement
                     License date: August 11, 2026
                     As amended: November 11, 2026


   By downloading, using, accessing or distributing any portion or
   element of LTX-2.x, you agree that you have read and accepted to be
   bound by this Agreement.

   1. Definitions

      1.1 "Agreement" means the terms and conditions for this LTX-2.x
          Community License Agreement and the exhibits, attachments, and
          Complementary Materials, as specified in this document.

      1.2 "Complementary Materials" means the accompanying
          documentation, tutorials, examples, configuration files and
          other materials made available by Licensor together with the
          LTX-2.x model weights and parameters, in each case as
          distributed by Licensor, but excluding the Apache Code.

      1.3 "Control" means the direct or indirect ownership of more than
          fifty percent (50%) of the voting securities or other
          ownership interests, or the power to direct the management and
          policies of such Entity through voting rights, contract, or
          otherwise.

      1.4 "Data" means a collection of information and/or content
          extracted from the dataset used with LTX-2.x, including to
          train, pretrain, or otherwise evaluate LTX-2.x. The Data is
          not licensed under this Agreement.

      1.5 "Derivatives of LTX-2.x" means all modifications to LTX-2.x,
          works based on LTX-2.x, or any other model which is created or
          initialized by transfer of patterns of the weights,
          parameters, activations or output of LTX-2.x, to the other
          model, in order to cause the other model to perform similarly
          to LTX-2.x, including - but not limited to - distillation
          methods entailing the use of intermediate data representations
          or methods based on the generation of synthetic data by
          LTX-2.x for training the other model. For clarity, Derivatives
          of LTX-2.x include: (i) any fine-tuned or adapted weights,
          parameters, or checkpoints derived from LTX-2.x; (ii)
          derivative model architectures that incorporate or are based
          upon LTX-2.x's architecture; and (iii) any modified or
          extended versions of the Complementary Materials. Derivatives
          of LTX-2.x do not include the Apache Code or any
          modification of it, which are governed solely by the Apache
          License.

      1.6 "Entity" means any individual, corporation, partnership,
          limited liability company, or other legal entity. For purposes
          of this Agreement, an Entity shall be deemed to include, on an
          aggregative basis, all subsidiaries, affiliates, and other
          companies under common Control with such Entity. When
          determining whether an Entity meets any threshold under this
          Agreement (including revenue thresholds in Section 2.1), all
          subsidiaries, affiliates, and companies under common Control
          shall be considered collectively.

      1.7 "Harm" includes but is not limited to physical, mental,
          psychological, financial and reputational damage, pain, or
          loss.

      1.8 "Licensor" or "LTX" means the owner that is granting the
          license under this Agreement. For the purposes of this
          Agreement, the Licensor is Lightricks Ltd.

      1.9 "LTX-2.x" means the large generative models,
          text/image/video/audio/3D generation models, and multimodal
          large language models and their software and algorithms,
          including trained model weights, parameters (including
          optimizer states), machine-learning model code,
          inference-enabling code, training-enabling code, fine-tuning
          enabling code, accompanying source code, scripts, and all
          other elements of the foregoing distributed and made publicly
          available by LTX (including, for example, at
          https://github.com/Lightricks/LTX-2, but excluding the
          Apache Code). This license is applicable to all LTX-2.5
          versions released since August 11, 2026, and all future
          releases of LTX-2.x under this license.

      1.10 "Output" means the results of operating LTX-2.x as embodied
           in informational content resulting therefrom.

      1.11 "you" (or "your") means an individual or legal Entity
           licensing LTX-2.x in accordance with this Agreement and/or
           otherwise downloading, accessing, distributing or using
           LTX-2.x for whichever purpose and in any field of use,
           including usage of LTX-2.x in an end-use application - e.g.
           chatbot, translator, image generator.

      1.12 "Apache Code" means the source code made available by
           Licensor that (a) loads and runs LTX-2.x for inference or (b)
           trains or fine-tunes LTX-2.x, consisting solely of
           https://github.com/lightricks/ltx-2 and identified by
           Licensor as licensed under the Apache License. The Apache Code does not include trained
           model weights, parameters, or any other element of LTX-2.x.

      1.13 "Apache License" means the Apache License, Version 2.0
           (https://www.apache.org/licenses/LICENSE-2.0).

   2. Grant of License.

      2.1 Subject to your compliance with the terms and conditions of
          this Agreement, you are granted a non-exclusive, worldwide,
          non-transferable and royalty-free limited license under
          Licensor's intellectual property or other rights owned by
          Licensor embodied in LTX-2.x to use, reproduce, prepare,
          distribute, publicly display, publicly perform, sublicense,
          copy, create derivative works of, and make modifications to
          LTX-2.x, for any purpose, subject to the restrictions set
          forth in Attachment A; provided however, that Entities with
          annual revenues of at least $10,000,000 (the "Commercial
          Entities") are required to obtain a paid license for any use
          (excluding use solely for a Non-Commercial Purpose as set
          forth in Section 2.2) of LTX-2.x and Derivatives of LTX-2.x
          (such paid license referred to herein as a "Commercial Use
          Agreement"), as will be provided by the Licensor. Commercial
          Entities interested in such a commercial license are required
          to contact Licensor (licensing@ltx.io). Any use of LTX-2.x or
          Derivatives of LTX-2.x by Commercial Entities not in
          accordance with this Agreement and/or the Commercial Use
          Agreement is strictly prohibited and shall be deemed a
          material breach of this Agreement. In the event of such
          material breach, and without limiting Licensor's right to
          terminate the Agreement or to pursue any other remedies
          available at law or in equity, you shall pay Licensor the
          license fees owed for the period such Commercial Entity used
          LTX-2.x (calculated at Licensor's standard commercial license
          fees, in effect during the relevant period or, absent
          published standard fees, a reasonable market rate for a
          comparable license), within thirty (30) days of Licensor's
          written demand.

      2.2 Notwithstanding the foregoing or anything to the contrary in
          this Agreement, a Commercial Entity may download and use
          LTX-2.x and Derivatives of LTX-2.x without obtaining the
          Commercial Use Agreement solely for a Non-Commercial Purpose.
          "Non-Commercial Purpose" means any of the following uses, but
          only so far as such Commercial Entity does not receive any
          direct or indirect payment arising from the use of LTX-2.x or
          Derivatives of LTX-2.x: (i) use by an individual acting in a
          personal capacity for research, experimentation, learning,
          private study, hobby or recreational projects, or personal
          entertainment, in each case where such use is not connected,
          directly or indirectly, to any commercial activity, business
          operation, or the performance of duties for an employer or any
          other Entity; and (ii) use by a Commercial Entity for testing,
          evaluation, or non-commercial research and development in a
          non-production or development environment. For clarity, use
          (a) for revenue-generating activity in any manner, whether
          direct or indirect, (b) in direct interactions with or that
          has impact on end users, or (c) to train, fine-tune, or
          distill any model (including any Derivative of LTX-2.x) for
          commercial use, in each case, is not a Non-Commercial Purpose
          and requires all Commercial Entities to obtain a paid license
          under the Commercial Use Agreement prior to such use. For the
          avoidance of doubt, the permission granted under this Section
          2.2 is a limited right of use only and does not convey or
          transfer any ownership right, title, or interest in or to
          LTX-2.x or any Derivatives of LTX-2.x, and all Derivatives of
          LTX-2.x created or used pursuant to this Section 2.2 remain
          subject to the terms of this Agreement, including Section 1.5.

      2.3 Apache Code. The Apache Code is not licensed under this
          Agreement. It is licensed to you separately under the Apache
          License, and nothing in this Agreement limits your rights in
          the Apache Code under the Apache License. The Apache License
          grants no right in LTX-2.x. Any use of LTX-2.x, including use
          together with the Apache Code or any modified version of it
          (for example, to run, train or fine-tune LTX-2.x), remains
          subject to this Agreement, including Sections 2, 4 and 6 and
          Attachment A.

   3. Distribution and Redistribution. You may host for third parties
      remote access purposes (e.g. software-as-a-service), reproduce and
      distribute copies of LTX-2.x or Derivatives of LTX-2.x thereof in
      any medium, with or without modifications, provided that you meet
      the following conditions:

      3.1 Use-based restrictions as referenced in Section 4 and all
          provisions of Attachment A MUST be included as an enforceable
          provision by you in any type of legal agreement (e.g. a
          license) governing the use and/or distribution of LTX-2.x or
          Derivatives of LTX-2.x, and you shall give notice to
          subsequent users you distribute to, that LTX-2.x or
          Derivatives of LTX-2.x are subject to Section 4 and Attachment
          A in their entirety, including all use restrictions and
          acceptable use policies;

      3.2 You must provide any third-party recipients of LTX-2.x or
          Derivatives of LTX-2.x a copy of this Agreement, including all
          attachments and use policies. Any Derivative of LTX-2.x (as
          defined in Section 1.5, including but not limited to
          fine-tuned weights, models trained on Outputs, or any other
          derivative) must be distributed
          exclusively under the terms of this Agreement, subject to
          Section 3.6, with a complete copy of this Agreement included;

      3.3 You must cause any modified files to carry prominent notices
          stating that you changed the files;

      3.4 You must retain all copyright, patent, trademark, and
          attribution notices excluding those notices that do not
          pertain to any part of LTX-2.x, Derivatives of LTX-2.x.

      3.5 Transfer of Derivatives. No transfer of any Derivative of
          LTX-2.x (including any fine-tuned weights, LoRA adapters, or
          similar adaptations) to a third party shall grant such third
          party any right, title, license, or authorization to access,
          use, reproduce, distribute, or exploit LTX-2.x, or any
          Derivative of LTX-2.x beyond the rights granted under this
          Agreement. If the transferee is a Commercial Entity (as
          defined in Section 2), it must obtain a paid license from
          Licensor prior to any use of any Derivative of LTX-2.x,
          regardless of who created such Derivative. Prior to or at the
          time of any such transfer, you shall notify the transferee in
          writing that (i) use of such Derivative of LTX-2.x is subject
          to the terms of this Agreement, and (ii) if the transferee is
          a Commercial Entity, it must obtain a separate paid license to
          LTX-2.x from Licensor. You shall not transfer any Derivative
          of LTX-2.x to a Commercial Entity unless such Commercial
          Entity has obtained the required paid license from Licensor
          prior to any use, and unless the proposed transferee has been
          so informed. You and the transferee shall each be responsible
          for ensuring the transferee obtains the required license from
          Licensor prior to any use of LTX-2.x or Derivative of LTX-2.x.
          Nothing in this Section 3.5 shall require a Commercial Entity
          to obtain a paid license for use solely for a Non-Commercial
          Purpose as permitted under Section 2.2.

      3.6 You may add your own copyright statement to your modifications
          and may provide additional license terms and conditions -
          respecting Section 3.1 - for use, reproduction, or
          distribution of your modifications, or for any such
          Derivatives of LTX-2.x as a whole, provided your use,
          reproduction, and distribution of LTX-2.x otherwise complies
          with the conditions stated in this Agreement, and you provide
          a complete copy of this Agreement with any such use,
          reproduction and distribution of LTX-2.x and any Derivatives
          thereof; provided that any such additional terms shall be
          additive only and shall not derogate from, conflict with,
          waive, or purport to modify any term of this Agreement, and
          this Agreement shall govern in the event of any conflict.

   4. Use-based restrictions. The restrictions set forth in Attachment A
      are considered Use-based restrictions. Therefore, you cannot use
      LTX-2.x and the Derivatives of LTX-2.x in violation of the
      specified restricted uses. You may use LTX-2.x subject to this
      Agreement, only for lawful purposes and in accordance with the
      Agreement. "Use" may include creating any content with,
      fine-tuning, updating, running, training, evaluating and/or
      re-parametrizing LTX-2.x. You shall require all of your users who
      use LTX-2.x or a Derivative of LTX-2.x to comply with the terms of
      this Section 4.

   5. The Output You Generate. Except as set forth herein, Licensor
      claims no rights in the Output you generate using LTX-2.x. You are
      accountable for input you insert into LTX-2.x, the Output you
      generate and its subsequent uses. No use of the Output can
      contravene any provision as stated in the Agreement.

   6. Updates and Runtime Restrictions; AI Regulations. To the maximum
      extent permitted by law, Licensor reserves the right to restrict
      (remotely or otherwise) usage of LTX-2.x in violation of this
      Agreement, update LTX-2.x through electronic means, or modify the
      Output of LTX-2.x based on updates. You shall undertake reasonable
      efforts to use the latest version of LTX-2.x. Any use of the
      non-current version of LTX-2.x is done solely at your risk. To the
      extent applicable to you, you shall comply with all laws and
      regulations governing artificial intelligence that apply to your
      use, deployment, or distribution of LTX-2.x, Derivatives of
      LTX-2.x, or Outputs, including Regulation (EU) 2024/1689 (the "EU
      AI Act") and the California AI Transparency Act (Cal. Bus. & Prof.
      Code § 22757 et seq.), each as amended from time to time and any
      other applicable laws, regulations, or binding guidance relating
      to artificial intelligence, transparency, content provenance, or
      synthetic media, together with any documentation made available by
      Licensor regarding compliance with the same (collectively, "AI
      Regulations"). You shall maintain (including within any
      application or service through which LTX-2.x, any Derivative of
      LTX-2.x, or any Output is made available), and shall not remove,
      disable, alter, or circumvent, any safety or security measures,
      disclosures, metadata, watermarking, content provenance, latent
      disclosure, or other transparency features or functionalities
      included or embedded within LTX-2.x or any Derivative of LTX-2.x
      (including where implemented in the Apache Code or any
      other software through which LTX-2.x is run), or applied to any
      Output, in furtherance of AI Regulations,
      including any capability of LTX-2.x to include latent disclosures
      in Outputs, and you shall include equivalent obligations in any
      agreement governing your distribution of LTX-2.x or any Derivative
      of LTX-2.x. You are solely responsible for any transparency,
      disclosure, marking, or labeling obligations applicable to you
      under AI Regulations as a provider or deployer of LTX-2.x, any
      Derivative of LTX-2.x, or any system incorporating any of the
      foregoing, including any obligation to disclose that content is
      artificially generated or manipulated. If Licensor knows or
      reasonably believes that you have modified LTX-2.x or any
      Derivative of LTX-2.x such that it is no longer capable of
      including any disclosure required by AI Regulations in Outputs, or
      that you have otherwise removed, disabled, or circumvented any
      feature or functionality described in this Section, Licensor may
      in its sole discretion revoke the license granted under this
      Agreement effective immediately upon notice to you, and upon such
      revocation you shall immediately cease all use of LTX-2.x and
      Derivatives of LTX-2.x. Licensor makes no representation or
      warranty that LTX-2.x, any Derivative of LTX-2.x, or any Output
      complies with any AI Regulations applicable to your specific use
      case or deployment, and you are solely responsible for determining
      the applicability of, and ensuring your compliance with, all AI
      Regulations. You shall indemnify, defend, and hold harmless
      Licensor and its affiliates from and against any and all claims,
      liabilities, losses, damages, costs, and expenses (including
      reasonable attorneys' fees) arising out of or relating to your
      use, deployment, distribution, or modification of LTX-2.x, any
      Derivative of LTX-2.x, or any Output in violation of, or your
      other failure to comply with, any AI Regulations.

      For purposes of the EU AI Act, Licensor makes LTX-2.x openly
      available under this community license and intends that LTX-2.x be
      treated as a free and open-source general purpose AI model within
      the meaning of Article 53(2) of the EU AI Act. You acknowledge and
      agree that (a) to the extent the free and open source derogations
      under Article 53(2) of the EU AI Act apply, Licensor's obligations
      under the EU AI Act with respect to LTX-2.x are limited to those
      applicable to providers of free and open source general purpose AI
      models (it being acknowledged that such derogations do not extend
      to the obligations under Article 53(1)(c) and (d)), (b) you
      acknowledge that LTX-2.x is not intended to be integrated into a
      high risk AI system, and shall be fully and solely responsible for
      any obligation resulting from such integration, (c) if you
      integrate LTX-2.x or any Derivative of LTX-2.x into a high-risk AI
      system you shall be solely responsible for all provider
      obligations that would otherwise apply to Licensor under the EU AI
      Act, and (d) you shall not take any action, or omit to take any
      action, that would cause Licensor to lose the benefit of the free
      and open source derogations under the EU AI Act, and you shall
      indemnify and hold Licensor harmless from any liability, costs, or
      expenses arising from your breach of this Section.

   7. Export Controls and Sanctions Compliance. You acknowledge that
      LTX-2.x, Derivatives of LTX-2.x may be subject to export control
      laws and regulations, including but not limited to the U.S. Export
      Administration Regulations and sanctions programs administered by
      the Office of Foreign Assets Control (OFAC). You represent and
      warrant that you and any users of LTX-2.x are not (i) located in,
      organized under the laws of, or ordinarily resident in any country
      or territory subject to comprehensive sanctions; (ii) identified
      on any U.S. government restricted party list, including the
      Specially Designated Nationals and Blocked Persons List; or (iii)
      otherwise prohibited from receiving LTX-2.x under applicable law.
      You shall not export, re-export, or transfer LTX-2.x, directly or
      indirectly, in violation of any applicable export control or
      sanctions laws or regulations. You agree to comply with all
      applicable trade control laws and shall indemnify and hold
      Licensor harmless from any claims arising from your failure to
      comply with such laws.

   8. Trademarks; Reservation of Rights. Nothing in this Agreement
      permits you to make use of Licensor's trademarks, trade names,
      logos or to otherwise suggest endorsement or misrepresent the
      relationship between the parties; and any rights not expressly
      granted herein are reserved by the Licensor. Except as expressly
      set forth in this Agreement, Licensor does not grant, directly or
      by implication, estoppel, statute or otherwise, any right or
      license in its, or its affiliates', intellectual property rights
      or other proprietary rights. For avoidance of doubt, all
      intellectual property rights in Derivatives of LTX-2.x shall be
      subject to the terms of this Agreement, and you acquire no right,
      title, or interest in or to LTX-2.x itself, which is and remains
      the exclusive property of Licensor. You shall not assert any
      ownership or other right in LTX-2.x or any Derivative of LTX-2.x
      in any manner that restricts, encumbers, or is inconsistent with
      the rights retained by Licensor or granted to other licensees
      under this Agreement.

   9. Disclaimer of Warranty. Unless required by applicable law or
      agreed to in writing, Licensor provides LTX-2.x on an "AS IS"
      BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either
      express or implied, including, without limitation, any warranties
      or conditions of TITLE, NON-INFRINGEMENT, MERCHANTABILITY, or
      FITNESS FOR A PARTICULAR PURPOSE. You are solely responsible for
      determining the appropriateness of using or redistributing LTX-2.x
      and Derivatives of LTX-2.x and assume any risks associated with
      your exercise of permissions under this Agreement.

   10. Limitation of Liability. To the fullest extent permitted by
       applicable law, in no event and under no legal theory, whether in
       tort (including negligence), contract, or otherwise, unless
       required by applicable law (such as deliberate and grossly
       negligent acts) or agreed to in writing, shall Licensor be liable
       to you or any other individual or Entity for damages, including
       any direct, indirect, special, incidental, or consequential
       damages of any character arising as a result of this Agreement or
       out of the use of, or inability to use LTX-2.x or any Derivative
       of LTX-2.x (including but not limited to damages for loss of
       goodwill, work stoppage, computer failure or malfunction, or any
       and all other commercial damages or losses), even if Licensor has
       been advised of the possibility of such damages.

   11. Accepting Warranty or Additional Liability. While redistributing
       LTX-2.x and Derivatives of LTX-2.x, you may, provided you do not
       violate the terms of this Agreement, choose to offer and charge a
       fee for, acceptance of support, warranty, indemnity, or other
       liability obligations. However, in accepting such obligations,
       you may act only on your own behalf and on your sole
       responsibility, not on behalf of Licensor, and only if you agree
       to indemnify, defend, and hold Licensor harmless for any
```

## Family `rlhflow/armorm-llama3`

- Representative repo: https://huggingface.co/RLHFlow/ArmoRM-Llama3-8B-v0.1 (12,151 downloads)
- Other repos: none
- HF license tags in family: llama3
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `vaelico/wulver`

- Representative repo: https://huggingface.co/Vaelico/Wulver (12,130 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: https://krea.ai/krea-2-licensing
- Gated: no

### `LICENSE.md` (verbatim)
Source: https://huggingface.co/Vaelico/Wulver/blob/main/LICENSE.md

```text
# Krea 2 Community License Agreement

Source: https://www.krea.ai/krea-2-licensing (captured 2026-09-03; verbatim text of the Agreement)

This Krea 2 Community License Agreement (this "Agreement") is a legal agreement between you,
 whether an individual or an entity ("You" or "you"), and Krea.ai, Inc., a Delaware
 corporation ("Krea"), governing Your use of the Krea 2 model, which is made available in two
 downloadable variants: "Krea 2 Raw" and "Krea 2 Turbo." This includes the model weights,
 parameters, architecture, documentation, and any associated materials made available by Krea
 under this Agreement (collectively, the "Krea Model").
 By downloading, accessing, copying, using, or distributing Krea 2 Raw Model, Krea 2 Turbo
 Model, or any Derivative thereof, you acknowledge that you have read, understood, and agree
 to be bound by the terms and conditions of this Agreement. If you do not agree to these
 terms, you may not use the Krea Model.
 1. DEFINITIONS
 "Commercial Use" means any use of the Krea Model, Derivatives, or Outputs in connection
 with any business, trade, or commercial activity, including but not limited to the sale,
 licensing, or distribution of products or services, or the generation of revenue, whether
 directly or indirectly.
 "Content Filters" means technical and organizational safeguards designed to prevent
 prohibited uses and prohibited Outputs, including but not limited to prompt filtering,
 output filtering, abuse detection, user reporting, moderation workflows, and human review.
 "Derivative" or "Derivative Model" means any (a) modified version of the Krea Model,
 including any fine-tuned, distilled, or merged version, (b) work based on the Krea Model,
 or (c) otherwise modifying the Krea Model or any portion thereof.
 "Enterprise License" means a separate commercial license agreement between you and Krea
 for use of the Krea Model beyond the scope permitted under this Agreement.
 "Output" means any content, data, images, or other materials generated by the Krea Model
 or any Derivative Model in response to an input or prompt. For the avoidance of doubt,
 Outputs do not include any components of the Krea Model, such as fine-tuned versions,
 weights, or parameters.
 "You", "Your", "you" or "your" means the individual or entity entering into this
 Agreement. If you are entering into this Agreement on behalf of your employer or another
 person or entity, "you" and "your" also mean that person or entity, and you represent and
 warrant that (a) you have reached the age of legal consent under applicable law and (b)
 you have the legal authority to bind that person or entity to this Agreement.

 2. LICENSE GRANT AND COMMERCIAL USE TERMS
 2.1 Grant of Rights. Subject to this Agreement, Krea grants you a limited,
 non-exclusive, worldwide, non-transferable, non-sublicensable, revocable, royalty-free license
 to use, reproduce, distribute, copy, create Derivatives of, make modifications to, and generate
 Outputs from the Krea Model. Commercial Use of the Krea Model is permitted under this Agreement
 only if you satisfy the requirements of Section 2.3. Any Commercial Use that does not satisfy
 Section 2.3 requires an Enterprise License from Krea prior to such use.
 2.2 Reservation of Rights. Krea reserves all rights not expressly granted.
 No other licenses are granted, whether by waiver, estoppel, implication, or otherwise.
 2.3 Revenue Threshold for Commercial Use. Commercial Use under this
 Agreement of the Krea Model, Derivatives, or Outputs is permitted only if you (including
 all affiliated entities under common ownership or control) have total company-wide annual
 revenue of less than one million United States dollars ($1,000,000 USD), calculated on a
 trailing twelve-month basis and including all revenue from all sources. If you meet or
 exceed this threshold, you must obtain a separate enterprise license from Krea prior to
 any Commercial Use. If your revenue meets or exceeds this threshold at any time during
 your use of the Krea Model under this Agreement, you must immediately cease Commercial Use
 and contact Krea. You can obtain a commercial license to run Krea models on your own infrastructure, or direct enterprise license inquiries to [email protected] .

 3. DISTRIBUTION REQUIREMENTS
 3.1 Distribution Requirements. If you distribute or make available the Krea
 Model (or any Derivative thereof), or a product or service (including another AI model) that
 contains any of them, you shall (a) provide a copy of this Agreement and require each recipient
 to be bound by the Terms of this Agreement; (b) include "Krea" at the beginning of any such
 AI model name (e.g., "Krea 2 [Your Model Name]"); and (c) retain the following attribution
 notice within a "Notice" text file distributed as part of such copies: "Krea 2 is licensed
 under the Krea 2 Community License Agreement. For more information, visit https://krea.ai/krea-2-licensing."
 3.2 Derivative Distribution Requirements. In the case of distribution of Derivatives
 made by you: (a) your attribution notice must state that you have modified the Krea Model;
 (b) any terms you impose on recipients of your Derivatives must not conflict with this Agreement,
 must not restrict their rights to use the Krea Model under this Agreement, and must include
 warranty and liability protections for Krea that are at least as strong as those in this Agreement;
 and (c) you must not represent that your Derivatives are official Krea products or endorsed
 by Krea, unless Krea authorizes you to do so in writing.
 3.3 No Removal of Notices. You shall not remove, alter, or obscure any copyright
 notices, license terms, attribution notices, or other proprietary markings contained in or
 accompanying the Krea Model.

 4. RESTRICTIONS AND PROHIBITED USES
 4.1 General Restrictions. You shall not, and shall not permit any third party
 to:
 (a) Use the Krea Model, any Derivative, or any Output in violation of applicable law,
 regulation, this Agreement, or the Acceptable Use Policy ;

 (b) Sublicense, sell, lease, or otherwise transfer the Krea Model or any rights therein,
 except as expressly permitted under Section 3 (Distribution Requirements);

 (c) Circumvent or remove any security, usage restrictions, content provenance, or
 watermarking mechanisms in the Krea Model; or

 (d) Use or distribute the Krea Model in any manner that does not comply with applicable
 trade compliance laws and regulations, including United States export control and
 sanctions laws.

 4.2 Content Filtering Requirement. You must implement reasonable and appropriate
 Content Filter measures to detect, prevent, and mitigate the generation or distribution of
 prohibited, harmful, or unlawful content through your deployment of the Krea Model or any Derivative.
 Such measures may include, but are not limited to: (a) open-source content classifiers, such
 as Falconsai/nsfw_image_detection, NudeNet, or CompVis safety checker; (b) commercial content
 moderation APIs, such as Hive Moderation or Microsoft Azure AI Content Safety; (c) manual human
 review processes; and/or (d) any combination of the foregoing or other technically appropriate
 measures.
 The foregoing Content Filters are provided as examples only and do not constitute an
 endorsement, recommendation, or warranty by Krea. Krea is not responsible for the
 accuracy, availability, licensing terms, or performance of any third-party Content
 Filters. You are solely responsible for evaluating and selecting Content Filters
 appropriate to your use case and applicable legal requirements.
 4.3 Content Provenance and AI Disclosure. Where required by applicable law,
 regulation, or platform policy, you must clearly disclose that Outputs were generated using
 artificial intelligence. You are solely responsible for compliance with all applicable content
 provenance, labeling, and disclosure requirements.
 4.4 Acceptable Use Policy Compliance. You must comply with the Acceptable Use Policy , which is incorporated herein by
 reference.

 5. INTELLECTUAL PROPERTY
 5.1 Krea's Ownership. As between you and Krea, Krea retains all right, title,
 and interest in and to the Krea Model, including all intellectual property rights therein.
 Nothing in this Agreement transfers or assigns to you any ownership interest in the Krea Model.
 5.2 Ownership of Derivatives. Subject to Krea's ownership of the underlying
 Krea Model, you own all right, title, and interest in and to any Derivatives that you create,
 including any original contributions, modifications, or improvements made by you. Such ownership
 is subject to and does not limit Krea's rights in the underlying Krea Model or your obligations
 under this Agreement.
 5.3 Outputs. You own all Outputs you generate, subject to your compliance
 with this Agreement. Krea claims no ownership of Outputs. You are solely and exclusively responsible
 for all Outputs, including their content, accuracy, legality, and any and all consequences
 of their use or distribution.
 5.4 Trademarks and Implied Licenses. You may use the Krea name only as set
 forth in Section 3 (Distribution Requirements). No other license or right in any Krea intellectual
 property is granted or implied.

 6. DISCLAIMER OF WARRANTIES
 Unless required by applicable law, the Krea Model is provided "as is" and "with all
 faults" without warranty of any kind, express or implied, including but not limited to the
 warranties of merchantability, fitness for a particular purpose, title, non-infringement,
 or accuracy. Krea does not warrant that the Krea Model will meet your requirements, that
 the operation of the Krea Model will be uninterrupted or error-free, or that defects in
 the Krea Model will be corrected.
 Krea makes no representations or warranties regarding the accuracy, reliability,
 completeness, or quality of any Outputs generated by the Krea Model. You acknowledge that
 Outputs may contain errors, inaccuracies, biases, content that infringes or
 misappropriates third-party intellectual property or other rights, or objectionable
 content, and you assume all risk associated with your use of any Outputs. You are solely
 responsible for determining the appropriateness of using the Krea Model and assume all
 risks associated with your use of the Krea Model and any Outputs.

 7. LIMITATION OF LIABILITY
 To the maximum extent permitted by applicable law, in no event shall Krea, its affiliates,
 officers, directors, employees, agents, licensors, or suppliers be liable for any
 indirect, incidental, special, consequential, punitive, or exemplary damages, including
 but not limited to damages for loss of profits, goodwill, use, data, or other intangible
 losses, arising out of or in connection with this Agreement or your use of or inability to
 use the Krea Model, regardless of the theory of liability (contract, tort, products
 liability, strict liability, warranty or otherwise) and even if Krea has been advised of
 the possibility of such damages. The limitations of liability set forth in this section
 shall apply notwithstanding any failure of essential purpose of any limited remedy.

 8. INDEMNIFICATION
 You will indemnify, defend, and hold harmless Krea and its affiliates, officers,
 directors, employees, agents, licensors, and suppliers from and against any and all
 claims, demands, actions, suits, proceedings, losses, damages, liabilities, costs, and
 expenses (including reasonable attorneys' fees and court costs) arising out of or in
 connection with: (a) your access to, use, deployment, or distribution of the Krea Model,
 any Derivative, or any Output; (b) any Derivative created by you or any Output generated
 by you, including any claim arising from the content, accuracy, or legality of such
 Output; (c) your breach of this Agreement, including your failure to implement content
 filters where required (d) your violation of any applicable law, regulation, or
 third-party right; and (e) any claim that your use of the Krea Model, any Derivative, or
 any Output infringes, misappropriates, or otherwise violates any intellectual property,
 privacy, publicity, or other right of any third party.
 Krea reserves the right, at your expense, to assume the exclusive defense and control of
 any matter subject to indemnification by you, and you agree to cooperate with Krea's
 defense of such claims. You shall not settle any claim without Krea's prior written
 consent.
 For the avoidance of doubt, Krea has no obligation to indemnify, defend, or hold harmless
 you or any third party for any claim, loss, or liability arising from or related to the
 Krea Model, any Derivative, any Output, or this Agreement. All indemnification obligations
 under this Agreement run solely from you to Krea.

 9. TERMINATION
 9.1 Termination for Breach. This Agreement and all rights granted hereunder
 will terminate automatically and immediately upon any breach by you of any term or condition
 of this Agreement.
 9.2 Termination for Convenience. Krea may terminate this Agreement or any
 rights granted to you under this Agreement for any reason upon thirty (30) days' prior written
 or electronic notice to you.
 9.3 Litigation Termination. If you bring any legal claim or initiate any legal
 proceeding (including any cross-claim or counterclaim) against Krea or any other person or
 entity arising out of or relating to the Krea Model, any Derivative, any Output, or this Agreement,
 all licenses granted to you under this Agreement will automatically terminate as of the date
 such claim or proceeding is filed.
 9.4 Effect of Termination. Upon termination of this Agreement for any reason,
 you must immediately cease all use of the Krea Model and any Derivatives, and destroy all copies
 of the Krea Model and any Derivatives in your possession or control. Termination shall not
 relieve you of any obligations accrued prior to termination, including indemnification obligations.
 9.5 Survival. Sections 1, 4, 5, 6, 7, 8, 9.4, 9.5, and 10 shall survive any
 termination or expiration of this Agreement.

 10. GENERAL
 10.1 Governing Law. This Agreement shall be governed by and construed in accordance
 with the laws of the State of Delaware, United States of America, without regard to its conflict
 of laws principles.
 10.2 Entire Agreement. This Agreement, together with the Acceptable Use Policy
 incorporated herein by reference, constitutes the entire agreement between you and Krea with
 respect to the subject matter hereof and supersedes all prior or contemporaneous communications,
 representations, or agreements, whether oral or written.
 10.3 Severability and Waiver. If any provision of this Agreement is held invalid
 or unenforceable, the remaining provisions continue in full force and effect. Krea's failure
 to exercise or enforce any right or provision of this Agreement will not operate as a waiver
 of such right or provision.

```

### `NOTICE` (verbatim)
Source: https://huggingface.co/Vaelico/Wulver/blob/main/NOTICE

```text
Krea 2 - Wulver (v0.5; the v0.1 beta files are also in this repository)

This model is a modified version (full fine-tune / Derivative) of the Krea 2 model by Krea.

Krea 2 is licensed under the Krea 2 Community License Agreement. For more information, visit https://krea.ai/krea-2-licensing.

Modifications (v0.5): full-parameter fine-tune of Krea 2 Raw on a curated anthro/furry/kemono/anime dataset with multi-format captions and artist tokens (13 epochs at 512 px, the last one with a learning-rate anneal, followed by an artist pass at 512 px and a final curated pass at 1024 px). The Turbo files merge the official Krea 2 Turbo LoRA by Krea into these weights at strength 1.0. The fp8, int8 ConvRot and W4A8 ConvRot files are format conversions of the same weights.

Modifications (v0.1): full-parameter fine-tune of Krea 2 Raw on a curated anthro/furry/kemono/anime dataset with multi-format captions; the Turbo files merge the official Krea 2 Turbo LoRA at a tuned strength.

Weights, text encoder and VAE architecture unchanged.

This Derivative is distributed under the same Krea 2 Community License Agreement (see LICENSE.md), including its Acceptable Use Policy (https://www.krea.ai/krea-2-use-policy). Recipients are bound by that Agreement. Not affiliated with or endorsed by Krea.

```

### Model card: License section (verbatim)

```text
This is a modified version of the **Krea 2** model by Krea.
Krea 2 is licensed under the [Krea 2 Community License Agreement](https://krea.ai/krea-2-licensing) —
by using this model you agree to its terms (including the [Acceptable Use Policy](https://www.krea.ai/krea-2-use-policy)).
The full license text is included as `LICENSE.md` and the attribution notice as `NOTICE` in this repository.
Not affiliated with or endorsed by Krea.

<div align="center">
  <img src="assets/vaelico-logo.png" width="40" alt="Vaelico"><br>
  <em>by Vaelico — generate online shortly at <a href="https://vaelico.ai">vaelico.ai</a></em>
</div>
```

## Family `desert-ant-labs/clear`

- Representative repo: https://huggingface.co/desert-ant-labs/clear (12,107 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: https://license.desertant.com/
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

### Model card: License section (verbatim)

```text
[Desert Ant Labs Source-Available License](https://license.desertant.com/). Free for most
apps, and a commercial license is required at scale. Full terms are at the link.
Licensing: <licensing@desertant.com>.

Third-party notices for the weights: [`THIRD_PARTY_NOTICES.md`](https://huggingface.co/desert-ant-labs/clear/blob/main/THIRD_PARTY_NOTICES.md).
```

