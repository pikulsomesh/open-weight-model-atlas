# License batch 61 (2026-12-07)

> For each model family below, classify into tiers A-E per 03_license_tiers.md (strict policy: debatable cases take the more conservative tier with a treatment_note). For each, output YAML: family, license_name, tier, conditions (list: mau_cap, attribution, naming_restriction, aup, maas_restriction, region_exclusion, output_use_restriction, copyleft_scope, non_commercial), the verbatim clause (<= 2 sentences) driving each condition, effective use-case verdicts (internal_tool, saas, on_device, finetune_redistribute, api_resale: allowed / conditional / prohibited / unclear), treatment_note, and confidence. Mark anything ambiguous E.

## Family `jondurbin/bagel`

- Representative repo: https://huggingface.co/jondurbin/bagel-8b-v1.0 (9,244 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: https://huggingface.co/meta-llama/Meta-Llama-3-8B/blob/main/LICENSE
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `nvidia/mit-b3`

- Representative repo: https://huggingface.co/nvidia/mit-b3 (9,169 downloads)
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

## Family `retro-diffusion/rd-flow-64`

- Representative repo: https://huggingface.co/Retro-Diffusion/rd-flow-64 (9,134 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: LICENSE.md
- Gated: no

### `LICENSE.md` (verbatim)
Source: https://huggingface.co/Retro-Diffusion/rd-flow-64/blob/main/LICENSE.md

```text
# RD Flow 64 Model License

Version 1.0, November 25, 2026
Copyright (c) 2026 Astropulse, LLC (Retro Diffusion)

This license covers the RD Flow 64 model. In short: the model is free for non-commercial use, and the images you make
with it are yours, to use however you like, commercially included. The model itself, access to it, and anything made
from it may not be sold or used commercially, and the images may not be used to train other models. For commercial
use, generate with [Retro Diffusion](https://retrodiffusion.ai).

By downloading, using, copying, modifying or distributing the Model, you agree to this license.

## 1. Definitions

- **"Model"** means the RD Flow 64 model weights, configuration and any other files Astropulse publishes with them
  (including on Hugging Face at Retro-Diffusion/rd-flow-64), except the prompt reader described in section 8.
- **"Derivative"** means any model or set of weights created from, based on or including any part of the Model:
  fine-tunes, merges, adapters and LoRAs trained on or for it, quantized or converted copies, and models distilled
  from it.
- **"Outputs"** means the images you generate with the Model or a Derivative.
- **"Commercial Use"** means any use intended for, or directed toward, commercial advantage or monetary compensation,
  directly or indirectly, including the uses listed in section 3.
- **"You"** means the person or organization exercising rights under this license.

## 2. What you may do

Astropulse grants you a worldwide, royalty-free, non-exclusive, non-transferable, non-sublicensable license to use,
copy, modify, create Derivatives of, and distribute the Model and Derivatives, for non-commercial purposes only, under
the terms of this license. Personal projects, hobby use, education and research are non-commercial uses.

## 3. What you may not do with the Model, access to it, or Derivatives

You may not, without a separate written license from Astropulse:

1. Sell, rent, lease, license, sublicense, trade or otherwise transfer the Model or a Derivative for any payment or
   other consideration.
2. Provide access to the Model or a Derivative to others in exchange for payment, a subscription, advertising revenue
   or any other consideration, for example through a website, an app, a bot or an API.
3. Include, embed or bundle the Model or a Derivative in any commercial product or service, or have a commercial
   product or service call the Model or a Derivative, for example a game that ships the Model or generates images with
   it while it runs.
4. Use the Model or a Derivative to provide services to others for payment, for example a paid image-generation or
   commission service, or an advertising or marketing service that produces material for clients.
5. Use the Model or a Derivative in any other Commercial Use.

These limits apply to the Model and Derivatives. They do not limit what you do with your Outputs, except as stated in
section 4.

## 4. No training on Outputs

You may not use Outputs, in whole or in part, to train, fine-tune, distill or otherwise create or improve any machine
learning model, including a Derivative, and you may not allow or help anyone else to do so.

## 5. Your Outputs are yours

As between you and Astropulse, you own the Outputs you generate. Astropulse claims no ownership of, and no rights in,
your Outputs. Subject only to section 4 and applicable law, you may use your Outputs for any purpose, commercial uses
included. For example, you may:

- generate images in advance and include them in a game, app or other product as assets;
- use them on your website, in your publications and in advertising for your own products and services;
- sell them directly, or sell products that include them.

You are responsible for your Outputs and for how you use them. Whether an Output can be protected by copyright depends
on the law where you are, and Astropulse makes no promise about it.

## 6. Redistribution and attribution

If you distribute the Model or a Derivative, you must:

1. include a copy of this license, and distribute the Model or Derivative under this same license only;
2. keep the copyright notice above, and state any changes you made;
3. credit the Model as "RD Flow 64 by Retro Diffusion" with a link to https://retrodiffusion.ai.

## 7. Acceptable use

You may not use the Model, a Derivative or Outputs to break any law, or to create sexual content involving minors,
content that harasses or threatens real people, or content that infringes the rights of others.

## 8. The prompt reader

The prompt reader in the `text_encoder/` folder is part of Qwen3-VL-4B-Instruct by the Qwen team. It is licensed by
its authors under the Apache License 2.0 (see `text_encoder/LICENSE` and `text_encoder/NOTICE`), and this license does
not change its terms.

## 9. Termination

Your rights under this license end automatically if you break any of its terms. When they end, you must stop using
and distributing the Model and all Derivatives. Sections 4, 5, 10 and 11 continue to apply.

## 10. No warranty

THE MODEL IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING WITHOUT LIMITATION ANY
WARRANTY OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE, NON-INFRINGEMENT, OR THAT OUTPUTS WILL BE FREE OF THIRD
PARTY RIGHTS.

## 11. Limitation of liability

TO THE EXTENT PERMITTED BY LAW, IN NO EVENT SHALL ASTROPULSE, LLC BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY,
WHETHER IN CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE MODEL, DERIVATIVES OR OUTPUTS,
OR THEIR USE.

## 12. Commercial licensing

For commercial use, generate with [Retro Diffusion](https://retrodiffusion.ai).

```

### Model card: License section (verbatim)

```text
The RD Flow 64 weights are licensed under the [RD Flow 64 Model License](LICENSE.md). In short:

- **The model is non-commercial.** The model, access to it and anything made from it (fine-tunes, merges, LoRAs,
  distillations) may not be sold, traded or used commercially: no games that ship it or call it, no paid or
  ad-supported sites, apps or APIs offering it, no paid services built on it.
- **Your images are yours.** You own the images you make and can use them for anything, commercially included:
  assets in a game, images on your website or in your ads, or selling them directly.
- **No training on outputs.** Images made with RD Flow 64 may not be used to train or improve any AI model.

The prompt reader in `text_encoder/` is part of Qwen3-VL-4B-Instruct by the Qwen team and stays under the Apache 2.0
license. For commercial use, generate with [Retro Diffusion](https://retrodiffusion.ai). The inference code on GitHub
is MIT licensed.
```

## Family `fancyfeast/big-asp-v2`

- Representative repo: https://huggingface.co/fancyfeast/big-asp-v2 (8,944 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `idea-research/rex-omni`

- Representative repo: https://huggingface.co/IDEA-Research/Rex-Omni (8,941 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

### `LICENSE` (verbatim)
Source: https://huggingface.co/IDEA-Research/Rex-Omni/blob/main/LICENSE

```text
IDEA License 1.0

This License Agreement (as may be amended in accordance with this License Agreement, “License”), between you, or your employer or other entity (if you are entering into this agreement on behalf of your employer or other entity) (“Licensee” or “you”) and the International Digital Economy Academy (“IDEA” or “we”) applies to your use of any computer program, algorithm, source code, object code, or software that is made available by IDEA under this License (“Software”) and any specifications, manuals, documentation, and other written information provided by IDEA related to the Software (“Documentation”). 

By downloading the Software or by using the Software, you agree to the terms of this License. If you do not agree to this License, then you do not have any rights to use the Software or Documentation (collectively, the “Software Products”), and you must immediately cease using the Software Products. If you are agreeing to be bound by the terms of this License on behalf of your employer or other entity, you represent and warrant to IDEA that you have full legal authority to bind your employer or such entity to this License. If you do not have the requisite authority, you may not accept the License or access the Software Products on behalf of your employer or other entity.

1. LICENSE GRANT

a. You are granted a non-exclusive, worldwide, transferable, sublicensable, irrevocable, royalty free and limited license under IDEA’s copyright interests to use, reproduce, distribute, copy, create derivative works of, and make modifications to the Software solely for your non-commercial research purposes. 

b. The grant of rights expressly set forth in this Section 1 (License Grant) are the complete grant of rights to you in the Software Products, and no other licenses are granted, whether by waiver, estoppel, implication, equity or otherwise. IDEA and its licensors reserve all rights not expressly granted by this License.

c. If you intend to use the Software Products for any commercial purposes, you must request a license from IDEA, which IDEA may grant to you in its sole discretion.

2. REDISTRIBUTION AND USE 

a. If you distribute or make the Software Products, or any derivative works thereof, available to a third party, you shall provide a copy of this Agreement to such third party. 

b. You must retain in all copies of the Software Products that you distribute the following attribution notice: "T  is licensed under the IDEA License 1.0, Copyright (c) IDEA. All Rights Reserved."

d. Your use of the Software Products must comply with applicable laws and regulations (including trade compliance laws and regulations).

e. You will not, and will not permit, assist or cause any third party to use, modify, copy, reproduce, create derivative works of, or distribute the Software Products (or any derivative works thereof, works incorporating the Software Products, or any data produced by the Software), in whole or in part, for in any manner that infringes, misappropriates, or otherwise violates any third-party rights.

3. DISCLAIMER OF WARRANTY

UNLESS REQUIRED BY APPLICABLE LAW, THE SOFTWARE PRODUCTS AND ANY OUTPUT AND RESULTS THEREFROM ARE PROVIDED ON AN "AS IS" BASIS, WITHOUT WARRANTIES OF ANY KIND, EITHER EXPRESS OR IMPLIED, INCLUDING, WITHOUT LIMITATION, ANY WARRANTIES OF TITLE, NON-INFRINGEMENT, MERCHANTABILITY, OR FITNESS FOR A PARTICULAR PURPOSE. YOU ARE SOLELY RESPONSIBLE FOR DETERMINING THE APPROPRIATENESS OF USING OR REDISTRIBUTING THE SOFTWARE PRODUCTS AND ASSUME ANY RISKS ASSOCIATED WITH YOUR USE OF THE SOFTWARE PRODUCTS AND ANY OUTPUT AND RESULTS.

4. LIMITATION OF LIABILITY

IN NO EVENT WILL IDEA OR ITS AFFILIATES BE LIABLE UNDER ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, TORT, NEGLIGENCE, PRODUCTS LIABILITY, OR OTHERWISE, ARISING OUT OF THIS AGREEMENT, FOR ANY LOST PROFITS OR ANY INDIRECT, SPECIAL, CONSEQUENTIAL, INCIDENTAL, EXEMPLARY OR PUNITIVE DAMAGES, EVEN IF IDEA OR ITS AFFILIATES HAVE BEEN ADVISED OF THE POSSIBILITY OF ANY OF THE FOREGOING.

5. INDEMNIFICATION

You will indemnify, defend and hold harmless IDEA and our subsidiaries and affiliates, and each of our respective shareholders, directors, officers, employees, agents, successors, and assigns (collectively, the “IDEA Parties”) from and against any losses, liabilities, damages, fines, penalties, and expenses (including reasonable attorneys’ fees) incurred by any IDEA Party in connection with any claim, demand, allegation, lawsuit, proceeding, or investigation (collectively, “Claims”) arising out of or related to: (a) your access to or use of the Software Products (as well as any results or data generated from such access or use); (b) your violation of this License; or (c) your violation, misappropriation or infringement of any rights of another (including intellectual property or other proprietary rights and privacy rights). You will promptly notify the IDEA Parties of any such Claims, and cooperate with IDEA Parties in defending such Claims. You will also grant the IDEA Parties sole control of the defense or settlement, at IDEA’s sole option, of any Claims. This indemnity is in addition to, and not in lieu of, any other indemnities or remedies set forth in a written agreement between you and IDEA or the other IDEA Parties.

6. TERMINATION; SURVIVAL

a. This License will automatically terminate upon any breach by you of the terms of this License.

b. If you institute litigation or other proceedings against IDEA or any entity (including a cross-claim or counterclaim in a lawsuit) alleging that the Software Products, or any portion of any of the foregoing, constitutes infringement of intellectual property or other rights owned or licensable by you, then any licenses granted to you under this Agreement shall terminate as of the date such litigation or claim is filed or instituted.

c. The following sections survive termination of this License: 2 (Redistribution and use), 3 (Disclaimers of Warranty), 4 (Limitation of Liability), 5 (Indemnification), 6 (Termination; Survival), 7 (Trademarks) and 8 (Applicable Law; Dispute Resolution). 

7. TRADEMARKS

Licensee has not been granted any trademark license as part of this License and may not use any name or mark associated with IDEA without the prior written permission of IDEA, except to the extent necessary to make the reference required by the attribution notice of this Agreement.

8. APPLICABLE LAW; DISPUTE RESOLUTION

This License will be governed and construed under the laws of the People’s Republic of China without regard to conflicts of law provisions. The parties expressly agree that the United Nations Convention on Contracts for the International Sale of Goods will not apply. Any suit or proceeding arising out of or relating to this License will be brought in the courts, as applicable, in Shenzhen, Guangdong, and each party irrevocably submits to the jurisdiction and venue of such courts.
```

## Family `ozzygt/realvisxl-v4.0-inpainting`

- Representative repo: https://huggingface.co/OzzyGT/RealVisXL_V4.0_inpainting (8,900 downloads)
- Other repos: none
- HF license tags in family: openrail++
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `zai-org/codegeex4-all`

- Representative repo: https://huggingface.co/zai-org/codegeex4-all-9b (8,863 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: https://huggingface.co/THUDM/codegeex4-all-9b/blob/main/LICENSE
- Gated: no

### `LICENSE` (verbatim)
Source: https://huggingface.co/zai-org/codegeex4-all-9b/blob/main/LICENSE

```text
The CodeGeeX4 License

1. 定义

“许可方”是指分发其软件的 CodeGeeX 团队。
“软件”是指根据本许可提供的 CodeGeeX4 模型参数。

2. 许可授予

根据本许可的条款和条件，许可方特此授予您非排他性、全球性、不可转让、不可再许可、可撤销、免版税的版权许可。
本许可允许您免费使用本仓库中的所有开源模型进行学术研究，对于希望将模型用于商业目的的用户，需在[这里](https://open.bigmodel.cn/mla/form)完成登记。经过登记的用户可以免费使用本模型进行商业活动，但必须遵守本许可的所有条款和条件。
上述版权声明和本许可声明应包含在本软件的所有副本或重要部分中。
如果您分发或提供 THUDM / 智谱AI 关于 CodeGeeX4 开源模型的材料（或其任何衍生作品），或使用其中任何材料（包括 CodeGeeX4 系列的所有开源模型）的产品或服务，您应:

(A) 随任何此类 THUDM / 智谱AI 材料提供本协议的副本；
(B) 在相关网站、用户界面、博客文章、关于页面或产品文档上突出显示 “Built with CodeGeeX4”。
如果您使用 THUDM / 智谱AI的 CodeGeeX4 开源模型的材料来创建、训练、微调或以其他方式改进已分发或可用的 AI 模型，您还应在任何此类 AI 模型名称的开头添加 “CodeGeeX4”。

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
请注意，许可证可能会更新到更全面的版本。 有关许可和版权的任何问题，请通过 license@zhipuai.cn 与我们联系。
1. Definitions
“Licensor” means the CodeGeeX Team that distributes its Software.
“Software” means the CodeGeeX4 model parameters made available under this license.
2. License
Under the terms and conditions of this license, the Licensor hereby grants you a non-exclusive, worldwide, non-transferable, non-sublicensable, revocable, royalty-free copyright license.
This license allows you to use all open source models in this repository for free for academic research. For users who wish to use the models for commercial purposes, please do so [here](https://open.bigmodel.cn/mla/form)
Complete registration. Registered users are free to use this model for commercial activities, but must comply with all terms and conditions of this license.
The copyright notice and this license notice shall be included in all copies or substantial portions of the Software.
If you distribute or provide THUDM / Zhipu AI materials on the CodeGeeX4 open source model (or any derivative works thereof), or products or services that use any materials therein (including all open source models of the CodeGeeX4 series), you should:
(A) Provide a copy of this Agreement with any such THUDM/Zhipu AI Materials;
(B) Prominently display "Built with CodeGeeX4" on the relevant website, user interface, blog post, related page or product documentation.
If you use materials from THUDM/Zhipu AI's CodeGeeX4 model to create, train, operate, or otherwise improve assigned or available AI models, you should also add "CodeGeeX4" to the beginning of any such AI model name.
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
The model weights are licensed under the following [License](./LICENSE).
```

## Family `mlabonne/meta-llama-3.1`

- Representative repo: https://huggingface.co/mlabonne/Meta-Llama-3.1-8B-Instruct-abliterated (8,833 downloads)
- Other repos: none
- HF license tags in family: llama3.1
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `ebanlee/kobart-summary-v3`

- Representative repo: https://huggingface.co/EbanLee/kobart-summary-v3 (8,824 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `keremberke/yolov5m-license-plate`

- Representative repo: https://huggingface.co/keremberke/yolov5m-license-plate (8,824 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

