# License batch 51 (2026-12-04)

> For each model family below, classify into tiers A-E per 03_license_tiers.md (strict policy: debatable cases take the more conservative tier with a treatment_note). For each, output YAML: family, license_name, tier, conditions (list: mau_cap, attribution, naming_restriction, aup, maas_restriction, region_exclusion, output_use_restriction, copyleft_scope, non_commercial), the verbatim clause (<= 2 sentences) driving each condition, effective use-case verdicts (internal_tool, saas, on_device, finetune_redistribute, api_resale: allowed / conditional / prohibited / unclear), treatment_note, and confidence. Mark anything ambiguous E.

## Family `bosonai/higgs-tts-2`

- Representative repo: https://huggingface.co/bosonai/higgs-tts-2-3b-base (11,779 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

### `LICENSE` (verbatim)
Source: https://huggingface.co/bosonai/higgs-tts-2-3b-base/blob/main/LICENSE

```text
BOSON HIGGS AUDIO 2 COMMUNITY LICENSE AGREEMENT

Boson Higgs Audio 2 Version Release Date: June 20, 2025

This License Agreement (the “Agreement”) is entered into by and between Licensee (as defined below) and Boson AI USA, Inc. (“Boson”) and is based upon the Meta Llama 3 Community License Agreement as of April 18, 2024 (the “Meta License Agreement”), which can be found at https://llama.meta.com/llama3/license/. The terms and conditions of the Meta License Agreement are hereby incorporated herein by reference and Unless stated otherwise below, its terms apply. The Higgs Audio 2 model developed by Boson AI USA, Inc. (“Higgs Materials”) is an audio model derived from Meta Llama 3 software and algorithms. 

“Agreement” means the terms and conditions for use, reproduction, distribution and modification of the Higgs Materials set forth herein and the Meta License Agreement.

“Licensee” or “you” means you, or your employer or any other person or entity (if you are entering into this Agreement on such person or entity’s behalf), of the age required under applicable laws, rules or regulations to provide legal consent and that has legal authority to bind your employer or such other person or entity if you are entering into this Agreement on their behalf.

“Higgs Audio 2” means the foundational large audio language models and software and algorithms, including machine-learning model code, trained model weights, inference-enabling code, training-enabling code, fine-tuning enabling code and other elements of the foregoing developed by Boson AI distributed at https://github.com/boson-ai/boson-multimodal or otherwise.
“Higgs Materials” means, collectively, Boson’s proprietary modification of Meta Llama 3 and Documentation (and any portion thereof) made available under this Agreement.

“Boson” or “we” means Boson AI USA, Inc.

By clicking “I Accept” below or by using or distributing any portion or element of the Higgs Materials, you agree to be bound by this Agreement.

1. License Rights and Redistribution.
a. Grant of Rights. You are granted a non-exclusive, worldwide, non-transferable and royalty-free limited license under Boson’s intellectual property or other rights owned by Boson embodied in the Higgs Materials to use, reproduce, distribute, copy, create derivative works of, and make modifications to the Higgs Materials.
b. Redistribution and Use.
i. If you distribute or make available the Higgs Materials (or any derivative works thereof), or a product or service that uses any of them, including another AI model, you shall (A) provide a copy of this Agreement and the of Meta License ’s Llama 3 agreement with any such Higgs Materials; and (B) prominently display “Built with Higgs Materials licensed from Boson AI USA, Inc., Copyright Boson AI USA, Inc., All Rights Reserved and Meta Llama 3 licensed under the Meta Llama 3 Community License, Copyright Meta Platforms, Inc., All Right Reserved". based on Meta Llama 3” on a related website, user interface, blogpost, about page, or product documentation. If you use the Higgs Materials to create, modify, enhance, train, fine tune, or otherwise improve an AI model or similar software, which is distributed or made available, you shall also include “Higgs Audio 2” at the beginning of any such AI model or software name.
ii. Even if you receive Higgs Materials, or any modifications, enhancements or derivative works thereof, from a Licensee as part of an integrated end user product, then Section 2 of this Agreement will apply to you.
iii. You must retain in all copies of the Llama Materials that you distribute and as set forth above, include the following attribution notice within a “Notice” text file distributed as a part of such copies: 
“Meta Llama 3 is licensed under the Meta Llama 3 Community License, Copyright © Meta Platforms, Inc. All Rights Reserved.”
“Boson Higgs Audio 2 is licensed under the Boson Community License, Copyright © Boson AI USA, Inc. All Rights Reserved.”
iv. Your use of the Higgs Materials must comply with applicable laws and regulations (including trade compliance laws and regulations) and adhere to the Acceptable Use Policy for the Llama Materials (available at https://llama.meta.com/llama3/use-policy), which is hereby incorporated by reference into this Agreement.
v. You will not use the Higgs Materials or any output or results of the Higgs Materials to improve any other large language model (excluding Boson Higgs Audio 2 or derivative works thereof).
vi. You hereby acknowledge that Boson is the owner of the Higgs Materials and under no circumstance shall you bring any legal action, claim, charge, demand challenging such ownership rights of Boson.

2. Additional Commercial Terms. If the annual active users of the products or services made available by or for Licensee, or Licensee’s affiliates, is greater than 100,000 annual active users in the preceding calendar year, you must request an expanded license from Boson AI, which Boson AI may grant to you in its sole discretion, and you are not authorized to exercise any of the rights under this Agreement unless or until Boson AI otherwise expressly grants you such rights.

3. Disclaimer of Warranty. UNLESS REQUIRED BY APPLICABLE LAW, THE Higgs Materials AND ANY OUTPUT AND RESULTS THEREFROM ARE PROVIDED ON AN “AS IS” BASIS, WITH ALL FAULTS, WITHOUT WARRANTIES OF ANY KIND EXPRESS, IMPLIED, BASED UPON CUSTOM AND USAGE OR COURSE OF DEALING, AND BOSON AI DISCLAIMS ALL WARRANTIES OF ANY KIND, BOTH EXPRESS AND IMPLIED, INCLUDING, WITHOUT LIMITATION, ANY WARRANTIES OF TITLE, NON-INFRINGEMENT, MERCHANTABILITY, OR FITNESS FOR A PARTICULAR PURPOSE. YOU ARE SOLELY RESPONSIBLE FOR DETERMINING THE APPROPRIATENESS OF USING OR REDISTRIBUTING THE HIGGS MATERIALS AND ASSUME ANY AND ALL RISKS ASSOCIATED WITH YOUR USE OF THE HIGGS MATERIALS AND ANY OUTPUT AND RESULTS.

4. Limitation of Liability. IN NO EVENT WILL BOSON AI OR ITS AFFILIATES BE LIABLE UNDER ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, TORT, NEGLIGENCE, PRODUCTS LIABILITY, OR OTHERWISE, ARISING OUT OF THIS AGREEMENT, FOR ANY LOST PROFITS OR ANY INDIRECT, SPECIAL, CONSEQUENTIAL, INCIDENTAL, EXEMPLARY OR PUNITIVE DAMAGES, EVEN IF BOSON, META  OR ITS AFFILIATES HAVE BEEN ADVISED OF THE POSSIBILITY OF ANY OF THE FOREGOING.

5. Intellectual Property.
a. No trademark licenses are granted under this Agreement, or in connection with the Higgs Materials.,  nNeither Boson nor Licensee may use any name or mark owned by, or associated with, the other party hereto or any of its affiliates, except as required for reasonable and customary use in describing and redistributing the Higgs Materials or as set forth in this Section 5(a). Boson hereby grants you a license to use “Higgs Audio 2” (the “Mark”) solely as required to comply with the last sentence of Section 1.b.i. All goodwill arising out of your use of the Mark will inure to the benefit of Meta and Boson AI.
b. Subject to Boson’s ownership of the Higgs Materials and derivatives made by or for Boson AI, with respect to any derivative works and modifications of the Higgs Materials that are made by you, as between you and Boson AI, you are and will be the owner of such derivative works and modifications.
c. If you institute litigation or other proceedings against Boson AI, Meta or any entity (including a cross-claim or counterclaim in a lawsuit) alleging that the Higgs Materials or Boson Higgs Audio 2 outputs or results, or any portion thereof any of the foregoing, constitutes infringement of the intellectual property or other rights owned or licensable by you, then any licenses granted to you hereunder this Agreement shall immediately terminate as of the date such litigation or claim is filed or instituted. You will indemnify and hold harmless Boson AI from and against any claim, charge, demand, cause of action by any third party arising out of or related to your use or distribution of the Higgs Materials.

6. Term and Termination. The term of this Agreement will commence upon your acceptance of this Agreement or access to the Higgs Materials and will continue in full force and effect until terminated in accordance with the terms and conditions herein. Boson AI may terminate this Agreement if you are in breach of any term or condition of this Agreement by providing you with written notice. Upon your receipt of written notice of termination of this Agreement, you shall delete the Higgs Materials from any computer, server or IT device and cease use of the Higgs Materials in all respects. Sections 1(b)(vi), 3, 4 and 7 shall survive the termination of this Agreement.

7. Governing Law and Jurisdiction. This Agreement will be governed and construed under the laws of the State of California without regard to choice of law principles, and the UN Convention on Contracts for the International Sale of Goods does not apply to this Agreement. The federal courts in the Northern District of California and the state courts in Santa Clara County, California shall have exclusive jurisdiction of any dispute arising out of this Agreement.

```

### Model card: License section (verbatim)

```text
See [LICENSE](./LICENSE)
```

## Family `ai-coustics/quail-multi-speaker`

- Representative repo: https://huggingface.co/ai-coustics/quail-multi-speaker (11,730 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: https://ai-coustics.com/legal/model-license
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `argmaxinc/whisperkit-pro`

- Representative repo: https://huggingface.co/argmaxinc/whisperkit-pro (11,686 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: https://huggingface.co/argmaxinc/whisperkit-pro/blob/main/LICENSE_NOTICE.txt
- Gated: no

### `LICENSE_NOTICE.txt` (verbatim)
Source: https://huggingface.co/argmaxinc/whisperkit-pro/blob/main/LICENSE_NOTICE.txt

```text
Argmax proprietary and confidential. Under NDA.

Copyright 2024 Argmax, Inc. All rights reserved.

Unauthorized access, copying, use, distribution, and or commercialization of this file, via any medium or means is strictly prohibited.

Please contact Argmax for licensing information at info@argmaxinc.com.

```

## Family `vaelico/wulver`

- Representative repo: https://huggingface.co/Vaelico/Wulver (11,596 downloads)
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

## Family `tokyotech-llm/llama-3.1-swallow`

- Representative repo: https://huggingface.co/tokyotech-llm/Llama-3.1-Swallow-8B-Instruct-v0.5 (6,771 downloads)
- Other repos: tokyotech-llm/Llama-3.1-Swallow-8B-Instruct-v0.3
- HF license tags in family: llama3.1, llama3.3
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

### `LICENSE` (verbatim)
Source: https://huggingface.co/tokyotech-llm/Llama-3.1-Swallow-8B-Instruct-v0.5/blob/main/LICENSE

```text
LLAMA 3.1 COMMUNITY LICENSE AGREEMENT
Llama 3.1 Version Release Date: July 23, 2024

“Agreement” means the terms and conditions for use, reproduction, distribution and modification of the
Llama Materials set forth herein.

“Documentation” means the specifications, manuals and documentation accompanying Llama 3.1
distributed by Meta at https://llama.meta.com/doc/overview.

“Licensee” or “you” means you, or your employer or any other person or entity (if you are entering into
this Agreement on such person or entity’s behalf), of the age required under applicable laws, rules or
regulations to provide legal consent and that has legal authority to bind your employer or such other
person or entity if you are entering in this Agreement on their behalf.

“Llama 3.1” means the foundational large language models and software and algorithms, including
machine-learning model code, trained model weights, inference-enabling code, training-enabling code,
fine-tuning enabling code and other elements of the foregoing distributed by Meta at
https://llama.meta.com/llama-downloads.

“Llama Materials” means, collectively, Meta’s proprietary Llama 3.1 and Documentation (and any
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
thereof), or a product or service (including another AI model) that contains any of them, you shall (A)
provide a copy of this Agreement with any such Llama Materials; and (B) prominently display “Built with
Llama” on a related website, user interface, blogpost, about page, or product documentation. If you use
the Llama Materials or any outputs or results of the Llama Materials to create, train, fine tune, or
otherwise improve an AI model, which is distributed or made available, you shall also include “Llama” at
the beginning of any such AI model name.

      ii. If you receive Llama Materials, or any derivative works thereof, from a Licensee as part 
of an integrated end user product, then Section 2 of this Agreement will not apply to you.

      iii. You must retain in all copies of the Llama Materials that you distribute the following
attribution notice within a “Notice” text file distributed as a part of such copies: “Llama 3.1 is
licensed under the Llama 3.1 Community License, Copyright © Meta Platforms, Inc. All Rights
Reserved.”

      iv. Your use of the Llama Materials must comply with applicable laws and regulations
(including trade compliance laws and regulations) and adhere to the Acceptable Use Policy for the Llama
Materials (available at https://llama.meta.com/llama3_1/use-policy), which is hereby incorporated by
reference into this Agreement.

2. Additional Commercial Terms. If, on the Llama 3.1 version release date, the monthly active users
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
use “Llama” (the “Mark”) solely as required to comply with the last sentence of Section 1.b.i. You will
comply with Meta’s brand guidelines (currently accessible at
https://about.meta.com/brand/resources/meta/company-brand/ ). All goodwill arising out of your use
of the Mark will inure to the benefit of Meta.

  b. Subject to Meta’s ownership of Llama Materials and derivatives made by or for Meta, with
respect to any derivative works and modifications of the Llama Materials that are made by you, as
between you and Meta, you are and will be the owner of such derivative works and modifications.

  c. If you institute litigation or other proceedings against Meta or any entity (including a
cross-claim or counterclaim in a lawsuit) alleging that the Llama Materials or Llama 3.1 outputs or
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

### `Notice` (verbatim)
Source: https://huggingface.co/tokyotech-llm/Llama-3.1-Swallow-8B-Instruct-v0.5/blob/main/Notice

```text
Llama 3.1 is licensed under the Llama 3.1 Community License, Copyright © Meta Platforms, Inc. All Rights Reserved.
Gemma is provided under and subject to the Gemma Terms of Use found at ai.google.dev/gemma/terms
```

### `USE_POLICY.md` (verbatim)
Source: https://huggingface.co/tokyotech-llm/Llama-3.1-Swallow-8B-Instruct-v0.5/blob/main/USE_POLICY.md

```text
**Llama 3.3** **Acceptable Use Policy**

Meta is committed to promoting safe and fair use of its tools and features, including Llama 3.3. If you access or use Llama 3.3, you agree to this Acceptable Use Policy (“**Policy**”). The most recent copy of this policy can be found at [https://www.llama.com/llama3\_3/use-policy](https://www.llama.com/llama3_3/use-policy).

**Prohibited Uses**

We want everyone to use Llama 3.3 safely and responsibly. You agree you will not use, or allow others to use, Llama 3.3 to:

1. Violate the law or others’ rights, including to:

   1. Engage in, promote, generate, contribute to, encourage, plan, incite, or further illegal or unlawful activity or content, such as:  
      1. Violence or terrorism  
      2. Exploitation or harm to children, including the solicitation, creation, acquisition, or dissemination of child exploitative content or failure to report Child Sexual Abuse Material  
      3. Human trafficking, exploitation, and sexual violence  
      4. The illegal distribution of information or materials to minors, including obscene materials, or failure to employ legally required age-gating in connection with such information or materials.  
      5. Sexual solicitation  
      6. Any other criminal activity

   2. Engage in, promote, incite, or facilitate the harassment, abuse, threatening, or bullying of individuals or groups of individuals

   3. Engage in, promote, incite, or facilitate discrimination or other unlawful or harmful conduct in the provision of employment, employment benefits, credit, housing, other economic benefits, or other essential goods and services

   4. Engage in the unauthorized or unlicensed practice of any profession including, but not limited to, financial, legal, medical/health, or related professional practices

   5. Collect, process, disclose, generate, or infer private or sensitive information about individuals, including information about individuals’ identity, health, or demographic information, unless you have obtained the right to do so in accordance with applicable law

   6. Engage in or facilitate any action or generate any content that infringes, misappropriates, or otherwise violates any third-party rights, including the outputs or results of any products or services using the Llama Materials

   7. Create, generate, or facilitate the creation of malicious code, malware, computer viruses or do anything else that could disable, overburden, interfere with or impair the proper working, integrity, operation or appearance of a website or computer system

   8. Engage in any action, or facilitate any action, to intentionally circumvent or remove usage restrictions or other safety measures, or to enable functionality disabled by Meta 

2. Engage in, promote, incite, facilitate, or assist in the planning or development of activities that present a risk of death or bodily harm to individuals, including use of Llama 3.3 related to the following:

   1. Military, warfare, nuclear industries or applications, espionage, use for materials or activities that are subject to the International Traffic Arms Regulations (ITAR) maintained by the United States Department of State or to the U.S. Biological Weapons Anti-Terrorism Act of 1989 or the Chemical Weapons Convention Implementation Act of 1997

   2. Guns and illegal weapons (including weapon development)

   3. Illegal drugs and regulated/controlled substances

   4. Operation of critical infrastructure, transportation technologies, or heavy machinery

   5. Self-harm or harm to others, including suicide, cutting, and eating disorders

   6. Any content intended to incite or promote violence, abuse, or any infliction of bodily harm to an individual

3. Intentionally deceive or mislead others, including use of Llama 3.3 related to the following:

   1. Generating, promoting, or furthering fraud or the creation or promotion of disinformation

   2. Generating, promoting, or furthering defamatory content, including the creation of defamatory statements, images, or other content

   3. Generating, promoting, or further distributing spam

   4. Impersonating another individual without consent, authorization, or legal right

   5. Representing that the use of Llama 3.3 or outputs are human-generated

   6. Generating or facilitating false online engagement, including fake reviews and other means of fake online engagement 

4. Fail to appropriately disclose to end users any known dangers of your AI system

5. Interact with third party tools, models, or software designed to generate unlawful content or engage in unlawful or harmful conduct and/or represent that the outputs of such tools, models, or software are associated with Meta or Llama 3.3

With respect to any multimodal models included in Llama 3.3, the rights granted under Section 1(a) of the Llama 3.3 Community License Agreement are not being granted to you if you are an individual domiciled in, or a company with a principal place of business in, the European Union. This restriction does not apply to end users of a product or service that incorporates any such multimodal models.

Please report any violation of this Policy, software “bug,” or other problems that could lead to a violation of this Policy through one of the following means:

* Reporting issues with the model: [https://github.com/meta-llama/llama-models/issues](https://l.workplace.com/l.php?u=https%3A%2F%2Fgithub.com%2Fmeta-llama%2Fllama-models%2Fissues&h=AT0qV8W9BFT6NwihiOHRuKYQM_UnkzN_NmHMy91OT55gkLpgi4kQupHUl0ssR4dQsIQ8n3tfd0vtkobvsEvt1l4Ic6GXI2EeuHV8N08OG2WnbAmm0FL4ObkazC6G_256vN0lN9DsykCvCqGZ)  
* Reporting risky content generated by the model: [developers.facebook.com/llama\_output\_feedback](http://developers.facebook.com/llama_output_feedback)  
* Reporting bugs and security concerns: [facebook.com/whitehat/info](http://facebook.com/whitehat/info)  
* Reporting violations of the Acceptable Use Policy or unlicensed uses of Llama 3.3: LlamaUseReport@meta.com

```

### Model card: License section (verbatim)

```text
[META LLAMA 3.1 COMMUNITY LICENSE](https://www.llama.com/llama3_1/license/) and [Gemma Terms of Use](https://ai.google.dev/gemma/terms)
```

## Family `unfilteredai/nsfw-gen-v2`

- Representative repo: https://huggingface.co/UnfilteredAI/NSFW-gen-v2 (11,518 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `stabilityai/stablelm-2-1`

- Representative repo: https://huggingface.co/stabilityai/stablelm-2-1_6b (9,974 downloads)
- Other repos: stabilityai/stablelm-2-1_6b-chat
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

### `LICENSE.md` (verbatim)
Source: https://huggingface.co/stabilityai/stablelm-2-1_6b/blob/main/LICENSE.md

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

## Family `stabilityai/stable-audio-open-small`

- Representative repo: https://huggingface.co/stabilityai/stable-audio-open-small (11,451 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: LICENSE
- Gated: yes

### `LICENSE` (verbatim)
Source: https://huggingface.co/stabilityai/stable-audio-open-small/blob/main/LICENSE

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

## Family `john6666/autismmix-sdxl-autismmix-pony-sdxl`

- Representative repo: https://huggingface.co/John6666/autismmix-sdxl-autismmix-pony-sdxl (11,443 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: https://freedevproject.org/faipl-1.0-sd/
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `lykon/absolutereality`

- Representative repo: https://huggingface.co/Lykon/AbsoluteReality (11,387 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

