# License batch 101 (2026-12-07)

> For each model family below, classify into tiers A-E per 03_license_tiers.md (strict policy: debatable cases take the more conservative tier with a treatment_note). For each, output YAML: family, license_name, tier, conditions (list: mau_cap, attribution, naming_restriction, aup, maas_restriction, region_exclusion, output_use_restriction, copyleft_scope, non_commercial), the verbatim clause (<= 2 sentences) driving each condition, effective use-case verdicts (internal_tool, saas, on_device, finetune_redistribute, api_resale: allowed / conditional / prohibited / unclear), treatment_note, and confidence. Mark anything ambiguous E.

<<<<<<< HEAD
## Family `joeygambino/joyai-echo-ltx23-echovid-ltxaud-surgical`

- Representative repo: https://huggingface.co/joeygambino/joyai-echo-ltx23-echoVid-ltxAud-surgical (1,035 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: https://huggingface.co/Lightricks/LTX-2/blob/main/LICENSE.txt
- Gated: no

### `LICENSE` (verbatim)
Source: https://huggingface.co/joeygambino/joyai-echo-ltx23-echoVid-ltxAud-surgical/blob/main/LICENSE

```text
                         LTX-2 Community License Agreement
                           License date: January 5, 2026


By using or distributing any portion or element of LTX-2, you agree
to be bound by this Agreement.

   1. Definitions.

      "Agreement" means the terms and conditions for the license, use,
      reproduction, and distribution of LTX-2 and the Complementary
      Materials, as specified in this document.

      "Control" means the direct or indirect ownership of fifty percent
      (50%) or more of the voting securities or other ownership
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
      required to contact Licensor. Any commercial use of LTX-2 or
      Derivatives of LTX-2 by the Commercial Entities not in accordance
      with this Agreement and/or the Commercial Use Agreement is strictly
      prohibited and shall be deemed a material breach of this Agreement.
      Such material breach will be subject, in addition to any license
      fees owed to Licensor for the period such Commercial Entity used
      LTX-2 (as will be determined by Licensor), to liquidated damages,
      which will be paid to Licensor immediately upon demand, in an
      amount equal to double the amount that would otherwise have been
      paid by you for the relevant period of time. Such amount reflects
      a reasonable estimation of the losses and administrative costs
      incurred due to such breach. You agree and understand that this
      remedy does not limit the Licensor's right to pursue other remedies
      available at law or equity.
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

## Family `bigscience/bloomz-1b7`

- Representative repo: https://huggingface.co/bigscience/bloomz-1b7 (1,034 downloads)
- Other repos: none
- HF license tags in family: bigscience-bloom-rail-1.0
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `argosa/d-fine-seg`

- Representative repo: https://huggingface.co/ArgoSA/D-FINE-seg (1,026 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: https://github.com/ArgoHA/D-FINE-seg#license
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

### Model card: License section (verbatim)

```text
- The code and the COCO-pretrained checkpoints (detection, instance segmentation, person keypoints) are Apache-2.0.
- The Cityscapes semantic-segmentation checkpoints (`dfine_sem_*_cityscapes.pt`) are derivative works of the [Cityscapes dataset](https://www.cityscapes-dataset.com/) and inherit its [terms of use](https://www.cityscapes-dataset.com/license/): non-commercial purposes only (academic research, teaching, scientific publications, personal experimentation), no commercial gain. Train on your own data and the resulting model is yours to ship - the code stays Apache-2.0 (no AGPL).
```

## Family `metric-ai/armenian-text-embeddings-1`

- Representative repo: https://huggingface.co/Metric-AI/armenian-text-embeddings-1 (1,026 downloads)
=======
## Family `yaolily/timechat-captioner-grpo`

- Representative repo: https://huggingface.co/yaolily/TimeChat-Captioner-GRPO-7B (117 downloads)
>>>>>>> origin/main
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

<<<<<<< HEAD
## Family `aubmindlab/aragpt2-medium`

- Representative repo: https://huggingface.co/aubmindlab/aragpt2-medium (1,024 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

### `LICENSE` (verbatim)
Source: https://huggingface.co/aubmindlab/aragpt2-medium/blob/main/LICENSE

```text
==========================================
SOFTWARE LICENSE AGREEMENT - AraGPT2
==========================================

* NAME:  AraGPT2: Pre-Training Text Discriminatorsfor Arabic Language Understanding

* ACKNOWLEDGMENTS

This [software] was generated by [American
University of Beirut] (“Owners”). The statements
made herein are solely the responsibility of the author[s].

 The following software programs and programs have been used in the
 generation of [AraGPT2]:

	+ gpt-2-simple
	   - Max Woolf, 2020.
	   - License and link : https://github.com/minimaxir/gpt-2-simple

	+ GPT2-ML
	   - Zhibo Zhang, GPT2-ML: GPT-2 for Multiple Languages, 2019
	   - License and link : https://github.com/imcaspar/gpt2-ml

	+ PyArabic
	   - T. Zerrouki, Pyarabic, An Arabic language library for Python,
	        https://pypi.python.org/pypi/pyarabic/, 2010
	   - License and link: https://github.com/linuxscout/pyarabic/

* LICENSE

This software and database is being provided to you, the LICENSEE,
by the Owners under the following license. By obtaining, using and/or
copying this software and database, you agree that you have read,
understood, and will comply with these terms and conditions.  You
further agree that you have read and you will abide by the license
agreements provided in the above links under “acknowledgements”:
Permission to use, copy, modify and distribute this software and
database and its documentation for any purpose and without fee or
royalty is hereby granted, provided that you agree to comply with the
following copyright notice and statements, including the disclaimer,
and that the same appear on ALL copies of the software, database and
documentation, including modifications that you make for internal use
or for distribution. [AraGPT2] Copyright 2020 by [American University
of Beirut]. All rights reserved. If you remix, transform, or build
upon the material, you must distribute your contributions under the
same license as this one. You may not apply legal terms or technological
measures that legally restrict others from doing anything this license
permits. THIS SOFTWARE IS PROVIDED "AS IS" AND THE OWNERS MAKE NO
REPRESENTATIONS OR WARRANTIES, EXPRESS OR IMPLIED. BY WAY OF EXAMPLE,
BUT NOT LIMITATION, THE OWNERS MAKE NO REPRESENTATIONS OR WARRANTIES OF
MERCHANT-ABILITY OR FITNESS FOR ANY PARTICULAR PURPOSE OR THAT THE USE OF
THE LICENSED SOFTWARE, DATABASE OR DOCUMENTATION WILL NOT INFRINGE ANY THIRD
PARTY PATENTS, COPYRIGHTS, TRADEMARKS OR OTHER RIGHTS. The name of the
Owners may not be used in advertising or publicity pertaining to
distribution of the software and/or database. Title to copyright in
this software, database and any associated documentation shall at all
times remain with the Owners and LICENSEE agrees to preserve same.

The use of AraGPT2 should be cited as follows:

@inproceedings{antoun-etal-2021-aragpt2,
    title = "{A}ra{GPT}2: Pre-Trained Transformer for {A}rabic Language Generation",
    author = "Antoun, Wissam  and
      Baly, Fady  and
      Hajj, Hazem",
    booktitle = "Proceedings of the Sixth Arabic Natural Language Processing Workshop",
    month = apr,
    year = "2021",
    address = "Kyiv, Ukraine (Virtual)",
    publisher = "Association for Computational Linguistics",
    url = "https://www.aclweb.org/anthology/2021.wanlp-1.21",
    pages = "196--207",
}

[AraGPT2] Copyright 2020 by [American University of Beirut].
All rights reserved.
==========================================
```

## Family `tencent/weviscut`

- Representative repo: https://huggingface.co/tencent/WeVisCut (1,022 downloads)
- Other repos: none
- HF license tags in family: other
=======
## Family `lmms-lab/llava-next-video`

- Representative repo: https://huggingface.co/lmms-lab/LLaVA-NeXT-Video-7B-DPO (116 downloads)
- Other repos: none
- HF license tags in family: llama2
>>>>>>> origin/main
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

### Model card: License section (verbatim)

```text
The WeVisCut code is released under the [Apache License 2.0](https://github.com/Tencent/WeVisCut/blob/main/LICENSE). Model weights and third-party components are subject to their respective license terms.
```

## Family `apple/deeplabv3-mobilevit-xx-small`

- Representative repo: https://huggingface.co/apple/deeplabv3-mobilevit-xx-small (1,014 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

### `LICENSE` (verbatim)
Source: https://huggingface.co/apple/deeplabv3-mobilevit-xx-small/blob/main/LICENSE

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

## Family `lightricks/ltx-video-iclora-pose`

- Representative repo: https://huggingface.co/Lightricks/LTX-Video-ICLoRA-pose-13b-0.9.7 (1,007 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

### Model card: License section (verbatim)

```text
For licensing information, please refer to the [LTXV Open Weights License](LTX-Video-Open-Weights-License-0.X.txt).
```

## Family `typhoon-ai/llama3.2-typhoon2`

- Representative repo: https://huggingface.co/typhoon-ai/llama3.2-typhoon2-3b-instruct (1,005 downloads)
- Other repos: none
- HF license tags in family: llama3.2
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `was/pika-h3-flex-ptd`

- Representative repo: https://huggingface.co/WAS/Pika-H3-Flex-PTD (1,000 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: LICENSE
- Gated: no

### `LICENSE` (verbatim)
Source: https://huggingface.co/WAS/Pika-H3-Flex-PTD/blob/main/LICENSE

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
Source: https://huggingface.co/WAS/Pika-H3-Flex-PTD/blob/main/NOTICE

```text
MiniMax H3 is licensed under the MiniMax H3 Community License Agreement, Copyright © 2026 MiniMax. All Rights Reserved.

Pika H3 Flex adapters (Pika-Labs/Pika-H3-Flex)
Copyright © 2026 Mellis, Inc.
These adapters are Model Derivatives of MiniMax H3 and are distributed under the
MiniMax H3 Community License Agreement.

Int8 PTD four-step files (nynxz/MiniMax-H3-PTD-LoRAs)
ptd/ptd_h3_4step_int8.safetensors and ptd/ptd_h3_ref2va_4step_int8.safetensors, by Nynxz.
Modified from the two PTD releases below: the fl2va file converted from the released training
checkpoint to ComfyUI safetensors, and in both the adapter factors quantized to int8 with one
float32 scale per row. Model Derivatives of MiniMax H3, distributed under the MiniMax H3
Community License Agreement. https://huggingface.co/nynxz/MiniMax-H3-PTD-LoRAs/blob/main/NOTICE

PTD few-step students of MiniMax-H3, fl2va four-step (epfl-vita/PTD-weights)
These PTD adapter weights were trained by EPFL VITA Lab based on the paper
"Parametric Trajectory Distillation for Few-Step Video Generation (PTD)". They are
Model Derivatives of MiniMax H3 and are subject to the MiniMax H3 Community License Agreement.

Ref2VA PTD LoRAs, four-step (taobao-content-ai/MiniMax-H3-PTD-LoRAs)
Model Derivatives of MiniMax H3, distributed under the MiniMax H3 Community License Agreement.

Modifications
The files in this repository were modified by WAS (WAS Node Suite) in 2026. Each one is one of
the int8 PTD four-step files above, with a Pika H3 Flex adapter stored once as a shared section
applied at strength 0.5. The tensors of both sources are otherwise unchanged. Each file's
safetensors metadata records both sources by name and SHA-256.

```

### Model card: License section (verbatim)

```text
MiniMax H3 Community License Agreement. See [LICENSE](LICENSE) and [NOTICE](NOTICE).
```

## Family `matthijs/mms-tts-eng`

- Representative repo: https://huggingface.co/Matthijs/mms-tts-eng (115 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `vita-mllm/vita-1.5`

- Representative repo: https://huggingface.co/VITA-MLLM/VITA-1.5 (110 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `abacusai/dracarys`

- Representative repo: https://huggingface.co/abacusai/Dracarys-72B-Instruct (103 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: https://huggingface.co/Qwen/Qwen2-72B-Instruct/blob/main/LICENSE
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `abacusai/smaug-qwen2`

- Representative repo: https://huggingface.co/abacusai/Smaug-Qwen2-72B-Instruct (100 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: https://huggingface.co/Qwen/Qwen2-72B-Instruct/blob/main/LICENSE
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `argilla-warehouse/llama-3.1`

- Representative repo: https://huggingface.co/argilla-warehouse/Llama-3.1-8B-MagPie-Ultra (76 downloads)
- Other repos: none
- HF license tags in family: llama3.1
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `manu/sentence-croissant-alpha-v0.3`

- Representative repo: https://huggingface.co/manu/sentence_croissant_alpha_v0.3 (74 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `yifanzhang114/slime-vicuna`

- Representative repo: https://huggingface.co/yifanzhang114/SliME-vicuna-13B (33 downloads)
- Other repos: yifanzhang114/SliME-vicuna-7B
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

### Model card: License section (verbatim)

```text
Llama 2 is licensed under the LLAMA 2 Community License, 
Copyright (c) Meta Platforms, Inc. All Rights Reserved.

**Where to send questions or comments about the model:**
https://github.com/yfzhang114/SliME/issues
```

## Family `syzygyresearch/miniac-embed`

- Representative repo: https://huggingface.co/SyzygyResearch/miniac-embed (61 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

