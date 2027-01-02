# License batch 67 (2027-01-02)

> For each model family below, classify into tiers A-E per 03_license_tiers.md (strict policy: debatable cases take the more conservative tier with a treatment_note). For each, output YAML: family, license_name, tier, conditions (list: mau_cap, attribution, naming_restriction, aup, maas_restriction, region_exclusion, output_use_restriction, copyleft_scope, non_commercial), the verbatim clause (<= 2 sentences) driving each condition, effective use-case verdicts (internal_tool, saas, on_device, finetune_redistribute, api_resale: allowed / conditional / prohibited / unclear), treatment_note, and confidence. Mark anything ambiguous E.

## Family `lorenzodemattei/geppetto`

- Representative repo: https://huggingface.co/LorenzoDeMattei/GePpeTto (893 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `tiantiaf/wavlm-large-voice-quality`

- Representative repo: https://huggingface.co/tiantiaf/wavlm-large-voice-quality (891 downloads)
- Other repos: none
- HF license tags in family: openrail
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `jaume/gemma`

- Representative repo: https://huggingface.co/Jaume/gemma-2b-embeddings (888 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `ghost613/whisper-large-v3-turbo-korean`

- Representative repo: https://huggingface.co/ghost613/whisper-large-v3-turbo-korean (885 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `supertone/supertonic`

- Representative repo: https://huggingface.co/Supertone/supertonic (879 downloads)
- Other repos: none
- HF license tags in family: openrail
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

### `LICENSE` (verbatim)
Source: https://huggingface.co/Supertone/supertonic/blob/main/LICENSE

```text
BigScience Open RAIL-M License
dated August 18, 2022

Section I: PREAMBLE

This Open RAIL-M License was created by BigScience, a collaborative open innovation project aimed at
the responsible development and use of large multilingual datasets and Large Language Models
(“LLMs”). While a similar license was originally designed for the BLOOM model, we decided to adapt it
and create this license in order to propose a general open and responsible license applicable to other
machine learning based AI models (e.g. multimodal generative models).
In short, this license strives for both the open and responsible downstream use of the accompanying
model. When it comes to the open character, we took inspiration from open source permissive licenses
regarding the grant of IP rights. Referring to the downstream responsible use, we added use-based
restrictions not permitting the use of the Model in very specific scenarios, in order for the licensor to be
able to enforce the license in case potential misuses of the Model may occur. Even though downstream
derivative versions of the model could be released under different licensing terms, the latter will always
have to include - at minimum - the same use-based restrictions as the ones in the original license (this
license).
The development and use of artificial intelligence (“AI”), does not come without concerns. The world has
witnessed how AI techniques may, in some instances, become risky for the public in general. These risks
come in many forms, from racial discrimination to the misuse of sensitive information.
BigScience believes in the intersection between open and responsible AI development; thus, this License
aims to strike a balance between both in order to enable responsible open-science in the field of AI.
This License governs the use of the model (and its derivatives) and is informed by the model card
associated with the model.

NOW THEREFORE, You and Licensor agree as follows:

1. Definitions
(a) "License" means the terms and conditions for use, reproduction, and Distribution as defined in
this document.
(b) “Data” means a collection of information and/or content extracted from the dataset used with the
Model, including to train, pretrain, or otherwise evaluate the Model. The Data is not licensed under
this License.
(c)“Output” means the results of operating a Model as embodied in informational content resulting
therefrom.
(d)“Model” means any accompanying machine-learning based assemblies (including checkpoints),
consisting of learnt weights, parameters (including optimizer states), corresponding to the model
architecture as embodied in the Complementary Material, that have been trained or tuned, in whole or
in part on the Data, using the Complementary Material.
(e) “Derivatives of the Model” means all modifications to the Model, works based on the Model, or any
other model which is created or initialized by transfer of patterns of the weights, parameters,
activations or output of the Model, to the other model, in order to cause the other model to perform
similarly to the Model, including - but not limited to - distillation methods entailing the use of
intermediate data representations or methods based on the generation of synthetic data by the Model
for training the other model.
(f)“Complementary Material” means the accompanying source code and scripts used to define,
run, load, benchmark or evaluate the Model, and used to prepare data for training or evaluation, if
any. This includes any accompanying documentation, tutorials, examples, etc, if any.
(g) “Distribution” means any transmission, reproduction, publication or other sharing of the Model or
Derivatives of the Model to a third party, including providing the Model as a hosted service made
available by electronic or other remote means - e.g. API-based or web access.
(h) “Licensor” means the copyright owner or entity authorized by the copyright owner that is
granting the License, including the persons or entities that may have rights in the Model and/or
distributing the Model.
(i) "You" (or "Your") means an individual or Legal Entity exercising permissions granted by this
License and/or making use of the Model for whichever purpose and in any field of use, including
usage of the Model in an end-use application - e.g. chatbot, translator, image generator.
(j) “Third Parties” means individuals or legal entities that are not under common control with
Licensor or You.
(k) "Contribution" means any work of authorship, including the original version of the Model and
any modifications or additions to that Model or Derivatives of the Model thereof, that is
intentionally submitted to Licensor for inclusion in the Model by the copyright owner or by an
individual or Legal Entity authorized to submit on behalf of the copyright owner. For the
purposes of this definition,
“submitted” means any form of electronic, verbal, or written
communication sent to the Licensor or its representatives, including but not limited to
communication on electronic mailing lists, source code control systems, and issue tracking
systems that are managed by, or on behalf of, the Licensor for the purpose of discussing and
improving the Model, but excluding communication that is conspicuously marked or otherwise
designated in writing by the copyright owner as "Not a Contribution."
(l) "Contributor" means Licensor and any individual or Legal Entity on behalf of whom a
Contribution has been received by Licensor and subsequently incorporated within the Model.


Section II: INTELLECTUAL PROPERTY RIGHTS

Both copyright and patent grants apply to the Model, Derivatives of the Model and Complementary
Material. The Model and Derivatives of the Model are subject to additional terms as described in Section III.

2. Grant of Copyright License. Subject to the terms and conditions of this License, each Contributor
hereby grants to You a perpetual, worldwide, non-exclusive, no-charge, royalty-free, irrevocable copyright license to reproduce, prepare, publicly display, publicly perform, sublicense, and distribute the
Complementary Material, the Model, and Derivatives of the Model.

3. Grant of Patent License. Subject to the terms and conditions of this License and where and as
applicable, each Contributor hereby grants to You a perpetual, worldwide, non-exclusive, no-charge,
royalty-free, irrevocable (except as stated in this paragraph) patent license to make, have made, use, offer
to sell, sell, import, and otherwise transfer the Model and the Complementary Material, where such
license applies only to those patent claims licensable by such Contributor that are necessarily infringed by
their Contribution(s) alone or by combination of their Contribution(s) with the Model to which such
Contribution(s) was submitted. If You institute patent litigation against any entity (including a cross-claim
or counterclaim in a lawsuit) alleging that the Model and/or Complementary Material or a Contribution
incorporated within the Model and/or Complementary Material constitutes direct or contributory patent
infringement, then any patent licenses granted to You under this License for the Model and/or Work shall
terminate as of the date such litigation is asserted or filed.
Section III: CONDITIONS OF USAGE, DISTRIBUTION AND REDISTRIBUTION

4. Distribution and Redistribution. You may host for Third Party remote access purposes (e.g.
software-as-a-service), reproduce and distribute copies of the Model or Derivatives of the Model thereof
in any medium, with or without modifications, provided that You meet the following conditions:

a. Use-based restrictions as referenced in paragraph 5 MUST be included as an enforceable provision
by You in any type of legal agreement (e.g. a license) governing the use and/or distribution of the
Model or Derivatives of the Model, and You shall give notice to subsequent users You Distribute to,
that the Model or Derivatives of the Model are subject to paragraph 5. This provision does not apply
to the use of Complementary Material.

b. You must give any Third Party recipients of the Model or Derivatives of the Model a copy of this
License;

c. You must cause any modified files to carry prominent notices stating that You changed the files;

d. You must retain all copyright, patent, trademark, and attribution notices excluding those notices
that do not pertain to any part of the Model, Derivatives of the Model.
You may add Your own copyright statement to Your modifications and may provide additional or
different license terms and conditions - respecting paragraph 4.a.
- for use, reproduction, or Distribution
of Your modifications, or for any such Derivatives of the Model as a whole, provided Your use,
reproduction, and Distribution of the Model otherwise complies with the conditions stated in this License.

5. Use-based restrictions. The restrictions set forth in Attachment A are considered Use-based restrictions.
Therefore You cannot use the Model and the Derivatives of the Model for the specified restricted uses. You
may use the Model subject to this License, including only for lawful purposes and in accordance with the
License. Use may include creating any content with, finetuning, updating, running, training, evaluating and/or
reparametrizing the Model. You shall require all of Your users who use the Model or a Derivative of the Model
to comply with the terms of this paragraph (paragraph 5).

6. The Output You Generate. Except as set forth herein, Licensor claims no rights in the Output You
generate using the Model. You are accountable for the Output you generate and its subsequent uses. No
use of the output can contravene any provision as stated in the License.

Section IV: OTHER PROVISIONS

7. Updates and Runtime Restrictions. To the maximum extent permitted by law, Licensor reserves the
right to restrict (remotely or otherwise) usage of the Model in violation of this License, update the Model
through electronic means, or modify the Output of the Model based on updates. You shall undertake
reasonable efforts to use the latest version of the Model.

8. Trademarks and related. Nothing in this License permits You to make use of Licensors’ trademarks,
trade names, logos or to otherwise suggest endorsement or misrepresent the relationship between the
parties; and any rights not expressly granted herein are reserved by the Licensors.

9. Disclaimer of Warranty. Unless required by applicable law or agreed to in writing, Licensor provides
the Model and the Complementary Material (and each Contributor provides its Contributions) on an "AS
IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied,
including, without limitation, any warranties or conditions of TITLE, NON-INFRINGEMENT,
MERCHANTABILITY , or FITNESS FOR A PARTICULAR PURPOSE. You are solely responsible for
determining the appropriateness of using or redistributing the Model, Derivatives of the Model, and the
Complementary Material and assume any risks associated with Your exercise of permissions under this
License.

10. Limitation of Liability. In no event and under no legal theory, whether in tort (including negligence),
contract, or otherwise, unless required by applicable law (such as deliberate and grossly negligent acts) or
agreed to in writing, shall any Contributor be liable to You for damages, including any direct, indirect,
special, incidental, or consequential damages of any character arising as a result of this License or out of
the use or inability to use the Model and the Complementary Material (including but not limited to
damages for loss of goodwill, work stoppage, computer failure or malfunction, or any and all other
commercial damages or losses), even if such Contributor has been advised of the possibility of such
damages.

11. Accepting Warranty or Additional Liability. While redistributing the Model, Derivatives of the
Model and the Complementary Material thereof, You may choose to offer, and charge a fee for, acceptance
of support, warranty, indemnity, or other liability obligations and/or rights consistent with this License.
However, in accepting such obligations, You may act only on Your own behalf and on Your sole
responsibility, not on behalf of any other Contributor, and only if You agree to indemnify, defend, and
hold each Contributor harmless for any liability incurred by, or claims asserted against, such Contributor
by reason of your accepting any such warranty or additional liability.

12. If any provision of this License is held to be invalid, illegal or unenforceable, the remaining
provisions shall be unaffected thereby and remain valid as if such provision had not been set forth herein.

END OF TERMS AND CONDITIONS

Attachment A

Use Restrictions

You agree not to use the Model or Derivatives of the Model:
(a) In any way that violates any applicable national, federal, state, local or international law
or regulation;
(b) For the purpose of exploiting, harming or attempting to exploit or harm minors in any
way;
(c) To generate or disseminate verifiably false information and/or content with the purpose of
harming others;
(d) To generate or disseminate personal identifiable information that can be used to harm an
individual;
(e) To generate or disseminate information and/or content (e.g. images, code, posts, articles),
and place the information and/or content in any context (e.g. bot generating tweets)
without expressly and intelligibly disclaiming that the information and/or content is
machine generated;
(f) To defame, disparage or otherwise harass others;
(g) To impersonate or attempt to impersonate (e.g. deepfakes) others without their consent;
(h) For fully automated decision making that adversely impacts an individual’s legal rights or
otherwise creates or modifies a binding, enforceable obligation;
(i) For any use intended to or which has the effect of discriminating against or harming
individuals or groups based on online or offline social behavior or known or predicted
personal or personality characteristics;
(j) To exploit any of the vulnerabilities of a specific group of persons based on their age,
social, physical or mental characteristics, in order to materially distort the behavior of a
person pertaining to that group in a manner that causes or is likely to cause that person or
another person physical or psychological harm;
(k) For any use intended to or which has the effect of discriminating against individuals or
groups based on legally protected characteristics or categories;
(l) To provide medical advice and medical results interpretation;
(m) To generate or disseminate information for the purpose to be used for administration of
justice, law enforcement, immigration or asylum processes, such as predicting an
individual will commit fraud/crime commitment (e.g. by text profiling, drawing causal
relationships between assertions made in documents, indiscriminate and
arbitrarily-targeted use).

```

### Model card: License section (verbatim)

```text
This project’s sample code is released under the MIT License. - see the [LICENSE](https://github.com/supertone-inc/supertonic?tab=MIT-1-ov-file) for details.

The accompanying model is released under the OpenRAIL-M License. - see the [LICENSE](https://huggingface.co/Supertone/supertonic/blob/main/LICENSE) file for details.

This model was trained using PyTorch, which is licensed under the BSD 3-Clause License but is not redistributed with this project. - see the [LICENSE](https://docs.pytorch.org/FBGEMM/general/License.html) for details.

Copyright (c) 2025 Supertone Inc.
```

## Family `upskyy/kf-deberta-multitask`

- Representative repo: https://huggingface.co/upskyy/kf-deberta-multitask (866 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `akhooli/gpt2-small-arabic`

- Representative repo: https://huggingface.co/akhooli/gpt2-small-arabic (826 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `efwkjn/whisper-ja`

- Representative repo: https://huggingface.co/efwkjn/whisper-ja-1.5B (823 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `gronlp/gpt2-small-dutch-embeddings`

- Representative repo: https://huggingface.co/GroNLP/gpt2-small-dutch-embeddings (817 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `moonshine-ai/moonshine-tiny-ja`

- Representative repo: https://huggingface.co/moonshine-ai/moonshine-tiny-ja (810 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

### `LICENSE.txt` (verbatim)
Source: https://huggingface.co/moonshine-ai/moonshine-tiny-ja/blob/main/LICENSE.txt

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

