# License batch 60 (2026-12-15)

> For each model family below, classify into tiers A-E per 03_license_tiers.md (strict policy: debatable cases take the more conservative tier with a treatment_note). For each, output YAML: family, license_name, tier, conditions (list: mau_cap, attribution, naming_restriction, aup, maas_restriction, region_exclusion, output_use_restriction, copyleft_scope, non_commercial), the verbatim clause (<= 2 sentences) driving each condition, effective use-case verdicts (internal_tool, saas, on_device, finetune_redistribute, api_resale: allowed / conditional / prohibited / unclear), treatment_note, and confidence. Mark anything ambiguous E.

## Family `phaimodellab/phai-m1`

- Representative repo: https://huggingface.co/PhaiModelLab/Phai-M1 (11,700 downloads)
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

## Family `aida-upm/mstsb-paraphrase-multilingual-mpnet`

- Representative repo: https://huggingface.co/AIDA-UPM/mstsb-paraphrase-multilingual-mpnet-base-v2 (11,635 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `openthaigpt/openthaigpt1.5`

- Representative repo: https://huggingface.co/openthaigpt/openthaigpt1.5-7b-instruct (11,599 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

### `LICENSE` (verbatim)
Source: https://huggingface.co/openthaigpt/openthaigpt1.5-7b-instruct/blob/main/LICENSE

```text
Qwen LICENSE AGREEMENT
 
Qwen LICENSE AGREEMENT Release Date: September 19, 2024
 
By clicking to agree or by using or distributing any portion or element of the Qwen Materials, you will be deemed to have recognized and accepted the content of this Agreement, which is effective immediately.
 
1. Definitions
    a. This Qwen LICENSE AGREEMENT (this "Agreement") shall mean the terms and conditions for use, reproduction, distribution and modification of the Materials as defined by this Agreement.
    b. "We" (or "Us") shall mean Alibaba Cloud.
    c. "You" (or "Your") shall mean a natural person or legal entity exercising the rights granted by this Agreement and/or using the Materials for any purpose and in any field of use.
    d. "Third Parties" shall mean individuals or legal entities that are not under common control with us or you.
    e. "Qwen" shall mean the large language models, and software and algorithms, consisting of trained model weights, parameters (including optimizer states), machine-learning model code, inference-enabling code, training-enabling code, fine-tuning enabling code and other elements of the foregoing distributed by us.
    f. "Materials" shall mean, collectively, Alibaba Cloud's proprietary Qwen and Documentation (and any portion thereof) made available under this Agreement.
    g. "Source" form shall mean the preferred form for making modifications, including but not limited to model source code, documentation source, and configuration files.
    h. "Object" form shall mean any form resulting from mechanical transformation or translation of a Source form, including but not limited to compiled object code, generated documentation, and conversions to other media types.
 
2. Grant of Rights
You are granted a non-exclusive, worldwide, non-transferable and royalty-free limited license under Alibaba Cloud's intellectual property or other rights owned by us embodied in the Materials to use, reproduce, distribute, copy, create derivative works of, and make modifications to the Materials.
 
3. Redistribution
You may distribute copies or make the Materials, or derivative works thereof, available as part of a product or service that contains any of them, with or without modifications, and in Source or Object form, provided that you meet the following conditions:
    a. You shall give any other recipients of the Materials or derivative works a copy of this Agreement;
    b. You shall cause any modified files to carry prominent notices stating that you changed the files;
    c. You shall retain in all copies of the Materials that you distribute the following attribution notices within a "Notice" text file distributed as a part of such copies: "Qwen is licensed under the Qwen LICENSE AGREEMENT, Copyright (c) Alibaba Cloud. All Rights Reserved."; and
    d. You may add your own copyright statement to your modifications and may provide additional or different license terms and conditions for use, reproduction, or distribution of your modifications, or for any such derivative works as a whole, provided your use, reproduction, and distribution of the work otherwise complies with the terms and conditions of this Agreement.
 
4. Restrictions
If you are commercially using the Materials, and your product or service has more than 100 million monthly active users, you shall request a license from us. You cannot exercise your rights under this Agreement without our express authorization.
 
5. Rules of use
    a. The Materials may be subject to export controls or restrictions in China, the United States or other countries or regions. You shall comply with applicable laws and regulations in your use of the Materials.
    b. If you use the Materials or any outputs or results therefrom to create, train, fine-tune, or improve an AI model that is distributed or made available, you shall prominently display “Built with Qwen” or “Improved using Qwen” in the related product documentation.
 
6. Intellectual Property
    a. We retain ownership of all intellectual property rights in and to the Materials and derivatives made by or for us. Conditioned upon compliance with the terms and conditions of this Agreement, with respect to any derivative works and modifications of the Materials that are made by you, you are and will be the owner of such derivative works and modifications.
    b. No trademark license is granted to use the trade names, trademarks, service marks, or product names of us, except as required to fulfill notice requirements under this Agreement or as required for reasonable and customary use in describing and redistributing the Materials.
    c. If you commence a lawsuit or other proceedings (including a cross-claim or counterclaim in a lawsuit) against us or any entity alleging that the Materials or any output therefrom, or any part of the foregoing, infringe any intellectual property or other right owned or licensable by you, then all licenses granted to you under this Agreement shall terminate as of the date such lawsuit or other proceeding is commenced or brought.
 
7. Disclaimer of Warranty and Limitation of Liability
    a. We are not obligated to support, update, provide training for, or develop any further version of the Qwen Materials or to grant any license thereto.
    b. THE MATERIALS ARE PROVIDED "AS IS" WITHOUT ANY EXPRESS OR IMPLIED WARRANTY OF ANY KIND INCLUDING WARRANTIES OF MERCHANTABILITY, NONINFRINGEMENT, OR FITNESS FOR A PARTICULAR PURPOSE. WE MAKE NO WARRANTY AND ASSUME NO RESPONSIBILITY FOR THE SAFETY OR STABILITY OF THE MATERIALS AND ANY OUTPUT THEREFROM.
    c. IN NO EVENT SHALL WE BE LIABLE TO YOU FOR ANY DAMAGES, INCLUDING, BUT NOT LIMITED TO ANY DIRECT, OR INDIRECT, SPECIAL OR CONSEQUENTIAL DAMAGES ARISING FROM YOUR USE OR INABILITY TO USE THE MATERIALS OR ANY OUTPUT OF IT, NO MATTER HOW IT’S CAUSED.
    d. You will defend, indemnify and hold harmless us from and against any claim by any third party arising out of or related to your use or distribution of the Materials.
 
8. Survival and Termination.
    a. The term of this Agreement shall commence upon your acceptance of this Agreement or access to the Materials and will continue in full force and effect until terminated in accordance with the terms and conditions herein.
    b. We may terminate this Agreement if you breach any of the terms or conditions of this Agreement. Upon termination of this Agreement, you must delete and cease use of the Materials. Sections 7 and 9 shall survive the termination of this Agreement.
 
9. Governing Law and Jurisdiction.
    a. This Agreement and any dispute arising out of or relating to it will be governed by the laws of China, without regard to conflict of law principles, and the UN Convention on Contracts for the International Sale of Goods does not apply to this Agreement.
    b. The People's Courts in Hangzhou City shall have exclusive jurisdiction over any dispute arising out of this Agreement.
```

## Family `vikhyatk/moondream1`

- Representative repo: https://huggingface.co/vikhyatk/moondream1 (11,507 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `nvidia/nvidia-nemotron-parse-v1.2`

- Representative repo: https://huggingface.co/nvidia/NVIDIA-Nemotron-Parse-v1.2 (11,505 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

### Model card: License section (verbatim)

```text
Governing Terms: Your use of this model is governed by the: [NVIDIA Nemotron Open Model License](https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-nemotron-open-model-license/). Use of the tokenizer included in this model is governed by the [CC-BY-4.0 license](https://creativecommons.org/licenses/by/4.0/).<br>
```

## Family `openchat/openchat-3.6`

- Representative repo: https://huggingface.co/openchat/openchat-3.6-8b-20240522 (11,453 downloads)
- Other repos: none
- HF license tags in family: llama3
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `ricecake/krea-2-anime-tuned-raw`

- Representative repo: https://huggingface.co/ricecake/Krea-2-Anime-tuned-Raw (11,351 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: https://cdn.jsdelivr.net/gh/krea-ai/krea-2@db3984fbc6e13b34c0064990fc2d95ac64d00058/assets/hf_samples/LICENSE.pdf
- Gated: yes

### `LICENSE.pdf`: NOT FETCHED (gated or missing; set HF_TOKEN and accept the terms)
Link: https://huggingface.co/ricecake/Krea-2-Anime-tuned-Raw/blob/main/LICENSE.pdf

### `NOTICE`: NOT FETCHED (gated or missing; set HF_TOKEN and accept the terms)
Link: https://huggingface.co/ricecake/Krea-2-Anime-tuned-Raw/blob/main/NOTICE

### Model card: License section (verbatim)

```text
- Distributed under the [Krea 2 Community License Agreement](https://cdn.jsdelivr.net/gh/krea-ai/krea-2@db3984fbc6e13b34c0064990fc2d95ac64d00058/assets/hf_samples/LICENSE.pdf) (`LICENSE.pdf`; see `NOTICE`). This model is a modified derivative of the Krea Model and is neither an official Krea product nor endorsed by Krea.
- If you deploy this model, the license requires implementing content filters (§4.2), complying with the [Acceptable Use Policy](https://www.krea.ai/krea-2-use-policy), and disclosing AI-generated outputs where applicable (§4.3).
```

## Family `kakaocorp/kanana-1.5-v`

- Representative repo: https://huggingface.co/kakaocorp/kanana-1.5-v-3b-instruct (11,271 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: LICENSE
- Gated: no

### `LICENSE` (verbatim)
Source: https://huggingface.co/kakaocorp/kanana-1.5-v-3b-instruct/blob/main/LICENSE

```text
KANANA LICENSE AGREEMENT

Kanana Release Date: July 17, 2025

This KANANA LICENSE AGREEMENT (this “Agreement”) is made by and between you and Kakao Corp. (“KAKAO”) that governs your use of Kanana Materials that KAKAO provides to you.
By using, copying, modifying, distributing, performing, or displaying all or part of Kanana Materials, or otherwise accepting the terms and conditions of this Agreement, you agree to be bound by this Agreement. You hereby represent and warrant that (i) you are legally authorized to enter into this Agreement, and (ii) if you are entering into this Agreement on behalf of a legal entity, you have the authority to legally and validly bind such entity.

1. Definition
    1.1 “Agreement” means the terms and conditions for use, copying, distribution and modification of Kanana Materials as set forth herein.
    1.2 “KAKAO” means Kakao Corp.
    1.3 “You” means an individual or legal entity that enters into this Agreement with KAKAO and exercises its rights hereunder or uses Kanana Materials for any purpose. If you enter into this Agreement on behalf of a legal entity, “you” shall include such entity.
    1.4 “Kanana” means the basic large-scale language model, software, and algorithms distributed by KAKAO under this Agreement, including parameters (such as Model Weights and optimizer status), machine learning model codes, inference/learning/fine-tuning codes, and other related elements.
    1.5 “Documentation” means the specifications, manuals, and other documentation accompanying Kanana distributed by KAKAO.
    1.6 “Kanana Materials” means, collectively, Kanana and Documentation, including any portions or components thereof.
    1.7 “Outputs” means information content generated by operating or otherwise using Kanana Materials.
    1.8 “Derivative Works” means (i) any modifications to Kanana, (ii) any work of authorship based on Kanana, or (iii) any other designed machine learning models that either directly use the patterns of Model Weights, parameters, operations, and/or outputs or incorporate a substantial part of Kanana’s performance or functional characteristics through methods including, but not limited to, transfer learning, fine-tuning, or knowledge distillation. This includes distillation methods using Kanana’s intermediate data representations or a method based on the synthetic data outputs generated by Kanana; provided, however, that Outputs shall not be deemed to be Derivative Works.
    1.9 “Model Weights” means a set of numerical parameter values generated during Kanana’s learning process, representing the result of substantial investment and effort by KAKAO.

2. Grant of License and Use Policy
    2.1 Grant of License. Subject to the terms and conditions of this Agreement, you are granted a non-exclusive, worldwide, non-transferrable, royalty-free limited license under KAKAO’s intellectual property or other rights owned by KAKAO that enables you to access, download, install, copy, use, reproduce, distribute, create Derivative Works of, and make modifications to Kanana Materials.
    2.2 Policy on Prohibited Use. Your use of Kanana Materials and Derivative Works must comply with applicable laws and regulations and adhere to KAKAO’s Guidelines For Responsible AI (https://www.kakaocorp.com/page/responsible/detail/guidelinesForResponsibleAI), which is hereby incorporated into this Agreement.
    2.3 This Agreement applies solely to Kanana-*** and shall not apply to any other models distributed by KAKAO under separate licenses. Licenses applicable to such other models shall not apply to Kanana-***.
    2.4 The license terms applicable to a specific version of Kanana applies exclusively to that version and shall not extend to any other versions. Each version shall be deemed as an independent and separate work of authorship.
    2.5 You may use each version of Kanana only in accordance with the license terms expressly specified for that version, and you shall not claim that the license terms applicable to one version apply to any other version.
    2.6 You shall not combine different versions of Kanana versions that are subject to different license terms in order to circumvent any applicable license terms.

3. Redistribution
    3.1 You may copy, distribute or disclose Kanana, Derivative Works, or any products or services that contain Kanana or Derivative Works; provided, however, that you shall:
        (i) incorporate the compliance obligation set forth in the Policy on Prohibited Use provision of Section 2.2 in any agreement for use and distribution and notify subsequent users that such use restrictions apply;
        (ii) provide any recipients of Kanana Materials or Derivative Works a copy of this Agreement;
        (iii) expressly indicate in any files you have modified that it has been modified by you;
        (iv) include a “Notice” text file that includes the following notice:
            “Kanana is licensed in accordance with the Kanana License Agreement. Copyright © KAKAO Corp. All Rights Reserved.”; and
        (v) clearly display the phrase “Powered by Kanana” on related websites, user interfaces, blog posts, introduction pages, or product documentation in a manner that is easily recognizable to users. In addition, if you use Kanana Materials or their outputs to create, train, improve, or enhance other AI models and distribute them, you must include ‘Kanana’ as a prefix to the name of such AI models.
    3.2 You may add your own copyright statement to your modifications of Kanana Materials and may provide additional or different license terms and conditions; provided, however, that such additional or different license terms and conditions shall not violate or conflict with any provisions of this Agreement.

4. Additional Commercial Terms
    4.1 If you wish to engage in any of the following activities using Kanana Materials or any Derivative Works, you must obtain a separate commercial license expressly granted by KAKAO:
        (i) Offering or (re)selling to third parties access to Kanana Materials or any Derivative Works through API, cloud platforms, or other remote access services;
        (ii) Offering or (re)selling to third parties Kanana Materials or any Derivative Works in whole or in part, as part of a system integration (SI) or on-premise deployment solution; or
        (iii) Offering or (re)selling to third parties Kanana Materials or any Derivative Works embedded in an on-device domains.
    4.2 If, as of Kanana Release Date, the number of monthly active users of the products or services provided by you and/or your affiliates, is greater than 10 million in the preceding calendar month, you must obtain a separate commercial license expressly granted by KAKAO.
    4.3 For clarity, unless your activities or conditions fall within those specified in Sections 4.1 and 4.2 above, you may use Kanana Materials or any Derivative Works for the development and operation of your own services without obtaining a commercial license from KAKAO.
    4.4	The grant of any commercial license under Sections 4.1 and 4.2 shall be at KAKAO’s sole discretion

5. Outputs
KAKAO will not claim any rights to Outputs you generate using Kanana Materials. You shall be solely responsible for Outputs and the use thereof.

6. Disclaimer of Warranty
Unless required by law, Kanana Materials are provided on an “AS IS” basis, and KAKAO disclaims all warranties of any kind, both express and implied, including, without limitation, any warranties of title, non-infringement, merchantability, or fitness for a particular purpose.

7. Limitation on Liability
Unless required by law, in no event shall KAKAO be liable to you for damages, including any direct, indirect, special, consequential, incidental, and punitive damages of any character arising out of the use or inability to use Kanana Materials, Derivative Works, or Outputs, even if KAKAO has been advised of the possibility of such damages.

8. Indemnification
You shall indemnify and hold KAKAO harmless from and against any and all claims that may be filed by a third party as a result of your infringement of any third party’s rights or violation of any applicable law, to the extent caused by your use or distribution of Kanana Materials, Derivative Works, or Outputs; provided, however, that the foregoing shall not apply to claims resulting from KAKAO’s willful or gross negligence.

9. Intellectual Property
    9.1 This Agreement does not grant you any rights to use KAKAO’s trademarks, service marks, or product names. However, on a limited basis and solely for the purpose of complying with Section 3.1(v), KAKAO authorizes you to use the Kanana trademark, provided that KAKAO may require you to discontinue such use at any time if you impair the value of the Kanana trademark.
    9.2 KAKAO retains ownership of Kanana Materials and Derivative Works created by KAKAO, but you will retain ownership of any Derivative Works and modifications made by you.
    9.3 If you bring any legal action or proceeding against KAKAO or a third party alleging that the Kanana Materials, Derivative Works, or Outputs infringe your intellectual property rights, your rights under this Agreement shall automatically terminate as of the date such action is filed.
    9.4 You acknowledge that Model Weights are a valuable asset of KAKAO. You shall not extract, copy, distribute, modify Model Weights or use them to train new models, except as expressly permitted under this Agreement.
    9.5 The protections under this Agreement apply to all components of Kanana Materials (irrespective of whether it is recognized as a work of authorship), including, but not limited to, Model Weights, parameters, algorithms, or structures. You may exercise your rights in these components only to the extent expressly permitted under this Agreement.

10. Term and Termination
The term of this Agreement will commence upon your acceptance of this Agreement or access to Kanana Materials and will continue in full force and effect until terminated in accordance with the terms and conditions herein. KAKAO may terminate this Agreement if you are in breach of any term or condition of this Agreement. Upon termination of this Agreement, you shall delete and cease use of Kanana Materials and Derivative Works. Sections 5, 6, 7, 8, 10 and 11 shall survive the termination of this Agreement.

11. Governing Law and Arbitration
    11.1 This Agreement will be governed and construed under the laws of the Republic of Korea, without regard to its conflicts of laws principles.
    11.2 Any disputes arising out of or in connection with this Agreement shall be finally settled by arbitration in accordance with the International Arbitration Rules of the Korean Commercial Arbitration Board. The number of arbitrators shall be one. The seat, or legal place, of arbitral proceedings shall be Seoul, Republic of Korea. The language to be used in the arbitral proceedings shall be English. Either party may seek interim or provisional relief from a court of competent jurisdiction, which shall not be considered a waiver of any provision in this Section. The arbitral tribunal also has the authority to issue orders for interim or provisional relief.

12. No Waiver
KAKAO’s failure or delay in exercising any of its rights under this Agreement shall not constitute a waiver of such rights.
```

## Family `humarin/chatgpt-paraphraser-on-t5`

- Representative repo: https://huggingface.co/humarin/chatgpt_paraphraser_on_T5_base (11,248 downloads)
- Other repos: none
- HF license tags in family: openrail
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `facebook/mask2former-swin-tiny-coco-panoptic`

- Representative repo: https://huggingface.co/facebook/mask2former-swin-tiny-coco-panoptic (11,073 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

