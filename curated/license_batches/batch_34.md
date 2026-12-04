# License batch 34 (2026-12-04)

> For each model family below, classify into tiers A-E per 03_license_tiers.md (strict policy: debatable cases take the more conservative tier with a treatment_note). For each, output YAML: family, license_name, tier, conditions (list: mau_cap, attribution, naming_restriction, aup, maas_restriction, region_exclusion, output_use_restriction, copyleft_scope, non_commercial), the verbatim clause (<= 2 sentences) driving each condition, effective use-case verdicts (internal_tool, saas, on_device, finetune_redistribute, api_resale: allowed / conditional / prohibited / unclear), treatment_note, and confidence. Mark anything ambiguous E.

## Family `comfy-org/flux-1-krea-dev`

- Representative repo: https://huggingface.co/Comfy-Org/Flux-1-Krea-Dev (49,982 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: https://huggingface.co/black-forest-labs/FLUX.1-Krea-dev/blob/main/LICENSE.md
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `speech-arena-2025/df-arena`

- Representative repo: https://huggingface.co/Speech-Arena-2025/DF_Arena_1B_V_1 (49,888 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

### `LICENSE.txt` (verbatim)
Source: https://huggingface.co/Speech-Arena-2025/DF_Arena_1B_V_1/blob/main/LICENSE.txt

```text
===========================================

Portions of this software are derived from third-party projects distributed under the MIT License.
These portions remain under their original MIT terms (see Section 1 below).

All original contributions and modifications are provided under a
Non-Commercial License as described in Section 2 below.

For commercial use, a separate commercial license agreement is required (see Section 3).

----------------------------------------------------------------------
Section 1: Upstream Code (MIT License)
----------------------------------------------------------------------

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the “Software”), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in
all copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED “AS IS”, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN
THE SOFTWARE.

----------------------------------------------------------------------
Section 2: Original Contributions (Non-Commercial License)
----------------------------------------------------------------------

Permission is hereby granted to use, copy, modify, and distribute the original
contributions, in source or binary form, for research
and non-commercial purposes only, subject to the following conditions:

1. Any distribution of this software must include this license text in full.
2. Any derivative work must clearly indicate the modifications made and retain
   the non-commercial restriction.
3. No part of this software may be sold, licensed, or used in a commercial
   product or service without prior written permission.
4. Non-commercial use includes academic research, teaching, and personal experimentation.

THE ORIGINAL CONTRIBUTIONS ARE PROVIDED “AS IS” WITHOUT WARRANTY OF ANY KIND,
EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF
MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT.

----------------------------------------------------------------------
Section 3: Commercial Licensing
----------------------------------------------------------------------

Commercial use of this software, including but not limited to use in products,
services, or for-profit research, requires a separate commercial license.

To inquire about commercial licensing, please contact:

Email: ajinkya.kulkarni@idiap.ch

----------------------------------------------------------------------
END OF LICENSE
----------------------------------------------------------------------
```

### Model card: License section (verbatim)

```text
We use a non-commercial license which can be found [here](./LICENSE.txt)
```

## Family `omlab/vlx-seek-1.5`

- Representative repo: https://huggingface.co/omlab/VLX-Seek-1.5-10B (48,913 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: LICENSE
- Gated: no

### `LICENSE` (verbatim)
Source: https://huggingface.co/omlab/VLX-Seek-1.5-10B/blob/main/LICENSE

```text
OmAI Model License v1.0

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

      "License" shall mean the terms and conditions for use, reproduction,
      and distribution as defined by Sections 1 through 11 of this document.

      "Licensor" means Hangzhou OmAI Technology Co., Ltd. ("OmAI").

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

      "Work" means the model weights, checkpoint files, and associated
      configuration files that OmAI identifies as covered by this License in
      the model card or accompanying release documentation. Third-party
      material licensed separately remains subject to its own terms.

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

      For purposes of this License, fine-tunes, quantizations, conversions,
      and merges that modify or incorporate the Work's weights are
      Derivative Works. Using an adapter with the Work is use of the Work.

      "Commercial Use" means exercising rights in the Work or a Derivative
      Work for direct or indirect commercial advantage or monetary
      compensation. It includes use in internal business operations, paid
      products or deployments, and paid hosted services.

      "Annual Revenue" means total worldwide revenue from all activities of
      You or, if You are a Legal Entity, of all entities comprising that
      Legal Entity, for the most recently completed fiscal year. Calculate
      it on a consolidated basis or aggregate revenue and exclude
      transactions between those entities. Before the first completed fiscal
      year, use actual revenue earned to date. Convert amounts to U.S.
      dollars using a recognized exchange rate for the relevant period,
      applied consistently.

   2. Grant of Copyright License. Subject to the terms and conditions of
      this License, including Section 5, each Contributor hereby grants to
      You a perpetual, worldwide, non-exclusive, no-charge, royalty-free,
      irrevocable copyright license, subject to Section 11, to use,
      reproduce, prepare Derivative Works of, publicly display, publicly
      perform, sublicense, and distribute the Work and such Derivative
      Works in Source or Object form.

   3. Grant of Patent License. Subject to the terms and conditions of
      this License, including Section 5, each Contributor hereby grants to
      You a perpetual, worldwide, non-exclusive, no-charge, royalty-free,
      irrevocable patent license, subject to this section and Section 11,
      to make, have made,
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
      comply with Section 5 and meet the following conditions:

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

      Any sublicense or additional terms for a Derivative Work leave Section
      5 applicable to the Work and Derivative Works. Each recipient must
      independently qualify under Section 5 or be covered by a separate
      written agreement with OmAI.

   5. Commercial Use Limitation.

      (a) You may make Commercial Use of the Work or a Derivative Work under
      this License only while Your Annual Revenue is below US$10,000,000. At
      or above US$10,000,000, You must obtain a separate written commercial
      license from OmAI before making or continuing Commercial Use.

      (b) Non-commercial use, including non-commercial research and
      evaluation, is permitted regardless of Annual Revenue. This includes
      non-commercial activities in furtherance of a non-profit organization's
      mission, including research and education. For purposes of this License,
      conducting those activities as part of the organization's internal
      operations does not, by itself, constitute Commercial Use.

      Hosting the Work or a Derivative Work solely to provide free downloads
      under Section 4 is permitted regardless of Annual Revenue. Recipients
      remain subject to this License.

   6. Submission of Contributions. Unless You explicitly state otherwise,
      any Contribution intentionally submitted for inclusion in the Work
      by You to the Licensor shall be under the terms and conditions of
      this License, without any additional terms or conditions.
      Notwithstanding the above, nothing herein shall supersede or modify
      the terms of any separate license agreement you may have executed
      with Licensor regarding such Contributions.

   7. Trademarks. This License does not grant permission to use the trade
      names, trademarks, service marks, or product names of the Licensor,
      except as required for reasonable and customary use in describing the
      origin of the Work and reproducing the content of the NOTICE file.

   8. Disclaimer of Warranty. Unless required by applicable law or
      agreed to in writing, Licensor provides the Work (and each
      Contributor provides its Contributions) on an "AS IS" BASIS,
      WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or
      implied, including, without limitation, any warranties or conditions
      of TITLE, NON-INFRINGEMENT, MERCHANTABILITY, or FITNESS FOR A
      PARTICULAR PURPOSE. You are solely responsible for determining the
      appropriateness of using or redistributing the Work and assume any
      risks associated with Your exercise of permissions under this License.

   9. Limitation of Liability. In no event and under no legal theory,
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

   10. Accepting Warranty or Additional Liability. While redistributing
      the Work or Derivative Works thereof, You may choose to offer,
      and charge a fee for, acceptance of support, warranty, indemnity,
      or other liability obligations and/or rights consistent with this
      License. However, in accepting such obligations, You may act only
      on Your own behalf and on Your sole responsibility, not on behalf
      of any other Contributor, and only if You agree to indemnify,
      defend, and hold each Contributor harmless for any liability
      incurred by, or claims asserted against, such Contributor by reason
      of your accepting any such warranty or additional liability.

   11. Termination.

      Your rights under this License terminate automatically if You fail to
      comply with its terms. Upon termination, You must cease exercising
      those rights and delete all copies of the Work and Derivative Works
      held under this License, except to the extent applicable law requires
      retention. Termination does not affect the rights of recipients who
      received copies in compliance with this License and continue to comply
      with it. Sections 8 through 11 survive termination.

   END OF TERMS AND CONDITIONS
```

## Family `mesolitica/wav2vec2-xls-r`

- Representative repo: https://huggingface.co/mesolitica/wav2vec2-xls-r-300m-mixed (48,701 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `unsloth/gemma-2`

- Representative repo: https://huggingface.co/unsloth/gemma-2-2b-it (15,920 downloads)
- Other repos: unsloth/gemma-2-9b-it, unsloth/gemma-2-2b, unsloth/gemma-2-9b
- HF license tags in family: gemma
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `manjushri/pornworks-real-porn-photo-realistic-nsfw-sdxl-and-pony-chekpoint`

- Representative repo: https://huggingface.co/Manjushri/pornworks-real-porn-photo-realistic-nsfw-sdxl-and-pony-chekpoint (47,443 downloads)
- Other repos: none
- HF license tags in family: openrail++
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `silvermoong/silvermoonmix-anima-evolved`

- Representative repo: https://huggingface.co/silvermoong/SilvermoonMix-Anima-Evolved (47,381 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: LICENSE.md
- Gated: no

### `LICENSE.md` (verbatim)
Source: https://huggingface.co/silvermoong/SilvermoonMix-Anima-Evolved/blob/main/LICENSE.md

```text
CircleStone Labs Non-Commercial License v1.2

CircleStone Labs LLC (“we” or “our” or “Company”) is pleased to make the weights, parameters, and inference code for the CircleStone Models (as defined below) freely available for your non-commercial and non-production use as set forth in this CircleStone Labs Non-Commercial License (“License”).  “Models” includes all model elements, such as weights, algorithms, software, checkpoints, parameters, source code (inference code, evaluation code, and if applicable, fine-tuning code) and any other materials associated with the CircleStone AI models made available by Company under this License, including if any, the technical documentation, manuals, and instructions for the use and operation thereof (individually and collectively, the “CircleStone Models”). Note that we may also make available certain elements of what is included in the definition of “CircleStone Model” under a separate license, such as the inference code, and nothing in this License will be deemed to restrict or limit any other licenses granted by us in such elements.

By downloading, accessing, using, Distributing (as defined below), or creating a Derivative (as defined below) of the CircleStone Model, you agree to the terms of this License. If you do not agree to this License, then you do not have any rights to access, use, Distribute or create a Derivative of the CircleStone Model and you must immediately cease using the CircleStone Model. If you are agreeing to be bound by the terms of this License on behalf of your employer or other entity, you represent and warrant to us that you have full legal authority to bind your employer or such entity to this License. If you do not have the requisite authority, you may not accept the License or access the CircleStone Model on behalf of your employer or other entity.

1. Definitions.
- a. “Derivative”  means any (i) modified version of the CircleStone Model (including but not limited to any customized or fine-tuned version thereof), (ii) work based on the CircleStone Model, including Low-rank Adaptations (“LoRAs”) and textual inversions based on a CircleStone Model, or (iii) any other derivative work thereof. For the avoidance of doubt, Outputs are not considered Derivatives under this License.
- b. “Distribution” or “Distribute” or “Distributing” means providing or making available, by any means, a copy of the CircleStone Models and/or the Derivatives as the case may be, including by making the CircleStone Models and/or the Derivatives available to third-parties on a hosted basis.
- c. “Non-Commercial Purpose” means any of the following uses, but only so far as you do not receive any direct or indirect payment arising from the use of the CircleStone Model, or Derivatives: (i) personal use for research, experimentation, and testing for the benefit of public knowledge, personal study, private entertainment, hobby projects, or otherwise not directly or indirectly connected to any commercial activities, business operations, or employment responsibilities; (ii) internal use by commercial or for-profit entities for testing, evaluation, or non-commercial research and development in a non-production environment; and (iii) use by any charitable organization for charitable purposes, or for testing or evaluation. For clarity, use (a) for revenue-generating activity, (b) in direct interactions with or that has impact on third-party end users, or (c) to train, fine tune, or distill other models for commercial use, in each case, is not a Non-Commercial Purpose.
- d. “Outputs” means any content generated by the operation of the CircleStone Models or Derivatives from an input (such as an image input) or prompt (i.e., text instructions) provided by users. For the avoidance of doubt, Outputs do not include any components of the CircleStone Models, such as any fine-tuned versions of the CircleStone Models, any LoRAs or textual inversions, the weights, or parameters.
- e. “you” or “your” means the individual or entity entering into this License with Company.

2. License Grant.
- a. License. Subject to your compliance with this License, Company grants you a non-exclusive, worldwide, non-transferable, non-sublicensable, revocable, royalty free, and limited license to access, use, create Derivatives of, and Distribute the CircleStone Models and Derivatives solely for your Non-Commercial Purposes. The foregoing license is personal to you, and you may not assign or sublicense this License or any other rights or obligations under this License without Company’s prior written consent; any such assignment or sublicense will be void and will automatically and immediately terminate this License.  Any restrictions set forth herein regarding the CircleStone Model also apply to any Derivative you create or that are created on your behalf.
- b. Non-Commercial Use Only.  You may only access, use, Distribute, or create Derivatives of the CircleStone Model or Derivatives for Non-Commercial Purposes, unless otherwise expressly granted by this License.  If you want to use a CircleStone Model or a Derivative for any purpose that is not expressly authorized under this License, such as for a commercial activity, you must request a license from Company, which Company may grant to you in Company’s sole discretion and which additional use may be subject to a fee, royalty or other revenue share. Please refer to the details in the Model Card if you would like a commercial license.
- c. Selling Derivatives. Persons operating in an individual capacity may sell Derivatives owned or created by them. This includes (i) requiring payment to download model weights, (ii) paid commissions for the creation of Derivatives, whether the resulting model is published publicly or delivered privately to the Commissioner, (iii) collecting donations or payments of any kind for the creation of a Derivative. This right to sell Derivatives extends solely to the model weights, and not to any larger product, tool, or feature which incorporates the Model.
- d. Reserved Rights. The grant of rights expressly set forth in this License are the complete grant of rights to you in the CircleStone Model, and no other licenses are granted, whether by waiver, estoppel, implication, equity, or otherwise except as otherwise agreed in writing by Company. Company and its licensors reserve all rights not expressly granted by this License.
- e. Outputs. We claim no ownership rights in and to the Outputs. You are solely responsible for the Outputs you generate and their subsequent uses in accordance with this License. You may use Outputs for any purpose (including for commercial purposes), except as expressly prohibited herein.
- f. You are solely responsible for your use of all Outputs generated through the Models and/or any Derivatives, including for ensuring that such Outputs are used in a manner that is non-infringing and otherwise compliant with all applicable laws, rules and regulations.

3. Distribution. Subject to this License, you may Distribute copies of the CircleStone Model and/or Derivatives made by you, under the following conditions:
- a. you must make available a copy of this License to third-party recipients of the CircleStone Models and/or Derivatives you Distribute, and specify that any rights to use the CircleStone Models and/or Derivatives shall be directly granted by Company to said third-party recipients pursuant to this License;
- b. you must prominently display the following notice alongside the Distribution of the CircleStone Model or Derivative (such as via a “Notice” text file distributed as part of such CircleStone Model or Derivative) (the “Attribution Notice”):

“The CircleStone Model is licensed by CircleStone Labs LLC under the CircleStone Non-Commercial License. Copyright CircleStone Labs LLC.
IN NO EVENT SHALL CIRCLESTONE LABS LLC BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH USE OF THIS MODEL.”

- c. with respect to each licensee who purchases a commercial license to the Models, you agree that such licensee shall have the right to exercise such commercial license with respect to all Derivatives developed by you pursuant to the same terms and conditions agreed by the Company and such commercial licensee with respect to the Models; provided, that, you will not be entitled to receive any royalty fees, license fees or other remuneration in connection with the commercial licensee’s use of your Derivatives under such commercial license, and you hereby waive all right to receive any consideration in connection therewith;
- d. in the case of Distribution of Derivatives made by you: (i) you must also include in the Attribution Notice a statement that you have modified the applicable CircleStone Model; (ii) any terms and conditions you impose on any third-party recipients relating to Derivatives made by or for you shall neither limit such third-party recipients’ use of the CircleStone Model or any Derivatives made by or for Company in accordance with this License nor conflict with any of its terms and conditions and must include disclaimer of warranties and limitation of liability provisions that are at least as protective of Company as those set forth herein; and (iii) you must not misrepresent or imply, through any means, that the Derivatives made by or for you and/or any modified version of the CircleStone Model you Distribute under your name and responsibility is an official product of the Company or has been endorsed, approved or validated by the Company, unless you are authorized by Company to do so in writing; and

4. Restrictions.  You will not, and will not permit, assist or cause any third party to
- a. use, modify, copy, reproduce, create Derivatives of, or Distribute the CircleStone Model (or any Derivative thereof, or any data produced by the CircleStone Model), in whole or in part, (i) for any commercial or production purposes (with the exception that Outputs may be used commercially as per 2(d)), (ii) in any manner that infringes, misappropriates, or otherwise violates (or is likely to infringe, misappropriate, or otherwise violate) any third party’s legal rights, including rights of publicity or “digital replica” rights, (iii) in any unlawful, fraudulent, defamatory, or abusive activity, (iv) to generate unlawful content, including child sexual abuse material, or non-consensual intimate images; or (v) in any manner that violates any applicable laws, rules, regulations, directives, or governmental requirements;
- b. alter or remove copyright and other proprietary notices which appear on or in any portion of the CircleStone Model;
- c. utilize any equipment, device, software, or other means to circumvent or remove any security or protection used by Company in connection with the CircleStone Model, or to circumvent or remove any usage restrictions, or to enable functionality disabled by CircleStone Model;
- d. offer or impose any terms on the CircleStone Model that alter, restrict, or are inconsistent with the terms of this License; and
- e. directly or indirectly Distribute, export, or otherwise transfer CircleStone Model (i) to any individual, entity, or country prohibited by any applicable U.S. and non-U.S. export control and trade sanctions laws (“Export Laws”); (ii) to anyone on U.S. or non-U.S. government restricted parties lists; (iii) for any purpose prohibited by Export Laws, including nuclear, chemical or biological weapons, or missile technology applications; or (iv) use or download CircleStone Model if you or they are (a) located in a comprehensively sanctioned jurisdiction, (b) currently listed on any U.S. or non-U.S. restricted parties list, or (c) for any purpose prohibited by Export Laws.

5. DISCLAIMERS.  THE CIRCLESTONE MODELS ARE PROVIDED “AS IS” AND “WITH ALL FAULTS” WITH NO WARRANTY OF ANY KIND, EXPRESS OR IMPLIED. COMPANY EXPRESSLY DISCLAIMS ALL REPRESENTATIONS AND WARRANTIES, EXPRESS OR IMPLIED, WHETHER BY STATUTE, CUSTOM, USAGE OR OTHERWISE AS TO ANY MATTERS RELATED TO THE CIRCLESTONE MODELS, INCLUDING BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE, TITLE, SATISFACTORY QUALITY, OR NON-INFRINGEMENT. COMPANY MAKES NO WARRANTIES OR REPRESENTATIONS THAT THE CIRCLESTONE MODELS WILL BE ERROR FREE OR FREE OF VIRUSES OR OTHER HARMFUL COMPONENTS, OR PRODUCE ANY PARTICULAR RESULTS.

6. LIMITATION OF LIABILITY.  TO THE FULLEST EXTENT PERMITTED BY LAW, IN NO EVENT WILL COMPANY BE LIABLE TO YOU OR YOUR EMPLOYEES, AFFILIATES, USERS, OFFICERS OR DIRECTORS (A) UNDER ANY THEORY OF LIABILITY, WHETHER BASED IN CONTRACT, TORT, NEGLIGENCE, STRICT LIABILITY, WARRANTY, OR OTHERWISE UNDER THIS LICENSE, OR (B) FOR ANY INDIRECT, CONSEQUENTIAL, EXEMPLARY, INCIDENTAL, PUNITIVE OR SPECIAL DAMAGES OR LOST PROFITS, EVEN IF COMPANY HAS BEEN ADVISED OF THE POSSIBILITY OF SUCH DAMAGES. THE CIRCLESTONE MODELS, THEIR CONSTITUENT COMPONENTS, AND ANY OUTPUT (COLLECTIVELY, “MODEL MATERIALS”) ARE NOT DESIGNED OR INTENDED FOR USE IN ANY APPLICATION OR SITUATION WHERE FAILURE OR FAULT OF THE MODEL MATERIALS COULD REASONABLY BE ANTICIPATED TO LEAD TO SERIOUS INJURY OF ANY PERSON, INCLUDING POTENTIAL DISCRIMINATION OR VIOLATION OF AN INDIVIDUAL’S PRIVACY RIGHTS, OR TO SEVERE PHYSICAL, PROPERTY, OR ENVIRONMENTAL DAMAGE (EACH, A “HIGH-RISK USE”). IF YOU ELECT TO USE ANY OF THE MODEL MATERIALS FOR A HIGH-RISK USE, YOU DO SO AT YOUR OWN RISK. YOU AGREE TO DESIGN AND IMPLEMENT APPROPRIATE DECISION-MAKING AND RISK-MITIGATION PROCEDURES AND POLICIES IN CONNECTION WITH A HIGH-RISK USE SUCH THAT EVEN IF THERE IS A FAILURE OR FAULT IN ANY OF THE MODEL MATERIALS, THE SAFETY OF PERSONS OR PROPERTY AFFECTED BY THE ACTIVITY STAYS AT A LEVEL THAT IS REASONABLE, APPROPRIATE, AND LAWFUL FOR THE FIELD OF THE HIGH-RISK USE.

7. INDEMNIFICATION. You will indemnify, defend and hold harmless Company and our subsidiaries and affiliates, and each of our respective shareholders, directors, officers, employees, agents, successors, and assigns (collectively, the “Company Parties”) from and against any losses, liabilities, damages, fines, penalties, and expenses (including reasonable attorneys’ fees) incurred by any Company Party in connection with any claim, demand, allegation, lawsuit, proceeding, or investigation (collectively, “Claims”) arising out of or related to  (a) your access to or use of the CircleStone Models (including in connection with any Output, results or data generated from such access or use), including any High-Risk Use; (b) your violation of this License; or (c) your violation, misappropriation or infringement of any rights of another (including intellectual property or other proprietary rights and privacy rights). You will promptly notify the Company Parties of any such Claims, and cooperate with Company Parties in defending such Claims. You will also grant the Company Parties sole control of the defense or settlement, at Company’s sole option, of any Claims. This indemnity is in addition to, and not in lieu of, any other indemnities or remedies set forth in a written agreement between you and Company or the other Company Parties.

8. Termination; Survival.
- a. This License will automatically terminate upon any breach by you of the terms of this License.
- b. If you initiate any legal action or proceedings against Company or any other entity (including a cross-claim or counterclaim in a lawsuit), alleging that the CircleStone Models, any Derivative, or any part thereof, infringe upon intellectual property or other rights owned or licensable by you, then any licenses granted to you under this License will immediately terminate as of the date such legal action or claim is filed or initiated.
- c. Upon termination of this License, you must cease all use, access or Distribution of the CircleStone Model and any Derivatives.  The following sections survive termination of this License: 2(c), 2(d), 4-11.

9. Third Party Materials. The CircleStone Models may contain third-party software or other components (including free and open source software) (all of the foregoing, “Third Party Materials”), which are subject to the license terms of the respective third-party licensors. Your dealings or correspondence with third parties and your use of or interaction with any Third Party Materials are solely between you and the third party. Company does not control or endorse, and makes no representations or warranties regarding, any Third Party Materials, and your access to and use of such Third Party Materials are at your own risk.

10. Trademarks. You have not been granted any trademark license as part of this License and may not use any name, logo or trademark associated with Company without the prior written permission of Company, except to the extent necessary to make the reference required in the Attribution Notice as specified above or as is reasonably necessary in describing the CircleStone Model and its creators.

11. General. This License will be governed and construed under the laws of the State of Delaware without regard to conflicts of law provisions. If any provision or part of a provision of this License is unlawful, void or unenforceable, that provision or part of the provision is deemed severed from this License, and will not affect the validity and enforceability of any remaining provisions. The failure of Company to exercise or enforce any right or provision of this License will not operate as a waiver of such right or provision. This License does not confer any third-party beneficiary rights upon any other person or entity. This License, together with the documentation, contains the entire understanding between you and Company regarding the subject matter of this License, and supersedes all other written or oral agreements and understandings between you and Company regarding such subject matter.  Notwithstanding the foregoing, if you enter into a commercial license with the Company, then such commercial license will supersede this License in all respects.
```

### `NOTICE` (verbatim)
Source: https://huggingface.co/silvermoong/SilvermoonMix-Anima-Evolved/blob/main/NOTICE

```text
The CircleStone Model is licensed by CircleStone Labs LLC under the CircleStone Non-Commercial License. Copyright CircleStone Labs LLC.
IN NO EVENT SHALL CIRCLESTONE LABS LLC BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH USE OF THIS MODEL.

SilvermoonMix-Anima-Evolved is a modification of the Anima model by silvermoong. It is not an official CircleStone Labs product and does not imply their endorsement, approval, or validation.

Rights to use the Anima model and its derivatives are granted directly by CircleStone Labs under the accompanying CircleStone Labs Non-Commercial License v1.2 in LICENSE.md.

Built on NVIDIA Cosmos.
Anima is a derivative of nvidia/Cosmos-Predict2-2B-Text2Image and is subject to the NVIDIA Open Model License Agreement insofar as it applies to derivative models:
https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
```

### Model card: License section (verbatim)

```text
Use is subject to the [CircleStone Labs Non-Commercial License v1.2](LICENSE.md), including its stated exceptions. Generated images may be used commercially under its terms. Rights to use the Anima model and its derivatives are granted directly by CircleStone Labs under that license.

SilvermoonMix-Anima-Evolved is a modification of Anima by silvermoong. It is not an official CircleStone Labs product and does not imply their endorsement, approval, or validation.

> The CircleStone Model is licensed by CircleStone Labs LLC under the CircleStone Non-Commercial License. Copyright CircleStone Labs LLC.
> IN NO EVENT SHALL CIRCLESTONE LABS LLC BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH USE OF THIS MODEL.

Built on NVIDIA Cosmos. Anima is a derivative of [Cosmos-Predict2-2B-Text2Image](https://huggingface.co/nvidia/Cosmos-Predict2-2B-Text2Image); the [NVIDIA Open Model License Agreement](https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/) applies insofar as it governs derivative models. See also [NOTICE](NOTICE).
```

## Family `google/t5gemma-s-s-prefixlm`

- Representative repo: https://huggingface.co/google/t5gemma-s-s-prefixlm (47,324 downloads)
- Other repos: none
- HF license tags in family: gemma
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: yes

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `unsloth/krea-2-turbo`

- Representative repo: https://huggingface.co/unsloth/Krea-2-Turbo-FP8 (47,175 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: https://huggingface.co/unsloth/Krea-2-Turbo-FP8/blob/main/LICENSE.pdf
- Gated: no

### `LICENSE.pdf` (verbatim, truncated)
Source: https://huggingface.co/unsloth/Krea-2-Turbo-FP8/blob/main/LICENSE.pdf

```text
%PDF-1.4
%����
1 0 obj
<</Title (KREA COMMUNITY LICENSE AGREEMENT)
/Producer (Skia/PDF m151 Google Docs Renderer)>>
endobj
3 0 obj
<</ca 1
/BM /Normal>>
endobj
6 0 obj
<</Filter /FlateDecode
/Length 11061>> stream
x��}ێ$In�{}E<h��FҌ�`���ia�����$@��,���n�p�`FV���a�J������9x)�r�	/�ҙ.���_��4������~��������������������_�����H������_���o�*& ���,���/�p��w�ot�\J)�_�/��^���?���/��/Ƞ��v��߿���A��˯����BQS%����/,��?]~�?_���ކ����JJ�rA6+h��~��P+��?WC��_@T��߆��;J��hz�D)�5�l�7lͱ,.�vj�*oc[c��1�����?/��������\������2,������
k#��%�ž�Ϡ`a�><��6<T�n�(_��O����O3�i��'�_~�@$j��~��'�2<EP*��8�7+.}X������(�|�5PT�=�N`��`�4Z�J�Z��'T k��O����}�m�I�ZJQƷ_iц���Q�l=��D��������?����u��Ij{�F��C�j|8��S�D`XzͶe��4:#���h+����jH�kIH-���v������'>�+�u��S�fvb�PZ�7���ءsmx���?}�?#�Fpþ��3��v|](��D�{�v���P���䨪A7m�o:�3_�
���6������@�ݔ��("��h֯������@4�ԑ�//���R��v�'=����_nG��К�>Ԣ|[1�t��i�����Cc���p���<
R�ޖ�{��Ȧ��%�V�R����4�V�b�.���ݘ>2G7�L���1�^���7����"�����U̱5�Iۼ��_{�Tm��o�L��1���x�嗥�i�9I�mLj���j��%o4�nme��_�A��Ͱs���K/U!P��ӬP�BeY�ϻ�k]���.�Z+�߇is�
��h�*����.�"@Ez˛�t�jVg�T��v�+}?��;��;rGY�v��3�(%���.��5�:���EE�J��A�
c�r���%�[:�����*BӞ�{���K�M�ܧ�����f����t��
����ߒ�m�fy� �@�\�ߚ��Sz����Swi��z8�m�z_˅N癧J?�TYŚ�R1Pk84����N��.z����ND	6�޻p�K����	kλ,]��)Pš��聶-}6�^�v��@j���Y�Qȋ�D�Υ�%@�T��}�*�/����0�}���O�23�*���j�v���]� :��Y�z�PO��) 6���9KR
Tf�9C�������O�~�2��|`�L�	A�:4۫#|\�ȝ�i��5o���S%`e�<\�+g0�DB?-�'濴�q*Փ�'�z��kc|������Q*C+�Ȝ�k��܉#��(|l�a�M�B�����CjЬ���s̏��E"��]K[��_U)m� 7���;-��QP��̴8xe���X���g%T�a)�e*�1���a��1@T�{a�m��
y@�dV@Q�'>�Ȓ��,<آ���B&�m�^�c�f�f�H2�(���o��^���8�+i�ձ\B���yݞHC������U�����5���Ů6;�����G�߂������d�h�?^!���b�A4�Ah�5#04eܥ�T`�^Y���X��)\!)�5-S;2�7w�
!?O���g��	��N�gW�2�k�v��Z��L�	j�>t�{�.�7�JX��J�Dz-Y"L,o���O�Uh[�˞�ԭ�?��z���BW-^�?Xf-��@j)M�s�Ѧ����ă2�L�y)Bo�Pq�W����w��C5�1-�Y����ʤɊ?v��=[J��=�J�RS��G�$Z%��?�;TnBi#7�����a����,�����)V�^F���1J�((�%m��c�����k%�
�;���BC�<�ba�;<6Q�7,S��O�5(��n�Z
h�6�9���,(#�Q_?�Q��E#p���d$����W���.�ċ�777�K�Q���ޞ��š�y��;�5o8,RpD�l��\�7eT`n��(�����ؘY@d��a)cq�[�W����G��|����_���T����t���U��+��'Ѧ���{��ę�3�͆�ځۆ��Y�r��!�p�}�:s��b�*�Q�Z��`��=��Ͳ�扵4�p���50��{��#gDoK�1����̰�qc)�ek�I"�
�խ|�Ű:��!&��Ҋ`m���;�I�����4�����\+[9x��n���9��R�Ro���FДƃ�XE	8�9��"��b�Q��j��-`\�LO'��<ʑ3���άw)���&M�mh��h�IS���ޝW�ދ�"5o{;��b���W�fE6!j�L"e�-����w�*+���|�(���WVo����޷���J�K�Ӎ���[rL��;|���I��~Na,�X�:�Gs�s}�f�Ҡ�y<ɚ���A&�j�a'�D�p����������b-��VM��'osck*�qh�4:�T�wB�0��qH;��D{m�;�*�7�����
�[���ZNf�bkFFK牙�f�Ïo�G��R��\�BI[bt6��?����e��ò���׌^u|xJk�qr̄fM��8۩Ì�O)J��?�=��҄��v^ӹ�����3�$-@g`�sy��N@�ѹ<��CQr<̲�<�6w
��\��T�ӽ%�9���*HS�HK�lk@��y���͙��� ���|N���Ӂ֖fc��m𫃕%��g����/�4rqZ�R|����Uqm��a�݋S�y�(i���A��i�qg6ճF+����y��F�p��t�'F"���"(̭��/�Ä*����{�,w!�F[=���6it���r ��p{�	:���h_߂#{�b����YK[g��������iEU 3����f��ƍ����'�6,T�,�T:�.���/��;;E��L)��S�b���B7Ʌ�х���pa�y���wT�5��=��\8�	��u�a���P�z��P�^��S��ײE�^�C�����	�?���>�# ��~�B������X�ϸ9�e�b0�Ȍ)��at@A,�����D��P^`�$m�}eH���A�;���߿-�'�������jS>i���.���M��2܃�_m���NhoҰ��]]�v��Zwu��[�h �F�
�[HRq��kY��}g(��k_��>�-����J��Ki��"t,�R�׻����_��q��N�T*�8*�J���X�T�qN*6w�L�ƇM[��T��qJ�M�@�<���E�Bu�R�ž\��nХm&��nm2Oޮ+8un8��K� E.�"�B���C��Ohq��n�����|-(3���Wnr&��������<��H�O#V��j�Y�z׏ƹ�
ʥ�!T�x�1��OCE���6�#�6�1�B����Bq<���֜?�{���.Z�����'6C{1�	�V\�%}4�󎓊����� /Y�jU�N���]�ӤO9��g��A-��0g	j��x�����j�_o����T�'~����]�˚*���E0���HO����w.��:�p�G�}}�f��:X՞7��ѵ��[E��~�4Z�+Oi�~��1�U�s�]�FW�7�zZ4�8!�v���y�]���Sᰩ���z'�^{�W0��!y?�U<@$�ƅ�l�-���*�W��z��US�M{��O,��\N�=~on۴-P��Ws�.�[�7��q5T�r`W�����͞d	��V�;�7K�!
&�������{E{S��>wC��U���p�
Q#�Z���p6C�8��v��ڕ�&������&u*#���]�E�W���YA�]����`�O�����G%�W`3Oy��jL��u�Oz��������r� Kg�K;��1�j^_;o�5Plwv��
�IC��uo�`�t9g�i�'�<k�_�H���H��S���0����}�>�aB�i��������M����P���*��ݕ��Z@�8]aN(���X�ڮBb��{^w0Re2w`��gh��-�o��I��´i���8b�+��Z^aF����3�ހ���篂"�΅�JXo�0���ٕ�s��ɳ�nD��I���ػ'N�ퟵ�B�`�.�t��6��x8-��~�J�k�[�*z�m"ڇ�����4@մ�ˣ�^���������
��35&M�eĈG�!���%5��*�╖$��4��Xܒ#XVW�H��(*N�|����Q+�W/�.�Ul�_�;\ȵ{�3���q�x�{�z����"����w�HR��[<r�U��|ǉQm����rځZ٘֓�I�9��7�x���+�ý'i��+���h�o��C��Z�V�ҽO6kZ��z(s��B(�ة& ���MK�ę�o�i&��&�h����Hк�6�g���'� ����Ug˲nu�����er��2@}7@oQ!�=��^����)�^���^�`~7�ɿ�F#��\��69�������/ynd|,� s�vH� B5�^EH����J��|����A�v���?&Z�.�k{��
):S��%�S�b��L�SIj��u�hH���t�ϓ�M���1M��<�&����������;�TW��w�Bŷ@vW}ioNj���X��e6�<a�Z*U��H^���h�ƭ'Ѡ�PX��9��4���qu�$�ff���Y=��y��+�'�*�����9a�ƎRu�~8��I�j�oU�������4�͓Le��]Vs�7w곦�*�hS\{���q�9��\E�Ͷ(��z<�ծ������UӘ�f)�b���?2�{���K}����M�{�
zG^xPd/��Y=��@���qi$|�B-�H}y�C���Um2t���B�2i�o���C:�Pa�p8�ˋ.f]�`�Jp;YW��jCƍ�&j������EL��;t}�H�Ml����\��JnG�UO�\�v�Ff7���#~��8aZh��Q2/�ת��=�#?��1~��Y�Y~�5�tcs�c��2X'����ЫI�ȱ؋����d�'Y:l�oHZ�����'�eNKi$�e:[���35��u��b�w�Ns��jSE[4�%��
�#��l�7|��/�"�� ##eͨ��A����E�:�J�`ڄ\Ҽ���(�s�vc��=��$��̰f�N\�"^���ԋ2E�gh5%��6ry�$$���EBiSb�@�Ot�R$Y6-�n�U��-��,E�\u�Tg�y���&D�ǉ��%09�Z�1�~_���W�����QQ��M;�c�~�]�捜�0$N�#���r_D�K1�����p�Eų�MR��5�-���od��A$��[+i�[���&�}{�����rS�lϋ�-e�U��f�dY�1��,O�]�	M<��3�.�{�0v��OM�2���t�n�ң:!���I'�=�����M�B����B�z�5���I2���Yl�l���?�����,�Ϟ�y9��1hżS+����)��O'��tr^֤���t�,�d����/jn�T����P��"y�t
o�n�,Eѯ��_ci�(�;�jZ�;����BY�GJ���6u��J��'_rl��[�|��W�i)u�ڤ�S����9ʷ�f�v�h�(qf�\Ma_�h�jqW0k.�� ��h�U��`�����O�r?GrO�9U@�B=e�)q�t���IXE�7[2�����c^J�2D1�V�+x��]�����$��{b �Ɔ)����b䮄��|t�\�����.�h���=:����	�zu"��I���/�4$vc�Цo�a�z�:�������[��z�|�ba��(�)(�`��E�B�v<)�u�~�C�����k��M@�[���y}�m5�H}�~��dN����SV��#��CW����y���3������,J�!>y����Y��%7׽�M�:�j�@Y�m��Dd]0=�;>n��Q��9�}�>I�^D��`��J0�E���]��c��Or�P��)Y<�c�$,�^^������<Ӯ��m�hn��{�Vq��z�����T�Օyi����
�:r�	�)���?:B�Ԑ~^�q�Sp��Aʦ��9]�T�Q��V��^5��.�ĉ����p�6�Ⱦs��8W�ǧ���c��'D����M{�� ����M(	�[tcR�|ʯ�A�r�!xz��eiG����.��ׇ��*B�>�Fu��V���\�T`D�\H�g�Q�X�Ϟԏ� ���}��k4�Y�ۗ�ʑ���v���l�9��K
A�2l�
s�������\un�bU��\fz�����ɋgq�� ���²i����|J�����hJ��1YC�]�)��i�řG+>���]$���Q �#�����Gؙ~�0R�뽔�����d�b� ��«4�����~!�cD:lnf����6N��;�^hz@�'en]}�� ����Ĭ���\N$è���tp�@�y� ����V_�+��LșL��)1Њ��:�(�+_�4h.{�M�	�d�	N�	ۇ�	C
��'i��"�;S�}�1�U��lH��Wր;������J⪖iw��w����!���=�["���^- �s�����i)��Ay@La�R�a[���)�R�O�~M55�R�Ʈ��	����Ay0�&��c���gB�����Z}�¾�P��jq{'_Wfz�7�/ $�̈ ��R�eO��ɦ)t4�G#�R웯��s(\ݻ��<.rg���=)ͣή��-�H��>�q��s	z�y�X"�-�M}Hﲨ_Q�� ��U_���Is ݔ&��;{������K3�� m���Bn6Þ����������g�P6k��@��Mh���8�ᓨ}�l�Չ��y�����l�!L����hS��do�6*i�Fm���7�u�)@�|&E�?x��;0�DXJ��\��E.>�o�2Tl�K��k��Ӽ�� I���\@1:#��sKdQ���Hg3��}��������X{E$U�^6����`;��,��B�m�K��(�Ȉ������[��D^�r�e-����0�#+P�ت���g�3T�!b��Rs�щ�ƫ+LV1���iw� q?,�u-e�F�2�(���~~4[M��B~�0؀{�����{�e��iZ���bf���Ż�?��bi�Ẓ2g-�Yĩ1"�Y{�5��I�i�襌>x��#��k�c-�eM�f#�|�1��uQ�������,E(�`�,X�24��	�O"�����:��Z�.*�u1�=*�9(}N�厇�ݻA�p���f20��
���F��x�}��@u޴�+7=��%2��`1�!S߳$�����"	c��X��(N�p?�M�ы�r!6��c�xZ���H���t�Z��"�1�_C,��w���vN�C��8��$�Q�]W�,c�p,�˲u0!�jnɣ@��4��tN~ͩP�p����P��x�*O�K�I�Y>kH4$&�����@�Z������]�"��NC-*����h6���D�$wS��1Y�|�Ypuċ���t���'ZԥK�A�/�y��5���\Co� �L�g�dH�4-J��B;�����TFU�����⾚���!]�4O{d�P�I�tE�<��-40��~�Qg����Q�.N��1�t�ٕ����̦�[���
�ww8%����0�J�]0u{��X-��9y,�'��`cNk�Q�P�~�f���D���@!'49��sJ�S�h�$ph��.̳�-����eͩw��v��������4 ->M�
��i�;2]m���]���,���:�.�MZ�2����)|C�V�7&���=&�7at9�̧>�NQ�z�#'RTr��sx½�"��8��W��n��7Ŕ�
ӁqM��5gPȃ�l������g��O��>�6����(W�P(ݕ�����B�I�����}1���E��q=��npMJ�y�]�<�A��C�̙�9<]�b֔�$QЯɅUC�ۘ�QM�ڊ�&jb��5��{��⊷��Z�S�L8,d��E��<?�׷k�{j�=v��XKd'�.j���ӳT��eW�����H(�u4��B7`�"��bO��5���.M�����Q�s� <�c���N�c��D��J����TG�R�P�p�c6@c��<?�O�$vpOM%|r�kt���I�N	�f~���M}�e� ����	^Z���3��y+�ZǏ�*pҏZ,��D�3wCUƐ�z��
(٘whQ��u��P�n��Y���� �	�C<��7yq7p�V��
�ߧhӽ��#���58��G m���jΟ�*��3s�~���YUĻ��^�s�><�`*�{ �t�w�:߂ԅkK?l���#��J`�|��:����-d:�ȣ�bVG}��d�!=�l��"dz:CP�mU�$k:9��g)�Ԥ�w�y]�hBe��t'�6��P�R-���$�� |��qd�8V����y�>����D
nԝY�$��4�1*f{x��c<����L�;]Y�o���B/C���iu���9����I3�j��~NpX]�����$���
ڌ�T��>S��?��>8���N�0Tγ1c��}��{o����-��4�Z���#�1X�Y��0!��E��V�*y
$�4�Alc����g�:S��C)?�Bp��<"�3i��n��|xF�<-�4r&0�n����:�-q)�'?��"����hr��Y�nO���I�	���3=M���s��%�10)��+�/6�:8V��"�7Jl��Y2�5� �C��Q+f� xy���O��A�6O�gͩW-�5��(}\Q�;Y�T��SSe�;��
6k�
i^t�m�u�褑��u�/[�|]Z���sھwa�N� ��O�U��V�/�[���ʵ4��Q
M�T��ϱ����#$�������y�L��ކ'��q������.F�Ā�X���Ԡ)�虝祈�<����}�^��z�B�u�5{�::���MǛx{��͹�G����)ڍ��	Z��~���L�o��۵� � ek���Rrl����`�����l���ī���/��[W[*�)+�!���n����֑��O6[o^)�!�y��`Kީ�����+�M5]�g0%�(,�[�EU�mɬ�\�W�����ض���kxo�/D��is���8�w�g�$_\5���I���!�ϓ�1�
�$N��$Ԝ�a�#��I��S��{/:*_Di����:;�:�X�6����5���-������~�s�Z`�}FGKi���%������!qU�mN�_��g�2K���΁R4�W�;'����J�a�h���R��1Q��S��ƈ��~VO�&��A�{\������������)�1��`�Ġ��Ѱl:K���Ӗ[T{�D��$�=DO�tVAOZ�q��fΟq�#��Ɵ�u(�|,�Y^�9��#�!t0����J������#�s荁�'+8�:��d��;k�᪟��T��;F��:b��s��+x�X�E�T"^�Ŷl]VGB�2R3Ε�	�V�j�(P<��8�^xLB*�Py� RP3g���iuŠ����~�]0�F�c���XN#�M/��U��y�I3m
M���[aA.dF����)\ե��<L�j�hM=J����.��H�@�b�H�7D¬a�K���tmN@^Ƞ��TI7��%jɇp �#��n�FYb������>ZL��Jky#����������l�k�=Xnu�Ӓw{�9��?f���&�y)�b�%;�M�O���4/H��$�P�����}�|q��C���5�L��q#�R�O.�޷���m@.^;����
"{/j�R�3��xe�qX�r�Yx�
5O�%I�v��m�@�H�}g{g��ԠZ�D����O���
��1��ƨ���*/�;�j��`D�Q�^��>���3C�B��p��"{i�]�1��ũ��:��)�P��V�@�T���A����%���H�$]42��mY����-�q�,|�+[�a�3�Ih��1���������S����ip�w`���6��\�39wX>g��[^Cp���ӣ��urU��gq���t�I}���<r�s�;;i��y�赃��^:���(�XT,q�Zي��݀�􈳉�fg��y-_��sp��	��C�DN��d�^&��a@ȣ�tVvqF��.[�6#oJq�׏�����䌼\~j$ܨ�-��9�hu�䎦���;U�yߏyT�Lx�r#�i^�K���OM��Q�YF��RnI����9�ANf6�
&�<�c��l##�au���.��R��=�9��w��i L�&�>0�jZ���s �o�pa��vTT�='gJ3)Iՙ-������K�IS�(��g���G�#ע��et��2�"X��������Ss����	�"��a�}j�ἥ��}�I�}��zXGk�sI>I��.y3���X��y�*#W����ֺڤ�y,�J f�ޭ�ߦ�4�!g��� �"jZ˸��WOO�ؘ� [���ك���THk^�Hyu!T��w��}��kQ�G��<��ձ/8�>;��]��a�\���J���� j�m�.ސc��qtfk�0�Fb�4pw԰����i�jNݿ���JGCo�I2N �I�>ۋ��_��y��d��N��c��6ٔ��mU�Zs������i�K�F�dI\q2^�iSC��Tl��	��Mrq���?�F�]��Zi����W�hh�Ҵ��V�ؗ&�D]�����/�p���~��{�gNQe�Ky+B�(��`�>Z��}�I,xA)�c��h��7n���H��Cu2�ɱ:�\�`��[�[s,��]۳&��uv��?q���
endstream
endobj
8 0 obj
<</CA 1
/ca 1
/LC 0
/LJ 0
/LW 1.33333337
/ML 10
/SA true
/BM /Normal>>
endobj
9 0 obj
<</Type /Annot
/Subtype /Link
/F 4
/Border [0 0 0]
/Rect [339.97751 482.61328 429.75061 495.26221]
/A <</Type /Action
/S /URI
/URI (mailto:opensource@krea.ai)>>
/StructParent 2>>
endobj
10 0 obj
<</Filter /FlateDecode
/Length 12555>> stream
x��}M�l7r����ZP4�$`P�%c�q^��`l�{�?0V=Uf^F�%3^ճ��E[U*^2H��|)/��|)/M��_���}���_��_������Ͽ��/��/��[~�����_�� ���_��ۗ��_�����()�/��^��f�J/���wc������^������_~������?�����'F\D;�����u3?����.��߼�����_�aL�ҋt�bD��� ��^�%�j���3Se����Th/�fR�SEh��L�hy��&L���dy]��#Yܘ��A5yz�ey�7sx��9���_����w?��?����������i����c�Ӫ�z-���y���u̫SC�9����w���;a�:�Ի��l`j4�~"�k�_'O?�_T +d��a�� �|��ӂ��?��
pՊ�0��JK�֤�	�(SǙ�~|���"
���0�$�0b1խ�W+�y�j��Me��.�Zak���ED��u���3��_^S�J3�~qyݮ�\h��d(�M�����U�����_v�� 	MҶ���6�n�h��z�`R�p�P�[oY��P�f���
�ix$�ϗ𭀾N��#|5�Z���w�0y���pkr�1���~�|���A~ }{�k� 3��a���[��46`*�|צ^�z�vįoMmB�bo�u���m#��2Т(����Һ3kU`�&�P��d<��̥�|�"�W��3�*�:
�dķkۡV�"��!��Z�T�U��/~V����wH_��B-l�B���G����N>R�O�|S^PK}?���
@�	�7E,�B[WM@�h�y�3�eXC�����T��$S��9�ƀ������^��ӿ��� �(��ҠPә��j��{�b����f6 H)Xʉ���	y݄�"x��/[���ё�����ē=��rZ���Q��0������qiХLO��z�	�a�ߎ�~�.
�ۇa�B�4����Jn�����)XR`��=E�3�.�R%oM�B��8l�ޑl��ys��B/�gWP~�81Vd��/�ҕ�B����HW����]��=��i��u�{W���T��W3:�����ks��W�")��p`�]ٴ�D<��L�r	a���U"0�-�"�ܧ&ޏ��p���w/8���-��JނN�.~��*/?0��X���Y�����G~�?�`\�O*��~Y���NI�`]�qo7����ڥ�g��h+���P�?E����u�!<���!"$h2����O���q8C�_��a�p'O�_
�xM�a�C��\<D�$�V�vQ[�x�'�J��t�h�>q�'��\�_>�W����`��~���u�V<���a�F��q�Ȥ�����㆝Rd����.�hy2�z+8;��IۊJ���x�A���-:��b�S��u׳3 QN[*w�{|b�)�:����oD��U�/W�Z���įE����i��A�2�AS!<q����P{�Px/�<�jMɓ�Ic̓\��	x�BG��U���V/2�i��Փ49"(/?(B�^?LU�'
B?2��l��+�v����"Wr|;�[��,���ц��(��.��O��؊�c1��R4ko�thZ��q�Y����B$�ʅ�-�:p�G簨8�:S?�����025�.$-�j�a��_�!� �zd"�F.Fp6��� ���$�Z�m䃢����鹛 R���IV�6�\�ռ���\�x�Vg
nsA�.}v�ʠ����]X���]ˀ<�v�Y�s�49�_�x'�U�9�&��K�w�.�E�	zc/�9�H��ʖoLR9�>j�\q���hG)έ#/bP�fo�护C-�~����J������6�&Z'��2a(���[&Q$�����+�Tb��C�9�Q� �|<vQ��e#'o뫙W�ʉ߄�R�°a�C�n̆��y�f�����X��m/ä�;́m�"����8�]3D+�v0�:۽y�V'�U��Ի�d��Ŧ[�a��d-�Z��O���:�\�����j�����b�j�A��qq�OWJ^Ys�����,����. r�n�<�u;br4J�*<"&I�W*���������{	��b�����>�
Z�[0I���cSIG�}�xyg�����i
��Y�N�=�_zpr�.f&� �g6k���Yo�HX�w��������4���z��Y0�L����r���ff:WogKZjE��3,���^��Ѵ�{�:6��2R�/ŀ
y]X����3�;�(�o��FX:~�>���(�<�)z�bꭄ��ܸ�y9oI��_[�K:e�_�ZY,����{.J�O5=DU�Ъ`���ʠ������P������^��;p��V��ڼL�rutCu���U��K0R�����	���F	::K�R+U)3�ō���z)�� �a�Zz�Xm��;�ɂ��SQ��d�F�m�[��v����F0%wI{PP�:Q</-���kΚ�����v���リ��аA%tc+i�\���~0���g"�@Z0o�V�����r�����&^=������<�|X�oǿ`BЊ:9���&9<��=���D?ET�zF���x����{�;h\	�y?�JZ�j��zN���;��Ξ��Fٖ,E�x3O�-
'���͞��T��IS7��ٮ���*�]���3�T懩�嶏a&�qv�?I�^�����%��sm`g"֗2�Ԝ�.�=�䶃�X���j�N
������s�}����퀟�#�F�zE@�rM�:5�	�68��p]b�R�6I�$)tG�6q}p�B2,Z��Ĕ�,"�bq3�8��F�0L����6��0o�nDpw<��r�4uN���r������A�K��z' �T��
*}�~��1��h��)���h�J�ܺK�y�1ko��)���ȬC�Z�bԤ�T��Ѯ�24�2��9��nɖCl�C�?�L�
�����w*i�8���1_�`� �,�
ԼP>M�K�.�M!��$&wo��L�[��e#�@�ރ�pN�g��i��k&�ы,�t.���G%�+�B��u�.���ڼ�c
�W�E;��	��f�zr�㘪%ØR�lD2l�)����[���{Å��%"�R��u�I�������,���҆�4y-��� ��rmW��܍V��My v��X�d�枃�� g���t�A�@�DHU��=�u� 9ծ��U.e:�AJ�RT�2��JwD�rCd���Y���@����7�]��^E���s����­���,�	�S�YЏ'0¤�i�x����p����yG�	qe�C�%����>X���%h��^�#7�^%%\���eG����y��,t1w�`;�+yY����r"��ŕ����~O���m�t+��u�7w3r6�W`&̸�&��2.^�0z
R���@ePx��w��=�v��˯#}�%��24i^<����b�3B����?M
�%��7�Z~�#�7ʸ�ݢz��jЉ$�Ql��*��$8&F��O�������4OC��)�e|�ɰ�&�Mi��êO�+P������KSD�=�:@ly,y����L��v_�!���$�w�e-�z�Ӽ����껁+���/��;� Nc��=�&0M]�+���r�B�-ъ�Rv5r��c �[ b�r�7Ag⼇��ҵ��3n���S!1�*�JNJ�F�� l4-\�sŐn�"S��]��T��JnsvBt�5/;�hP֩^�� e���
�\�=��Nsz��mU� �o���8<��� t�.%�#^��e[���ܱ��&�fT�iБ块'#Q�zZ������䔒93�p�oo"��X�_9�T3���Z3.� '��{�F䁽��w�H)���9��:@%�ߔ�NP���	�V�4FM�q��?r�:�^�{��i�1�޹R��5�[�l�ǰ��@��~�z��5������Y�s�J��ٞ 93��)�I����|G�ֽ���G�>ތ_���y���Y���K��z�|�QrC5�$r?��r�B�y��~�r�8��(v͑��W�G�[�q>�pzb9����y9Ѽ�'�bz��hS�U��e�P��������K"r�ۣ�ʴweω�	����Y)�Hw���A��Dfq-�)b�s�j�5������6�4�'#"G�=-g�M�{{oδʶk��<E�*�X�鬂4�A��M2�7�'q�qSn�O=�s'�~�h9�>
]$���)����/۩��d������=Î��Nyϖo�z=�r	�
�'�X��pmP{��$��F *-�{o��*9�� q�n@&q��6Չ�� �>�>#���5��WӞ'��z��T�~�p�Kc:
��.B��u.'�J��vK�\�nEor��X�J�&��y6�MɆ���L�\�˱�MyO6�%OZQ�d�8.�}._<�>������t��a���^* �<p���������?���ߋ;�:�=y�U�t���~M��5^�c��k���ӮPd��%s �)pߨ[/�!�Q��gZ���v���[�:\��xQ*�D=���[���8�?���ru� 7o�����:�G��Cʈ��-�0��=U:^2I>-	���T��z�s>��������R�ؠ��b�9`:��퀹6�@C�mv� CE����UNGRA���==AE@���>x�;/�_��e0�&v�!T��&I���z�]Y^�q|�1��p����!KP�Q<�>��/G
<���.'7����tq;u�u"��.����~��{��B�l���c)m�Ľ��1Ӡ쎀䕕�%��q��er<^�g�XN�hK�IW`���&K�P�W�C�X���a�z��_� ꠼O��_��}��[5�����OK�*pmN�r8=zZB�T`y��5L[�,�?�^��)I�[g�u1n��jƅ��eZ���$�S� �R�m�.t/�3z(��۽F��:Hsf��Ux�
��A���V,
΃�Y�~����e�����r}C��Hs�-i�R��vL<�7r���Tq���Z��ił�rJ�j%9�d��66�	�{���d��=&�q�4>%"��Cj<��o�]"屵��R���z��[u�J�}�C� W��Gm�x�۩d����u������V� ��N����Q	�2��#b5���]9���u�1�$�4���	{~9�E�F�ˢ4(d�sy��3�#9S�B�]9������m�y����^�uרx�#��ݕ�{��
ff�n��BA��Z:��2Q�gzun��߂�/Ahҡ1�Ѥ��t�\��7<j���6j��a�~he���*P�����r�ATs;��J�7�'|R
z�w)��U�ԧ��T�5�rp�l|9��MLM�U΢�`#oɚ\D{
p���~=ֲ1�郚���I�6�ԋ��ÈϢ�ݧA<y0�R/)�\/aA����)Q��pY�'��sM��'il��Pἵ� �����fZ�3���Lg��E@�\��K���9(�\0���������l�������1̚�6@�N�h���]e�ڬ)�i�Ԥ4�Z��]�30&݂x�Ike���Z�Z1E��'���˰�^�N��Ɩ�IG ��y���=Q���
�Vd���L~T<��h�g��-�A���8 X֚حU�d�>q��V�˭e�2�����-e@q��>Qq^��^�u_�P��'�u]�߅l�LG1�af��W����{X�&I��"�b�Pm΢��z�-�E����%6���K�56V�R���7�V�e*hi�L5iQ�?\i:���D;�T�9�Eb`�Q�s��@|WgmZm�k�a
$�ƋzZ�<6�<� ��%QQ!��
L���ήpa-^$��Z��(t���4/�z�*w�����b��M��ʉ[�;�K%ςYN!(�8Q���#���P��sƂ��07�\��(<r`I�U��`A�O�+���b,��&s!}�q��z�9ig�=�7�<�J@��Q�>�FA���J�����#3�Ĥ���$���,G�[
�``~��Zm�[���U	���r-��6�C�S����+��`�T��/�`J	�a�S���¬ޱ�ȣ"
�vs���1)�gVr�6@l]��j�Qdq�C�3���:�k^�Pnd
�� ɤ�T���|y�É��ˤ�ɒk��u/�\w�Q p�[x���b�=���	}Ԛ�����:�һ8�u�eJ�:���G-@X�9�uC��M�!��a�%ͽ��O�Wכ�W��!$�j���E6J7�1���^+N���jz\��?0e��0������7?�ӿOG=c8�0Ba��dh'.s��0��pM��C/J��������|`��bK�Wez�0�'�Μ�ܹ��'�����{wa�Y9�|s��������z�v}Ao��nn�F� e~[��g�����[�kY��2�N��ܻ�ԍ2;;d�W�����A�J�.���0Y!�t�j��j�z��DX��.�4�Ec�����F��e`(t�ώS'��W綠3%��xG�-���+��o��o�a+�.<髿�r��|ۊ��p�'Λ툚]W1�HU�y�#�7j��}ZRP�M��3���t%�
'�X4z�x�C�!�i]v��Cb�L�X8�{���C���΃9�E�y�4ߎ���A����>v�鍖�eJ�\�l�5�%��Y�sQ�{ȀF]bV����MC�������T�Y:�<q���fˋ�o�'��������Lځ���{���W����*P?-�-b��IC$��Sی��Y$�hX�_�!��w%J��f?�w�Gx���~жY]Z�ƭ��uQ-w#aG@�,��ҝ^��N� ~��0�w�?�{yuxd��ŕl�NsP�f8*�F�U�)��Ng*,����ƀdN��%�f��k�p#n�\���3%ф�RA���Z�b�n�M�Zt�<%-�T�����������~♈���~R���s�:eK��#��f_�
�A���1&l�4�}"�N$�Z�+A��(�\'���`R)�vhWG�;�u�tՠ4�㒯�;n�r����,r˞����bK�Rlҽ��EGf��#2�3sJ�Z'_���A��wkm6�3���2Gh�9��_���"�g�n&AT��G��)��H1�Y�'u��9��\{.D����x�ݷ��P���a�m<-P�������▫_B*�U93����I{��b��d���y�'C�n���l�/h��gb��'�7�7b'�8�me�l�;*n�{T-�E(t*�u�]ej�;(�����`�.�@}Os~;WL�U�00gA֠`w���V�^�EX��ͻ1�Nn�sO��鹡�!`�z��A�Q~L�ɛ��I�z� �L^�e��LG7x�{;�E��Bˑ@����M|U�t�}�v��Բޝ2a���������C �:8xxaa�	i�VHC:�D�um��P��p��r;Wt�έ�K�jg�R{/(����D����67�r���1Q{����l��
��@�OZ-����N}8x÷-�Y�I1���a�5�$��5PP痴I_L.M�&�%�B1GN9ܔ���G�����h_�м�ɑ�&��p��B��ɠO�Z/�>{'$\왦���%�	=�T��J����$)�7���fw8��f���W? :SI�mz�Ժ�f�������r�S.1	��y��P�� �%�ӓA����A�6ۻ*�2�j#���"k�6�D��VT�Ԕj�GU���2g�4Q�+O�J-B�ۺ;��h*Ɉ�O������Sw��6�����ſ1W�h��ϛU���Ylϕ��o�0`�6t�^��u�,�ٹ�%u��K�\��a�{�v�lȚ���k8����o�_�[��c�+����y��r5D�&^�% 7��Kr8V���gP(�Y�fޛ���ɀ�'L�r��wZ�9�Ѽ�������ޓuP�H��&f7KZj�Μ�2P#pPn��TӉ���+�fޝ�n@�߽�ߌ��D��l;gALԍf[���Z|>@�Z ��"i�ʣ�Uلڟ-���dy�W��2���m4�h�i2d EG�=� Rwa��#�ύV�ދ��%-V|Ce����_�<P��USHm�V�&I:���ضA�Z^S"���-G
@1/\��ڌ��T�i�����<is; �H�_5nD#����5����#��w�����x��SG���aF�'R���HQ�=@{a���tѻ�:��7�4���E��7%�NZ9�D��|��E��X
:{xm��ñ����_�#n��ױ�x��˩��ͯ$�4lu�J��	ӖD����#�S=c!bo ���Q�r��\������lN�Q��O@��??��{��{��r�0�����'R=+��%L�u��ڑ"�? �X����;�I����$���ǰ-=<i��[G�9�l�;�q�ʃ�!���F�����-ء�S502#C�c��e�佌����Q�$�ց���O�	R��<z� bb�{9+U/��:�lC�`<h�';T��哴V�{c�=��H◱��_Xcv꽾����}Ӑr��j�r� _��r��<"Q~�* 	^���M"�E�V�mF�[��
;V6{>��Ձ��D�M�D��K���	(�G�Ҙ�`W����`���{I��E��<����֠�ԁ�x�VY�5���?l]?g+w��c���9��^q�AV�m#{�Ho�u�/���{�{�x�$Ͱ1�ފ}<��}F�M�f�ڭJ15Oc'�� M>��z#Ru`/�H��J)3e�M��0E�ˀ�LBS�y�R��6ٗ[\J���AvH�È��2eVpN����?�����S����yʙ2�%�Ъ>�Þ<ŀz]��l|�
-
�&��(L�YF7�V�@�Qп\�:��Z4��\��ʦ���J��$7/�����",���?�L>��������WA�ڽ�1���=xu�"�ch��J	u��4�Z���Y�S'x������zn��������j^1��c`<���$*96~lձ�~�^Ehyt5P�2e%_F7���/�*5
:�I����kC�C�x����Ň���"By��B��/�gv��lQm՛!},+����ʯ���抅j�M�LU��K�]D���	���d\`0��`�����q����N���|*P����>�ߌ�W�R��N��E��3Ζ3xX�!����D����/<rߖG���X�jk��Y��y���HF^�5�I�7󢮑�8���\��è�)ɢ1k��.�-L�
��r�X��3�
�x�5Β��%ݽ:�*����L�Y�6�_Xns�S�ձR��L��v��)3��3��93$q�T�4C-�W�L�۷�U:�0μ�o�*r"�t���$���Bo�.�>O^X0�ߋ��.ۣ�KE�x=�h�̚�(�RF(.�v���n��hE��S��]ll�����^��SyA0���]��Qw�Mm�D��m���!�x����vk�Xv�[���s�OG�=x��v_�:���X\��gZkR��E�ŰzqR�t�]�h{�o�O��
�����{g�����\3h��;���r���7"~{��d�69»5~��RXn��"����Tr�JnF�y�9�Z�8�zz iE2�_'�]m��T=2���pŞ���(����s�=��}��h�I�;A
��$�=�6J0���oX���8*0����m`���_6G���I����\<v;�5(�]x O���������0�i�j��0�LW|`�({_��N%-I=gP�I ��r�U�No둴����2{"b����A1V�5��5og�Ӓ�v��(�
 NU�n���ցGr8�a����{��
!�Mk�]�8�%i�`��bS/��bz��x�0&��Ð�u����i��@��=՜p�X����&<:z ,�j�Qc=6�w�ܐ�CoY�YM�%���p2��I)RZ|'�8(1��&&���� �j��,v��$N����87�[��81vk[��c^=O��Z�#��"(m
�+��J�f�9�-��㑏��\ܡ`DyJyT�4��.i�O���-6�X�����_PB�:ɮ6`J�Zo��BN9�^�3�!b��:x����hDs�1��}�##��h�k1ytc�ɹ<�߾,����}�Y�X����
��)��9��uc�f�0�!�d�U^w�R��7�X�ə���͚N���#����M[���1��6�V1As��0�U?a3]"`���Y�B����� ���$��X䝕�}��?j�ts���v�^�\a�����_�a%]�,��W�@�I�f��U(�IB��5�*�cRyn!o�]=��fw��HG�����*��rv��!{��퀫�]��\n�TuH��uW��e�p���wb�/G0T�A���}��(n��o�O;�M�%pt>�y�Q�Y4ϰpҰ2���#��Ew!LT��h�/�2���$P�L2K�B��^����ֱ�S�=�"%���$u+
.B\7� ��<q}��+c�{��yq�q_��wn׋KUD�������A'g<�f�]��,�\��#I�Rՙuq�S�"���j*֒��'4c��=���*�*�XF ��'����-��D���bh�ڊz��y���^bŽԜ59L1�ΘP��ùߑF��ԝ��Z�q���E˘J��'T�kJ˳[0�U��c��{=l��8�I�����w���3�M����b������id�NlOռ�[�l'�&L�z7�k��p�>���8Q�Q`�D���.�.��� �$r�zo�w�\��bGxq��4�r�S�L��o��a�Ây�Fb'�|�N���8�N-g�,�Y�I���q�9�׽����&��5w�f��Y �鞞�K�\���>=R+B e�º�\oPj��$"��	�@�=�jk ��u��㫗�v5���&��ZU���2X�#�>N�!g�~��& �u�+4�<K[Aj�Yڟ�`��s�L��W�t�\��:i,X�U��u�p�f����?*��: "z�}Ҫ�Gʃ�m2⃆#C�j����(5�-b1��f���-iS9"En �0��5���c�tӁL���pk�x�μܧ�݃��2%br ���$i�S�NMn>�ؠ��G�5w)`�/X�.��jq�Ֆ{��ɬ�$	x��{�ëKT. �h�@�^�rh*z#B��y��Q�5U��L����[OK�ŋ�����
cz�ѫ��Q��L��U{�^/S��22OIGW'N���4E��r���%����V��i����{׊���U���(���
�?,GK7�_����p��\�#^\ŏ��(Lu��00vO����l�[��&��l�����s��ͷ7w�������Z�3K:ֻ{���U'o��P�(�ա��\LT�e�(��k��:l0a��h9�
�]�Y,F��LG�j���X�pQZa1��i4F���1�xKgx"���gt:�Zi��K`��9�w�d/(�T�U�l�q��5x�����A$`�-�6Ѡ v/_Z?����P��w�D��Z�W���L_��^�v�tx`��{ʄ�߲�b���p��b��ZӸtp�m�o��?I�;�|��i�(d�W��5����㚖aB��U�9��t�7N9�.�Iq�yA&�QH�R9��Hc�3_��6�bԽ�y���"�W6��죸�fq��#.�4w��u�l��t�sr?��n�.౪�����<l��m�Y	� �pc�{�:*���tG�(4�Aæ�=��U����RKt=��4�S|O�-��4��Ȩ��VJ"b��s����/l^8�\S��[	������j�e��;�pd9o>�D�N�t��]��u�v�/H�1�.���L�,^�����c��H.��)G�P�7	d��q�UFʭ8S�U4s	�m7�Ё�����7a��ps��ŻHR$@�aX����*OZh��U?qՕ�ӓ`09{RZ�u�+�,���>��t
 %j)ګ� !���7��V���^uA��bb�e	� ��5�*8�}��w�J���p�?�I�L���m�2m)
��w6�o�h	V��4mގ�o�C�Qt\�A5�@�_T��.��b�6Ak����s��^)�9�=������l�'gAL��`���=[�x�o���h\�l�	E��AJm�Ͳ�N�s��kgEޯc���RĀ�E���u�v5CT}iP;�Z��2cA�l�&W^��Ŭ���G{�:p����_���_���q��ţ|�G���[q�WL���#p�NoH<����nX�V�����K4�v��f{w�?��zq��\�R&�iy���/N�s$���:���s����q��{��:���ח�h>����Y5�ե�7-�Z�)/�`�`}yE�?���|��/�0���O�˕
endstream
endobj
12 0 obj
<</Type /Annot
/Subtype /Link
/F 4
/Border [0 0 0]
/Rect [277.09964 683.7146 377.21548 696.36353]
/A <</Type /Action
/S /URI
/URI (https://krea.ai/krea-2-use-policy)>>
/StructParent 4>>
endobj
13 0 obj
<</Type /Annot
/Subtype /Link
/F 4
/Border [0 0 0]
/Rect [368.85269 256.60425 468.96854 269.25317]
/A <</Type /Action
/S /URI
/URI (https://krea.ai/krea-2-use-policy)>>
/StructParent 5>>
endobj
14 0 obj
<</Filter /FlateDecode
/Length 11982>> stream
x��}ۮd�q�{E=`0��@6IÀ�G�,Ȳ ���0����u���vFUf�j6e�A�9:��qY���)���S:U�����??@��������'����������?}���������~_���O����O�s��6=�"ʸ���������X�[ki���<ه����C��������)�����w2qmt���
Rn9�~���7)%������O�i�b��4h���j:!�X/X��֋��*o�\u��z�YR������V��M��(����;���13���ڨY�1M���ݼׇ����o�������N���w�<wKOX��'�v�4j%����ʐY��[��l�j�T��Oo?�O���2�FX�v>�>SMVȚ�� �� 2H![{O����?����	�h���'\�?��q�Mʉr��E��������/Q���ߠ���4���nV\�,��	k�I���Ȩ�t��@M9l`�HjH�myn�i��l%��;�7�[F���B/6YN����ߗ�IZ[	�
��;ok+��@�uw����(�=��_��w�)��^iд<p�E�$��M����o?^>x�,0�ޞ��<����_���|+0%{��Yv3-B���t�"}�iѵ
y_[9/zM�B��R�?��Ϟ@�)���V�/�Ǖq�
����\!HTk�����ՠ�Ih`ΧE�$�T�gN�;K lE���}t�B��q�nSJ�u���ލ�4zD�`�-n9Qp���[��<4@�X�<���ԇR�ƍ�d���ۤ��w�!~p$;�g鬚�!����r�j�ܛo�zK���6XN�R����`�Ew	݋�,uA�ƍI$��p��0��u3#:����m\3�-p�\9n��p�;0��`${$�'������zQ/vw��b�=9���]����(B�,ܰ�Q��
����6�����	�zP�֒��T(Q�����/Z�,{�ZGK++� %�%l�\��l|o�/[���N��^I�*v���Y[��K�w޹���Q��9by`J�<NFH-�Z{�������g��F�N����f��t��֫o����?�����������_�o~���ik�7�9Y'�{�(ga�wH~����m��y�|S߬��o?/J�]���MjQ�_��+[ڻ׆�9�ā���,]�~p�˽�=W�ms�vSM����oS ���B�����^D����i��~נ+��dHMj��)�Ek���[�N�����]_�-�;8���h����<mrC.�;��R<�$%k���K�k�R�v(h�o�A�R���]j����vuTU@2w�|���Ԗo#i��0W֡c<?hhv4L
X�s�o�B��=WG�j���-I@���j���%��C�&�7���s�SQ����W��e��׸5ȅK�Iw�ښề2HD��M*�d�nqo	���9�?�-�UV��^D'���v���^�R[\�3�C'�*�v��K�5�541<t�zn�(d�Rt��7��c7|���v��,��Rz��|;��!U�����E�T
����K��1�O�m�Ak�^;�C\���q�{�ua���)�u�����aN��Z7Y����J$Ij����V�@L�-���Ҡ�\_��������� Y;[$��������O��]Fnw*
```

### `NOTICE` (verbatim)
Source: https://huggingface.co/unsloth/Krea-2-Turbo-FP8/blob/main/NOTICE

```text
Krea 2 is licensed under the Krea 2 Community License Agreement. For more
information, visit https://krea.ai/krea-2-licensing.

Modifications by Unsloth AI
---------------------------
This repository distributes a modified version of Krea 2 Turbo. The diffusion
transformer has been quantized from the dense bf16 weights with torchao dynamic
activation quantization (INT8 and FP8 variants), and the Qwen3-VL text encoder
has been saved with a layerwise fp8 storage cast applied. No other changes were
made to the model.

These are not official Krea products and are not endorsed by Krea.

A copy of the Krea 2 Community License Agreement is distributed alongside this
notice as LICENSE.pdf. Use of these weights is subject to that Agreement and to
the Krea Acceptable Use Policy at https://www.krea.ai/krea-2-use-policy.

```

### Model card: License section (verbatim)

```text
Krea does not claim copyright or other intellectual property rights over content generated by users of this model. Users are solely responsible for their outputs and any subsequent use of those outputs. As with other generative tools, the nature of a user's inputs influences the outputs produced, and prompts may produce images that implicate third-party rights. Users are solely responsible for assessing and addressing those risks. See the Krea 2 Community License for more information.
```

## Family `stabilityai/stable-audio-3-optimized`

- Representative repo: https://huggingface.co/stabilityai/stable-audio-3-optimized (46,570 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: LICENSE.md
- Gated: no

### `LICENSE.md` (verbatim)
Source: https://huggingface.co/stabilityai/stable-audio-3-optimized/blob/main/LICENSE.md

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

### `LICENSE_GEMMA.md` (verbatim)
Source: https://huggingface.co/stabilityai/stable-audio-3-optimized/blob/main/LICENSE_GEMMA.md

```text
# Gemma Terms of Use

The terms below apply to Gemma models listed in the Appendix at bottom of this page. For Gemma 4 terms, see the [Gemma 4 license](https://ai.google.dev/gemma/apache_2).

Last modified: April 1, 2026

By using, reproducing, modifying, distributing, performing or displaying any
portion or element of Gemma, Model Derivatives including via any Hosted Service,
(each as defined below) (collectively, the "**Gemma Services**") or otherwise
accepting the terms of this Agreement, you agree to be bound by this Agreement.

## Section 1: DEFINITIONS

### 1.1 Definitions

(a) "**Agreement** " or "**Gemma Terms of Use**" means these terms and conditions
that govern the use, reproduction, Distribution or modification of the Gemma
Services and any terms and conditions incorporated by reference.

(b) "**Distribution** " or "**Distribute** " means any transmission, publication,
or other sharing of Gemma or Model Derivatives to a third party, including by
providing or making Gemma or its functionality available as a hosted service via
API, web access, or any other electronic or remote means ("**Hosted Service**").

(c) "**Gemma** " means the set of machine learning language models, trained model
weights and parameters identified in the [Appendix](https://ai.google.dev/gemma/terms#appendix),
regardless of the source that you obtained it from.

(d) "**Google**" means Google LLC.

(e) "**Model Derivatives**" means all (i) modifications to Gemma, (ii) works based
on Gemma, or (iii) any other machine learning model which is created by transfer
of patterns of the weights, parameters, operations, or Output of Gemma, to that
model in order to cause that model to perform similarly to Gemma, including
distillation methods that use intermediate data representations or methods based
on the generation of synthetic data Outputs by Gemma for training that model.
For clarity, Outputs are not deemed Model Derivatives.

(f) "**Output**" means the information content output of Gemma or a Model
Derivative that results from operating or otherwise using Gemma or the Model
Derivative, including via a Hosted Service.

### 1.2

As used in this Agreement, "**including** " means
"**including without limitation**".

## Section 2: ELIGIBILITY AND USAGE

### 2.1 Eligibility

You represent and warrant that you have the legal capacity to enter into this
Agreement (including being of sufficient age of consent). If you are accessing
or using any of the Gemma Services for or on behalf of a legal entity, (a) you
are entering into this Agreement on behalf of yourself and that legal entity,
(b) you represent and warrant that you have the authority to act on behalf of
and bind that entity to this Agreement and (c) references to "**you** " or
"**your**" in the remainder of this Agreement refers to both you (as an
individual) and that entity.

### 2.2 Use

You may use, reproduce, modify, Distribute, perform or display any of the Gemma
Services only in accordance with the terms of this Agreement, and must not
violate (or encourage or permit anyone else to violate) any term of this
Agreement.

## Section 3: DISTRIBUTION AND RESTRICTIONS

### 3.1 Distribution and Redistribution

You may reproduce or Distribute copies of Gemma or Model Derivatives if you meet
all of the following conditions:

1. You must include the use restrictions referenced in Section 3.2 as an enforceable provision in any agreement (e.g., license agreement, terms of use, etc.) governing the use and/or distribution of Gemma or Model Derivatives and you must provide notice to subsequent users you Distribute to that Gemma or Model Derivatives are subject to the use restrictions in Section 3.2.
2. You must provide all third party recipients of Gemma or Model Derivatives a copy of this Agreement.
3. You must cause any modified files to carry prominent notices stating that you modified the files.
4. All Distributions (other than through a Hosted Service) must be accompanied by a "**Notice** " text file that contains the following notice: "**Gemma is provided under and subject to the Gemma Terms of Use found at ai.google.dev/gemma/terms**".

You may add your own intellectual property statement to your modifications and,
except as set forth in this Section, may provide additional or different terms
and conditions for use, reproduction, or Distribution of your modifications, or
for any such Model Derivatives as a whole, provided your use, reproduction,
modification, Distribution, performance, and display of Gemma otherwise complies
with the terms and conditions of this Agreement. Any additional or different
terms and conditions you impose must not conflict with the terms of this
Agreement.

### 3.2 Use Restrictions

You must not use any of the Gemma Services:

1. for the restricted uses set forth in the Gemma Prohibited Use Policy at [ai.google.dev/gemma/prohibited_use_policy](https://ai.google.dev/gemma/prohibited_use_policy) ("**Prohibited Use Policy**"), which is hereby incorporated by reference into this Agreement; or
2. in violation of applicable laws and regulations.

To the maximum extent permitted by law, Google reserves the right to restrict
(remotely or otherwise) usage of any of the Gemma Services that Google
reasonably believes are in violation of this Agreement.

### 3.3 Generated Output

Google claims no rights in Outputs you generate using Gemma. You and your users
are solely responsible for Outputs and their subsequent uses.

## Section 4: ADDITIONAL PROVISIONS

### 4.1 Updates

Google may update Gemma from time to time.

### 4.2 Trademarks

Nothing in this Agreement grants you any rights to use Google's trademarks,
trade names, logos or to otherwise suggest endorsement or misrepresent the
relationship between you and Google. Google reserves any rights not expressly
granted herein.

### 4.3 DISCLAIMER OF WARRANTY

UNLESS REQUIRED BY APPLICABLE LAW, THE GEMMA SERVICES, AND OUTPUTS, ARE PROVIDED
ON AN "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, EITHER
EXPRESS OR IMPLIED, INCLUDING ANY WARRANTIES OR CONDITIONS OF TITLE,
NON-INFRINGEMENT, MERCHANTABILITY, OR FITNESS FOR A PARTICULAR PURPOSE. YOU ARE
SOLELY RESPONSIBLE FOR DETERMINING THE APPROPRIATENESS OF USING, REPRODUCING,
MODIFYING, PERFORMING, DISPLAYING OR DISTRIBUTING ANY OF THE GEMMA SERVICES
OR OUTPUTS AND ASSUME ANY AND ALL RISKS ASSOCIATED WITH YOUR USE OR DISTRIBUTION
OF ANY OF THE GEMMA SERVICES OR OUTPUTS AND YOUR EXERCISE OF RIGHTS AND
PERMISSIONS UNDER THIS AGREEMENT.

### 4.4 LIMITATION OF LIABILITY

TO THE FULLEST EXTENT PERMITTED BY APPLICABLE LAW, IN NO EVENT AND UNDER NO
LEGAL THEORY, WHETHER IN TORT (INCLUDING NEGLIGENCE), PRODUCT LIABILITY,
CONTRACT, OR OTHERWISE, UNLESS REQUIRED BY APPLICABLE LAW, SHALL GOOGLE OR ITS
AFFILIATES BE LIABLE TO YOU FOR DAMAGES, INCLUDING ANY DIRECT, INDIRECT,
SPECIAL, INCIDENTAL, EXEMPLARY, CONSEQUENTIAL, OR PUNITIVE DAMAGES, OR LOST
PROFITS OF ANY KIND ARISING FROM THIS AGREEMENT OR RELATED TO, ANY OF THE GEMMA
SERVICES OR OUTPUTS EVEN IF GOOGLE OR ITS AFFILIATES HAVE BEEN ADVISED OF THE
POSSIBILITY OF SUCH DAMAGES.

### 4.5 Term, Termination, and Survival

The term of this Agreement will commence upon your acceptance of this Agreement
(including acceptance by your use, modification, or Distribution, reproduction,
performance or display of any portion or element of the Gemma Services) and will
continue in full force and effect until terminated in accordance with the terms
of this Agreement. Google may terminate this Agreement if you are in breach of
any term of this Agreement. Upon termination of this Agreement, you must delete
and cease use and Distribution of all copies of Gemma and Model Derivatives in
your possession or control. Sections 1, 2.1, 3.3, 4.2 to 4.9 shall survive the
termination of this Agreement.

### 4.6 Governing Law and Jurisdiction

This Agreement will be governed by the laws of the State of California without
regard to choice of law principles. The UN Convention on Contracts for the
International Sale of Goods does not apply to this Agreement. The state and
federal courts of Santa Clara County, California shall have exclusive
jurisdiction of any dispute arising out of this Agreement.

### 4.7 Severability

If any provision of this Agreement is held to be invalid, illegal or
unenforceable, the remaining provisions shall be unaffected thereby and remain
valid as if such provision had not been set forth herein.

### 4.8 Entire Agreement

This Agreement states all the terms agreed between the parties and supersedes
all other agreements between the parties as of the date of acceptance relating
to its subject matter.

### 4.9 No Waiver

Google will not be treated as having waived any rights by not exercising (or
delaying the exercise of) any rights under this Agreement.

## Appendix

- [Gemma 1](https://ai.google.dev/gemma/docs/core/model_card)
- [Gemma 1.1](https://ai.google.dev/gemma/docs/core/model_card)
- [Gemma 2](https://ai.google.dev/gemma/docs/core/model_card_2)
- [Gemma 3](https://ai.google.dev/gemma/docs/core/model_card_3)
- [Gemma 3n](https://ai.google.dev/gemma/docs/3n)
- [FunctionGemma](https://ai.google.dev/gemma/docs/functiongemma)
- [EmbeddingGemma](https://ai.google.dev/gemma/docs/embeddinggemma)
- [PaliGemma](https://ai.google.dev/gemma/docs/paligemma/model-card)
- [PaliGemma 2](https://ai.google.dev/gemma/docs/paligemma/model-card-2)
- [ShieldGemma](https://ai.google.dev/gemma/docs/shieldgemma/model_card)
- [ShieldGemma 2](https://ai.google.dev/gemma/docs/shieldgemma/model_card_2)
- [CodeGemma](https://ai.google.dev/gemma/docs/codegemma/model_card)
- [CodeGemma 1.1](https://ai.google.dev/gemma/docs/codegemma/model_card)
- [Gemma 2 JPN](https://huggingface.co/google/gemma-2-2b-jpn-it)
- [DataGemma RIG](https://www.kaggle.com/models/google/datagemma-rig)
- [DataGemma RAG](https://www.kaggle.com/models/google/datagemma-rag)
- [RecurrentGemma](https://ai.google.dev/gemma/docs/recurrentgemma/model_card)
- [Gemma Scope](https://ai.google.dev/gemma/docs/gemma_scope)
- [Gemma-APS](https://ai.google.dev/gemma/docs/gemma-aps)
- [T5Gemma](https://www.kaggle.com/models/google/t5gemma)
- [VaultGemma](https://www.kaggle.com/models/google/vaultgemma)
- [FunctionGemma](https://www.kaggle.com/models/google/functiongemma)
- [T5Gemma 2](https://www.kaggle.com/models/google/t5gemma-2)
- [TranslateGemma](https://www.kaggle.com/models/google/translategemma)

> [!NOTE]
> **Note:** Previous versions of these Terms are [archived here](https://ai.google.dev/gemma/terms-archive).
```

### `NOTICE` (verbatim)
Source: https://huggingface.co/stabilityai/stable-audio-3-optimized/blob/main/NOTICE

```text
Gemma is provided under and subject to the Gemma Terms of Use found at ai.google.dev/gemma/terms

```

