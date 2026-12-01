# License batch 40 (2026-12-01)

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

## Family `gronlp/gpt2-small-dutch`

- Representative repo: https://huggingface.co/GroNLP/gpt2-small-dutch (15,800 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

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

## Family `nvidia/fixer`

- Representative repo: https://huggingface.co/nvidia/Fixer (15,209 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

### Model card: License section (verbatim)

```text
Your use of the model is governed by the [NVIDIA Open Model License Agreement](https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/).
```

## Family `unsloth/gemma-2`

- Representative repo: https://huggingface.co/unsloth/gemma-2-2b-it (15,017 downloads)
- Other repos: none
- HF license tags in family: gemma
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `llamaindex/ocria-nano-1`

- Representative repo: https://huggingface.co/llamaindex/OCRia-nano-1 (14,857 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: LICENSE
- Gated: no

### `LICENSE` (verbatim)
Source: https://huggingface.co/llamaindex/OCRia-nano-1/blob/main/LICENSE

```text
                    OCRia-nano-1 MODEL LICENSE

Licensor: LlamaIndex, Inc.
Based on the AI Pubs Open RAIL-M License, Version 0.1, March 2, 2023 (http://licenses.ai/), as modified below.

LICENSING INQUIRIES: Anyone interested in licensing the Model or the Licensed Code, including for uses that Attachment A restricts, may contact LlamaIndex at https://www.llamaindex.ai/contact. This notice does not change the terms below.

PLEASE READ THESE TERMS CAREFULLY BEFORE USING THE MODEL, THE LICENSED CODE OR A DERIVATIVE WORK OF EITHER MADE AVAILABLE IN CONNECTION WITH THESE TERMS.  BY DOWNLOADING, REPRODUCING, DISTRIBUTING OR USING THE MODEL, THE LICENSED CODE OR A DERIVATIVE WORK OF EITHER IN ANY MANNER, YOU (“YOU”) AGREE TO BE BOUND BY THESE TERMS (THE “AGREEMENT”) TO THE EXCLUSION OF ALL OTHER TERMS. YOU REPRESENT AND WARRANT THAT YOU HAVE THE AUTHORITY TO ENTER INTO THIS AGREEMENT; IF YOU ARE ENTERING INTO THIS AGREEMENT ON BEHALF OF AN ORGANIZATION OR ENTITY, REFERENCES TO AND “YOU” IN THIS AGREEMENT, REFER TO THAT ORGANIZATION OR ENTITY. IF YOU DO NOT AGREE TO ALL OF THE FOLLOWING, YOU MAY NOT DOWNLOAD, REPRODUCE, DISTRIBUTE OR USE THE MODEL, THE LICENSED CODE OR A DERIVATIVE WORK OF EITHER IN ANY MANNER.
 Section  I:  PREAMBLE
This OpenRAIL-M License, as modified, is generally applicable to any machine-learning Model.
The “Open” nomenclature indicates that the licensed Model is be freely accessible to downstream and other users.  The “RAIL” nomenclature indicates that there are use restrictions prohibiting the use of the Model. These restrictions are intended to avoid potential misuse. This License specifies that the  use restrictions in the original License must apply to such derivatives. As modified, this License also covers the Licensed Code that Licensor distributes with the Model, on the same terms as the Model (see paragraph 1A).
NOW THEREFORE, You and Licensor agree as follows:
1. Definitions
(a) “Complementary Material” means the applicable source code and scripts used to define, run, load, benchmark or evaluate the Model, and used to prepare data for training or evaluation, if any. This includes any accompanying documentation, tutorials, examples, and any related information, if any. Complementary Material is not licensed under this License, except for the Licensed Code, which is.
(b) "Contribution" means any work, including the original version of the Model and any modifications or additions to that Model or Derivatives of the Model thereof, that is intentionally submitted to Licensor for inclusion in the Model by the rights owner or by an individual or legal entity authorized to submit on behalf of the rights owner. For the purposes of this definition, “submitted” means any form of electronic, verbal, or written communication sent to the Licensor or its representatives, including but not limited to communication on electronic mailing lists, source code control systems, and issue tracking systems that are managed by, or on behalf of, the Licensor for the purpose of discussing and improving the Model, but excluding communication that is conspicuously marked or otherwise designated in writing by the rights owner as "Not a Contribution."
(c) "Contributor"  means Licensor and any individual or legal entity on behalf of whom a Contribution has been received by Licensor and subsequently incorporated within the Model.
(d) “Data” means a collection of information and/or content extracted from the dataset used with the Model, including to train, pretrain, or otherwise evaluate the Model. The Data is not licensed under this License.
(e) “Derivatives of the Model” means all modifications to the Model, works based on the Model, or any other model which is created or initialized by transfer of patterns of the weights, parameters, activations or output of the Model, to the other model, in order to cause the other model to perform similarly to the Model, including - but not limited to - distillation methods entailing the use of intermediate data representations or methods based on the generation of synthetic data by the Model for training the other model.
(f) “Distribution” means any transmission, reproduction, publication, distribution, or other sharing of the Licensed Materials to a third party, including providing the Model or the Licensed Code as a hosted service made available by electronic or other remote means, including but not limited to API-based or web access.
(g) “Harm” includes but is not limited to physical, mental, psychological, financial and reputational damage, pain, or loss
(h) "License" means the terms and conditions for use, reproduction, and Distribution as defined in this document.
(i) “Licensor” means LlamaIndex, Inc., the rights owner of the Model, together with any entity authorized by it to distribute the Model.
(j) “Model” means any accompanying machine-learning based assemblies (including checkpoints), consisting of learnt weights, parameters (including optimizer states), corresponding to the model architecture as embodied in the Complementary Material, that have been trained or tuned, in whole or in part on the Data, using the Complementary Material.
(k) “Output” means the results of operating a Model or the Licensed Code as embodied in informational content resulting therefrom, including transcriptions and layout boxes.
(l) “Third Parties” means individuals or legal entities that are not under common control with Licensor or You.
(m) "You" (or "Your")  means an individual or legal entity exercising permissions granted by this License and/or making use of the Model for whichever purpose and in any field of use, including usage of the Model in an end-use application, including but not limited to a chatbot, translator, or image generator.
(n) “Research Purposes” means (i) non-commercial research, teaching and study, including at academic and non-profit institutions; (ii) evaluating or benchmarking the Model, by any person or organization, including publishing the results; and (iii) internal research and development that does not use the Model, its Derivatives or its Output in a product, service or production workflow offered to or used for third parties or for Your business operations.
(o) “Competing Service” means any product or service, including any API, hosted service or software, that offers document parsing, optical character recognition, or extraction of text, tables, charts or fields from documents, and that competes with any product or service offered by Licensor or its affiliates, including LlamaParse and LlamaCloud.
(p) “Licensed Code” means the configuration and data files (including character sets and model metadata), and any source code, that Licensor distributes together with the Model under this License in the repository in which Licensor publishes the Model, and any other file Licensor marks as licensed under this License. LiteParse, the software Licensor publishes to run the Model, is licensed separately under the Apache License, Version 2.0, and is not Licensed Code.
(q) “Derivatives of the Licensed Code” means any modification of the Licensed Code, any work based on or derived from the Licensed Code, including a translation or port of it to another programming language or framework, and any software that incorporates the Licensed Code in whole or in part.
(r) “Licensed Materials” means the Model, Derivatives of the Model, the Licensed Code and Derivatives of the Licensed Code.
1A. Licensed Code. Every grant, condition, use-based restriction and other provision of this License that applies to the Model applies equally to the Licensed Code, and every provision that applies to Derivatives of the Model applies equally to Derivatives of the Licensed Code. In particular, the Licensed Code may be used, reproduced, modified and Distributed only as this License permits for the Model, and the use-based restrictions of Attachment A, including its revenue and funding thresholds and the Competing Service restriction, apply to the Licensed Code and to its Output. The Licensed Code is not open-source software.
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
7.  Attribution.  In connection with any use or Distribution of any Model or Derivatives of the Model, You agree to give appropriate credit and attribution to Licensor, provide a link to the original Model or Derivatives of the Model, provide a copy of this License, and identify any changes You have made to the Model or Derivatives of the Model (collectively, the “Attribution”).  The Attribution must not suggest endorsement by any Licensor.
8.  Share-a-Like.  As a condition to the license and authorizations herein, You agree to apply this License (to the exclusion of all others) to any and all copies of the Model, Derivatives of the Model, and any changes or improvements to the Model or Derivatives of the Model. This paragraph does not apply to Output, except that Output may not be used to create a Derivative of the Model (for example, by distillation) other than for Research Purposes.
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
As conditions to the Licenses set forth in this Agreement, You agree not to use, reproduce, modify, create or Distribute the Licensed Materials or Output (collectively, “Use”)  in any of the following ways:
1. Legal:
(a) In any way that violates any applicable national, federal, state, local or international law or regulation; or
(b) to directly or indirectly infringe or misappropriate any third party intellectual property rights (including those of Licensor or any Contributor)
2. Commercial:
(a) for any purpose if You (your employer, or the entity you are affiliated with) generated more than two million US Dollars ($2,000,000) in gross revenue in the prior year, except where Your Use is limited to personal use or Research Purposes;
(b) for any purpose if You (your employer, or the entity you are affiliated with) has raised more than two million US dollars ($2,000,000) in total equity or debt funding from any source, except where Your Use is limited to personal use or Research Purposes; or
(c) to provide, or as part of, a Competing Service, whatever Your revenue or funding, except for Research Purposes.
Anyone interested in licensing the Model or the Licensed Code, including commercial and broader use licenses for the uses restricted above, may contact LlamaIndex at: https://www.llamaindex.ai/contact

Attachment B
THIRD-PARTY NOTICE
The Model was trained by Licensor and does not include third-party model weights. Part of its training labels were produced by OCRia-1, a model of Licensor; training also used public datasets under their own licenses, as listed in the Model's technical report. The Data is not licensed under this License.
The Model is run by LiteParse (https://github.com/run-llama/liteparse), licensed under the Apache License, Version 2.0, and by ONNX Runtime (https://github.com/microsoft/onnxruntime), licensed under the MIT License, or tract (https://github.com/sonos/tract), licensed under the Apache License, Version 2.0 or the MIT License. None of these are included in the Model, and each is governed by its own license.

```

### Model card: License section (verbatim)

```text
The weights are released under the [OCRia-nano-1 Model License](LICENSE), based on the AI Pubs Open RAIL-M license:

- **Free for research:** academic and non-profit research, teaching, evaluation and benchmarking by anyone (including
  publishing the results), and internal R&D that does not reach a product or production workflow.
- **Free for personal use, and for commercial use** by organizations under $2M in annual revenue and under $2M in
  total funding.
- **Commercial license needed** above those thresholds, and for any use in a document parsing, OCR or extraction
  product or service that competes with LlamaParse or LlamaCloud, whatever your size.

**Licensing:** anyone interested in licensing OCRia-nano-1 may contact LlamaIndex at
[https://www.llamaindex.ai/contact](https://www.llamaindex.ai/contact).

You own your outputs. [LiteParse](https://github.com/run-llama/liteparse), which runs the models, is open source under
the Apache License 2.0 and is not covered by this license; ONNX Runtime (MIT), which LiteParse downloads to run them,
keeps its own license. See Attachment B of the license.
```

## Family `apple/mobilevit-xx-small`

- Representative repo: https://huggingface.co/apple/mobilevit-xx-small (13,940 downloads)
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

## Family `facebook/contriever-msmarco`

- Representative repo: https://huggingface.co/facebook/contriever-msmarco (13,784 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

