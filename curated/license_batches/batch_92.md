# License batch 92 (2026-12-15)

> For each model family below, classify into tiers A-E per 03_license_tiers.md (strict policy: debatable cases take the more conservative tier with a treatment_note). For each, output YAML: family, license_name, tier, conditions (list: mau_cap, attribution, naming_restriction, aup, maas_restriction, region_exclusion, output_use_restriction, copyleft_scope, non_commercial), the verbatim clause (<= 2 sentences) driving each condition, effective use-case verdicts (internal_tool, saas, on_device, finetune_redistribute, api_resale: allowed / conditional / prohibited / unclear), treatment_note, and confidence. Mark anything ambiguous E.

## Family `iapp/openthai2.1-asr-streaming-20261202`

- Representative repo: https://huggingface.co/iapp/OpenThai2.1-ASR-Streaming-20261202 (2,563 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: LICENSE
- Gated: no

### `LICENSE` (verbatim)
Source: https://huggingface.co/iapp/OpenThai2.1-ASR-Streaming-20261202/blob/main/LICENSE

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

## Family `somosnlp-hackathon-2022/paraphrase-spanish-distilroberta`

- Representative repo: https://huggingface.co/somosnlp-hackathon-2022/paraphrase-spanish-distilroberta (2,556 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `nvidia/cuda-autocomplete`

- Representative repo: https://huggingface.co/nvidia/CUDA-Autocomplete (2,555 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

### Model card: License section (verbatim)

```text
Use of this model is governed by the [NVIDIA Open Model License Agreement](https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/).

Additional Information.For Qwen2.5-Coder-7B, [Apache License, Version 2.0](https://huggingface.co/Qwen/Qwen2.5-Coder-7B/blob/main/LICENSE).
```

## Family `acon96/home-functiongemma`

- Representative repo: https://huggingface.co/acon96/Home-FunctionGemma-270m (2,552 downloads)
- Other repos: none
- HF license tags in family: gemma
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

### Model card: License section (verbatim)

```text
The model is licensed under the Gemma license as it is a fine-tuning of the FunctionGemma model.
```

## Family `chendelong/directsam-1800px-0424`

- Representative repo: https://huggingface.co/chendelong/DirectSAM-1800px-0424 (2,526 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `nvidia/cosmos-h-surgical`

- Representative repo: https://huggingface.co/nvidia/Cosmos-H-Surgical (2,525 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: https://github.com/OpenMDW/OpenMDW/blob/main/1.1/LICENSE.OpenMDW-1.1
- Gated: no

### `LICENSE` (verbatim)
Source: https://huggingface.co/nvidia/Cosmos-H-Surgical/blob/main/LICENSE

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

### `LICENSE.weights` (verbatim)
Source: https://huggingface.co/nvidia/Cosmos-H-Surgical/blob/main/LICENSE.weights

```text
# Cosmos-H-Surgical Model Weights License

The Cosmos-H-Surgical v0.3.1 model weights are provided under
OpenMDW License Agreement, version 1.1 (OpenMDW-1.1).

Full license text: [LICENSE](LICENSE)

Official license source:
https://github.com/OpenMDW/OpenMDW/blob/main/1.1/LICENSE.OpenMDW-1.1

Cosmos 2.5 model artifacts and their applicable terms remain available from
the `cosmos-2.5` release branch.

```

### `NOTICE` (verbatim)
Source: https://huggingface.co/nvidia/Cosmos-H-Surgical/blob/main/NOTICE

```text
Cosmos-H-Surgical

Copyright (c) 2026 NVIDIA CORPORATION & AFFILIATES.

Cosmos-H-Surgical 0.3.1 uses NVIDIA Cosmos Framework as an external,
commit-pinned dependency. Cosmos Framework is provided under OpenMDW-1.1 and
retains its own copyright, origin, and third-party notices:

  Source: https://github.com/NVIDIA/cosmos-framework
  Revision: ed8287fd7477113f8ac4f6b84290514d55cf0cdc
  License: OpenMDW-1.1

Project-owned files and the Cosmos-H-Surgical v0.3.1 model weights, including
the surgical training integration, are provided under OpenMDW-1.1. Installed
Cosmos Framework files are not overwritten.

Third-party attribution information is summarized in ATTRIBUTIONS.md. The
locked dependency graph is recorded in `uv.lock`.

```

### Model card: License section (verbatim)

```text
The model weights and accompanying Cosmos-H-Surgical source code are provided
under [OpenMDW-1.1](LICENSE). The official license source is available from the
[OpenMDW repository](https://github.com/OpenMDW/OpenMDW/blob/main/1.1/LICENSE.OpenMDW-1.1).
Third-party software and upstream model components remain subject to their own
license terms.
```

## Family `bappi/qwen2.5-coder`

- Representative repo: https://huggingface.co/bappi/Qwen2.5-Coder-3B-Uncensored (2,487 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `john6666/big-lust-v16-sdxl`

- Representative repo: https://huggingface.co/John6666/big-lust-v16-sdxl (2,471 downloads)
- Other repos: none
- HF license tags in family: creativeml-openrail-m
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `openchat/openchat-3.5-0106-gemma`

- Representative repo: https://huggingface.co/openchat/openchat-3.5-0106-gemma (2,462 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: https://ai.google.dev/gemma/terms
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `nvidia/cosmos-h-dreams`

- Representative repo: https://huggingface.co/nvidia/Cosmos-H-Dreams (2,455 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
- Gated: no

### `LICENSE` (verbatim)
Source: https://huggingface.co/nvidia/Cosmos-H-Dreams/blob/main/LICENSE

```text
NVIDIA Open Model License Agreement

IMPORTANT NOTICE – PLEASE READ AND AGREE BEFORE USING THE NVIDIA MODELS.

Last Modified: October 24, 2025

This NVIDIA Open Model License Agreement (the "Agreement") is a legal
agreement between the Legal Entity You represent, or if no entity is
identified, You and NVIDIA Corporation and its Affiliates ("NVIDIA") and
governs Your use of the Models that NVIDIA provides to You under this
Agreement. NVIDIA and You are each a "party" and collectively the "parties."

NVIDIA models released under this Agreement are intended to be used
permissively and enable the further development of AI technologies. Subject
to the terms of this Agreement, NVIDIA confirms that:

  * Models are commercially usable.
  * You are free to create and distribute Derivative Models.
  * NVIDIA does not claim ownership to any outputs generated using the
    Models or Derivative Models.

By using, reproducing, modifying, distributing, performing or displaying any
portion or element of the Model or Derivative Model, or otherwise accepting
the terms of this Agreement, you agree to be bound by this Agreement.


1. Definitions.

   The following definitions apply to this Agreement:

   1.1 "Derivative Model" means all (a) modifications to the Model,
       (b) works based on the Model, and (c) any other derivative works of
       the Model. An output is not a Derivative Model.

   1.2 "Legal Entity" means the union of the acting entity and all other
       entities that control, are controlled by, or are under common control
       with that entity. For the purposes of this definition, "control"
       means (a) the power, direct or indirect, to cause the direction or
       management of such entity, whether by contract or otherwise, or
       (b) ownership of fifty percent (50%) or more of the outstanding
       shares, or (c) beneficial ownership of such entity.

   1.3 "Model" means the machine learning model, software, checkpoints,
       learnt weights, algorithms, parameters, configuration files and
       documentation shared under this Agreement.

   1.4 "NVIDIA Cosmos Model" means a multimodal Model shared under this
       Agreement.

   1.5 "Special-Purpose Model" means a Model that is only competent in a
       narrow set of purpose-specific tasks and should not be used for
       unintended or general-purpose applications.

   1.6 "You" or "Your" means an individual or Legal Entity exercising
       permissions granted by this Agreement.


2. Conditions for Use, License Grant, AI Ethics and IP Ownership.

   2.1 Conditions for Use. The Model and any Derivative Model are subject to
       additional terms as described in Section 2 and Section 3 of this
       Agreement and govern Your use. If You institute copyright or patent
       litigation against any entity (including a cross-claim or counterclaim
       in a lawsuit) alleging that the Model or a Derivative Model
       constitutes direct or contributory copyright or patent infringement,
       then any licenses granted to You under this Agreement for that Model
       or Derivative Model will terminate as of the date such litigation is
       filed. If You bypass, disable, reduce the efficacy of, or circumvent
       any technical limitation, safety guardrail or associated safety
       guardrail hyperparameter, encryption, security, digital rights
       management, or authentication mechanism (collectively "Guardrail")
       contained in the Model without a substantially similar Guardrail
       appropriate for your use case, your rights under this Agreement will
       automatically terminate. NVIDIA may indicate in relevant documentation
       that a Model is a Special-Purpose Model. NVIDIA may update this
       Agreement to comply with legal and regulatory requirements at any time
       and You agree to either comply with any updated license or cease Your
       copying, use, and distribution of the Model and any Derivative Model.

   2.2 License Grant. The rights granted herein are explicitly conditioned on
       Your full compliance with the terms of this Agreement. Subject to the
       terms and conditions of this Agreement, NVIDIA hereby grants to You a
       perpetual, worldwide, non-exclusive, no-charge, royalty-free,
       revocable (as stated in Section 2.1) license to publicly perform,
       publicly display, reproduce, use, create derivative works of, make,
       have made, sell, offer for sale, distribute (through multiple tiers of
       distribution) and import the Model.

   2.3 AI Ethics. Use of the Models under the Agreement must be consistent
       with NVIDIA's Trustworthy AI terms found at
       https://www.nvidia.com/en-us/agreements/trustworthy-ai/terms/.

   2.4 NVIDIA owns the Model and any Derivative Models created by NVIDIA.
       Subject to NVIDIA's underlying ownership rights in the Model or its
       Derivative Models, You are and will be the owner of Your Derivative
       Models. NVIDIA claims no ownership rights in outputs. You are
       responsible for outputs and their subsequent uses. Except as expressly
       granted in this Agreement, (a) NVIDIA reserves all rights, interests
       and remedies in connection with the Model and (b) no other license or
       right is granted to you by implication, estoppel or otherwise.


3. Redistribution.

   You may reproduce and distribute copies of the Model or Derivative Models
   thereof in any medium, with or without modifications, provided that You
   meet the following conditions:

   3.1 If you distribute the Model, You must give any other recipients of the
       Model a copy of this Agreement and include the following attribution
       notice within a "Notice" text file with such copies: "Licensed by
       NVIDIA Corporation under the NVIDIA Open Model License";

   3.2 If you distribute or make available a NVIDIA Cosmos Model, or a
       product or service (including an AI model) that contains or uses a
       NVIDIA Cosmos Model, use a NVIDIA Cosmos Model to create a Derivative
       Model, or use a NVIDIA Cosmos Model or its outputs to create, train,
       fine tune, or otherwise improve an AI model, you will include "Built
       on NVIDIA Cosmos" on a related website, user interface, blogpost,
       about page, or product documentation; and

   3.3 You may add Your own copyright statement to Your modifications and may
       provide additional or different license terms and conditions for use,
       reproduction, or distribution of Your modifications, or for any such
       Derivative Models as a whole, provided Your use, reproduction, and
       distribution of the Model otherwise complies with the conditions
       stated in this Agreement.


4. Separate Components.

   The Models may include or be distributed with components provided with
   separate legal notices or terms that accompany the components, such as an
   Open Source Software License or other third-party license. The components
   are subject to the applicable other licenses, including any proprietary
   notices, disclaimers, requirements and extended use rights; except that
   this Agreement will prevail regarding the use of third-party Open Source
   Software License, unless a third-party Open Source Software License
   requires its license terms to prevail. "Open Source Software License"
   means any software, data or documentation subject to any license
   identified as an open source license by the Open Source Initiative
   (https://opensource.org), Free Software Foundation (https://www.fsf.org)
   or other similar open source organization or listed by the Software
   Package Data Exchange (SPDX) Workgroup under the Linux Foundation
   (https://www.spdx.org).


5. Trademarks.

   This Agreement does not grant permission to use the trade names,
   trademarks, service marks, or product names of NVIDIA, except as required
   for reasonable and customary use in describing the origin of the Model and
   reproducing the content of the "Notice" text file.


6. Disclaimer of Warranty.

   UNLESS REQUIRED BY APPLICABLE LAW OR AGREED TO IN WRITING, NVIDIA
   PROVIDES THE MODEL ON AN "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS
   OF ANY KIND, EITHER EXPRESS OR IMPLIED, INCLUDING, WITHOUT LIMITATION, ANY
   WARRANTIES OR CONDITIONS OF TITLE, NON-INFRINGEMENT, MERCHANTABILITY, OR
   FITNESS FOR A PARTICULAR PURPOSE. YOU ARE SOLELY RESPONSIBLE FOR REVIEWING
   MODEL DOCUMENTATION, INCLUDING ANY SPECIAL-PURPOSE MODEL LIMITATIONS, AND
   DETERMINING THE APPROPRIATENESS OF USING OR REDISTRIBUTING THE MODEL,
   DERIVATIVE MODELS AND OUTPUTS. YOU ASSUME ANY RISKS ASSOCIATED WITH YOUR
   EXERCISE OF PERMISSIONS UNDER THIS AGREEMENT.


7. Limitation of Liability.

   IN NO EVENT AND UNDER NO LEGAL THEORY, WHETHER IN TORT (INCLUDING
   NEGLIGENCE), CONTRACT, OR OTHERWISE, UNLESS REQUIRED BY APPLICABLE LAW
   (SUCH AS DELIBERATE AND GROSSLY NEGLIGENT ACTS) OR AGREED TO IN WRITING,
   WILL NVIDIA BE LIABLE TO YOU FOR DAMAGES, INCLUDING ANY DIRECT, INDIRECT,
   SPECIAL, INCIDENTAL, OR CONSEQUENTIAL DAMAGES OF ANY CHARACTER ARISING AS
   A RESULT OF THIS AGREEMENT OR OUT OF THE USE OR INABILITY TO USE THE
   MODEL, DERIVATIVE MODELS OR OUTPUTS (INCLUDING BUT NOT LIMITED TO DAMAGES
   FOR LOSS OF GOODWILL, WORK STOPPAGE, COMPUTER FAILURE OR MALFUNCTION, OR
   ANY AND ALL OTHER COMMERCIAL DAMAGES OR LOSSES), EVEN IF NVIDIA HAS BEEN
   ADVISED OF THE POSSIBILITY OF SUCH DAMAGES.


8. Indemnity.

   You will indemnify and hold harmless NVIDIA from and against any claim by
   any third party arising out of or related to your use or distribution of
   the Model, Derivative Models or outputs.


9. Feedback.

   NVIDIA appreciates your feedback, and You agree that NVIDIA may use it
   without restriction or compensation to You.


10. Governing Law.

    This Agreement will be governed in all respects by the laws of the United
    States and the laws of the State of Delaware, without regard to conflict
    of laws principles or the United Nations Convention on Contracts for the
    International Sale of Goods. The state and federal courts residing in
    Santa Clara County, California will have exclusive jurisdiction over any
    dispute or claim arising out of or related to this Agreement, and the
    parties irrevocably consent to personal jurisdiction and venue in those
    courts; except that, either party may apply for injunctive remedies or an
    equivalent type of urgent legal relief in any jurisdiction.


11. Trade and Compliance.

    You agree to comply with all applicable export, import, trade and
    economic sanctions laws and regulations, as amended, including without
    limitation U.S. Export Administration Regulations and Office of Foreign
    Assets Control regulations. These laws include restrictions on
    destinations, end-users and end-use.


Version Release Date: October 24, 2025

Source: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/

Copyright (c) NVIDIA Corporation. All rights reserved.

```

### Model card: License section (verbatim)

```text
Use of this model is governed by the [NVIDIA Open Model License Agreement](https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/).
```

