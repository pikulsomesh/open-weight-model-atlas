# License batch 47 (2026-12-01)

> For each model family below, classify into tiers A-E per 03_license_tiers.md (strict policy: debatable cases take the more conservative tier with a treatment_note). For each, output YAML: family, license_name, tier, conditions (list: mau_cap, attribution, naming_restriction, aup, maas_restriction, region_exclusion, output_use_restriction, copyleft_scope, non_commercial), the verbatim clause (<= 2 sentences) driving each condition, effective use-case verdicts (internal_tool, saas, on_device, finetune_redistribute, api_resale: allowed / conditional / prohibited / unclear), treatment_note, and confidence. Mark anything ambiguous E.

## Family `mlabonne/neuraldaredevil`

- Representative repo: https://huggingface.co/mlabonne/NeuralDaredevil-8B-abliterated (15,995 downloads)
- Other repos: none
- HF license tags in family: llama3
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `llava-hf/llava-v1.6-vicuna`

- Representative repo: https://huggingface.co/llava-hf/llava-v1.6-vicuna-7b-hf (15,717 downloads)
- Other repos: none
- HF license tags in family: llama2
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `trmteb/turkish-embedding-model`

- Representative repo: https://huggingface.co/trmteb/turkish-embedding-model (15,665 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `nvidia/cosmos-reason1`

- Representative repo: https://huggingface.co/nvidia/Cosmos-Reason1-7B (15,627 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

### Model card: License section (verbatim)

```text
This model is released under the  [NVIDIA Open Model License](https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license). Additional Information: [Apache License 2.0](https://huggingface.co/datasets/choosealicense/licenses/blob/main/markdown/apache-2.0.md).

For a custom license, please contact [cosmos-license@nvidia.com](mailto:cosmos-license@nvidia.com).

Under the NVIDIA Open Model License, NVIDIA confirms:

* Models are commercially usable.
* You are free to create and distribute Derivative Models.
* NVIDIA does not claim ownership to any outputs generated using the Models or Derivative Models.

**Important Note**: If You bypass, disable, reduce the efficacy of, or circumvent any technical limitation, safety guardrail or associated safety guardrail hyperparameter, encryption, security, digital rights management, or authentication mechanism (collectively “Guardrail”) contained in the Model without a substantially similar Guardrail appropriate for your use case, your rights under this Agreement [NVIDIA Open Model License Agreement](https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license) will automatically terminate.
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

## Family `apple/mobilevit-xx-small`

- Representative repo: https://huggingface.co/apple/mobilevit-xx-small (15,497 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

### `LICENSE` (verbatim)
Source: https://huggingface.co/apple/mobilevit-xx-small/blob/main/LICENSE

```text
Disclaimer: IMPORTANT: This Apple Machine Learning Research Model is
specifically developed and released by Apple Inc. ("Apple") for the sole purpose
of scientific research of artificial intelligence and machine-learning
technology. “Apple Machine Learning Research Model” means the model, including
but not limited to algorithms, formulas, trained model weights, parameters,
configurations, checkpoints, and any related materials (including
documentation).

This Apple Machine Learning Research Model is provided to You by
Apple in consideration of your agreement to the following terms, and your use,
modification, creation of Model Derivatives, and or redistribution of the Apple
Machine Learning Research Model constitutes acceptance of this Agreement. If You
do not agree with these terms, please do not use, modify, create Model
Derivatives of, or distribute this Apple Machine Learning Research Model or
Model Derivatives.

* License Scope: In consideration of your agreement to abide by the following
  terms, and subject to these terms, Apple hereby grants you a personal,
  non-exclusive, worldwide, non-transferable, royalty-free, revocable, and
  limited license, to use, copy, modify, distribute, and create Model
  Derivatives (defined below) of the Apple Machine Learning Research Model
  exclusively for Research Purposes. You agree that any Model Derivatives You
  may create or that may be created for You will be limited to Research Purposes
  as well. “Research Purposes” means non-commercial scientific research and
  academic development activities, such as experimentation, analysis, testing
  conducted by You with the sole intent to advance scientific knowledge and
  research. “Research Purposes” does not include any commercial exploitation,
  product development or use in any commercial product or service.

* Distribution of Apple Machine Learning Research Model and Model Derivatives:
  If you choose to redistribute Apple Machine Learning Research Model or its
  Model Derivatives, you must provide a copy of this Agreement to such third
  party, and ensure that the following attribution notice be provided: “Apple
  Machine Learning Research Model is licensed under the Apple Machine Learning
  Research Model License Agreement.” Additionally, all Model Derivatives must
  clearly be identified as such, including disclosure of modifications and
  changes made to the Apple Machine Learning Research Model. The name,
  trademarks, service marks or logos of Apple may not be used to endorse or
  promote Model Derivatives or the relationship between You and Apple. “Model
  Derivatives” means any models or any other artifacts created by modifications,
  improvements, adaptations, alterations to the architecture, algorithm or
  training processes of the Apple Machine Learning Research Model, or by any
  retraining, fine-tuning of the Apple Machine Learning Research Model.

* No Other License: Except as expressly stated in this notice, no other rights
  or licenses, express or implied, are granted by Apple herein, including but
  not limited to any patent, trademark, and similar intellectual property rights
  worldwide that may be infringed by the Apple Machine Learning Research Model,
  the Model Derivatives or by other works in which the Apple Machine Learning
  Research Model may be incorporated.

* Compliance with Laws: Your use of Apple Machine Learning Research Model must
  be in compliance with all applicable laws and regulations.

* Term and Termination: The term of this Agreement will begin upon your
  acceptance of this Agreement or use of the Apple Machine Learning Research
  Model and will continue until terminated in accordance with the following
  terms. Apple may terminate this Agreement at any time if You are in breach of
  any term or condition of this Agreement. Upon termination of this Agreement,
  You must cease to use all Apple Machine Learning Research Models and Model
  Derivatives and permanently delete any copy thereof. Sections 3, 6 and 7 will
  survive termination.

* Disclaimer and Limitation of Liability: This Apple Machine Learning Research
  Model and any outputs generated by the Apple Machine Learning Research Model
  are provided on an “AS IS” basis. APPLE MAKES NO WARRANTIES, EXPRESS OR
  IMPLIED, INCLUDING WITHOUT LIMITATION THE IMPLIED WARRANTIES OF
  NON-INFRINGEMENT, MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE,
  REGARDING THE APPLE MACHINE LEARNING RESEARCH MODEL OR OUTPUTS GENERATED BY
  THE APPLE MACHINE LEARNING RESEARCH MODEL. You are solely responsible for
  determining the appropriateness of using or redistributing the Apple Machine
  Learning Research Model and any outputs of the Apple Machine Learning Research
  Model and assume any risks associated with Your use of the Apple Machine
  Learning Research Model and any output and results. IN NO EVENT SHALL APPLE BE
  LIABLE FOR ANY SPECIAL, INDIRECT, INCIDENTAL OR CONSEQUENTIAL DAMAGES ARISING
  IN ANY WAY OUT OF THE USE, REPRODUCTION, MODIFICATION AND/OR DISTRIBUTION OF
  THE APPLE MACHINE LEARNING RESEARCH MODEL AND ANY OUTPUTS OF THE APPLE MACHINE
  LEARNING RESEARCH MODEL, HOWEVER CAUSED AND WHETHER UNDER THEORY OF CONTRACT,
  TORT (INCLUDING NEGLIGENCE), STRICT LIABILITY OR OTHERWISE, EVEN IF APPLE HAS
  BEEN ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.

* Governing Law: This Agreement will be governed by and construed under the laws
  of the State of California without regard to its choice of law principles. The
  Convention on Contracts for the International Sale of Goods shall not apply to
  the Agreement except that the arbitration clause and any arbitration hereunder
  shall be governed by the Federal Arbitration Act, Chapters 1 and 2. 

Copyright (C) 2025 Apple Inc. All Rights Reserved.

```

## Family `facebook/mask2former-swin-large-cityscapes-semantic`

- Representative repo: https://huggingface.co/facebook/mask2former-swin-large-cityscapes-semantic (15,478 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `monadical-labs/minecraft-skin-generator-sdxl`

- Representative repo: https://huggingface.co/monadical-labs/minecraft-skin-generator-sdxl (15,433 downloads)
- Other repos: none
- HF license tags in family: openrail
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `taylorai/bge-micro`

- Representative repo: https://huggingface.co/TaylorAI/bge-micro (15,413 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `vaelico/wulver`

- Representative repo: https://huggingface.co/Vaelico/Wulver (15,344 downloads)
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

