# License batch 100 (2026-12-11)

> For each model family below, classify into tiers A-E per 03_license_tiers.md (strict policy: debatable cases take the more conservative tier with a treatment_note). For each, output YAML: family, license_name, tier, conditions (list: mau_cap, attribution, naming_restriction, aup, maas_restriction, region_exclusion, output_use_restriction, copyleft_scope, non_commercial), the verbatim clause (<= 2 sentences) driving each condition, effective use-case verdicts (internal_tool, saas, on_device, finetune_redistribute, api_resale: allowed / conditional / prohibited / unclear), treatment_note, and confidence. Mark anything ambiguous E.

## Family `deepseek-ai/deepseek-math`

- Representative repo: https://huggingface.co/deepseek-ai/deepseek-math-7b-rl (1,642 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: https://github.com/deepseek-ai/DeepSeek-Math/blob/main/LICENSE-MODEL
- Gated: no

### `LICENSE` (verbatim)
Source: https://huggingface.co/deepseek-ai/deepseek-math-7b-rl/blob/main/LICENSE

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

## Family `nvidia/efficient-dlm`

- Representative repo: https://huggingface.co/nvidia/Efficient-DLM-4B (1,639 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `nvidia/muse-spark-open`

- Representative repo: https://huggingface.co/nvidia/Muse-Spark-Open-816B-A42B-DFlash2 (1,631 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

### Model card: License section (verbatim)

```text
**GOVERNING TERMS:** Use of the model/checkpoints is governed by the [NVIDIA Open Model Agreement](https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-agreement/). <br>
**Additional Information:** Meta’s Muse Model [License](https://huggingface.co/meta-models/Muse-Spark-Open-816B-A42B/blob/main/LICENSE.md). **Built with Muse Spark Open**.
```

## Family `mbzuai-paris/nile`

- Representative repo: https://huggingface.co/MBZUAI-Paris/Nile-Chat-4B (1,614 downloads)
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

## Family `gronlp/gpt2-small-italian`

- Representative repo: https://huggingface.co/GroNLP/gpt2-small-italian (1,609 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `ceia-ufg/gemma-3-gaia`

- Representative repo: https://huggingface.co/CEIA-UFG/Gemma-3-Gaia-PT-BR-4b-it (1,590 downloads)
- Other repos: none
- HF license tags in family: gemma
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `moonshine-ai/moonshine-tiny-ko`

- Representative repo: https://huggingface.co/moonshine-ai/moonshine-tiny-ko (1,589 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

### `LICENSE.txt` (verbatim)
Source: https://huggingface.co/moonshine-ai/moonshine-tiny-ko/blob/main/LICENSE.txt

```text
 MOONSHINE AI COMMUNITY LICENSE AGREEMENT 
 
 Last Updated: June 15th, 2025


I. INTRODUCTION

This Agreement applies to any individual person or entity ("You", "Your" or
"Licensee") that uses or distributes any portion or element of the Moonshine AI
Materials or Derivative Works thereof for any Research & Non-Commercial or
Commercial purpose. Capitalized terms not otherwise defined herein are defined
in Section V below.


This Agreement is intended to allow research, non-commercial, and limited
commercial uses of the Models free of charge. In order to ensure that certain
limited commercial uses of the Models continue to be allowed, this Agreement
preserves free access to the Models for people or organizations generating
annual revenue of less than US $1,000,000 (or local currency equivalent). 


By clicking "I Accept" or by using or distributing or using any portion or
element of the Moonshine Materials or Derivative Works, You agree that You have
read, understood and are bound by the terms of this Agreement. If You are acting
on behalf of a company, organization or other entity, then "You" includes you
and that entity, and You agree that You: (i) are an authorized representative of
such entity with the authority to bind such entity to this Agreement, and (ii)
You agree to the terms of this Agreement on that entity's behalf. 

II. RESEARCH & NON-COMMERCIAL USE LICENSE

Subject to the terms of this Agreement, Moonshine AI grants You a non-exclusive,
worldwide, non-transferable, non-sublicensable, revocable and royalty-free
limited license under Moonshine AI's intellectual property or other rights owned
by Moonshine AI embodied in the Moonshine AI Materials to use, reproduce,
distribute, and create Derivative Works of, and make modifications to, the
Moonshine AI Materials for any Research or Non-Commercial Purpose. "Research
Purpose" means academic or scientific advancement, and in each case, is not
primarily intended for commercial advantage or monetary compensation to You or
others. "Non-Commercial Purpose" means any purpose other than a Research Purpose
that is not primarily intended for commercial advantage or monetary compensation
to You or others, such as personal use (i.e., hobbyist) or evaluation and
testing. 

III. COMMERCIAL USE LICENSE

Subject to the terms of this Agreement (including the remainder of this Section
III), Moonshine AI grants You a non-exclusive, worldwide, non-transferable,
non-sublicensable, revocable and royalty-free limited license under Moonshine
AI's intellectual property or other rights owned by Moonshine AI embodied in the
Moonshine AI Materials to use, reproduce, distribute, and create Derivative
Works of, and make modifications to, the Moonshine AI Materials for any
Commercial Purpose. "Commercial Purpose" means any purpose other than a Research
Purpose or Non-Commercial Purpose that is primarily intended for commercial
advantage or monetary compensation to You or others, including but not limited
to, (i) creating, modifying, or distributing Your product or service, including
via a hosted service or application programming interface, and (ii) for Your
business's or organization's internal operations. If You are using or
distributing the Moonshine AI Materials for a Commercial Purpose, You must
register with Moonshine AI at (https://moonshine.ai/community-license). If at
any time You or Your Affiliate(s), either individually or in aggregate, generate
more than USD $1,000,000 in annual revenue (or the equivalent thereof in Your
local currency), regardless of whether that revenue is generated directly or
indirectly from the Moonshine AI Materials or Derivative Works, any licenses
granted to You under this Agreement shall terminate as of such date. You must
request a license from Moonshine AI at (https://moonshine.ai/license) , which
Moonshine AI may grant to You in its sole discretion. If you receive Moonshine
AI Materials, or any Derivative Works thereof, from a Licensee as part of an
integrated end user product, then Section III of this Agreement will not apply
to you.

IV. GENERAL TERMS

Your Research, Non-Commercial, and Commercial License(s) under this Agreement
are subject to the following terms. a. Distribution & Attribution. If You
distribute or make available the Moonshine AI Materials or a Derivative Work to
a third party, or a product or service that uses any portion of them, You shall:
(i) provide a copy of this Agreement to that third party, (ii) retain the
following attribution notice within a "Notice" text file distributed as a part
of such copies: "This Moonshine AI Model is licensed under the Moonshine AI
Community License, Copyright © Moonshine AI Ltd. All Rights Reserved", and (iii)
prominently display "Powered by Moonshine AI" on a related website, user
interface, blogpost, about page, or product documentation. If You create a
Derivative Work, You may add your own attribution notice(s) to the "Notice" text
file included with that Derivative Work, provided that You clearly indicate
which attributions apply to the Moonshine AI Materials and state in the "Notice"
text file that You changed the Moonshine AI Materials and how it was modified.
b. Use Restrictions. Your use of the Moonshine AI Materials and Derivative
Works, including any output or results of the Moonshine AI Materials or
Derivative Works, must comply with applicable laws and regulations (including
Trade Control Laws and equivalent regulations) and adhere to the Documentation
and Moonshine AI's AUP, which is hereby incorporated by reference. Furthermore,
You will not use the Moonshine AI Materials or Derivative Works, or any output
or results of the Moonshine AI Materials or Derivative Works, to create or
improve any foundational generative AI model (excluding the Models or Derivative
Works). c. Intellectual Property. (i) Trademark License. No trademark licenses
are granted under this Agreement, and in connection with the Moonshine AI
Materials or Derivative Works, You may not use any name or mark owned by or
associated with Moonshine AI or any of its Affiliates, except as required under
Section IV(a) herein. (ii) Ownership of Derivative Works. As between You and
Moonshine AI, You are the owner of Derivative Works You create, subject to
Moonshine AI's ownership of the Moonshine AI Materials and any Derivative Works
made by or for Moonshine AI. (iii) Ownership of Outputs. As between You and
Moonshine AI, You own any outputs generated from the Models or Derivative Works
to the extent permitted by applicable law. (iv) Disputes. If You or Your
Affiliate(s) institute litigation or other proceedings against Moonshine AI
(including a cross-claim or counterclaim in a lawsuit) alleging that the
Moonshine AI Materials, Derivative Works or associated outputs or results, or
any portion of any of the foregoing, constitutes infringement of intellectual
property or other rights owned or licensable by You, then any licenses granted
to You under this Agreement shall terminate as of the date such litigation or
claim is filed or instituted. You will indemnify and hold harmless Moonshine AI
from and against any claim by any third party arising out of or related to Your
use or distribution of the Moonshine AI Materials or Derivative Works in
violation of this Agreement. (v) Feedback. From time to time, You may provide
Moonshine AI with verbal and/or written suggestions, comments or other feedback
related to Moonshine AI's existing or prospective technology, products or
services (collectively, "Feedback"). You are not obligated to provide Moonshine
AI with Feedback, but to the extent that You do, You hereby grant Moonshine AI a
perpetual, irrevocable, royalty-free, fully-paid, sub-licensable, transferable,
non-exclusive, worldwide right and license to exploit the Feedback in any manner
without restriction. Your Feedback is provided "AS IS" and You make no
warranties whatsoever about any Feedback. d. Disclaimer Of Warranty. UNLESS
REQUIRED BY APPLICABLE LAW, THE MOONSHINE AI MATERIALS AND ANY OUTPUT AND
RESULTS THEREFROM ARE PROVIDED ON AN "AS IS" BASIS, WITHOUT WARRANTIES OF ANY
KIND, EITHER EXPRESS OR IMPLIED, INCLUDING, WITHOUT LIMITATION, ANY WARRANTIES
OF TITLE, NON-INFRINGEMENT, MERCHANTABILITY, OR FITNESS FOR A PARTICULAR
PURPOSE. YOU ARE SOLELY RESPONSIBLE FOR DETERMINING THE APPROPRIATENESS OR
LAWFULNESS OF USING OR REDISTRIBUTING THE MOONSHINE AI MATERIALS, DERIVATIVE
WORKS OR ANY OUTPUT OR RESULTS AND ASSUME ANY RISKS ASSOCIATED WITH YOUR USE OF
THE MOONSHINE AI MATERIALS, DERIVATIVE WORKS AND ANY OUTPUT AND RESULTS. e.
Limitation Of Liability. IN NO EVENT WILL MOONSHINE AI OR ITS AFFILIATES BE
LIABLE UNDER ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, TORT, NEGLIGENCE,
PRODUCTS LIABILITY, OR OTHERWISE, ARISING OUT OF THIS AGREEMENT, FOR ANY LOST
PROFITS OR ANY DIRECT, INDIRECT, SPECIAL, CONSEQUENTIAL, INCIDENTAL, EXEMPLARY
OR PUNITIVE DAMAGES, EVEN IF MOONSHINE AI OR ITS AFFILIATES HAVE BEEN ADVISED OF
THE POSSIBILITY OF ANY OF THE FOREGOING. f. Term And Termination. The term of
this Agreement will commence upon Your acceptance of this Agreement or access to
the Moonshine AI Materials and will continue in full force and effect until
terminated in accordance with the terms and conditions herein. Moonshine AI may
terminate this Agreement if You are in breach of any term or condition of this
Agreement. Upon termination of this Agreement, You shall delete and cease use of
any Moonshine AI Materials or Derivative Works. Section IV(d), (e), and (g)
shall survive the termination of this Agreement. g. Governing Law. This
Agreement will be governed by and constructed in accordance with the laws of the
United States and the State of California without regard to choice of law
principles, and the UN Convention on Contracts for International Sale of Goods
does not apply to this Agreement.

V. DEFINITIONS 

"Affiliate(s)" means any entity that directly or indirectly controls, is
controlled by, or is under common control with the subject entity; for purposes
of this definition, "control" means direct or indirect ownership or control of
more than 50% of the voting interests of the subject entity. "Agreement" means
this Moonshine AI Community License Agreement. "AUP" means the Moonshine AI
Acceptable Use Policy available at https://moonshine.ai/use-policy, as may be
updated from time to time. "Derivative Work(s)" means (a) any derivative work of
the Moonshine AI Materials as recognized by U.S. copyright laws and (b) any
modifications to a Model, and any other model created which is based on or
derived from the Model or the Model's output, including"fine tune" and "low-rank
adaptation" models derived from a Model or a Model's output, but do not include
the output of any Model. "Documentation" means any specifications, manuals,
documentation, and other written information provided by Moonshine AI related to
the Software or Models. "Model(s)" means, collectively, Moonshine AI's
proprietary models and algorithms, including machine-learning models, trained
model weights and other elements of the foregoing. "Moonshine AI" or "we" means
Moonshine AI Ltd. and its Affiliates. "Software" means Moonshine AI's
proprietary software made available under this Agreement now or in the future. "
Moonshine AI Materials" means, collectively, Moonshine's proprietary Models,
Software and Documentation (and any portion or combination thereof) made
available under this Agreement. "Trade Control Laws" means any applicable U.S.
and non-U.S. export control and trade sanctions laws and regulations.
```

## Family `davidau/gemma-3`

- Representative repo: https://huggingface.co/DavidAU/gemma-3-1b-it-heretic-extreme-uncensored-abliterated (853 downloads)
- Other repos: DavidAU/Gemma-3-1B-it-GLM-4.7-Flash-Heretic-Uncensored-Thinking
- HF license tags in family: (none), apache-2.0
- Current atlas tier (pre-audit): A, E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `nvidia/real-time-re-use`

- Representative repo: https://huggingface.co/nvidia/Real-time_RE-USE (1,561 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

### Model card: License section (verbatim)

```text
This model is released under the [NVIDIA One-Way Noncommercial License (NSCLv1)](https://github.com/NVlabs/HMAR/blob/main/LICENSE).
```

## Family `bodhan-ai/indic-ocr`

- Representative repo: https://huggingface.co/bodhan-ai/indic-ocr (1,528 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: yes

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

