# License batch 73 (2026-12-01)

> For each model family below, classify into tiers A-E per 03_license_tiers.md (strict policy: debatable cases take the more conservative tier with a treatment_note). For each, output YAML: family, license_name, tier, conditions (list: mau_cap, attribution, naming_restriction, aup, maas_restriction, region_exclusion, output_use_restriction, copyleft_scope, non_commercial), the verbatim clause (<= 2 sentences) driving each condition, effective use-case verdicts (internal_tool, saas, on_device, finetune_redistribute, api_resale: allowed / conditional / prohibited / unclear), treatment_note, and confidence. Mark anything ambiguous E.

## Family `unfilteredai/nsfw-gen-anime-v2`

- Representative repo: https://huggingface.co/UnfilteredAI/NSFW-GEN-ANIME-v2 (3,756 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `aida-upm/star`

- Representative repo: https://huggingface.co/AIDA-UPM/star (3,751 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `opi-pg/qra`

- Representative repo: https://huggingface.co/OPI-PG/Qra-1b (1,910 downloads)
- Other repos: OPI-PG/Qra-7b
- HF license tags in family: apache-2.0, llama2
- Current atlas tier (pre-audit): A, E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `zai-org/glm-edge`

- Representative repo: https://huggingface.co/zai-org/glm-edge-4b-chat (1,936 downloads)
- Other repos: zai-org/glm-edge-1.5b-chat
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: LICENSE
- Gated: no

### `LICENSE` (verbatim)
Source: https://huggingface.co/zai-org/glm-edge-4b-chat/blob/main/LICENSE

```text
The GLM-Edge License

1. 定义

“许可方”是指分发其软件的 GLM-Edge 模型团队。
“软件”是指根据本许可提供的 GLM-Edge 模型参数。

2. 许可授予

根据本许可的条款和条件，许可方特此授予您非排他性、全球性、不可转让、不可再许可、可撤销、免版税的版权许可。
本许可允许您免费使用本仓库中的所有开源模型进行学术研究，对于希望将模型用于商业目的的用户，需在[这里](https://open.bigmodel.cn/mla/form)完成登记。经过登记的用户可以免费使用本模型进行商业活动，但必须遵守本许可的所有条款和条件。
上述版权声明和本许可声明应包含在本软件的所有副本或重要部分中。
如果您分发或提供 THUDM / 智谱AI 关于 GLM-Edge 开源模型的材料（或其任何衍生作品），或使用其中任何材料（包括 GLM-Edge 系列的所有开源模型）的产品或服务，您应:

(A) 随任何此类 THUDM / 智谱AI 材料提供本协议的副本；
(B) 在相关网站、用户界面、博客文章、关于页面或产品文档上突出显示 “Built with GLM-Edge”。
如果您使用 THUDM / 智谱AI的 GLM-Edge 开源模型的材料来创建、训练、微调或以其他方式改进已分发或可用的 AI 模型，您还应在任何此类 AI 模型名称的开头添加 “GLM-Edge”。

3. 限制

您不得出于任何军事或非法目的使用、复制、修改、合并、发布、分发、复制或创建本软件的全部或部分衍生作品。
您不得利用本软件从事任何危害国家安全和国家统一，危害社会公共利益及公序良俗，侵犯他人商业秘密、知识产权、名誉权、肖像权、财产权等权益的行为。
您在使用中应遵循使用地所适用的法律法规政策、道德规范等要求。

4. 免责声明

本软件“按原样”提供，不提供任何明示或暗示的保证，包括但不限于对适销性、特定用途的适用性和非侵权性的保证。
在任何情况下，作者或版权持有人均不对任何索赔、损害或其他责任负责，无论是在合同诉讼、侵权行为还是其他方面，由软件或软件的使用或其他交易引起、由软件引起或与之相关
软件。

5. 责任限制

除适用法律禁止的范围外，在任何情况下且根据任何法律理论，无论是基于侵权行为、疏忽、合同、责任或其他原因，任何许可方均不对您承担任何直接、间接、特殊、偶然、示范性、
或间接损害，或任何其他商业损失，即使许可人已被告知此类损害的可能性。

6. 争议解决

本许可受中华人民共和国法律管辖并按其解释。 因本许可引起的或与本许可有关的任何争议应提交北京市海淀区人民法院。
请注意，许可证可能会更新到更全面的版本。 有关许可和版权的任何问题，请通过 license@zhipuai.cn 或 opensource@zhipuai.cn 与我们联系。

1. Definitions

“Licensor” means the GLM-Edge Model Team that distributes its Software.
“Software” means the GLM-Edge model parameters made available under this license.

2. License

Under the terms and conditions of this license, the Licensor hereby grants you a non-exclusive, worldwide, non-transferable, non-sublicensable, revocable, royalty-free copyright license.
This license allows you to use all open source models in this repository for free for academic research. For users who wish to use the models for commercial purposes, please do so [here](https://open.bigmodel.cn/mla/form)
Complete registration. Registered users are free to use this model for commercial activities, but must comply with all terms and conditions of this license.
The copyright notice and this license notice shall be included in all copies or substantial portions of the Software.
If you distribute or provide THUDM / Zhipu AI materials on the GLM-Edge open source model (or any derivative works thereof), or products or services that use any materials therein (including all open source models of the GLM-Edge series), you should:

(A) Provide a copy of this Agreement with any such THUDM/Zhipu AI Materials;
(B) Prominently display "Built with GLM-Edge" on the relevant website, user interface, blog post, related page or product documentation.
If you use materials from THUDM/ZHIPU's GLM-Edge model to create, train, operate, or otherwise improve assigned or available AI models, you should also add "GLM-Edge" to the beginning of any such AI model name.

3. Restrictions

You are not allowed to use, copy, modify, merge, publish, distribute, copy or create all or part of the derivative works of this software for any military or illegal purposes.
You are not allowed to use this software to engage in any behavior that endangers national security and unity, endangers social public interests and public order, infringes on the rights and interests of others such as trade secrets, intellectual property rights, reputation rights, portrait rights, and property rights.
You should comply with the applicable laws, regulations, policies, ethical standards, and other requirements in the place of use during use.

4. Disclaimer

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE
WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR
COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR
OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.

5. Limitation of Liability

EXCEPT TO THE EXTENT PROHIBITED BY APPLICABLE LAW, IN NO EVENT AND UNDER NO LEGAL THEORY, WHETHER BASED IN TORT,
NEGLIGENCE, CONTRACT, LIABILITY, OR OTHERWISE WILL ANY LICENSOR BE LIABLE TO YOU FOR ANY DIRECT, INDIRECT, SPECIAL,
INCIDENTAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES, OR ANY OTHER COMMERCIAL LOSSES, EVEN IF THE LICENSOR HAS BEEN ADVISED
OF THE POSSIBILITY OF SUCH DAMAGES.

6. Dispute Resolution

This license shall be governed and construed in accordance with the laws of People’s Republic of China. Any dispute
arising from or in connection with this License shall be submitted to Haidian District People's Court in Beijing.

Note that the license is subject to update to a more comprehensive version. For any questions related to the license and
copyright, please contact us at license@zhipuai.cn.

```

### Model card: License section (verbatim)

```text
The usage of this model’s weights is subject to the terms outlined in the [LICENSE](LICENSE).
```

## Family `moonshine-ai/moonshine-tiny-ko`

- Representative repo: https://huggingface.co/moonshine-ai/moonshine-tiny-ko (3,721 downloads)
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

## Family `nvidia/audio-flamingo-next`

- Representative repo: https://huggingface.co/nvidia/audio-flamingo-next-hf (3,713 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

### Model card: License section (verbatim)

```text
The model is released under the [NVIDIA OneWay Noncommercial License](static/NVIDIA-OneWay-Noncommercial-License_22Mar2022-academic.docx). Portions of the dataset generation are also subject to the [Qwen Research License](https://huggingface.co/Qwen/Qwen2.5-3B/blob/main/LICENSE) and OpenAI's [Terms of Use](https://openai.com/policies/terms-of-use).
```

## Family `deepseek-ai/deepseek-vl2-small`

- Representative repo: https://huggingface.co/deepseek-ai/deepseek-vl2-small (3,703 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: https://github.com/deepseek-ai/DeepSeek-LLM/blob/HEAD/LICENSE-MODEL
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `naver-hyperclovax/hyperclovax-seed-text`

- Representative repo: https://huggingface.co/naver-hyperclovax/HyperCLOVAX-SEED-Text-Instruct-0.5B (3,700 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: LICENSE
- Gated: no

### `LICENSE` (verbatim)
Source: https://huggingface.co/naver-hyperclovax/HyperCLOVAX-SEED-Text-Instruct-0.5B/blob/main/LICENSE

```text
HyperCLOVA X SEED Model License Agreement

Model Release Date: April 24, 2025
 
This HyperCLOVA X SEED Model License Agreement (the “Agreement”) is a legal agreement between you and NAVER Corporation and NAVER Cloud Corporation (“NAVER”) and governs your use of the Models that NAVER provides to You under this Agreement. 

NAVER Corp., as the holder of the intellectual property of the Model, and its affiliate, NAVER Cloud Corp., as the exclusive business operator of HyperCLOVA X, enter into this Agreement with you. NAVER and you are each a “party” and collectively the “parties.”

By using, reproducing, modifying, distributing, performing or displaying any portion or element of the Model or Derivative Model, or otherwise accepting the terms of this Agreement, you agree to be bound by this Agreement. You represent to us that you are lawfully able to enter into contracts, and if you are entering into this Agreement for an entity, that you have legal authority to bind that entity. 

1.	Definitions. 

1.1.	"Affiliate” means any entity directly or indirectly controlling, controlled by or under common control with either party, where “control” means the possession, directly or indirectly, of the power to independently direct or cause the direction of the management and policies of an entity, whether through ownership of more than fifty percent (50%) of the stock or other equity interests entitled to vote for representation on its board of directors, or body performing similar functions, by contract or otherwise.

1.2.	“Derivative Model” means all (i) modifications to the Model, (ii) works based on the Model, or (iii) any other machine learning model which is created by transfer of patterns of the weights, parameters, operations, or Output of the Model, to that model in order to cause that model to perform similarly to the Model, including distillation methods that use intermediate data representations or methods based on the generation of synthetic data Outputs by the Model for training that Model. For clarity, Outputs are not deemed Derivative Model. 

1.3.	“Licensee” or “you” means you, or your employer or any other person or entity (if you are entering into this Agreement on such person or entity’s behalf), of the age required under applicable laws, rules or regulations to provide legal consent and that has legal authority to bind your employer or such other person or entity if you are entering in this Agreement on their behalf.

1.4.	“Model” means the foundational large language models and software and algorithms, including machine-learning model code and trained model weights distributed by NAVER. 

1.5.	“Output” means the information content output of the Model or a Derivative Model that results from operating or otherwise using the Model or Derivative Models. 

2.	Conditions for Use, License Grant and Restrictions

2.1.	Conditions for Use. The Model and any Derivative Model are subject to the terms of this Agreement and govern your use. If You institute copyright or patent litigation against any entity (including a crossclaim or counterclaim in a lawsuit) alleging that the Model or a Derivative Model constitutes direct or contributory copyright or patent infringement, then any license granted to you under this Agreement for that Model or Derivative Model will terminate as of the date such litigation is filed. NAVER may update this Agreement to comply with legal and regulatory requirements any time and You agree to either comply with any updated license or cease your copying, use, and distribution of the Model and any Derivative Model.

2.2.	License Grant. Subject to the terms and conditions of this Agreement, NAVER hereby grants to you a non-exclusive, worldwide, non-transferable, revocable and royalty-free limited license under NAVER’s intellectual property or other rights owned by NAVER embodied in the Model to access, download, install, copy, use, reproduce, distribute, create derivative works of, and make modifications to the Model. 

2.3.	Prohibited Use Policy. NAVER is committed to safety, trust and transparency in AI development. NAVER encourages You to (i) ensure that the product or service you develop, use, offer as a service or distributes meets the legal and ethical requirements of the relevant industry or use case, (ii) take reasonable measures to address unintended bias and to mitigate harm to others, including underrepresented or vulnerable groups, and (iii) inform users of the nature and limitations of the product or service. NAVER expressly prohibits the use of its products or services for any purpose in violation of applicable law and regulation, including but not limited to (a) illegal surveillance, (b) illegal collection or processing of biometric information without the consent of the subject where required under applicable law, or (c) illegal harassment, abuse, threatening or bullying of individuals or groups of individuals or intentionally misleading or deceiving others. 

3.	Redistribution. 

3.1.	You may reproduce, distribute or make available the Model or Derivative Models thereof, or a product or service (including another AI model) that contains any of them, if you meet all of the following conditions: you must (i) include the Prohibited Use Policy referenced in Section 2.3. as an enforceable provision in any agreement (e.g., license agreement, terms of use, etc.) governing the use and/or distribution of the Model or Derivative Model and you must provide notice to subsequence users you distribute to the Model or Derivative Models are subject to the use restrictions in Section 2.3., (ii) provide all third party recipients of the Model or Derivative Models a copy of this Agreement, (iii) cause any modified files to carry prominent notices stating that you modified the files; (iv) include the following attribution notice within a “Notice” text file distributed as part of such copies: “HyperCLOVA X SEED Model is licensed under the HyperCLOVA X SEED Model License Agreement, Copyright © NAVER Corp. All Rights Reserved.”, and (v) prominently display “Powered by HyperCLOVA X” on a related website, user interface, blogpost, about page, or product documentation. If you use the Model or any Outputs of the Model to create, train, fine tune, or otherwise improve an AI model, which is distributed or made available, you shall also include “HyperCLOVA X” at the beginning of any such AI model name.
3.2.	You may add your own copyright statement to your modifications and, except as set forth in this Section, may provide additional or different license terms and conditions for use, reproduction, or distribution of your modifications, or for any such Derivative Models as a whole, provided your use, reproduction, and distribution of the Model or Derivative Models otherwise comply with the terms and conditions stated in this Agreement. Any additional or different terms and conditions you impose must not conflict with the terms of this Agreement. 

4.	Additional Commercial Terms. If (i) as of the Model Release Date, the monthly active users of the products or services made available by or for Licensee, or Licensee’s Affiliates, is greater than 10 million monthly active users in the preceding calendar month, or (ii) the Licensee or its Affiliate distributes or makes available any product or service, which is substantially similar to or directly competes with any product and service provided by NAVER, then the Licensee must request a license from NAVER. Such license may be granted by NAVER at its sole discretion, and the Licensee is not authorized to exercise any rights under this Agreement unless and until NAVER expressly grants you such rights.

5.	Generated Output. NAVER claims no rights in Outputs you generate using the Model. You and your use are solely responsible for Outputs and their subsequent uses. 

6.	DISCLAIMER OF WARRANTY. UNLESS REQUIRED BY APPLICABLE LAW, THE MODEL AND ANY OUTPUT AND RESULTS THEREFROM ARE PROVIDED ON AN “AS IS” BASIS, WITHOUT WARRANTIES OR ANY KIND, AND NAVER DISCLAIMS ALL WARRANTIES OF ANY KIND, BOTH EXPRESS AND IMPLIED, INCLUDING WITHOUT LIMITATION, ANY WARRANTIES OF TITLE, NON-INFRINGEMENT, MERCHANTABILITY, OR FITNESS FOR A PARTICULAR PURPOSE. YOU ARE SOLELY RESPONSIBLE FOR DETERMINING THE APPROPRIATENESS OF USING OR REDISTRIBUTING THE MODEL, DERIVATIVE MODELS, OUTPUTS AND ASSUME ANY RISKS ASSOCIATED WITH YOUR USE OF THE MODEL AND ANY OUTPUTS AND RESULTS AND YOUR EXERCISE OF PERMISSION UNDER THIS AGREEMENT. 

7.	LIMITATION OF LIABILITY. IN NO EVENT AND UNDER NO LEGAL THEORY, WHETHER IN TORT (INCLUDING NEGLIGENCE), CONTRACT, OR OTHERWISE, UNLESS REQUIRED BY APPLICABLE LAW (SUCH AS IN CASES OF DELIBERATE AND GROSSLY NEGLIGENT ACTS), WILL NAVER BE LIABLE TO YOU FOR DAMAGES, INCLUDING ANY DIRECT, INDIRECT, SPECIAL, CONSEQUENTIAL, INCIDENTAL, EXEMPLARY, OR PUNITIVE DAMAGES, OR LOST PROFITS OF ANY KIND, ARISING FROM OR RELATED TO THIS AGREEMENT, OR RESULTING FROMTHE USE OR INABILITY TO USE THE MODEL, DERIVATIVE MODELS OR, OUTPUTS (INCLUDING, BUT NOT LIMITED TO, DAMAGES FOR LOSS OF GOODWILL, WORK STOPPAGES, COMPUTER FAILURE OR MALFUNCTION, OR ANY AND ALL OTHER COMMERCIAL DAMAGES OR LOSSES), EVEN IF NAVER HAS BEEN ADVISED OF THE POSSIBILITY OF SUCH DAMAGES. 

8.	Indemnity. You will indemnify and hold harmless NAVER from and against any claim by any third party arising out of or related to your use or distribution of the Model, Derivative Model or Outputs. 

9.	Intellectual Property.

9.1.	This Agreement does not grant permission to use the trade names, trademarks, service marks, or product names of NAVER, except as required for reasonable and customary use in describing the origin of the Model and reproducing the content of the “Notice” text file. 

9.2.	NAVER Corp. owns the Model and any Derivative Model created by NAVER Corp. Except as expressively granted in this Agreement, NAVER Corp. reserves all rights, interests and remedies in connection with the Model and Derivative Model created by NAVER Corp. and no other license or right is granted to you by implication, estoppel or otherwise. Subject to NAVER Corp.’s ownership of the Model and any Derivative Model made by or for NAVER Corp., with respect to any derivative works and modifications of the Model that are made by you, as between you and NAVER Corp., you are and will be the owner of such derivative works and modifications.

10.	Term and Termination. The term of this Agreement will commence upon your acceptance of this Agreement or access to the Model and will continue in full force and effect until terminated in accordance with the terms and conditions of this Agreement. NAVER may terminate this Agreement if you breach any of the terms or conditions of this Agreement. Upon termination of this Agreement, you shall delete and cease use of the Model and Derivative Model. Section 5, 6, 7 and 10 shall survive the termination of this Agreement. 

11.	Governing Law and Jurisdiction. 

11.1.	This Agreement will be governed by and construed in accordance with the laws of the Republic of Korea, without regard to its conflicts of laws principles. 

11.2.	Any disputes, controversies, or claims arising out of or relating to this Agreement, including its existence, validity, interpretation, performance, breach, or termination, shall be referred to and finally resolved by arbitration administered by the Korean Commercial Arbitration Board (KCAB) in accordance with the International Arbitration Rules of the Korean Commercial Arbitration Board in force at the time of the commencement of the arbitration. The seat of arbitration shall be Seoul, Republic of Korea. The tribunal shall consist of one arbitrator. The language of the arbitration shall be English. Either party may seek interim or provisional relief from a court of competent jurisdiction, and doing so shall not be considered a waiver of any provision in this section. The arbitral tribunal also has the authority to issue orders for interim or provisional relief.

12.	Modifications. NAVER reserves the right to modify or amend this Agreement at any time, in its sole discretion. Any modifications will be effective upon posting the updated Agreement on our website or through other means of communication. You are responsible for reviewing the Agreement periodically for changes. 

13.	No Waiver. NAVER will not be treated as having waived any rights by not exercising (or delaying the exercise of) any rights under this Agreement.
```

## Family `nousresearch/deephermes-3-llama-3`

- Representative repo: https://huggingface.co/NousResearch/DeepHermes-3-Llama-3-8B-Preview (2,904 downloads)
- Other repos: NousResearch/DeepHermes-3-Llama-3-3B-Preview
- HF license tags in family: llama3
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `bigscience/bloom-1b7`

- Representative repo: https://huggingface.co/bigscience/bloom-1b7 (3,606 downloads)
- Other repos: none
- HF license tags in family: bigscience-bloom-rail-1.0
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

