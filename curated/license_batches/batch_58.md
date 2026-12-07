# License batch 58 (2026-12-07)

> For each model family below, classify into tiers A-E per 03_license_tiers.md (strict policy: debatable cases take the more conservative tier with a treatment_note). For each, output YAML: family, license_name, tier, conditions (list: mau_cap, attribution, naming_restriction, aup, maas_restriction, region_exclusion, output_use_restriction, copyleft_scope, non_commercial), the verbatim clause (<= 2 sentences) driving each condition, effective use-case verdicts (internal_tool, saas, on_device, finetune_redistribute, api_resale: allowed / conditional / prohibited / unclear), treatment_note, and confidence. Mark anything ambiguous E.

## Family `sentence-transformers/msmarco-minilm-l6-cos-v5`

- Representative repo: https://huggingface.co/sentence-transformers/msmarco-MiniLM-L6-cos-v5 (10,096 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `nvidia/nvidia-nemotron-parse-v1.2`

- Representative repo: https://huggingface.co/nvidia/NVIDIA-Nemotron-Parse-v1.2 (10,082 downloads)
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

## Family `phaimodellab/phai-m1`

- Representative repo: https://huggingface.co/PhaiModelLab/Phai-M1 (10,056 downloads)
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

## Family `botp/stable-diffusion-v1-5`

- Representative repo: https://huggingface.co/botp/stable-diffusion-v1-5 (10,052 downloads)
- Other repos: none
- HF license tags in family: creativeml-openrail-m
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `gradientai/llama-3`

- Representative repo: https://huggingface.co/gradientai/Llama-3-8B-Instruct-Gradient-1048k (10,026 downloads)
- Other repos: none
- HF license tags in family: llama3
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

### `License` (verbatim)
Source: https://huggingface.co/gradientai/Llama-3-8B-Instruct-Gradient-1048k/blob/main/License

```text
META LLAMA 3 COMMUNITY LICENSE AGREEMENT
Meta Llama 3 Version Release Date: April 18, 2024

“Agreement” means the terms and conditions for use, reproduction, distribution and modification of the
Llama Materials set forth herein.

“Documentation” means the specifications, manuals and documentation accompanying Meta Llama 3
distributed by Meta at https://llama.meta.com/get-started/.

“Licensee” or “you” means you, or your employer or any other person or entity (if you are entering into
this Agreement on such person or entity’s behalf), of the age required under applicable laws, rules or
regulations to provide legal consent and that has legal authority to bind your employer or such other
person or entity if you are entering in this Agreement on their behalf.

“Meta Llama 3” means the foundational large language models and software and algorithms, including
machine-learning model code, trained model weights, inference-enabling code, training-enabling code,
fine-tuning enabling code and other elements of the foregoing distributed by Meta at
https://llama.meta.com/llama-downloads.

“Llama Materials” means, collectively, Meta’s proprietary Meta Llama 3 and Documentation (and any
portion thereof) made available under this Agreement.

“Meta” or “we” means Meta Platforms Ireland Limited (if you are located in or, if you are an entity, your
principal place of business is in the EEA or Switzerland) and Meta Platforms, Inc. (if you are located
outside of the EEA or Switzerland).

By clicking “I Accept” below or by using or distributing any portion or element of the Llama Materials,
you agree to be bound by this Agreement.

1. License Rights and Redistribution.

  a. Grant of Rights. You are granted a non-exclusive, worldwide, non-transferable and royalty-free
limited license under Meta’s intellectual property or other rights owned by Meta embodied in the Llama
Materials to use, reproduce, distribute, copy, create derivative works of, and make modifications to the
Llama Materials.

  b. Redistribution and Use.

      i. If you distribute or make available the Llama Materials (or any derivative works
thereof), or a product or service that uses any of them, including another AI model, you shall (A) provide
a copy of this Agreement with any such Llama Materials; and (B) prominently display “Built with Meta
Llama 3” on a related website, user interface, blogpost, about page, or product documentation. If you
use the Llama Materials to create, train, fine tune, or otherwise improve an AI model, which is
distributed or made available, you shall also include “Llama 3” at the beginning of any such AI model
name.

      ii. If you receive Llama Materials, or any derivative works thereof, from a Licensee as part 
of an integrated end user product, then Section 2 of this Agreement will not apply to you.

      iii. You must retain in all copies of the Llama Materials that you distribute the following
attribution notice within a “Notice” text file distributed as a part of such copies: “Meta Llama 3 is
licensed under the Meta Llama 3 Community License, Copyright © Meta Platforms, Inc. All Rights
Reserved.”

      iv. Your use of the Llama Materials must comply with applicable laws and regulations
(including trade compliance laws and regulations) and adhere to the Acceptable Use Policy for the Llama
Materials (available at https://llama.meta.com/llama3/use-policy), which is hereby incorporated by
reference into this Agreement.

      v. You will not use the Llama Materials or any output or results of the Llama Materials to
improve any other large language model (excluding Meta Llama 3 or derivative works thereof).

2. Additional Commercial Terms. If, on the Meta Llama 3 version release date, the monthly active users
of the products or services made available by or for Licensee, or Licensee’s affiliates, is greater than 700
million monthly active users in the preceding calendar month, you must request a license from Meta,
which Meta may grant to you in its sole discretion, and you are not authorized to exercise any of the
rights under this Agreement unless or until Meta otherwise expressly grants you such rights.

3. Disclaimer of Warranty. UNLESS REQUIRED BY APPLICABLE LAW, THE LLAMA MATERIALS AND ANY
OUTPUT AND RESULTS THEREFROM ARE PROVIDED ON AN “AS IS” BASIS, WITHOUT WARRANTIES OF
ANY KIND, AND META DISCLAIMS ALL WARRANTIES OF ANY KIND, BOTH EXPRESS AND IMPLIED,
INCLUDING, WITHOUT LIMITATION, ANY WARRANTIES OF TITLE, NON-INFRINGEMENT,
MERCHANTABILITY, OR FITNESS FOR A PARTICULAR PURPOSE. YOU ARE SOLELY RESPONSIBLE FOR
DETERMINING THE APPROPRIATENESS OF USING OR REDISTRIBUTING THE LLAMA MATERIALS AND
ASSUME ANY RISKS ASSOCIATED WITH YOUR USE OF THE LLAMA MATERIALS AND ANY OUTPUT AND
RESULTS.

4. Limitation of Liability. IN NO EVENT WILL META OR ITS AFFILIATES BE LIABLE UNDER ANY THEORY OF
LIABILITY, WHETHER IN CONTRACT, TORT, NEGLIGENCE, PRODUCTS LIABILITY, OR OTHERWISE, ARISING
OUT OF THIS AGREEMENT, FOR ANY LOST PROFITS OR ANY INDIRECT, SPECIAL, CONSEQUENTIAL,
INCIDENTAL, EXEMPLARY OR PUNITIVE DAMAGES, EVEN IF META OR ITS AFFILIATES HAVE BEEN ADVISED
OF THE POSSIBILITY OF ANY OF THE FOREGOING.

5. Intellectual Property.

  a. No trademark licenses are granted under this Agreement, and in connection with the Llama
Materials, neither Meta nor Licensee may use any name or mark owned by or associated with the other
or any of its affiliates, except as required for reasonable and customary use in describing and
redistributing the Llama Materials or as set forth in this Section 5(a). Meta hereby grants you a license to
use “Llama 3” (the “Mark”) solely as required to comply with the last sentence of Section 1.b.i. You will
comply with Meta’s brand guidelines (currently accessible at
https://about.meta.com/brand/resources/meta/company-brand/ ). All goodwill arising out of your use
of the Mark will inure to the benefit of Meta.

  b. Subject to Meta’s ownership of Llama Materials and derivatives made by or for Meta, with
respect to any derivative works and modifications of the Llama Materials that are made by you, as
between you and Meta, you are and will be the owner of such derivative works and modifications.

  c. If you institute litigation or other proceedings against Meta or any entity (including a
cross-claim or counterclaim in a lawsuit) alleging that the Llama Materials or Meta Llama 3 outputs or
results, or any portion of any of the foregoing, constitutes infringement of intellectual property or other
rights owned or licensable by you, then any licenses granted to you under this Agreement shall
terminate as of the date such litigation or claim is filed or instituted. You will indemnify and hold
harmless Meta from and against any claim by any third party arising out of or related to your use or
distribution of the Llama Materials.

6. Term and Termination. The term of this Agreement will commence upon your acceptance of this
Agreement or access to the Llama Materials and will continue in full force and effect until terminated in
accordance with the terms and conditions herein. Meta may terminate this Agreement if you are in
breach of any term or condition of this Agreement. Upon termination of this Agreement, you shall delete
and cease use of the Llama Materials. Sections 3, 4 and 7 shall survive the termination of this
Agreement.

7. Governing Law and Jurisdiction. This Agreement will be governed and construed under the laws of
the State of California without regard to choice of law principles, and the UN Convention on Contracts
for the International Sale of Goods does not apply to this Agreement. The courts of California shall have
exclusive jurisdiction of any dispute arising out of this Agreement.
```

## Family `vdo/stable-video-diffusion-img2vid-xt-1-1`

- Representative repo: https://huggingface.co/vdo/stable-video-diffusion-img2vid-xt-1-1 (9,944 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: LICENSE
- Gated: no

### `LICENSE` (verbatim)
Source: https://huggingface.co/vdo/stable-video-diffusion-img2vid-xt-1-1/blob/main/LICENSE

```text
STABILITY AI NON-COMMERCIAL RESEARCH COMMUNITY LICENSE AGREEMENT	
Dated: February 2, 2024

By clicking “I Accept” below or by using or distributing any portion or element of the Models, Software, Software Products or Derivative Works, you agree to the terms of this License. If you do not agree to this License, then you do not have any rights to use the Software Products or Derivative Works through this License, and you must immediately cease using the Software Products or Derivative Works. If you are agreeing to be bound by the terms of this License on behalf of your employer or other entity, you represent and warrant to Stability AI that you have full legal authority to bind your employer or such entity to this License. If you do not have the requisite authority, you may not accept the License or access the Software Products or Derivative Works on behalf of your employer or other entity.

"Agreement" means this Stable Non-Commercial Research Community License Agreement.

“AUP” means the Stability AI Acceptable Use Policy available at https://stability.ai/use-policy, as may be updated from time to time.

"Derivative Work(s)” means (a) any derivative work of the Software Products as recognized by U.S. copyright laws and (b) any modifications to a Model, and any other model created which is based on or derived from the Model or the Model’s output. For clarity, Derivative Works do not include the output of any Model.

“Documentation” means any specifications, manuals, documentation, and other written information provided by Stability AI related to the Software.

"Licensee" or "you" means you, or your employer or any other person or entity (if you are entering into this Agreement on such person or entity's behalf), of the age required under applicable laws, rules or regulations to provide legal consent and that has legal authority to bind your employer or such other person or entity if you are entering in this Agreement on their behalf.

“Model(s)" means, collectively, Stability AI’s proprietary models and algorithms, including machine-learning models, trained model weights and other elements of the foregoing, made available under this Agreement.

“Non-Commercial Uses” means exercising any of the rights granted herein for the purpose of research or non-commercial purposes. Non-Commercial Uses does not include any production use of the Software Products or any Derivative Works. 

"Stability AI" or "we" means Stability AI Ltd. and its affiliates.


"Software" means Stability AI’s proprietary software made available under this Agreement. 

“Software Products” means the Models, Software and Documentation, individually or in any combination. 



1. 	License Rights and Redistribution. 
a.  	Subject to your compliance with this Agreement, the AUP (which is hereby incorporated herein by reference), and the Documentation, Stability AI grants you a non-exclusive, worldwide, non-transferable, non-sublicensable, revocable, royalty free and limited license under Stability AI’s intellectual property or other rights owned or controlled by Stability AI embodied in the Software Products to use, reproduce, distribute, and create Derivative Works of, the Software Products, in each case for Non-Commercial Uses only. 
b.   You may not use the Software Products or Derivative Works to enable third parties to use the Software Products or Derivative Works as part of your hosted service or via your APIs, whether you are adding substantial additional functionality thereto or not. Merely distributing the Software Products or Derivative Works for download online without offering any related service (ex. by distributing the Models on HuggingFace) is not a violation of this subsection. If you wish to use the Software Products or any Derivative Works for commercial or production use or you wish to make the Software Products or any Derivative Works available to third parties via your hosted service or your APIs, contact Stability AI at https://stability.ai/contact.    
c.	If you distribute or make the Software Products, or any Derivative Works thereof, available to a third party, the Software Products, Derivative Works, or any portion thereof, respectively, will remain subject to this Agreement and you must (i) provide a copy of this Agreement to such third party, and (ii) retain the following attribution notice within a "Notice" text file distributed as a part of such copies: "This Stability AI Model is licensed under the Stability AI Non-Commercial Research Community License, Copyright (c) Stability AI Ltd. All Rights Reserved.” If you create a Derivative Work of a Software Product, you may add your own attribution notices to the Notice file included with the Software Product, provided that you clearly indicate which attributions apply to the Software Product and you must state in the NOTICE file that you changed the Software Product and how it was modified.
2.	Disclaimer of Warranty. UNLESS REQUIRED BY APPLICABLE LAW, THE SOFTWARE PRODUCTS  AND ANY OUTPUT AND RESULTS THEREFROM ARE PROVIDED ON AN "AS IS" BASIS, WITHOUT WARRANTIES OF ANY KIND, EITHER EXPRESS OR IMPLIED, INCLUDING, WITHOUT LIMITATION, ANY WARRANTIES OF TITLE, NON-INFRINGEMENT, MERCHANTABILITY, OR FITNESS FOR A PARTICULAR PURPOSE. YOU ARE SOLELY RESPONSIBLE FOR DETERMINING THE APPROPRIATENESS OF USING OR REDISTRIBUTING THE SOFTWARE PRODUCTS, DERIVATIVE WORKS OR ANY OUTPUT OR RESULTS AND ASSUME ANY RISKS ASSOCIATED WITH YOUR USE OF THE SOFTWARE PRODUCTS, DERIVATIVE WORKS AND ANY OUTPUT AND RESULTS. 
3.	Limitation of Liability. IN NO EVENT WILL STABILITY AI OR ITS AFFILIATES BE LIABLE UNDER ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, TORT, NEGLIGENCE, PRODUCTS LIABILITY, OR OTHERWISE, ARISING OUT OF THIS AGREEMENT, FOR ANY LOST PROFITS OR ANY DIRECT, INDIRECT, SPECIAL, CONSEQUENTIAL, INCIDENTAL, EXEMPLARY OR PUNITIVE DAMAGES, EVEN IF STABILITY AI OR ITS AFFILIATES HAVE BEEN ADVISED OF THE POSSIBILITY OF ANY OF THE FOREGOING. 
4.   	Intellectual Property.
a. 	No trademark licenses are granted under this Agreement, and in connection with the Software Products or Derivative Works, neither Stability AI nor Licensee may use any name or mark owned by or associated with the other or any of its affiliates, except as required for reasonable and customary use in describing and redistributing the Software Products or Derivative Works. 
b.	Subject to Stability AI’s ownership of the Software Products and Derivative Works made by or for Stability AI, with respect to any Derivative Works that are made by you, as between you and Stability AI, you are and will be the owner of such Derivative Works 
c. 	If you institute litigation or other proceedings against Stability AI (including a cross-claim or counterclaim in a lawsuit) alleging that the Software Products, Derivative Works or associated outputs or results, or any portion of any of the foregoing, constitutes infringement of intellectual property or other rights owned or licensable by you, then any licenses granted to you under this Agreement shall terminate as of the date such litigation or claim is filed or instituted. You will indemnify and hold harmless Stability AI from and against any claim by any third party arising out of or related to your use or distribution of the Software Products or Derivative Works in violation of this Agreement. 
5. 	Term and Termination. The term of this Agreement will commence upon your acceptance of this Agreement or access to the Software Products and will continue in full force and effect until terminated in accordance with the terms and conditions herein. Stability AI may terminate this Agreement if you are in breach of any term or condition of this Agreement. Upon termination of this Agreement, you shall delete and cease use of any Software Products or Derivative Works. Sections 2-4 shall survive the termination of this Agreement. 

6.	Governing Law. This Agreement will be governed by and construed in accordance with the laws of the United States and the State of California without regard to choice of law 
principles. 

```

## Family `nvidia/mistral-nemo-minitron`

- Representative repo: https://huggingface.co/nvidia/Mistral-NeMo-Minitron-8B-Instruct (9,892 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: https://developer.download.nvidia.com/licenses/nvidia-open-model-license-agreement-june-2024.pdf
- Gated: no

### `LICENSE` (verbatim)
Source: https://huggingface.co/nvidia/Mistral-NeMo-Minitron-8B-Instruct/blob/main/LICENSE

```text

```

### Model card: License section (verbatim)

```text
[NVIDIA Open Model License](https://developer.download.nvidia.com/licenses/nvidia-open-model-license-agreement-june-2024.pdf)
```

## Family `lykon/dreamshaper-8-inpainting`

- Representative repo: https://huggingface.co/Lykon/dreamshaper-8-inpainting (9,830 downloads)
- Other repos: none
- HF license tags in family: creativeml-openrail-m
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `google/translategemma`

- Representative repo: https://huggingface.co/google/translategemma-4b-it (9,811 downloads)
- Other repos: none
- HF license tags in family: gemma
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: yes

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `typhoon-ai/llama-3-typhoon-v1.5`

- Representative repo: https://huggingface.co/typhoon-ai/llama-3-typhoon-v1.5-8b-instruct (9,744 downloads)
- Other repos: none
- HF license tags in family: llama3
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

### `LICENSE` (verbatim)
Source: https://huggingface.co/typhoon-ai/llama-3-typhoon-v1.5-8b-instruct/blob/main/LICENSE

```text
META LLAMA 3 COMMUNITY LICENSE AGREEMENT
Meta Llama 3 Version Release Date: April 18, 2024

“Agreement” means the terms and conditions for use, reproduction, distribution and modification of the
Llama Materials set forth herein.

“Documentation” means the specifications, manuals and documentation accompanying Meta Llama 3
distributed by Meta at https://llama.meta.com/get-started/.

“Licensee” or “you” means you, or your employer or any other person or entity (if you are entering into
this Agreement on such person or entity’s behalf), of the age required under applicable laws, rules or
regulations to provide legal consent and that has legal authority to bind your employer or such other
person or entity if you are entering in this Agreement on their behalf.

“Meta Llama 3” means the foundational large language models and software and algorithms, including
machine-learning model code, trained model weights, inference-enabling code, training-enabling code,
fine-tuning enabling code and other elements of the foregoing distributed by Meta at
https://llama.meta.com/llama-downloads.

“Llama Materials” means, collectively, Meta’s proprietary Meta Llama 3 and Documentation (and any
portion thereof) made available under this Agreement.

“Meta” or “we” means Meta Platforms Ireland Limited (if you are located in or, if you are an entity, your
principal place of business is in the EEA or Switzerland) and Meta Platforms, Inc. (if you are located
outside of the EEA or Switzerland).

By clicking “I Accept” below or by using or distributing any portion or element of the Llama Materials,
you agree to be bound by this Agreement.

1. License Rights and Redistribution.

  a. Grant of Rights. You are granted a non-exclusive, worldwide, non-transferable and royalty-free
limited license under Meta’s intellectual property or other rights owned by Meta embodied in the Llama
Materials to use, reproduce, distribute, copy, create derivative works of, and make modifications to the
Llama Materials.

  b. Redistribution and Use.

      i. If you distribute or make available the Llama Materials (or any derivative works
thereof), or a product or service that uses any of them, including another AI model, you shall (A) provide
a copy of this Agreement with any such Llama Materials; and (B) prominently display “Built with Meta
Llama 3” on a related website, user interface, blogpost, about page, or product documentation. If you
use the Llama Materials to create, train, fine tune, or otherwise improve an AI model, which is
distributed or made available, you shall also include “Llama 3” at the beginning of any such AI model
name.

      ii. If you receive Llama Materials, or any derivative works thereof, from a Licensee as part 
of an integrated end user product, then Section 2 of this Agreement will not apply to you.

      iii. You must retain in all copies of the Llama Materials that you distribute the following
attribution notice within a “Notice” text file distributed as a part of such copies: “Meta Llama 3 is
licensed under the Meta Llama 3 Community License, Copyright © Meta Platforms, Inc. All Rights
Reserved.”

      iv. Your use of the Llama Materials must comply with applicable laws and regulations
(including trade compliance laws and regulations) and adhere to the Acceptable Use Policy for the Llama
Materials (available at https://llama.meta.com/llama3/use-policy), which is hereby incorporated by
reference into this Agreement.

      v. You will not use the Llama Materials or any output or results of the Llama Materials to
improve any other large language model (excluding Meta Llama 3 or derivative works thereof).

2. Additional Commercial Terms. If, on the Meta Llama 3 version release date, the monthly active users
of the products or services made available by or for Licensee, or Licensee’s affiliates, is greater than 700
million monthly active users in the preceding calendar month, you must request a license from Meta,
which Meta may grant to you in its sole discretion, and you are not authorized to exercise any of the
rights under this Agreement unless or until Meta otherwise expressly grants you such rights.

3. Disclaimer of Warranty. UNLESS REQUIRED BY APPLICABLE LAW, THE LLAMA MATERIALS AND ANY
OUTPUT AND RESULTS THEREFROM ARE PROVIDED ON AN “AS IS” BASIS, WITHOUT WARRANTIES OF
ANY KIND, AND META DISCLAIMS ALL WARRANTIES OF ANY KIND, BOTH EXPRESS AND IMPLIED,
INCLUDING, WITHOUT LIMITATION, ANY WARRANTIES OF TITLE, NON-INFRINGEMENT,
MERCHANTABILITY, OR FITNESS FOR A PARTICULAR PURPOSE. YOU ARE SOLELY RESPONSIBLE FOR
DETERMINING THE APPROPRIATENESS OF USING OR REDISTRIBUTING THE LLAMA MATERIALS AND
ASSUME ANY RISKS ASSOCIATED WITH YOUR USE OF THE LLAMA MATERIALS AND ANY OUTPUT AND
RESULTS.

4. Limitation of Liability. IN NO EVENT WILL META OR ITS AFFILIATES BE LIABLE UNDER ANY THEORY OF
LIABILITY, WHETHER IN CONTRACT, TORT, NEGLIGENCE, PRODUCTS LIABILITY, OR OTHERWISE, ARISING
OUT OF THIS AGREEMENT, FOR ANY LOST PROFITS OR ANY INDIRECT, SPECIAL, CONSEQUENTIAL,
INCIDENTAL, EXEMPLARY OR PUNITIVE DAMAGES, EVEN IF META OR ITS AFFILIATES HAVE BEEN ADVISED
OF THE POSSIBILITY OF ANY OF THE FOREGOING.

5. Intellectual Property.

  a. No trademark licenses are granted under this Agreement, and in connection with the Llama
Materials, neither Meta nor Licensee may use any name or mark owned by or associated with the other
or any of its affiliates, except as required for reasonable and customary use in describing and
redistributing the Llama Materials or as set forth in this Section 5(a). Meta hereby grants you a license to
use “Llama 3” (the “Mark”) solely as required to comply with the last sentence of Section 1.b.i. You will
comply with Meta’s brand guidelines (currently accessible at
https://about.meta.com/brand/resources/meta/company-brand/ ). All goodwill arising out of your use
of the Mark will inure to the benefit of Meta.

  b. Subject to Meta’s ownership of Llama Materials and derivatives made by or for Meta, with
respect to any derivative works and modifications of the Llama Materials that are made by you, as
between you and Meta, you are and will be the owner of such derivative works and modifications.

  c. If you institute litigation or other proceedings against Meta or any entity (including a
cross-claim or counterclaim in a lawsuit) alleging that the Llama Materials or Meta Llama 3 outputs or
results, or any portion of any of the foregoing, constitutes infringement of intellectual property or other
rights owned or licensable by you, then any licenses granted to you under this Agreement shall
terminate as of the date such litigation or claim is filed or instituted. You will indemnify and hold
harmless Meta from and against any claim by any third party arising out of or related to your use or
distribution of the Llama Materials.

6. Term and Termination. The term of this Agreement will commence upon your acceptance of this
Agreement or access to the Llama Materials and will continue in full force and effect until terminated in
accordance with the terms and conditions herein. Meta may terminate this Agreement if you are in
breach of any term or condition of this Agreement. Upon termination of this Agreement, you shall delete
and cease use of the Llama Materials. Sections 3, 4 and 7 shall survive the termination of this
Agreement.

7. Governing Law and Jurisdiction. This Agreement will be governed and construed under the laws of
the State of California without regard to choice of law principles, and the UN Convention on Contracts
for the International Sale of Goods does not apply to this Agreement. The courts of California shall have
exclusive jurisdiction of any dispute arising out of this Agreement.
```

