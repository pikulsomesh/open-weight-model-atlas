# License batch 42 (2026-12-23)

> For each model family below, classify into tiers A-E per 03_license_tiers.md (strict policy: debatable cases take the more conservative tier with a treatment_note). For each, output YAML: family, license_name, tier, conditions (list: mau_cap, attribution, naming_restriction, aup, maas_restriction, region_exclusion, output_use_restriction, copyleft_scope, non_commercial), the verbatim clause (<= 2 sentences) driving each condition, effective use-case verdicts (internal_tool, saas, on_device, finetune_redistribute, api_resale: allowed / conditional / prohibited / unclear), treatment_note, and confidence. Mark anything ambiguous E.

## Family `minimaxai/minimax-vl-01`

- Representative repo: https://huggingface.co/MiniMaxAI/MiniMax-VL-01 (5,139 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

### `LICENSE-CODE` (verbatim)
Source: https://huggingface.co/MiniMaxAI/MiniMax-VL-01/blob/main/LICENSE-CODE

```text

MIT License

Copyright 2025 MiniMax AI
Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated 
documentation files (the “Software”), to deal in the Software without restriction, including without limitation 
the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, 
and to permit persons to whom the Software is furnished to do so, subject to the following conditions:
The above copyright notice and this permission notice shall be included in all copies or substantial portions 
of the Software.
THE SOFTWARE IS PROVIDED “AS IS”, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED 
TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL 
THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF 
CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS 
IN THE SOFTWARE.
```

### `LICENSE-MODEL` (verbatim)
Source: https://huggingface.co/MiniMaxAI/MiniMax-VL-01/blob/main/LICENSE-MODEL

```text

MINIMAX MODEL LICENSE

Model Release Date: 15 January 2025

1. Definitions 
"Agreement" means the terms and conditions for use, reproduction, distribution and modification of the Model Materials set forth herein.
"Licensee" or "you" means you, or your employer or any other person or entity (if you are entering into this Agreement on such person or entity’s behalf), of the age required under applicable laws, rules or regulations to provide legal consent and that has legal authority to bind your employer or such other person or entity if you are entering in this Agreement on their behalf.
"Model" means the foundational large language models and software and algorithms, including machine-learning model code, trained model weights, inference-enabling code, training-enabling code, fine-tuning enabling code and other elements of the foregoing distributed by MiniMax at https://huggingface.co/MiniMaxAI and https://github.com/MiniMax-AI.
"Model Materials" means, collectively, the Model and any source code, scripts, specifications, manuals and documentation accompanying the Model (and any portion thereof) made available under this Agreement.
"MiniMax" or "we" means MiniMax AI. 

2. License Rights and Redistribution
   a. Grant of Rights. You are granted a non-exclusive, worldwide and royalty-free limited license under MiniMax’s intellectual property or other rights owned by MiniMax embodied in the Model Materials to use, reproduce, distribute, copy, create derivative works of, and make modifications to the Model Materials. 
   b. Redistribution and Use.  
      i. If you distribute or make available the Model Materials (or any derivative works thereof), or a product or service that uses any of them, including another AI model, you shall provide a copy of this Agreement with any such the Model Materials or derivative works and cause any modified files to carry prominent notices stating that you changed the files. You may add your own copyright statement to your modifications and may provide additional or different license terms and conditions for use, reproduction, or distribution of your modifications, or for any such derivative works as a whole, provided your use, reproduction, and distribution of the work otherwise complies with the terms and conditions of this Agreement.
      ii. You must retain in all copies of the Model Materials that you distribute the following attribution notice within a “Notice” text file distributed as a part of such copies: “MiniMax AI model is licensed under the MiniMax Model License, Copyright © MiniMax. All Rights Reserved.”
      iii. Your use of the Model Materials must comply with applicable laws and regulations (including trade compliance laws and regulations) and adhere to the Prohibited Uses Policy for the Model Materials, which is hereby incorporated by reference into this Agreement.  

3. Disclaimer of Warranty. UNLESS REQUIRED BY APPLICABLE LAW, THE MODEL MATERIALS AND ANY OUTPUT AND RESULTS THEREFROM ARE PROVIDED ON AN “AS IS” BASIS, WITHOUT WARRANTIES OF ANY KIND, AND MINIMAX DISCLAIMS ALL WARRANTIES OF ANY KIND, BOTH EXPRESS AND IMPLIED, INCLUDING, WITHOUT LIMITATION, ANY WARRANTIES OF TITLE, NON-INFRINGEMENT, MERCHANTABILITY, OR FITNESS FOR A PARTICULAR PURPOSE. YOU ARE SOLELY RESPONSIBLE FOR DETERMINING THE APPROPRIATENESS OF USING OR REDISTRIBUTING THE MODEL MATERIALS AND ASSUME ANY RISKS ASSOCIATED WITH YOUR USE OF THE MODEL MATERIALS AND ANY OUTPUT AND RESULTS.

4. Limitation of Liability. IN NO EVENT WILL MINIMAX OR ITS AFFILIATES BE LIABLE UNDER ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, TORT, NEGLIGENCE, PRODUCTS LIABILITY, OR OTHERWISE, ARISING OUT OF THIS AGREEMENT, FOR ANY LOST PROFITS OR ANY INDIRECT, SPECIAL, CONSEQUENTIAL, INCIDENTAL, EXEMPLARY OR PUNITIVE DAMAGES, EVEN IF MINIMAX OR ITS AFFILIATES HAVE BEEN ADVISED OF THE POSSIBILITY OF ANY OF THE FOREGOING.

5. Intellectual Property.
a. No trademark license is granted to use the trade names, trademarks, service marks, or product names of MiniMax, except as required to fulfill notice requirements under this Agreement.   
b. Subject to MiniMax’s ownership of the Model Materials and derivatives made by or for MiniMax, with respect to any derivative works and modifications of the Model Materials that are made by you, as between you and MiniMax, you are and will be the owner of such derivative works and modifications.
c. If you institute litigation or other proceedings against MiniMax or any entity (including a cross-claim or counterclaim in a lawsuit) alleging that the Model Materials or outputs or results, or any portion of any of the foregoing, constitutes infringement of intellectual property or other rights owned or licensable by you, then any licenses granted to you under this Agreement shall terminate as of the date such litigation or claim is filed or instituted. You will indemnify and hold harmless MiniMax from and against any claim by any third party arising out of or related to your use or distribution of the Model Materials.

6. Term and Termination. The term of this Agreement will commence upon your acceptance of this Agreement or access to the Model Materials and will continue in full force and effect until terminated in accordance with the terms and conditions herein. MiniMax may terminate this Agreement if you are in breach of any term or condition of this Agreement. Upon termination of this Agreement, you shall delete and cease use of the Model Materials. Sections 3, 4 and 7 shall survive the termination of this Agreement. 
 
7. Governing Law and Jurisdiction. This Agreement will be governed and construed under the laws of Singapore without regard to choice of law principles, and the UN Convention on Contracts for the International Sale of Goods does not apply to this Agreement. Any dispute arising out of or in connection with this Agreement, including any question regarding its existence, validity or termination, shall be referred to and finally resolved by arbitration administered by the Singapore International Arbitration Centre (“SIAC”) in accordance with the Arbitration Rules of the Singapore International Arbitration Centre (“SIAC Rules”) for the time being in force, which rules are deemed to be incorporated by reference in this clause.

Prohibited Uses Policy
You agree you will not use, or allow others to use, the Models or any derivatives of the Models to:
1. Violate any applicable federal, state, local, or international law or regulation, or infringe upon the lawful rights or interests of any third party.
2. Assist with, engage in or otherwise support any military purpose.
3. Exploit, harm, or attempt to exploit or harm minors in any way.
4. Generate or disseminate false or misleading information with the intent to cause harm.
5. Generate or disseminate content prohibited by applicable laws or regulations.
6. Generate or disseminate personally identifiable information without proper authorization or for unlawful or unreasonable purposes.
7. Defame, disparage, harass, or cause harm to any individual or entity. 
8. Conduct fully automated decision-making that adversely affects an individual’s legal rights or creates or modifies a binding, enforceable obligation.
9. Promote discrimination, hate speech, or harmful behavior against individuals or groups based on race or ethnic origin, religion, disability, age, nationality and national origin, veteran status, sexual orientation, gender or gender identity, caste, immigration status, or any other characteristic that is associated with systemic discrimination or marginalization.
```

## Family `alpindale/gemma`

- Representative repo: https://huggingface.co/alpindale/gemma-2b (5,105 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `stabilityai/stable-virtual-camera`

- Representative repo: https://huggingface.co/stabilityai/stable-virtual-camera (5,073 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: https://huggingface.co/stabilityai/stable-virtual-camera/blob/main/LICENSE
- Gated: yes

### `LICENSE` (verbatim)
Source: https://huggingface.co/stabilityai/stable-virtual-camera/blob/main/LICENSE

```text
Stability AI Non-Commercial License Agreement
Last Updated: February 20, 2025

I. INTRODUCTION

This Stability AI Non-Commercial License Agreement (the “Agreement”) applies to any individual person or entity
(“You”, “Your” or “Licensee”) that uses or distributes any portion or element of the Stability AI Materials or
Derivative Works thereof for any Research & Non-Commercial use. Capitalized terms not otherwise defined herein
are defined in Section IV below.

This Agreement is intended to allow research and non-commercial uses of the Model free of charge.

By clicking “I Accept” or by using or distributing or using any portion or element of the Stability Materials
or Derivative Works, You agree that You have read, understood and are bound by the terms of this Agreement.

If You are acting on behalf of a company, organization, or other entity, then “You” includes you and that entity,
and You agree that You:
(i) are an authorized representative of such entity with the authority to bind such entity to this Agreement, and
(ii) You agree to the terms of this Agreement on that entity’s behalf.

---

II. RESEARCH & NON-COMMERCIAL USE LICENSE

Subject to the terms of this Agreement, Stability AI grants You a non-exclusive, worldwide, non-transferable,
non-sublicensable, revocable, and royalty-free limited license under Stability AI’s intellectual property or other
rights owned by Stability AI embodied in the Stability AI Materials to use, reproduce, distribute, and create
Derivative Works of, and make modifications to, the Stability AI Materials for any Research or Non-Commercial Purpose.

- **“Research Purpose”** means academic or scientific advancement, and in each case, is not primarily intended
  for commercial advantage or monetary compensation to You or others.
- **“Non-Commercial Purpose”** means any purpose other than a Research Purpose that is not primarily intended
  for commercial advantage or monetary compensation to You or others, such as personal use (i.e., hobbyist)
  or evaluation and testing.

---

III. GENERAL TERMS

Your Research or Non-Commercial license under this Agreement is subject to the following terms.

### a. Distribution & Attribution
If You distribute or make available the Stability AI Materials or a Derivative Work to a third party, or a product
or service that uses any portion of them, You shall:
1. Provide a copy of this Agreement to that third party.
2. Retain the following attribution notice within a **"Notice"** text file distributed as a part of such copies:

   **"This Stability AI Model is licensed under the Stability AI Non-Commercial License,
   Copyright © Stability AI Ltd. All Rights Reserved."**

3. Prominently display **“Powered by Stability AI”** on a related website, user interface, blog post,
   about page, or product documentation.
4. If You create a Derivative Work, You may add your own attribution notice(s) to the **"Notice"** text file
   included with that Derivative Work, provided that You clearly indicate which attributions apply to the
   Stability AI Materials and state in the **"Notice"** text file that You changed the Stability AI Materials
   and how it was modified.

### b. Use Restrictions
Your use of the Stability AI Materials and Derivative Works, including any output or results of the Stability
AI Materials or Derivative Works, must comply with applicable laws and regulations (including Trade Control
Laws and equivalent regulations) and adhere to the Documentation and Stability AI’s AUP, which is hereby
incorporated by reference.

Furthermore, You will not use the Stability AI Materials or Derivative Works, or any output or results of the
Stability AI Materials or Derivative Works, to create or improve any foundational generative AI model
(excluding the Model or Derivative Works).

### c. Intellectual Property

#### (i) Trademark License
No trademark licenses are granted under this Agreement, and in connection with the Stability AI Materials
or Derivative Works, You may not use any name or mark owned by or associated with Stability AI or any of
its Affiliates, except as required under Section IV(a) herein.

#### (ii) Ownership of Derivative Works
As between You and Stability AI, You are the owner of Derivative Works You create, subject to Stability AI’s
ownership of the Stability AI Materials and any Derivative Works made by or for Stability AI.

#### (iii) Ownership of Outputs
As between You and Stability AI, You own any outputs generated from the Model or Derivative Works to the extent
permitted by applicable law.

#### (iv) Disputes
If You or Your Affiliate(s) institute litigation or other proceedings against Stability AI (including a
cross-claim or counterclaim in a lawsuit) alleging that the Stability AI Materials, Derivative Works, or
associated outputs or results, or any portion of any of the foregoing, constitutes infringement of intellectual
property or other rights owned or licensable by You, then any licenses granted to You under this Agreement
shall terminate as of the date such litigation or claim is filed or instituted.

You will indemnify and hold harmless Stability AI from and against any claim by any third party arising out
of or related to Your use or distribution of the Stability AI Materials or Derivative Works in violation of
this Agreement.

#### (v) Feedback
From time to time, You may provide Stability AI with verbal and/or written suggestions, comments, or other
feedback related to Stability AI’s existing or prospective technology, products, or services (collectively,
“Feedback”).

You are not obligated to provide Stability AI with Feedback, but to the extent that You do, You hereby grant
Stability AI a **perpetual, irrevocable, royalty-free, fully-paid, sub-licensable, transferable, non-exclusive,
worldwide right and license** to exploit the Feedback in any manner without restriction.

Your Feedback is provided **“AS IS”** and You make no warranties whatsoever about any Feedback.

---

IV. DEFINITIONS

- **“Affiliate(s)”** means any entity that directly or indirectly controls, is controlled by, or is under common
  control with the subject entity. For purposes of this definition, “control” means direct or indirect ownership
  or control of more than 50% of the voting interests of the subject entity.
- **“AUP”** means the Stability AI Acceptable Use Policy available at https://stability.ai/use-policy, as may
  be updated from time to time.
- **"Derivative Work(s)"** means:
  (a) Any derivative work of the Stability AI Materials as recognized by U.S. copyright laws.
  (b) Any modifications to a Model, and any other model created which is based on or derived from the Model or
      the Model’s output, including **fine-tune** and **low-rank adaptation** models derived from a Model or
      a Model’s output, but does not include the output of any Model.
- **“Model”** means Stability AI’s Stable Virtual Camera model.
- **"Stability AI" or "we"** means Stability AI Ltd. and its Affiliates.
- **"Software"** means Stability AI’s proprietary software made available under this Agreement now or in the future.
- **“Stability AI Materials”** means, collectively, Stability’s proprietary Model, Software, and Documentation
  (and any portion or combination thereof) made available under this Agreement.
- **“Trade Control Laws”** means any applicable U.S. and non-U.S. export control and trade sanctions laws and regulations.

```

### Model card: License section (verbatim)

```text
- **Non-Commercial License:** Free for research and non-commercial use by organizations and individuals. Please refer to Stability AI's Non-Commercial License, available [here](https://huggingface.co/stabilityai/stable-virtual-camera/blob/main/LICENSE), for more information.
```

## Family `inclusionai/ui-venus-2`

- Representative repo: https://huggingface.co/inclusionAI/UI-Venus-2-9B (5,033 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `nvidia/music-flamingo-2601`

- Representative repo: https://huggingface.co/nvidia/music-flamingo-2601-hf (4,817 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

### Model card: License section (verbatim)

```text
The model is released under the [NVIDIA OneWay Noncommercial License](static/NVIDIA-OneWay-Noncommercial-License_22Mar2022-academic.docx). Portions of the dataset generation are also subject to the [Qwen Research License](https://huggingface.co/Qwen/Qwen2.5-3B/blob/main/LICENSE) and OpenAI’s [Terms of Use](https://openai.com/policies/terms-of-use).
```

## Family `ideogram-ai/ideogram-4-nf4-diffusers`

- Representative repo: https://huggingface.co/ideogram-ai/ideogram-4-nf4-diffusers (4,785 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: https://huggingface.co/ideogram-ai/ideogram-4-nf4/blob/main/LICENSE.md
- Gated: yes

### `LICENSE.md` (verbatim)
Source: https://huggingface.co/ideogram-ai/ideogram-4-nf4-diffusers/blob/main/LICENSE.md

```text
Ideogram Non-Commercial Model Agreement

Last Updated: June 3, 2026

This Ideogram Non-Commercial Model Agreement (“Agreement”) is a legal agreement between you and Ideogram, Inc. (“Company”, “we” or “us”). This Agreement governs your access to and use of the Models (as defined below) that we make available to you under this Agreement. You expressly agree that if you accept the terms of this Agreement or if you otherwise download, access, use or Distribute any portion of the Model or Model Derivatives, then you agree to be bound by this Agreement. Company may designate certain materials that are designed to be used with the Models (such as related inference code) under a separate license or agreement, and nothing in this Agreement will be deemed to restrict or limit any other rights or licenses granted by Company in such other materials.

If you are entering into this Agreement on behalf of an entity, then “you” means that entity, and you represent and warrant that (a) you are an authorized representative of the entity with the authority to bind the entity to this Agreement and (b) you agree to this Agreement on the entity’s behalf.

1. Definitions.

(a) “Distribution” or “Distribute” means any distribution, making available, transmission, publication or other sharing of the Model or any Model Derivative with or to a third party, including by providing or making the Model or its functionality available as a hosted service via API, web access or any other electronic or remote means (“Hosted Service”), and including by incorporating the Model into products or services that you make available to third parties.

(b) “Model” means the machine learning model, software, algorithms, trained model weights, parameters and documentation that Company designates as subject to this Agreement. For clarity, the following are considered Models subject to this Agreement: Ideogram 4.

(c) “Model Derivative” means all (i) modifications to, and fine-tuned versions of, the Model, (ii) any other machine learning model which is created by transferring the weights and parameters of the Model (or patterns thereof) to such model in a manner that causes it to perform similar to the Model, or (iii) any other derivatives of the Model. For clarity, an Output is not a Model Derivative.

(d) “Non-Commercial Purposes” means activity or use that fits in any of the following categories: (i) use that does not directly or indirectly generate revenue and is not otherwise intended for or directed towards commercial advantage or monetary compensation, (ii) use by a for-profit entity solely for testing, evaluation, or research and development in a “non-production environment” (an environment that is not deployed in live systems, customer-facing applications or any other environment beyond internal development, testing or prototyping), (iii) personal use for research, experimentation, testing purposes as part of a personal study, private entertainment or hobby project, or (iv) use by a charitable organization for charitable purposes. Without limiting the foregoing, any use that involves training, fine tuning, or distilling AI models for commercial use or that involves generating Output to include in, or to advertise or promote, revenue-generating products or services, in each case, is not a Non-Commercial Purpose.

(e) “Output” means any content or other output generated by the inference operation of the Model or any Model Derivative, in response to an input or prompt provided by the user. For the avoidance of doubt, Outputs do not include any components of a Model, such as any fine-tuned versions of the Model, the weights, or parameters.

2. Grant of Rights.

We hereby permit you to use, reproduce, Distribute, copy, create derivative works of (including Model Derivatives), and make modifications to the Model for Non-Commercial Purposes subject to the terms of this Agreement, including any use restrictions set forth below. For clarity, you are only authorized to exercise the rights under this Agreement for Non-Commercial Purposes only, and may not exercise any of the rights under this Agreement for other purposes unless or until Company otherwise expressly grants you such rights in a separate agreement, which Company may grant or not grant in its sole discretion.

3. Redistribution and Use.

You may reproduce or Distribute copies of the Model or Model Derivatives only if you meet all of the following conditions: (i) all permitted use of the reproduced and re-Distributed Model or Model Derivatives must be on terms that are no less restrictive than those set forth in this Agreement for the Model (e.g., including the same standards for Non-Commercial Purposes as set forth in Section 2 above and at least the same use restrictions set forth in Section 4 below), (ii) you provide all third party recipients of the Model or Model Derivative a copy of this Agreement; (iii) you retain in all copies of the Model or Model Derivatives that you Distribute the following attribution notice within a “Notice” text file that accompanies such copy: “Ideogram 4 is provided under and subject to the Ideogram Non-Commercial Model Agreement available at https://github.com/ideogram-oss/ideogram-4/model_licenses/LICENSE-IDEOGRAM-4-NON-COMMERCIAL. All rights reserved. Copyright © Ideogram, Inc.”; (iv) you cause any modified files to carry prominent notices stating that you modified the files; (v) any terms and conditions you impose on third-party recipients must include a disclaimer of warranties and limitation of liability provisions that are at least as protective of Company as those set forth herein; and (vi) you must not misrepresent or imply that any Model Derivative made by you is an official product of Company or has been endorsed, approved or validated by Company.

4. Use Restrictions.

Your use of the Model and any Model Derivative must comply with applicable laws and regulations (including trade compliance laws and regulations) and adhere to the Acceptable Use Policy available at https://ideogram.ai/legal/usage-policy, which is hereby incorporated by reference into this Agreement. Without limiting the foregoing, you will not (and will not permit or enable any third party to) use the Model or any Model Derivative: (a) for military purposes or purposes of surveillance, including any research or development relating to surveillance; (b) for biometric processing; (c) in any manner that infringes, misappropriates, or otherwise violates any third party’s legal rights, including rights of publicity; (d) to generate unlawful content, including child sexual abuse material or non-consensual intimate images; (e) in any manner that violates any applicable privacy or data protection laws; or (f) to make automated decisions in domains that affect material or individual rights or well-being (e.g., finance, legal, employment, healthcare, housing, insurance and social welfare) or otherwise in a manner that poses a significant risk of harm to the health, safety or fundamental rights of persons, including to influence any “consequential decision” under applicable law or for any other use case that is categorized as “high risk” under applicable law (“High Risk Use Cases”). You are responsible for implementing appropriate safety measures, including content filters and human oversight, suitable for your use case and to prevent the creation, display, generation or reproduction of unlawful or infringing content, and for including any legally required disclosure (or other provenance measures) to disclose that the Output was generated or modified using artificial intelligence technologies. However, we may also implement certain safety measures, content protections and other technological measures for the Model, including content filters and watermarking, and you agree that you will not circumvent, remove, alter, deactivate, degrade or thwart any such measures. To the extent required under applicable law, you must ensure any Output includes disclosure or other indication that the Output was generated or modified using artificial intelligence technologies.

5. Disclaimer of Warranty.

UNLESS REQUIRED BY APPLICABLE LAW, THE MODEL, ANY MODEL DERIVATIVE AND ANY OUTPUT AND RESULTS THEREFROM ARE PROVIDED ON AN “AS IS” BASIS, WITHOUT WARRANTIES OF ANY KIND, AND WE DISCLAIM ALL WARRANTIES OF ANY KIND, BOTH EXPRESS AND IMPLIED, INCLUDING, WITHOUT LIMITATION, ANY WARRANTIES OF TITLE, NON-INFRINGEMENT, MERCHANTABILITY, OR FITNESS FOR A PARTICULAR PURPOSE. YOU ARE SOLELY RESPONSIBLE FOR DETERMINING THE APPROPRIATENESS OF, AND ASSUME ALL RISKS ASSOCIATED WITH, USING, REPRODUCING, MODIFYING, PERFORMING, DISPLAYING OR DISTRIBUTING THE MODEL, ANY MODEL DERIVATIVE OR ANY OUTPUT. YOU AGREE THAT THE MODEL AND ANY MODEL DERIVATIVE ARE NOT DESIGNED OR INTENDED FOR HIGH RISK USE CASES OR AS PART OF HIGH RISK AI SYSTEMS (AS DEFINED UNDER APPLICABLE LAWS), AND ANY SUCH USE IS IN VIOLATION OF THIS AGREEMENT AND AT YOUR OWN RISK.

6. Limitation of Liability.

IN NO EVENT WILL COMPANY OR ITS AFFILIATES BE LIABLE UNDER ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, TORT, NEGLIGENCE, PRODUCTS LIABILITY, OR OTHERWISE, ARISING OUT OF THIS AGREEMENT, FOR DAMAGES OF ANY KIND, INCLUDING DIRECT, INDIRECT, SPECIAL, CONSEQUENTIAL, INCIDENTAL, EXEMPLARY OR PUNITIVE DAMAGES OR LOST PROFITS OF ANY KIND, EVEN IF COMPANY OR ITS AFFILIATES HAVE BEEN ADVISED OF THE POSSIBILITY OF ANY OF THE FOREGOING.

7. Intellectual Property.

Company reserves any rights not expressly granted herein. Nothing in this Agreement grants you any rights to use Company’s trademarks, trade names, or logos (except as required for the attribution described above). Subject to Company’s ownership of the Model and Model Derivatives made by or for Company, with respect to any Model Derivatives that are made by you, as between you and Company, you own any incremental rights in such Model Derivatives beyond Company’s rights in the underlying Model or its own Model Derivatives. We claim no rights in outputs you generate using the Model. You are responsible for outputs and their subsequent uses. You may not use any Output to develop, train, fine-tune or distill a model or other product or services that is competitive with the Model or any of Company’s other products or services.

8. Indemnification.

You will indemnify and hold harmless the Company and its affiliates and each of their respective shareholders, directors, officers, employees, agents, successors, and assigns (collectively, the “Company Parties”) from and against any losses, liabilities, damages, fines, penalties, and expenses (including reasonable attorneys’ fees) incurred by any Company Party in connection with any claim, demand, allegation, lawsuit, proceeding, or investigation arising out of or related to your use, access, hosting or Distribution of the Model or Model Derivatives or any Outputs or your breach of this Agreement.

9. Term and Termination.

This Agreement continues in full force and effect until terminated in accordance with the terms and conditions herein. We may terminate this Agreement at any time upon notice to you. We may also terminate this Agreement if you are in breach of any term or condition of this Agreement. If you institute litigation or other proceedings against Company or any entity (including a cross-claim or counterclaim in a lawsuit) alleging that the Model, Model Derivative or output, or any portion of any of the foregoing, constitutes infringement of intellectual property or other rights owned or licensable by you, then any licenses granted to you under this Agreement shall terminate as of the date such litigation or claim is filed or instituted. Upon termination of this Agreement, you shall delete and cease use or Distribution of the Model and any Model Derivative. Sections 5–10 shall survive the termination of this Agreement.

10. General.

This Agreement will be governed and construed under the laws of the State of New York without regard to conflicts of law provisions. If any provision or part of a provision of this Agreement is unlawful, void or unenforceable, that provision or part of the provision is deemed severed from this Agreement, and will not affect the validity and enforceability of any remaining provisions. The failure of Company to exercise or enforce any right or provision of this Agreement will not operate as a waiver of such right or provision. This Agreement does not confer any third-party beneficiary rights upon any other person or entity. This Agreement contains the entire understanding between you and Company regarding the subject matter of this Agreement, and supersedes all other written or oral agreements and understandings between you and Company regarding such subject matter. You may not assign or transfer this Agreement, including any of your rights or obligations hereunder, without the prior written consent of Company. Any purported assignment not in accordance with this Section will be null and void. We may modify this Agreement from time to time in which case we will update the “Last Updated” date at the top of these Terms. It is your sole responsibility to review this Agreement from time to time to view any such changes. The updated Agreement will be effective as of the time of posting, or such later date as may be specified in the updated Agreement. Your continued access or use of the Model or any Model Derivatives after the modifications have become effective will be deemed your acceptance of the modified Agreement.
```

## Family `baselabs/groundhog-1`

- Representative repo: https://huggingface.co/baselabs/groundhog-1 (4,744 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: LICENSE
- Gated: no

### `LICENSE` (verbatim)
Source: https://huggingface.co/baselabs/groundhog-1/blob/main/LICENSE

```text
This repository contains a modified version of a third-party model.
- Baseten's modifications are licensed under the MIT License below.
- The underlying base model is licensed under the Apache License,
  Version 2.0 (https://www.apache.org/licenses/LICENSE-2.0). Your use of the
  model is also subject to that license. See NOTICE for attribution.

MIT License

Copyright (c) 2026 Baseten Labs, Inc.

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.

```

### `NOTICE` (verbatim)
Source: https://huggingface.co/baselabs/groundhog-1/blob/main/NOTICE

```text
groundhog-1
Copyright (c) 2026 Baseten Labs, Inc.

The model weights in this repository are a modified version of Gemma 4 26B A4B
IT (https://huggingface.co/google/gemma-4-26B-A4B-it), made available by
Google LLC under the Apache License, Version 2.0. Baseten modified the weights
by further training. The Apache License, Version 2.0 is available at
https://www.apache.org/licenses/LICENSE-2.0. Baseten's modifications are
licensed under the MIT License (see LICENSE). Gemma is a trademark of Google
LLC; this model is not affiliated with or endorsed by Google.

```

### Model card: License section (verbatim)

```text
groundhog-1 is fine-tuned by Baseten from [Gemma 4 26B A4B IT](https://huggingface.co/google/gemma-4-26B-A4B-it), which is licensed under the [Apache License 2.0](https://www.apache.org/licenses/LICENSE-2.0). Baseten's modifications are released under the MIT License. Use of the model is subject to both licenses; see [LICENSE](LICENSE) and [NOTICE](NOTICE).
```

## Family `bigcode/starcoder`

- Representative repo: https://huggingface.co/bigcode/starcoder (4,729 downloads)
- Other repos: none
- HF license tags in family: bigcode-openrail-m
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: yes

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

### Model card: License section (verbatim)

```text
The model is licensed under the BigCode OpenRAIL-M v1 license agreement. You can find the full agreement [here](https://huggingface.co/spaces/bigcode/bigcode-model-license-agreement).

**Email contact@bigcode-project.org with questions related to the license agreement and for appeals relating to use restrictions.**
```

## Family `jaykwok/qwen3-asr`

- Representative repo: https://huggingface.co/jaykwok/Qwen3-ASR-1.7B-JA-Anime-Galgame (3,169 downloads)
- Other repos: jaykwok/Qwen3-ASR-1.7B-JA-Anime-Galgame-hf
- HF license tags in family: apache-2.0, other
- Current atlas tier (pre-audit): A, E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

### Model card: License section (verbatim)

```text
The base model [Qwen/Qwen3-ASR-1.7B](https://huggingface.co/Qwen/Qwen3-ASR-1.7B) is released under Apache-2.0.

This fine-tuned checkpoint was trained on [litagin/Galgame_Speech_ASR_16kHz](https://huggingface.co/datasets/litagin/Galgame_Speech_ASR_16kHz). Users must review and comply with the dataset license and upstream terms before redistribution, commercial use, or further fine-tuning. This model card does not grant rights beyond the upstream model and dataset licenses.
```

## Family `drivendata/pasketti-phonetic`

- Representative repo: https://huggingface.co/drivendata/pasketti-phonetic (4,703 downloads)
- Other repos: none
- HF license tags in family: bigcode-openrail-m
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

