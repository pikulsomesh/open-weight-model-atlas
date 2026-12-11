# License batch 92 (2026-12-11)

> For each model family below, classify into tiers A-E per 03_license_tiers.md (strict policy: debatable cases take the more conservative tier with a treatment_note). For each, output YAML: family, license_name, tier, conditions (list: mau_cap, attribution, naming_restriction, aup, maas_restriction, region_exclusion, output_use_restriction, copyleft_scope, non_commercial), the verbatim clause (<= 2 sentences) driving each condition, effective use-case verdicts (internal_tool, saas, on_device, finetune_redistribute, api_resale: allowed / conditional / prohibited / unclear), treatment_note, and confidence. Mark anything ambiguous E.

## Family `unrestricted/sulphur-2`

- Representative repo: https://huggingface.co/Unrestricted/Sulphur-2-base (2,543 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

### `LICENSE.txt` (verbatim)
Source: https://huggingface.co/Unrestricted/Sulphur-2-base/blob/main/LICENSE.txt

```text
                         LTX-2 Community License Agreement
                           License date: January 5, 2026


By using or distributing any portion or element of LTX-2, you agree
to be bound by this Agreement.

   1. Definitions.

      "Agreement" means the terms and conditions for the license, use,
      reproduction, and distribution of LTX-2 and the Complementary
      Materials, as specified in this document.

      "Control" means the direct or indirect ownership of more than
      fifty percent (50%) of the voting securities or other ownership
      interests, or the power to direct the management and policies of
      such Entity through voting rights, contract, or otherwise.

      "Data" means a collection of information and/or content extracted
      from the dataset used with LTX-2, including to train, pretrain,
      or otherwise evaluate LTX-2. The Data is not licensed under this
      Agreement.

      "Derivatives of LTX-2" means all modifications to LTX-2, works
      based on LTX-2, or any other model which is created or initialized
      by transfer of patterns of the weights, parameters, activations or
      output of LTX-2, to the other model, in order to cause the other
      model to perform similarly to LTX-2, including – but not limited
      to - distillation methods entailing the use of intermediate data
      representations or methods based on the generation of synthetic
      data by LTX-2 for training the other model. For clarity, Derivatives
      of LTX-2 include: (i) any fine-tuned or adapted weights, parameters,
      or checkpoints derived from LTX-2; (ii) derivative model architectures
      that incorporate or are based upon LTX-2's architecture; and
      (iii) any modified or extended versions of the Complementary
      Materials. All intellectual property rights in Derivatives of LTX-2
      shall be subject to the terms of this Agreement, and you may not
      claim exclusive ownership rights in any Derivatives of LTX-2 that
      would restrict the rights granted herein.

      "Entity" means any individual, corporation, partnership, limited
      liability company, or other legal entity. For purposes of this
      Agreement, an Entity shall be deemed to include, on an aggregative
      basis, all subsidiaries, affiliates, and other companies under
      common Control with such Entity. When determining whether an Entity
      meets any threshold under this Agreement (including revenue
      thresholds), all subsidiaries, affiliates, and companies under
      common Control shall be considered collectively.

      "Harm" includes but is not limited to physical, mental,
      psychological, financial and reputational damage, pain, or loss.

      "Licensor" or "Lightricks" means the owner that is granting the
      license under this Agreement. For the purposes of this Agreement,
      the Licensor is Lightricks Ltd.

      "LTX-2" means the large language models, text/image/video/audio/3D
      generation models, and multimodal large language models and their
      software and algorithms, including trained model weights, parameters
      (including optimizer states), machine-learning model code,
      inference-enabling code, training-enabling code, fine-tuning
      enabling code, accompanying source code, scripts, documentation,
      tutorials, examples, and all other elements of the foregoing
      distributed and made publicly available by Lightricks (including,
      for example, at https://github.com/Lightricks/LTX-2) for the LTX-2
      model released on January 5, 2026. This license is applicable to
      all LTX-2 versions released since January 5, 2026, and all future
      releases of LTX-2 under this license.

      "Output" means the results of operating LTX-2 as embodied in
      informational content resulting therefrom.

      "you" (or "your") means an individual or legal Entity licensing
      LTX-2 in accordance with this Agreement and/or making use of LTX-2
      for whichever purpose and in any field of use, including usage of
      LTX-2 in an end-use application - e.g. chatbot, translator, image
      generator.

   2. Grant of License. Subject to the terms and conditions of this
      Agreement, you are granted a non-exclusive, worldwide,
      non-transferable and royalty-free limited license under Licensor's
      intellectual property or other rights owned by Licensor embodied
      in LTX-2 to use, reproduce, prepare, distribute, publicly display,
      publicly perform, sublicense, copy, create derivative works of,
      and make modifications to LTX-2, for any purpose, subject to the
      restrictions set forth in Attachment A; provided however, that
      Entities with annual revenues of at least $10,000,000 (the
      "Commercial Entities") are required to obtain a paid commercial
      use license in order to use LTX-2 and Derivatives of LTX-2,
      subject to the terms and provisions of a different license (the
      "Commercial Use Agreement"), as will be provided by the Licensor.
      Commercial Entities interested in such a commercial license are
      required to [contact Licensor](https://ltx.io/model/licensing).
      Any commercial use of LTX-2 or Derivatives of LTX-2 by the
      Commercial Entities not in accordance with this Agreement and/or
      the Commercial Use Agreement is strictly prohibited and shall be
      deemed a material breach of this Agreement. Such material breach
      will be subject, in addition to any license fees owed to Licensor
      for the period such Commercial Entity used LTX-2 (as will be
      determined by Licensor), to liquidated damages, which will be paid
      to Licensor immediately upon demand, in an amount equal to double
      the amount that would otherwise have been paid by you for the
      relevant period of time. Such amount reflects a reasonable estimation
      of the losses and administrative costs incurred due to such breach.
      You agree and understand that this remedy does not limit the Licensor's
      right to pursue other remedies available at law or equity.

   3. Distribution and Redistribution. You may host for third parties
      remote access purposes (e.g. software-as-a-service), reproduce
      and distribute copies of LTX-2 or Derivatives of LTX-2 thereof in
      any medium, with or without modifications, provided that you meet
      the following conditions:

      (a) Use-based restrictions as referenced in paragraph 4 and all
          provisions of Attachment A MUST be included as an enforceable
          provision by you in any type of legal agreement (e.g. a
          license) governing the use and/or distribution of LTX-2 or
          Derivatives of LTX-2, and you shall give notice to subsequent
          users you distribute to, that LTX-2 or Derivatives of LTX-2
          are subject to paragraph 4 and Attachment A in their entirety,
          including all use restrictions and acceptable use policies;

      (b) You must provide any third party recipients of LTX-2 or
          Derivatives of LTX-2 a copy of this Agreement, including all
          attachments and use policies. Any Derivative of LTX-2 (as
          defined in Section 1, including but not limited to fine-tuned
          weights, modified training code, models trained on Outputs, or
          any other derivative) must be distributed exclusively under
          the terms of this Agreement with a complete copy of this
          license included;

      (c) You must cause any modified files to carry prominent notices
          stating that you changed the files;

      (d) You must retain all copyright, patent, trademark, and
          attribution notices excluding those notices that do not
          pertain to any part of LTX-2, Derivatives of LTX-2.

      You may add your own copyright statement to your modifications and
      may provide additional or different license terms and conditions -
      respecting paragraph 3(a) - for use, reproduction, or distribution
      of your modifications, or for any such Derivatives of LTX-2 as a
      whole, provided your use, reproduction, and distribution of LTX-2
      otherwise complies with the conditions stated in this Agreement,
      and you provide a complete copy of this Agreement with any such
      use, reproduction and distribution of LTX-2 and any Derivatives
      thereof.

   4. Use-based restrictions. The restrictions set forth in Attachment A
      are considered Use-based restrictions. Therefore, you cannot use
      LTX-2 and the Derivatives of LTX-2 in violation of the specified
      restricted uses. You may use LTX-2 subject to this Agreement,
      including only for lawful purposes and in accordance with the
      Agreement. "Use" may include creating any content with, fine-tuning,
      updating, running, training, evaluating and/or re-parametrizing
      LTX-2. You shall require all of your users who use LTX-2 or a
      Derivative of LTX-2 to comply with the terms of this paragraph 4.

   5. The Output You Generate. Except as set forth herein, Licensor
      claims no rights in the Output you generate using LTX-2. You are
      accountable for input you insert into LTX-2, the Output you
      generate and its subsequent uses. No use of the Output can
      contravene any provision as stated in the Agreement.

   6. Updates and Runtime Restrictions. To the maximum extent permitted
      by law, Licensor reserves the right to restrict (remotely or
      otherwise) usage of LTX-2 in violation of this Agreement, update
      LTX-2 through electronic means, or modify the Output of LTX-2
      based on updates. You shall undertake reasonable efforts to use
      the latest version of LTX-2. Any use of the non-current version
      of LTX-2 is done solely at your risk.

   7. Export Controls and Sanctions Compliance. You acknowledge that
      LTX-2, Derivatives of LTX-2 may be subject to export control laws
      and regulations, including but not limited to the U.S. Export
      Administration Regulations and sanctions programs administered by
      the Office of Foreign Assets Control (OFAC). You represent and
      warrant that you and any users of LTX-2 are not (i) located in,
      organized under the laws of, or ordinarily resident in any country
      or territory subject to comprehensive sanctions; (ii) identified
      on any U.S. government restricted party list, including the
      Specially Designated Nationals and Blocked Persons List; or
      (iii) otherwise prohibited from receiving LTX-2 under applicable
      law. You shall not export, re-export, or transfer LTX-2, directly
      or indirectly, in violation of any applicable export control or
      sanctions laws or regulations. You agree to comply with all
      applicable trade control laws and shall indemnify and hold
      Licensor harmless from any claims arising from your failure to
      comply with such laws.

   8. Trademarks and related. Nothing in this Agreement permits you to
      make use of Licensor's trademarks, trade names, logos or to
      otherwise suggest endorsement or misrepresent the relationship
      between the parties; and any rights not expressly granted herein
      are reserved by the Licensor.

   9. Disclaimer of Warranty. Unless required by applicable law or
      agreed to in writing, Licensor provides LTX-2 on an "AS IS" BASIS,
      WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or
      implied, including, without limitation, any warranties or
      conditions of TITLE, NON-INFRINGEMENT, MERCHANTABILITY, or FITNESS
      FOR A PARTICULAR PURPOSE. You are solely responsible for
      determining the appropriateness of using or redistributing LTX-2
      and Derivatives of LTX-2 and assume any risks associated with
      your exercise of permissions under this Agreement.

   10. Limitation of Liability. In no event and under no legal theory,
       whether in tort (including negligence), contract, or otherwise,
       unless required by applicable law (such as deliberate and grossly
       negligent acts) or agreed to in writing, shall Licensor be liable
       to you for damages, including any direct, indirect, special,
       incidental, or consequential damages of any character arising as
       a result of this Agreement or out of the use or inability to use
       LTX-2 (including but not limited to damages for loss of goodwill,
       work stoppage, computer failure or malfunction, or any and all
       other commercial damages or losses), even if Licensor has been
       advised of the possibility of such damages.

   11. Accepting Warranty or Additional Liability. While redistributing
       LTX-2 and Derivatives of LTX-2, you may, provided you do not
       violate the terms of this Agreement, choose to offer and charge
       a fee for, acceptance of support, warranty, indemnity, or other
       liability obligations. However, in accepting such obligations,
       you may act only on your own behalf and on your sole
       responsibility, not on behalf of Licensor, and only if you agree
       to indemnify, defend, and hold Licensor harmless for any liability
       incurred by, or claims asserted against Licensor, by reason of
       your accepting any such warranty or additional liability.

   12. Governing Law. This Agreement and all relations, disputes, claims
       and other matters arising hereunder (including non-contractual
       disputes or claims) will be governed exclusively by, and construed
       exclusively in accordance with, the laws of the State of New York.
       To the extent permitted by law, choice of laws rules and the
       United Nations Convention on Contracts for the International Sale
       of Goods will not apply. For the purposes of adjudicating any
       action or proceeding to enforce the terms of this Agreement, you
       hereby irrevocably consent to the exclusive jurisdiction of, and
       venue in, the federal and state courts located in the County of
       New York within the State of New York. The prevailing party in
       any claim or dispute between the parties under this Agreement
       will be entitled to reimbursement of its reasonable attorneys'
       fees and costs. You hereby waive the right to a trial by jury,
       to participate in a class or representative action (including in
       arbitration), or to combine individual proceedings in court or
       in arbitration without the consent of all parties.

   13. Term and Termination. This Agreement is effective upon your
       acceptance and continues until terminated. Licensor may terminate
       this Agreement immediately upon written notice to you if you
       breach any provision of this Agreement, including but not limited
       to violations of the use restrictions in Attachment A or
       unauthorized commercial use. Upon termination: (a) all rights
       granted to you under this Agreement will immediately cease;
       (b) you must immediately cease all use of LTX-2 and Derivatives
       of LTX-2; (c) you must delete or destroy all copies of LTX-2
       and Derivatives of LTX-2 in your possession or control; and
       (d) you must notify any third parties to whom you distributed
       LTX-2 or Derivatives of LTX-2 of the termination. Sections 8-13,
       and Section 15 shall survive termination of this Agreement.
       Termination does not relieve you of any obligations incurred
       prior to termination, including payment obligations under
       Section 2. In addition, if You commence a lawsuit or other
       proceedings (including a cross-claim or counterclaim in a lawsuit)
       against Licensor or any person or entity alleging that LTX-2 or
       any Output, or any portion of any of the foregoing, infringe any
       intellectual property or other right owned or licensable by you,
       then all licenses granted to you under this Agreement shall
       terminate as of the date such lawsuit or other proceeding is filed.

   14. Disputes and Arbitration. All disputes arising in connection with
       this Agreement shall be finally settled by arbitration under the
       Rules of Arbitration of the International Chamber of Commerce
       ("ICC Rules"), by one (1) arbitrator appointed in accordance with
       the ICC Rules. The seat of arbitration shall be New York, NY, USA,
       and the proceedings shall be conducted in English. The arbitrator
       shall be empowered to grant any relief that a court could grant.
       Judgment on the arbitration award may be entered by any court
       having jurisdiction thereof. Each party waives its right to a
       trial by jury and to participate in any class or representative
       action.

   15. If any provision of this Agreement is held to be
       invalid, illegal
       or unenforceable, the remaining provisions shall be unaffected
       thereby and remain valid as if such provision had not been set
       forth herein.

   END OF TERMS AND CONDITIONS

   ATTACHMENT A: Use Restrictions

      When using the Outputs, LTX-2 and any Derivatives thereof, you
      will comply with the Acceptable Use Policy. In addition, you
      agree not to use the Outputs, LTX-2 or its Derivatives in any
      of the following ways:

      1. In any way that violates any applicable national, federal,
         state, local or international law or regulation;

      2. For the purpose of exploiting, Harming or attempting to
         exploit or Harm minors in any way;

      3. To generate or disseminate false information and/or content
         with the purpose of Harming others;

      4. To generate or disseminate personal identifiable information
         that can be used to Harm an individual;

      5. To generate or disseminate information and/or content (e.g.
         images, code, posts, articles), and place the information
         and/or content in any context (e.g. bot generating tweets)
         without expressly and intelligibly disclaiming that the
         information and/or content is machine generated;

      6. To defame, disparage or otherwise harass others;

      7. To impersonate or attempt to impersonate (e.g. deepfakes)
         others without their consent;

      8. For fully automated decision making that adversely impacts an
         individual's legal rights or otherwise creates or modifies a
         binding, enforceable obligation;

      9. For any use intended to or which has the effect of
         discriminating against or Harming individuals or groups based
         on online or offline social behavior or known or predicted
         personal or personality characteristics;

      10. To exploit any of the vulnerabilities of a specific group of
          persons based on their age, social, physical or mental
          characteristics, in order to materially distort the behavior
          of a person pertaining to that group in a manner that causes
          or is likely to cause that person or another person physical
          or psychological Harm;

      11. For any use intended to or which has the effect of
          discriminating against individuals or groups based on legally
          protected characteristics or categories;

      12. To provide medical advice and medical results interpretation;

      13. To generate or disseminate information for the purpose to be
          used for administration of justice, law enforcement,
          immigration or asylum processes, such as predicting an
          individual will commit fraud/crime commitment (e.g. by text
          profiling, drawing causal relationships between assertions
          made in documents, indiscriminate and arbitrarily-targeted use);

      14. To generate and/or disseminate malware (including – but not
          limited to – ransomware) or any other content to be used for
          the purpose of harming electronic systems;

      15. To engage in, promote, incite, or facilitate discrimination
          or other unlawful or harmful conduct in the provision of
          employment, employment benefits, credit, housing, or other
          essential goods and services;

      16. To engage in, promote, incite, or facilitate the harassment,
          abuse, threatening, or bullying of individuals or groups of
          individuals;

      17. For military, warfare, nuclear industries or applications,
          weapons development, or any use in connection with activities
          that may cause death, personal injury, or severe physical or
          environmental damage;

      18. For commercial use only: To train, improve, or fine-tune any
          other machine learning model, artificial intelligence system,
          or competing model, except for Derivatives of LTX-2 as
          expressly permitted under this Agreement;

      19. To circumvent, disable, or interfere with any technical
          limitations, safety features, content filters, or use
          restrictions implemented in LTX-2 by Licensor;

      20. To use LTX-2 or Derivatives of LTX-2 in any product, service,
          or application that directly competes with Licensor's
          commercial products or services, or is designed to replace or
          substitute Licensor's offerings in the market, without
          obtaining a separate commercial license from Licensor.

```

## Family `shrijanagain/speed2`

- Representative repo: https://huggingface.co/Shrijanagain/SPEED2-V0-0B7-CPT-SFT-fp8cpt (2,519 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `coral-project/roest-v3-wav2vec2`

- Representative repo: https://huggingface.co/CoRal-project/roest-v3-wav2vec2-315m (2,496 downloads)
- Other repos: none
- HF license tags in family: openrail
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `datalab-to/lift`

- Representative repo: https://huggingface.co/datalab-to/lift (2,476 downloads)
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

## Family `apple/openelm`

- Representative repo: https://huggingface.co/apple/OpenELM-270M (2,455 downloads)
- Other repos: none
- HF license tags in family: apple-amlr
- Current atlas tier (pre-audit): E
- Card license_link: LICENSE
- Gated: no

### `LICENSE` (verbatim)
Source: https://huggingface.co/apple/OpenELM-270M/blob/main/LICENSE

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

## Family `internlm/internlm2-math-plus`

- Representative repo: https://huggingface.co/internlm/internlm2-math-plus-7b (2,421 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `coral-project/roest-v3-whisper`

- Representative repo: https://huggingface.co/CoRal-project/roest-v3-whisper-1.5b (2,398 downloads)
- Other repos: none
- HF license tags in family: openrail
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `huggingfacem4/florence-2-docvqa`

- Representative repo: https://huggingface.co/HuggingFaceM4/Florence-2-DocVQA (2,396 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `embaas/sentence-transformers-multilingual-e5`

- Representative repo: https://huggingface.co/embaas/sentence-transformers-multilingual-e5-base (2,376 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

