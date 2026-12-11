# License batch 86 (2026-12-11)

> For each model family below, classify into tiers A-E per 03_license_tiers.md (strict policy: debatable cases take the more conservative tier with a treatment_note). For each, output YAML: family, license_name, tier, conditions (list: mau_cap, attribution, naming_restriction, aup, maas_restriction, region_exclusion, output_use_restriction, copyleft_scope, non_commercial), the verbatim clause (<= 2 sentences) driving each condition, effective use-case verdicts (internal_tool, saas, on_device, finetune_redistribute, api_resale: allowed / conditional / prohibited / unclear), treatment_note, and confidence. Mark anything ambiguous E.

## Family `nvidia/cosmos-h-dreams`

- Representative repo: https://huggingface.co/nvidia/Cosmos-H-Dreams (2,456 downloads)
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

## Family `nvidia/segformer-b1-finetuned-cityscapes-1024-1024`

- Representative repo: https://huggingface.co/nvidia/segformer-b1-finetuned-cityscapes-1024-1024 (2,407 downloads)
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

## Family `liquidai/lfm2-colbert`

- Representative repo: https://huggingface.co/LiquidAI/LFM2-ColBERT-350M (2,370 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: LICENSE
- Gated: no

### `LICENSE` (verbatim)
Source: https://huggingface.co/LiquidAI/LFM2-ColBERT-350M/blob/main/LICENSE

```text
LFM Open License v1.0 

TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

1. Definitions.

"License" shall mean the terms and conditions for use, reproduction, and distribution as defined by this document.

"Licensor" shall mean Liquid AI, Inc.

"Legal Entity" shall mean the union of the acting entity and all other entities that control, are controlled by, or are under common control with that entity. For the purposes of this definition, "control" means (i) the power, direct or indirect, to cause the direction or management of such entity, whether by contract or otherwise, or (ii) ownership of fifty percent (50%) or more of the outstanding shares, or (iii) beneficial ownership of such entity.

"You" (or "Your") shall mean an individual or Legal Entity exercising permissions granted by this License.

"Source" form shall mean the preferred form for making modifications, including but not limited to software source code, documentation source, and configuration files.

"Object" form shall mean any form resulting from mechanical transformation or translation of a Source form, including but not limited to compiled object code, generated documentation, and conversions to other media types.

"Work" shall mean the work of authorship, whether in Source or Object form, made available under the License, as indicated by a copyright notice that is included in or attached to the work.

"Derivative Works" shall mean any work, whether in Source or Object form, that is based on (or derived from) the Work and for which the editorial revisions, annotations, elaborations, or other modifications represent, as a whole, an original work of authorship. For the purposes of this License, Derivative Works shall not include works that remain separable from, or merely link (or bind by name) to the interfaces of, the Work and Derivative Works thereof.

"Contribution" shall mean any work of authorship, including the original version of the Work and any modifications or additions to that Work or Derivative Works thereof, that is intentionally submitted to Licensor for inclusion in the Work by the copyright owner or by an individual or Legal Entity authorized to submit on behalf of the copyright owner. For the purposes of this definition, "submitted" means any form of electronic, verbal, or written communication sent to the Licensor or its representatives, including but not limited to communication on electronic mailing lists, source code control systems, and issue tracking systems that are managed by, or on behalf of, the Licensor for the purpose of discussing and improving the Work, but excluding communication that is conspicuously marked or otherwise designated in writing by the copyright owner as "Not a Contribution."

"Contributor" shall mean Licensor and any individual or Legal Entity on behalf of whom a Contribution has been received by Licensor and subsequently incorporated within the Work.

"Commercial Use" shall mean any use of the Work for direct or indirect commercial advantage or monetary compensation.

"Qualified Non-Profit Organization" shall mean a Legal Entity that is organized and operated exclusively for religious, charitable, scientific, testing for public safety, literary, or educational purposes, and which is exempt from federal income tax under Section 501(c)(3) of the United States Internal Revenue Code of 1986, as amended, or any equivalent non-profit or charitable organization in a foreign jurisdiction.

"Non-Commercial or Research Purposes" shall mean purposes that do not involve any use of the Work or a Derivative Work for Commercial Use.

"Threshold" shall mean annual revenue of 10 million United States dollars ($10,000,000) or more.

2. Grant of Copyright License. Subject to the terms and conditions of this License, including the Commercial Use limitation set forth in Section 5, each Contributor hereby grants to You a perpetual, worldwide, non-exclusive, no-charge, royalty-free, irrevocable copyright license to reproduce, prepare Derivative Works of, publicly display, publicly perform, sublicense, and distribute the Work and such Derivative Works in Source or Object form.

3. Grant of Patent License. Subject to the terms and conditions of this License, including the Commercial Use limitation set forth in Section 5, each Contributor hereby grants to You a perpetual, worldwide, non-exclusive, no-charge, royalty-free, irrevocable (except as stated in this section) patent license to make, have made, use, offer to sell, sell, import, and otherwise transfer the Work, where such license applies only to those patent claims licensable by such Contributor that are necessarily infringed by their Contribution(s) alone or by combination of their Contribution(s) with the Work to which such Contribution(s) was submitted. If You institute patent litigation against any entity (including a cross-claim or counterclaim in a lawsuit) alleging that the Work or a Contribution incorporated within the Work constitutes direct or contributory patent infringement, then any patent licenses granted to You under this License for that Work shall terminate as of the date such litigation is filed.

4. Redistribution. You may reproduce and distribute copies of the Work or Derivative Works thereof in any medium, with or without modifications, and in Source or Object form, provided that You meet the following conditions:

(a) You must give any other recipients of the Work or Derivative Works a copy of this License; and

(b) You must cause any modified files to carry prominent notices stating that You changed the files; and

(c) You must retain, in the Source form of any Derivative Works that You distribute, all copyright, patent, trademark, and attribution notices from the Source form of the Work, excluding those notices that do not pertain to any part of the Derivative Works; and

(d) If the Work includes a "NOTICE" text file as part of its distribution, then any Derivative Works that You distribute must include a readable copy of the attribution notices contained within such NOTICE file, excluding those notices that do not pertain to any part of the Derivative Works, in at least one of the following places: within a NOTICE text file distributed as part of the Derivative Works; within the Source form or documentation, if provided along with the Derivative Works; or, within a display generated by the Derivative Works, if and wherever such third-party notices normally appear. The contents of the NOTICE file are for informational purposes only and do not modify the License. You may add Your own attribution notices within Derivative Works that You distribute, alongside or as an addendum to the NOTICE text from the Work, provided that such additional attribution notices cannot be construed as modifying the License.

You may add Your own copyright statement to Your modifications and may provide additional or different license terms and conditions for use, reproduction, or distribution of Your modifications, or for any such Derivative Works as a whole, provided Your use, reproduction, and distribution of the Work otherwise complies with the conditions stated in this License.

5. Commercial Use Limitation.

(a) The rights granted under this License for Commercial Use are conditioned upon You or Your Legal Entity not exceeding the Threshold.

(b) Any Commercial Use of the Work or a Derivative Work by a Legal Entity that exceeds the Threshold is not licensed under this Agreement.

(c) The Threshold shall not apply to a Qualified Non-Profit Organization's use of the Work or a Derivative Work for Non-Commercial or Research Purposes.

6. Submission of Contributions. Unless You explicitly state otherwise, any Contribution intentionally submitted for inclusion in the Work by You to the Licensor shall be under the terms and conditions of this License, without any additional terms or conditions. Notwithstanding the above, nothing herein shall supersede or modify the terms of any separate license agreement you may have executed with Licensor regarding such Contributions.

7. Trademarks. This License does not grant permission to use the trade names, trademarks, service marks, or product names of the Licensor, except for the reasonable and customary use in describing the origin of the Work and reproducing the content of the NOTICE file.

8. Disclaimer of Warranty. Unless required by applicable law or agreed to in writing, Licensor provides the Work (and each Contributor provides its Contributions) on an "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied, including, without limitation, any warranties or conditions of TITLE, NON-INFRINGEMENT, MERCHANTABILITY, or FITNESS FOR A PARTICULAR PURPOSE. You are solely responsible for determining the appropriateness of using or redistributing the Work and assume any risks associated with Your exercise of permissions under this License.

9. Limitation of Liability. In no event and under no legal theory, whether in tort (including negligence), contract, or otherwise, unless required by applicable law (such as deliberate and grossly negligent acts) or agreed to in writing, shall any Contributor be liable to You for damages, including any direct, indirect, special, incidental, or consequential damages of any character arising as a result of this License or out of the use or inability to use the Work (including but not limited to damages for loss of goodwill, work stoppage, computer failure or malfunction, or any and all other commercial damages or losses), even if such Contributor has been advised of the possibility of such damages.

10. Accepting Warranty or Additional Liability. While redistributing the Work or Derivative Works thereof, You may choose to offer, and charge a fee for, acceptance of support, warranty, indemnity, or other liability obligations and/or rights consistent with this License. However, in accepting such obligations, You may act only on Your own behalf and on Your sole responsibility, not on behalf of any other Contributor, and only if You agree to indemnify, defend, and hold each Contributor harmless for any liability incurred by, or claims asserted against, such Contributor by reason of your accepting any such warranty or additional liability.

11. Termination. This License will terminate automatically and immediately if You fail to comply with any of its terms and conditions. Upon termination, You must cease all use of the Work and any Derivative Works and delete all copies in Your possession.

END OF TERMS AND CONDITIONS
```

## Family `valurank/minilm-l6-keyword-extraction`

- Representative repo: https://huggingface.co/valurank/MiniLM-L6-Keyword-Extraction (2,365 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

### `LICENSE` (verbatim)
Source: https://huggingface.co/valurank/MiniLM-L6-Keyword-Extraction/blob/main/LICENSE

```text
MICROSOFT REFERENCE SOURCE LICENSE (MS-RSL)

This license governs use of the accompanying software. If you use the software, you accept this license. If you do not accept the license, do not use the software.

1. Definitions
The terms "reproduce," "reproduction" and "distribution" have the same meaning here as under U.S. copyright law.

"You" means the licensee of the software.

"Your company" means the company you worked for when you downloaded the software.

"Reference use" means use of the software within your company as a reference, in read only form, for the sole purposes of debugging your products, maintaining your products, or enhancing the interoperability of your products with the software, and specifically excludes the right to distribute the software outside of your company.

"Licensed patents" means any Licensor patent claims which read directly on the software as distributed by the Licensor under this license.

2. Grant of Rights
(A) Copyright Grant- Subject to the terms of this license, the Licensor grants you a non-transferable, non-exclusive, worldwide, royalty-free copyright license to reproduce the software for reference use.

(B) Patent Grant- Subject to the terms of this license, the Licensor grants you a non-transferable, non-exclusive, worldwide, royalty-free patent license under licensed patents for reference use.

3. Limitations
(A) No Trademark License- This license does not grant you any rights to use the Licensor's name, logo, or trademarks.

(B) If you begin patent litigation against the Licensor over patents that you think may apply to the software (including a cross-claim or counterclaim in a lawsuit), your license to the software ends automatically.

(C) The software is licensed "as-is." You bear the risk of using it. The Licensor gives no express warranties, guarantees or conditions. You may have additional consumer rights under your local laws which this license cannot change. To the extent permitted under your local laws, the Licensor excludes the implied warranties of merchantability, fitness for a particular purpose and non-infringement.
```

## Family `tiger-lab/mantis`

- Representative repo: https://huggingface.co/TIGER-Lab/Mantis-8B-siglip-llama3 (1,687 downloads)
- Other repos: TIGER-Lab/Mantis-8B-Idefics2, TIGER-Lab/Mantis-8B-Fuyu, TIGER-Lab/Mantis-8B-clip-llama3
- HF license tags in family: apache-2.0, cc-by-nc-4.0, llama3
- Current atlas tier (pre-audit): A, D, E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `foduucom/stockmarket-pattern-detection-yolov8`

- Representative repo: https://huggingface.co/foduucom/stockmarket-pattern-detection-yolov8 (2,301 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `mbzuai-paris/nile`

- Representative repo: https://huggingface.co/MBZUAI-Paris/Nile-Chat-4B (2,272 downloads)
- Other repos: none
- HF license tags in family: gemma
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

### `notice.txt` (verbatim)
Source: https://huggingface.co/MBZUAI-Paris/Nile-Chat-4B/blob/main/notice.txt

```text
Gemma is provided under and subject to the Gemma Terms of Use found at ai.google.dev/gemma/terms
```

## Family `prahaladha/hima-asr`

- Representative repo: https://huggingface.co/Prahaladha/hima-asr (2,252 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: https://huggingface.co/Prahaladha/hima-asr/blob/main/NOTICE
- Gated: no

### `LICENSE` (verbatim)
Source: https://huggingface.co/Prahaladha/hima-asr/blob/main/LICENSE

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

### `NOTICE` (verbatim)
Source: https://huggingface.co/Prahaladha/hima-asr/blob/main/NOTICE

```text
Hima checkpoints

Copyright 2026 the Hima authors.

What is ours is under the Apache License, Version 2.0 (see the file LICENSE): the code, the bridge,
the vote layer, and the changes that our training made to the weights.

These checkpoints start from two other models. Their terms stay in force for their parts.

1. The ears start from the audio part of Qwen3-ASR-1.7B, which is under the Apache License, Version 2.0.
   The weights were changed by further training.

2. The writer starts from Gemma 3 270M. The weights were changed by further training.
   Gemma is provided under and subject to the Gemma Terms of Use found at ai.google.dev/gemma/terms
   The writer part of every checkpoint here is a Model Derivative under those terms. If you use or pass on a
   checkpoint, the use restrictions in Section 3.2 of those terms apply to you
   (the Gemma Prohibited Use Policy: ai.google.dev/gemma/prohibited_use_policy).

```

### Model card: License section (verbatim)

```text
- **Hima-ASR's own parts** (projector, training changes, inference code): Apache 2.0, see `LICENSE`.
- **Audio encoder**: initialised from Qwen3-ASR-1.7B, Apache 2.0.
- **Text decoder**: initialised from Gemma 3 270M. Gemma is provided under and subject to the Gemma Terms of Use found at
  [ai.google.dev/gemma/terms](https://ai.google.dev/gemma/terms), including its use restrictions. Hima-ASR is a Model Derivative of Gemma,
  so any use or redistribution of Hima-ASR must follow those terms. See `NOTICE`.
```

## Family `deepseek-community/deepseek-vl`

- Representative repo: https://huggingface.co/deepseek-community/deepseek-vl-1.3b-chat (2,204 downloads)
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

## Family `nvidia/ising-calibration-1`

- Representative repo: https://huggingface.co/nvidia/Ising-Calibration-1-35B-A3B (2,159 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
- Gated: no

### `NOTICE` (verbatim)
Source: https://huggingface.co/nvidia/Ising-Calibration-1-35B-A3B/blob/main/NOTICE

```text
NVIDIA Ising Calibration 1 NIM
Copyright (c) 2026 NVIDIA CORPORATION & AFFILIATES. All rights reserved.

This NIM container is governed by the NVIDIA Software License Agreement
and the Product-Specific Terms for NVIDIA AI Products. Use of the model
is governed by the NVIDIA Open Model License.

================================================================================
Third-Party Software Attribution
================================================================================

This product includes a model derived from the following third-party work:

Qwen3.5-35B-A3B
Copyright 2026 Alibaba Cloud
Licensed under the Apache License, Version 2.0
https://huggingface.co/Qwen/Qwen3.5-35B-A3B

A copy of the Apache License, Version 2.0 is included in the file
APACHE-2.0.txt and is also available at:
http://www.apache.org/licenses/LICENSE-2.0

The NVIDIA-Ising-Calibration-1 model is a derivative work of Qwen3.5-35B-A3B,
created through supervised fine-tuning on quantum calibration experiment data.
The model weights and configuration have been modified from the original.

The original model card is available at:
https://huggingface.co/Qwen/Qwen3.5-35B-A3B

```

