# License batch 31 (2026-12-22)

> For each model family below, classify into tiers A-E per 03_license_tiers.md (strict policy: debatable cases take the more conservative tier with a treatment_note). For each, output YAML: family, license_name, tier, conditions (list: mau_cap, attribution, naming_restriction, aup, maas_restriction, region_exclusion, output_use_restriction, copyleft_scope, non_commercial), the verbatim clause (<= 2 sentences) driving each condition, effective use-case verdicts (internal_tool, saas, on_device, finetune_redistribute, api_resale: allowed / conditional / prohibited / unclear), treatment_note, and confidence. Mark anything ambiguous E.

## Family `ai-forever/rugpt3small-based-on-gpt2`

- Representative repo: https://huggingface.co/ai-forever/rugpt3small_based_on_gpt2 (16,682 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `facebook/mask2former-swin-large-coco-instance`

- Representative repo: https://huggingface.co/facebook/mask2former-swin-large-coco-instance (16,607 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `retro-diffusion/rd-flow-64`

- Representative repo: https://huggingface.co/Retro-Diffusion/rd-flow-64 (16,357 downloads)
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

## Family `princeton-nlp/sheared-llama`

- Representative repo: https://huggingface.co/princeton-nlp/Sheared-LLaMA-1.3B (16,056 downloads)
- Other repos: none
- HF license tags in family: apache-2.0
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `redis/langcache-embed-v2`

- Representative repo: https://huggingface.co/redis/langcache-embed-v2 (15,542 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `mihuai/turkish-stt`

- Representative repo: https://huggingface.co/mihuai/turkish-stt-66m-v2 (15,407 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: LICENSE
- Gated: no

### `LICENSE` (verbatim)
Source: https://huggingface.co/mihuai/turkish-stt-66m-v2/blob/main/LICENSE

```text
mihu Community License
Version 1.0

These terms govern all use of the turkish-stt and turkish-stt-66m-v2 materials released by mihu
("mihu", "Licensor"). By downloading, accessing, or otherwise using the Materials, you
("Licensee") accept and agree to be bound by this License.

1. DEFINITIONS
   1.1 "Materials" — the turkish-stt and turkish-stt-66m-v2 model weights, model card, and any
       accompanying code, documentation, or related artifacts released under this License.
   1.2 "Outputs" — anything produced by running the Materials.
   1.3 "Derivative" — any work created from, adapted from, or built upon the Materials.
   1.4 "Annual Revenue" — the combined worldwide gross revenue of Licensee together with
       its affiliates over the preceding twelve months.

2. COMMUNITY GRANT
   Provided Licensee's Annual Revenue stays below USD 500,000, and subject to every term
   below, Licensor grants Licensee a worldwide, non-exclusive, non-transferable,
   royalty-free, no-cost right to use, reproduce, and make Derivatives of the Materials.
   This covers, without limitation:
     (a) research and academic work;
     (b) personal and other non-commercial use;
     (c) commercial use within the revenue limit above, once any commercial-use
         registration that Licensor requires has been completed.

3. ABOVE THE THRESHOLD
   Once Licensee's Annual Revenue reaches USD 500,000 or more, no use is permitted under
   the Community Grant. Licensee must first secure a separate commercial agreement from
   mihu. Write to support@mihu.ai to arrange terms.

4. ATTRIBUTION
   Licensee shall (a) keep this License intact, together with any copyright or attribution
   notices, in a "NOTICE" file shipped alongside the Materials or any Derivative, and
   (b) show "Powered by mihu" clearly in any product, service, interface, or documentation
   that builds on the Materials or their Outputs.

5. RESTRICTIONS
   Licensee shall not:
     (a) use the Materials or Outputs to train, build, or refine any competing speech,
         foundational, or general-purpose AI model;
     (b) strip, hide, or modify any attribution or proprietary notice;
     (c) use the mihu name, logo, or marks beyond the attribution required in Section 4
         (no trademark rights are granted here);
     (d) use the Materials unlawfully or contrary to any Acceptable Use Policy that
         Licensor may publish;
     (e) sublicense, sell, or redistribute the Materials except where this License
         expressly allows it.

6. OWNERSHIP
   Between the parties, Licensor keeps all right, title, and interest in the Materials.
   Licensee holds the Derivatives it lawfully makes and the Outputs it generates, always
   subject to Licensor's rights in the underlying Materials. Nothing beyond the rights
   stated here is granted, by implication or otherwise.

7. NO WARRANTY
   THE MATERIALS ARE SUPPLIED "AS IS", WITH NO WARRANTY OF ANY KIND, WHETHER EXPRESS OR
   IMPLIED, INCLUDING ANY IMPLIED WARRANTY OF MERCHANTABILITY, FITNESS FOR A PARTICULAR
   PURPOSE, OR NON-INFRINGEMENT.

8. LIMITATION OF LIABILITY
   TO THE FULLEST EXTENT THE LAW ALLOWS, LICENSOR IS NOT LIABLE FOR ANY INDIRECT,
   INCIDENTAL, SPECIAL, CONSEQUENTIAL, OR EXEMPLARY DAMAGES CONNECTED TO THE MATERIALS OR
   THIS LICENSE.

9. TERMINATION
   This License ends automatically if (a) Licensee's Annual Revenue reaches or passes
   USD 500,000 without a commercial agreement in place, (b) Licensee breaches any term, or
   (c) Licensee brings litigation or a patent claim against Licensor over the Materials.
   On termination, Licensee must stop all use and delete every copy of the Materials. To
   keep using them, arrange a commercial agreement via support@mihu.ai.

10. GENERAL
   This License is the complete agreement covering the Materials. It is governed by the
   laws of Licensor's principal place of business, disregarding conflict-of-law rules.

© mihu. All rights reserved.

turkish-stt, turkish-stt-66m-v2 and the mihu Community License are provided by Hunters AI, operating
under the mihu brand. "mihu" is a trademark of Hunters AI.

```

### Model card: License section (verbatim)

```text
**mihu Community License** — see [`LICENSE`](LICENSE) for full terms.

---
```

## Family `minthy/rouwei-0.8`

- Representative repo: https://huggingface.co/Minthy/RouWei-0.8 (15,161 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

### Model card: License section (verbatim)

```text
Same as [illustrious](https://huggingface.co/OnomaAIResearch/Illustrious-xl-early-release-v0), please check out original page for limitation. Fell free to use in your merges, finetunes, ets. just please leave a link.
```

## Family `stepfun-ai/step-5`

- Representative repo: https://huggingface.co/stepfun-ai/Step-5-Preview (15,082 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: https://huggingface.co/stepfun-ai/Step-5-Preview/blob/main/LICENSE.txt
- Gated: no

### `LICENSE-CN.txt` (verbatim)
Source: https://huggingface.co/stepfun-ai/Step-5-Preview/blob/main/LICENSE-CN.txt

```text
StepFun模型许可证1.0版

版权所有 (c) 2026 StepFun AI
1.权利的授予
受限于本许可证的条款和条件，StepFun AI特此授予您一项永久的（受第5节约束）、全球性的、非排他的、免交易费的、免许可费的许可，以使用、复制、分发和分许可模型卡（“模型卡”）中所标识的StepFun模型，包括其权重、参数、配置、分词器、模型专用代码及文档（合称“本模型”），并修改本模型及制作其衍生成果。

StepFun AI及每个贡献者特此授予您一项永久的（受第5节约束）、全球性的、非排他的、免交易费的、免许可费的专利许可，以制造、委托制造、使用、许诺销售、销售、进口及以其他方式转移本模型和衍生成果，该许可仅及于StepFun AI或贡献者各自有权许可、且为StepFun AI或贡献者所提供形式的本模型或衍生成果所必然侵犯的专利权利要求。如果您对任何实体提起专利诉讼（包括在诉讼中提起交叉诉讼或反诉），主张按照StepFun AI或贡献者所提供形式的本模型或衍生成果构成专利的直接侵权或帮助侵权，则本专利许可自该诉讼提起之日起终止。

“衍生成果”系指经微调、蒸馏、合并、量化、剪枝、持续预训练或以其他方式修改而成的、复制或包含本模型实质部分的模型。仅通过API调用本模型的独立应用程序，并不构成衍生成果。在实质程度上基于本模型输出训练而成的模型，视为复制或包含了本模型的实质部分。“贡献者”系指制作衍生成果并在本许可证下分发或以其他方式提供该衍生成果的任何个人或法人实体。
2.条件
（a）再分发。当您分发本模型或衍生成果时，您必须提供本许可证的副本，保留所有版权、专利、商标和权属声明，以显著的声明标明您所作的修改，包含随本模型提供的任何NOTICE文件，并提供模型卡或其链接。NOTICE文件中的内容仅为提供信息，并不修改本许可证。您可以在您分发的衍生成果中添加您自己的权属声明，与本模型的NOTICE文本并列或作为其附件，只要该声明不被解释为修改本许可证。

（b）署名。如果在任何自然月内，您或您关联方提供的、使用或包含本模型或衍生成果的任何商业产品或服务的活跃用户超过100,000,000人，或产生的收入超过20,000,000美元（或其他货币的等值金额），则您此后必须在该产品或服务的用户界面（包括“关于”页面）及其用户协议或产品文档中显著展示“Powered by StepFun AI”（或StepFun AI书面指定的模型名称），其显著程度不得低于任何其他第三方组件声明，并在相关文档中保留模型名称及许可证声明。

（c）商业许可。在您或您关联方实施下列行为之前，您必须与StepFun AI另行签订商业许可协议：（i）作为向终端用户供应硬件设备（包括但不限于手机、车辆、智能眼镜、可穿戴设备、机器人或智能家居设备）的制造商或品牌所有者，首次将本模型或任何衍生成果的能力作为该等设备或其配套服务的功能进行商业化提供，无论直接提供或通过代表您或您关联方行事的第三方提供，无论部署于设备上、远程部署或部署于随设备供应的基础设施上，亦无论在出厂时交付或此后通过激活、下载或更新交付；或（ii）在您或您任何关联方经营MaaS业务期间，将本模型或任何衍生成果用于任何商业目的，且您及您关联方在任何连续十二个月期间内所有业务的合并收入超过20,000,000美元（或其他货币的等值金额）。
本第2（c）节不适用于不向任何第三方提供本模型或衍生成果、或其输出或底层能力的内部使用，亦不适用于通过StepFun AI认证的分发渠道获取的本模型或任何衍生成果在该认证范围内的使用。
“模型即服务”（MaaS）系指向第三方提供对本模型或衍生成果的推理或微调访问（包括通过API），且该第三方对输入、参数或训练数据拥有实质性控制。将本模型的能力嵌入特定终端用户功能而不向第三方提供该等控制，或仅将请求转发至其他提供方的模型，均不构成MaaS。
3.合规与商标
您应自行负责遵守所有适用的法律法规，包括关于数据、隐私、网络安全、安全、出口管制、制裁、消费者保护及特定行业合规的法律法规，并在您使用、修改或分发本模型或任何衍生成果的过程中尊重第三方权利。本许可证不授予使用StepFun AI的商号、商标、服务标志或产品名称的许可，但在描述本模型来源时的合理和习惯用法以及第2（b）节所要求的有限展示除外。您不得声明或暗示StepFun AI为您或您的产品或服务背书。
4.免责声明与责任限制
除非所适用法律要求或经书面同意：（A）本模型及任何衍生成果均“按原样”提供，没有任何明示或默示的保证或条件，包括关于所有权、不侵权、适销性或特定目的适用性的任何保证或条件，以及关于任何输出的准确性、可靠性或质量的任何保证或条件，您自行负责确认使用或再分发本模型或任何衍生成果的适当性，并承担与您行使本许可证下所授许可相关的任何风险；（B）在任何情况和任何法律理论下，无论在侵权（包括过失）、合同或其他方面，StepFun AI、其关联方或任何贡献者均不对您的损失承担责任，包括因本许可证或因使用或无法使用本模型、任何衍生成果或任何输出而导致的任何直接的、间接的、特殊的、偶然的或继发性的损失。
5.终止
对本许可证的任何重大违反，将终止本许可证项下授予您的权利。如您在StepFun AI发出书面通知后三十（30）日内纠正该违反行为，或StepFun AI书面确认恢复，则您的权利将得以恢复。终止后，您必须立即停止使用并销毁您所持有的本模型及任何衍生成果的所有副本，但在终止前合法获取副本的合规接收者可继续行使其在本许可证下的权利。
6.其他
本许可证的英文版本优先于任何译本。如对本许可证有任何疑问，请联系license@stepfun.ai。
条款和条件结束

```

### `LICENSE.txt` (verbatim)
Source: https://huggingface.co/stepfun-ai/Step-5-Preview/blob/main/LICENSE.txt

```text
StepFun Model License 1.0

Copyright (c) 2026 StepFun AI

1. Grant of Rights

Subject to the terms and conditions of this License, StepFun AI hereby grants You a perpetual (subject to Section 5), worldwide, non-exclusive, no-charge, royalty-free license to use, copy, distribute, and sublicense the StepFun model identified in the model card (the "Model Card"), including its weights, parameters, configuration, tokenizer, model-specific code, and documentation (collectively, the "Model"), and to modify the Model and create Derivative Works thereof.

StepFun AI and each Contributor hereby grant You a perpetual (subject to Section 5), worldwide, non-exclusive, no-charge, royalty-free patent license to make, have made, use, offer to sell, sell, import, and otherwise transfer the Model and Derivative Works, where such license applies only to those patent claims licensable by StepFun AI or such Contributor, respectively, that are necessarily infringed by the Model or a Derivative Work, in each case in the form provided by StepFun AI or such Contributor. This patent license terminates as of the date You institute patent litigation against any entity (including a cross-claim or counterclaim in a lawsuit) alleging that the Model or a Derivative Work in the form provided by StepFun AI or such Contributor constitutes direct or contributory patent infringement.

"Derivative Work" means a fine-tuned, distilled, merged, quantized, pruned, continually pre-trained, or otherwise modified model that reproduces or contains a substantial part of the Model. A separate application that only calls the Model through an API is not a Derivative Work solely for that reason. A model trained to a material extent on outputs of the Model is deemed to reproduce or contain a substantial part of the Model. "Contributor" means any individual or legal entity that creates a Derivative Work and distributes or otherwise makes it available under this License.

2. Conditions

(a) Redistribution. When You distribute the Model or a Derivative Work, You must provide a copy of this License, retain all copyright, patent, trademark, and attribution notices, identify Your modifications with prominent notices, include any NOTICE file supplied with the Model, and provide the Model Card or a link to it. The contents of any NOTICE file are for informational purposes only and do not modify this License. You may add Your own attribution notices within Derivative Works that You distribute, alongside or as an addendum to the NOTICE text from the Model, provided that such notices cannot be construed as modifying this License.

(b) Attribution. If, in any calendar month, any commercial product or service provided by You or Your affiliates that uses or incorporates the Model or a Derivative Work has more than 100,000,000 active users or generates revenue exceeding US$20,000,000 (or the equivalent in another currency), You must thereafter prominently display "Powered by StepFun AI" (or such Model name as StepFun AI designates in writing) on the user interface of that product or service (including the "About" page) and in its user agreement or product documentation with prominence at least equal to that of any other third-party component notice, and retain the Model name and license notices in related documentation.

(c) Commercial License. You must enter into a separate commercial license agreement with StepFun AI before You or Your affiliates: (i) acting as a manufacturer or brand owner of hardware devices (including, without limitation, phones, vehicles, smart glasses, wearables, robots, or smart-home devices) supplied to end users, first make the capabilities of the Model or any Derivative Work commercially available as a feature of those devices or their accompanying services, whether directly or through third parties acting on Your or their behalf, whether deployed on the device, remotely, or on infrastructure supplied with the device, and whether delivered at shipment or later by activation, download, or update; or (ii) use the Model or any Derivative Work for any commercial purpose while You or any of Your affiliates operate a MaaS business, if the combined revenue of You and Your affiliates from all sources exceeds US$20,000,000 (or the equivalent in another currency) over any consecutive twelve-month period.

This Section 2(c) does not apply to internal use that does not make the Model or a Derivative Work, or the outputs or underlying capabilities thereof, available to any third party, or to use of the Model or any Derivative Work obtained through a distribution channel certified by StepFun AI, within the scope of such certification.

"Model as a Service" (MaaS) means giving a third party inference or fine-tuning access to the Model or a Derivative Work, including through an API, where the third party has meaningful control over inputs, parameters, or training data. Neither embedding the Model's capabilities in a specific end-user feature without giving that control to a third party, nor merely relaying requests to another provider's model, constitutes MaaS.

3. Compliance and Trademarks

You are solely responsible for complying with all applicable laws and regulations, including those relating to data, privacy, security, safety, export control, sanctions, consumer protection, and sector-specific compliance, and for respecting third-party rights in connection with Your use, modification, or distribution of the Model or any Derivative Work. This License does not grant permission to use the trade names, trademarks, service marks, or product names of StepFun AI, except for reasonable and customary use in describing the origin of the Model and the limited display required by Section 2(b). You must not state or imply that StepFun AI endorses You or Your products or services.

4. Disclaimer and Liability

UNLESS REQUIRED BY APPLICABLE LAW OR AGREED TO IN WRITING: (A) THE MODEL AND ANY DERIVATIVE WORK ARE PROVIDED "AS IS", WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING ANY WARRANTIES OR CONDITIONS OF TITLE, NON-INFRINGEMENT, MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE, OR REGARDING THE ACCURACY, RELIABILITY, OR QUALITY OF ANY OUTPUT, AND YOU ARE SOLELY RESPONSIBLE FOR DETERMINING THE APPROPRIATENESS OF USING OR REDISTRIBUTING THE MODEL OR ANY DERIVATIVE WORK, AND FOR ASSUMING ANY RISKS ASSOCIATED WITH YOUR EXERCISE OF PERMISSIONS UNDER THIS LICENSE; AND (B) IN NO EVENT AND UNDER NO LEGAL THEORY, WHETHER IN TORT (INCLUDING NEGLIGENCE), CONTRACT, OR OTHERWISE, SHALL STEPFUN AI, ITS AFFILIATES, OR ANY CONTRIBUTOR BE LIABLE TO YOU FOR DAMAGES, INCLUDING ANY DIRECT, INDIRECT, SPECIAL, INCIDENTAL, OR CONSEQUENTIAL DAMAGES OF ANY CHARACTER ARISING AS A RESULT OF THIS LICENSE OR OUT OF THE USE OR INABILITY TO USE THE MODEL, ANY DERIVATIVE WORK, OR ANY OUTPUT.

5. Termination

Any material breach of this License terminates the rights granted to You hereunder. Your rights will be reinstated if the breach is cured within thirty (30) days after written notice from StepFun AI, or if StepFun AI confirms such reinstatement in writing. Upon termination, You must immediately cease all use of, and destroy all copies of, the Model and any Derivative Work in Your possession, except that compliant recipients who lawfully acquired copies thereof prior to termination may continue to exercise their rights under this License.

6. Miscellaneous

The English version of this License shall prevail over any translation. For any questions regarding this License, please contact license@stepfun.ai.

END OF TERMS AND CONDITIONS

```

### Model card: License section (verbatim)

```text
This model, including its weights, parameters, configuration, tokenizer, model-specific code, and documentation, is licensed under the StepFun Model License 1.0. The full text of the License is available in the [LICENSE.txt](https://huggingface.co/stepfun-ai/Step-5-Preview/blob/main/LICENSE.txt) file in this repository. The StepFun Model License 1.0 is an Apache-2.0-Style license, with additional attribution and commercial-license conditions specific to model use, modification and distribution.

Where accompanying materials in this repository, including sample code, datasets, third-party components and other documentation, are separately marked as subject to a different license, such materials are licensed under that license.
```

## Family `facebook/mask2former-swin-small-ade-semantic`

- Representative repo: https://huggingface.co/facebook/mask2former-swin-small-ade-semantic (14,677 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `silveroxides/flux.2-dev`

- Representative repo: https://huggingface.co/silveroxides/FLUX.2-dev-fp8_scaled (14,562 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: LICENSE.md
- Gated: no

### `LICENSE.txt` (verbatim)
Source: https://huggingface.co/silveroxides/FLUX.2-dev-fp8_scaled/blob/main/LICENSE.txt

```text
FLUX [dev] Non-Commercial License v2.0

Black Forest Labs Inc. (“we” or “our” or “Company”) is pleased to make the weights, parameters, and inference code for the FLUX [dev] Models (as defined below) freely available for your non-commercial and non-production use as set forth in this FLUX [dev] Non-Commercial License (“License”).  “Models” includes the models denoted as FLUX.x [dev], where “.x” denotes the FLUX model version number, including but not limited to FLUX.1 [dev], FLUX.1 Fill [dev], FLUX.1 Depth [dev], FLUX.1 Canny [dev], FLUX.1 Redux [dev], FLUX.1 Canny [dev] LoRA, FLUX.1 Depth [dev] LoRA, FLUX.1 Kontext [dev], FLUX.1 Krea [dev], and FLUX.2 [dev], and their elements which includes algorithms, software, checkpoints, parameters, source code (inference code, evaluation code, and if applicable, fine-tuning code) and any other materials associated with the FLUX [dev] AI models made available by Company under this License, including if any, the technical documentation, manuals, and instructions for the use and operation thereof (individually and collectively, the “FLUX [dev] Models”). Note that we may also make available certain elements of what is included in the definition of “FLUX [dev] Model” under a separate license, such as the inference code, and nothing in this License will be deemed to restrict or limit any other licenses granted by us in such elements.

By downloading, accessing, using, Distributing (as defined below), or creating a Derivative (as defined below) of the FLUX [dev] Model, you agree to the terms of this License. If you do not agree to this License, then you do not have any rights to access, use, Distribute or create a Derivative of the FLUX [dev] Model and you must immediately cease using the FLUX [dev] Model. If you are agreeing to be bound by the terms of this License on behalf of your employer or other entity, you represent and warrant to us that you have full legal authority to bind your employer or such entity to this License. If you do not have the requisite authority, you may not accept the License or access the FLUX [dev] Model on behalf of your employer or other entity.

    1. Definitions.
        a. “Derivative”  means any (i) modified version of the FLUX [dev] Model (including but not limited to any customized or fine-tuned version thereof), (ii) work based on the FLUX [dev] Model, or (iii) any other derivative work thereof. For the avoidance of doubt, Outputs are not considered Derivatives under this License. 
        b. “Distribution” or “Distribute” or “Distributing” means providing or making available, by any means, a copy of the FLUX [dev] Models and/or the Derivatives as the case may be. 
        c. “Non-Commercial Purpose” means any of the following uses, but only so far as you do not receive any direct or indirect payment arising from the use of the FLUX [dev] Model, Derivatives, or Content Filters (as defined below): (i) personal use for research, experiment, and testing for the benefit of public knowledge, personal study, private entertainment, hobby projects, or otherwise not directly or indirectly connected to any commercial activities, business operations, or employment responsibilities; (ii) use by commercial or for-profit entities for testing, evaluation, or non-commercial research and development in a non-production environment; and (iii) use by any charitable organization for charitable purposes, or for testing or evaluation. For clarity, use (a) for revenue-generating activity, (b) in direct interactions with or that has impact on end users, or (c) to train, fine tune, or distill other models for commercial use, in each case, is not a Non-Commercial Purpose.
        d. “Outputs” means any content generated by the operation of the FLUX [dev] Models or Derivatives from an input (such as an image input) or prompt (i.e., text instructions) provided by users. For the avoidance of doubt, Outputs do not include any components of the FLUX [dev] Models, such as any fine-tuned versions of the FLUX [dev] Models, the weights, or parameters. 
        e.   “you” or “your” means the individual or entity entering into this License with Company.

    2. License Grant.
        a. License. Subject to your compliance with this License, Company grants you a non-exclusive, worldwide, non-transferable, non-sublicensable, revocable, royalty free, and limited license to access, use, create Derivatives of, and Distribute the FLUX [dev] Models and Derivatives solely for your Non-Commercial Purposes. The foregoing license is personal to you, and you may not assign or sublicense this License or any other rights or obligations under this License without Company’s prior written consent; any such assignment or sublicense will be void and will automatically and immediately terminate this License.  Any restrictions set forth herein regarding the FLUX [dev] Model also apply to any Derivative you create or that are created on your behalf.
        b. Non-Commercial Use Only.  You may only access, use, Distribute, or create Derivatives of the FLUX [dev] Model or Derivatives for Non-Commercial Purposes.  If you want to use a FLUX [dev] Model or a Derivative for any purpose that is not expressly authorized under this License, such as for a commercial activity, you must request a license from Company, which Company may grant to you in Company’s sole discretion and which additional use may be subject to a fee, royalty or other revenue share. Please see www.bfl.ai if you would like a commercial license. 
        c. Reserved Rights. The grant of rights expressly set forth in this License are the complete grant of rights to you in the FLUX [dev] Model, and no other licenses are granted, whether by waiver, estoppel, implication, equity, or otherwise. Company and its licensors reserve all rights not expressly granted by this License. 
        d. Outputs. We claim no ownership rights in and to the Outputs. You are solely responsible for the Outputs you generate and their subsequent uses in accordance with this License. You may use Output for any purpose (including for commercial purposes), except as expressly prohibited herein. You may not use the Output to train, fine-tune, or distill a model that is competitive with a FLUX [dev] Model.
        e. You may access, use, Distribute, or create Output of the FLUX [dev] Model or Derivatives if you: (i) (A) implement and maintain content filtering measures (“Content Filters”) for your use of the FLUX [dev] Model or Derivatives to prevent the creation, display, transmission, generation, or dissemination of unlawful or infringing content, which may include Content Filters that we may make available for use with the FLUX [dev] Model (“Provided Content Filters”), or (B) ensure Output undergoes review for unlawful or infringing content before public or non-public distribution, display, transmission or dissemination; and (ii) ensure Output includes disclosure (or other indication) that the Output was generated or modified using artificial intelligence technologies to the extent required under applicable law.

    3. Distribution. Subject to this License, you may Distribute copies of the FLUX [dev] Model and/or Derivatives made by you, under the following conditions: 
        a. you must make available a copy of this License to third-party recipients of the FLUX [dev] Models and/or Derivatives you Distribute, and specify that any rights to use the FLUX [dev] Models and/or Derivatives shall be directly granted by Company to said third-party recipients pursuant to this License; 
        b. you must prominently display the following notice alongside the Distribution of the FLUX [dev] Model or Derivative (such as via a “Notice” text file distributed as part of such FLUX [dev] Model or Derivative) (the “Attribution Notice”): 


“The FLUX [dev] Model is licensed by Black Forest Labs Inc. under the FLUX [dev] Non-Commercial License. Copyright Black Forest Labs Inc. 
IN NO EVENT SHALL BLACK FOREST LABS INC. BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH USE OF THIS MODEL.”


        c. in the case of Distribution of Derivatives made by you: (i) you must also include in the Attribution Notice a statement that you have modified the applicable FLUX [dev] Model; (ii) any terms and conditions you impose on any third-party recipients relating to Derivatives made by or for you shall neither limit such third-party recipients’ use of the FLUX [dev] Model or any Derivatives made by or for Company in accordance with this License nor conflict with any of its terms and conditions and must include disclaimer of warranties and limitation of liability provisions that are at least as protective of Company as those set forth herein; and (iii) you must not misrepresent or imply, through any means, that the Derivatives made by or for you and/or any modified version of the FLUX [dev] Model you Distribute under your name and responsibility is an official product of the Company or has been endorsed, approved or validated by the Company, unless you are authorized by Company to do so in writing.

    4. Restrictions.  You will not, and will not permit, assist or cause any third party to 
        a. use, modify, copy, reproduce, create Derivatives of, or Distribute the FLUX [dev] Model (or any Derivative thereof, or any data produced by the FLUX [dev] Model), in whole or in part, (i) for any commercial or production purposes, (ii) military purposes, (iii) purposes of surveillance, including any research or development relating to surveillance, (iv) biometric processing, (v) in any manner that infringes, misappropriates, or otherwise violates (or is likely to infringe, misappropriate, or otherwise violate) any third party’s legal rights, including rights of publicity or “digital replica” rights, (vi) in any unlawful, fraudulent, defamatory, or abusive activity, (vii) to generate unlawful content, including child sexual abuse material, or non-consensual intimate images; or (viii) in any manner that violates any applicable law and any privacy or security laws, rules, regulations, directives, or governmental requirements (including the General Data Privacy Regulation (Regulation (EU) 2016/679), the California Consumer Privacy Act, any and all laws governing the processing of biometric information, and the EU Artificial Intelligence Act (Regulation (EU) 2024/1689), as well as all amendments and successor laws to any of the foregoing);
        b. alter or remove copyright and other proprietary notices which appear on or in any portion of the FLUX [dev] Model;
        c. utilize any equipment, device, software, or other means to circumvent or remove any security or protection used by Company in connection with the FLUX [dev] Model, or to circumvent or remove any usage restrictions, or to enable functionality disabled by FLUX [dev] Model; 
        d. offer or impose any terms on the FLUX [dev] Model that alter, restrict, or are inconsistent with the terms of this License;
        e. violate any applicable U.S. and non-U.S. export control and trade sanctions laws (“Export Laws”) in connection with your use or Distribution of any FLUX [dev] Model;
        f. directly or indirectly Distribute, export, or otherwise transfer FLUX [dev] Model (i) to any individual, entity, or country prohibited by Export Laws; (ii) to anyone on U.S. or non-U.S. government restricted parties lists; (iii) for any purpose prohibited by Export Laws, including nuclear, chemical or biological weapons, or missile technology applications; (iv) use or download FLUX [dev] Model if you or they are (a) located in a comprehensively sanctioned jurisdiction, (b) currently listed on any U.S. or non-U.S. restricted parties list, or (c) for any purpose prohibited by Export Laws; and (v) will not disguise your location through IP proxying or other methods.

    5. DISCLAIMERS.  THE FLUX [DEV] MODEL AND PROVIDED CONTENT FILTERS ARE PROVIDED “AS IS” AND “WITH ALL FAULTS” WITH NO WARRANTY OF ANY KIND, EXPRESS OR IMPLIED. COMPANY EXPRESSLY DISCLAIMS ALL REPRESENTATIONS AND WARRANTIES, EXPRESS OR IMPLIED, WHETHER BY STATUTE, CUSTOM, USAGE OR OTHERWISE AS TO ANY MATTERS RELATED TO THE FLUX [DEV] MODEL AND PROVIDED CONTENT FILTERS, INCLUDING BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE, TITLE, SATISFACTORY QUALITY, OR NON-INFRINGEMENT. COMPANY MAKES NO WARRANTIES OR REPRESENTATIONS THAT THE FLUX [DEV] MODEL AND PROVIDED CONTENT FILTERS WILL BE ERROR FREE OR FREE OF VIRUSES OR OTHER HARMFUL COMPONENTS, OR PRODUCE ANY PARTICULAR RESULTS.

    6. LIMITATION OF LIABILITY.  TO THE FULLEST EXTENT PERMITTED BY LAW, IN NO EVENT WILL COMPANY BE LIABLE TO YOU OR YOUR EMPLOYEES, AFFILIATES, USERS, OFFICERS OR DIRECTORS (A) UNDER ANY THEORY OF LIABILITY, WHETHER BASED IN CONTRACT, TORT, NEGLIGENCE, STRICT LIABILITY, WARRANTY, OR OTHERWISE UNDER THIS LICENSE, OR (B) FOR ANY INDIRECT, CONSEQUENTIAL, EXEMPLARY, INCIDENTAL, PUNITIVE OR SPECIAL DAMAGES OR LOST PROFITS, EVEN IF COMPANY HAS BEEN ADVISED OF THE POSSIBILITY OF SUCH DAMAGES. THE FLUX [DEV] MODEL, ITS CONSTITUENT COMPONENTS, PROVIDED CONTENT FILTERS, AND ANY OUTPUT (COLLECTIVELY, “MODEL MATERIALS”) ARE NOT DESIGNED OR INTENDED FOR USE IN ANY APPLICATION OR SITUATION WHERE FAILURE OR FAULT OF THE MODEL MATERIALS COULD REASONABLY BE ANTICIPATED TO LEAD TO SERIOUS INJURY OF ANY PERSON, INCLUDING POTENTIAL DISCRIMINATION OR VIOLATION OF AN INDIVIDUAL’S PRIVACY RIGHTS, OR TO SEVERE PHYSICAL, PROPERTY, OR ENVIRONMENTAL DAMAGE (EACH, A “HIGH-RISK USE”). IF YOU ELECT TO USE ANY OF THE MODEL MATERIALS FOR A HIGH-RISK USE, YOU DO SO AT YOUR OWN RISK. YOU AGREE TO DESIGN AND IMPLEMENT APPROPRIATE DECISION-MAKING AND RISK-MITIGATION PROCEDURES AND POLICIES IN CONNECTION WITH A HIGH-RISK USE SUCH THAT EVEN IF THERE IS A FAILURE OR FAULT IN ANY OF THE MODEL MATERIALS, THE SAFETY OF PERSONS OR PROPERTY AFFECTED BY THE ACTIVITY STAYS AT A LEVEL THAT IS REASONABLE, APPROPRIATE, AND LAWFUL FOR THE FIELD OF THE HIGH-RISK USE.

    7. INDEMNIFICATION. You will indemnify, defend and hold harmless Company and our subsidiaries and affiliates, and each of our respective shareholders, directors, officers, employees, agents, successors, and assigns (collectively, the “Company Parties”) from and against any losses, liabilities, damages, fines, penalties, and expenses (including reasonable attorneys’ fees) incurred by any Company Party in connection with any claim, demand, allegation, lawsuit, proceeding, or investigation (collectively, “Claims”) arising out of or related to  (a) your access to or use of the FLUX [dev] Model (including in connection with any Output, results or data generated from such access or use, or from your access or use of any Content Filters), including any High-Risk Use; (b) your Content Filters, including your failure to implement any Content Filters where required by this License such as in Section 2(e); (c) your violation of this License; or (d) your violation, misappropriation or infringement of any rights of another (including intellectual property or other proprietary rights and privacy rights). You will promptly notify the Company Parties of any such Claims, and cooperate with Company Parties in defending such Claims. You will also grant the Company Parties sole control of the defense or settlement, at Company’s sole option, of any Claims. This indemnity is in addition to, and not in lieu of, any other indemnities or remedies set forth in a written agreement between you and Company or the other Company Parties.

    8. Termination; Survival.
        a. This License will automatically terminate upon any breach by you of the terms of this License.
        b. We may terminate this License, in whole or in part, at any time upon notice (including electronic) to you.
        c. If you initiate any legal action or proceedings against Company or any other entity (including a cross-claim or counterclaim in a lawsuit), alleging that the FLUX [dev] Model, any Derivative, or Provided Content Filters, or any part thereof, infringe upon intellectual property or other rights owned or licensable by you, then any licenses granted to you under this License will immediately terminate as of the date such legal action or claim is filed or initiated.
        d. Upon termination of this License, you must cease all use, access or Distribution of the FLUX [dev] Model, any Derivatives, and any Provided Content Filters.  The following sections survive termination of this License: 2(c), 2(d), 4-11.  

    9. Third Party Materials. The FLUX [dev] Model and Provided Content Filters may contain third-party software or other components (including free and open source software) (all of the foregoing, “Third Party Materials”), which are subject to the license terms of the respective third-party licensors. Your dealings or correspondence with third parties and your use of or interaction with any Third Party Materials are solely between you and the third party. Company does not control or endorse, and makes no representations or warranties regarding, any Third Party Materials, and your access to and use of such Third Party Materials are at your own risk.

    10. Trademarks. You have not been granted any trademark license as part of this License and may not use any name, logo or trademark associated with Company without the prior written permission of Company, except to the extent necessary to make the reference required in the Attribution Notice as specified above or as is reasonably necessary in describing the FLUX [dev] Model and its creators.  

    11. General. This License will be governed and construed under the laws of the State of Delaware without regard to conflicts of law provisions. If any provision or part of a provision of this License is unlawful, void or unenforceable, that provision or part of the provision is deemed severed from this License, and will not affect the validity and enforceability of any remaining provisions. The failure of Company to exercise or enforce any right or provision of this License will not operate as a waiver of such right or provision. This License does not confer any third-party beneficiary rights upon any other person or entity. This License, together with the documentation, contains the entire understanding between you and Company regarding the subject matter of this License, and supersedes all other written or oral agreements and understandings between you and Company regarding such subject matter. 

```

