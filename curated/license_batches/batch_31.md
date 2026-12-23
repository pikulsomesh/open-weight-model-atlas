# License batch 31 (2026-12-23)

> For each model family below, classify into tiers A-E per 03_license_tiers.md (strict policy: debatable cases take the more conservative tier with a treatment_note). For each, output YAML: family, license_name, tier, conditions (list: mau_cap, attribution, naming_restriction, aup, maas_restriction, region_exclusion, output_use_restriction, copyleft_scope, non_commercial), the verbatim clause (<= 2 sentences) driving each condition, effective use-case verdicts (internal_tool, saas, on_device, finetune_redistribute, api_resale: allowed / conditional / prohibited / unclear), treatment_note, and confidence. Mark anything ambiguous E.

## Family `ai-forever/rugpt3small-based-on-gpt2`

- Representative repo: https://huggingface.co/ai-forever/rugpt3small_based_on_gpt2 (16,875 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `retro-diffusion/rd-flow-64`

- Representative repo: https://huggingface.co/Retro-Diffusion/rd-flow-64 (16,816 downloads)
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

## Family `facebook/mask2former-swin-large-coco-instance`

- Representative repo: https://huggingface.co/facebook/mask2former-swin-large-coco-instance (16,643 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `princeton-nlp/sheared-llama`

- Representative repo: https://huggingface.co/princeton-nlp/Sheared-LLaMA-1.3B (16,048 downloads)
- Other repos: none
- HF license tags in family: apache-2.0
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `minthy/rouwei-0.8`

- Representative repo: https://huggingface.co/Minthy/RouWei-0.8 (15,812 downloads)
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

## Family `microsoft/maira-2`

- Representative repo: https://huggingface.co/microsoft/maira-2 (15,677 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: https://huggingface.co/microsoft/maira-2/blob/main/LICENSE
- Gated: yes

### `LICENSE` (verbatim)
Source: https://huggingface.co/microsoft/maira-2/blob/main/LICENSE

```text
MICROSOFT RESEARCH LICENSE TERMS
IF YOU LIVE IN THE UNITED STATES, PLEASE READ THE “BINDING ARBITRATION AND CLASS ACTION WAIVER” SECTION BELOW. IT AFFECTS HOW DISPUTES ARE RESOLVED.
These license terms are an agreement between you and Microsoft Corporation (or one of its affiliates). They apply to the source code, object code, machine learning models, or data (collectively “Materials”) that accompany this license. IF YOU COMPLY WITH THESE LICENSE TERMS, YOU HAVE THE RIGHTS BELOW. BY USING THE MATERIALS, YOU ACCEPT THESE TERMS.
1) INSTALLATION AND USE RIGHTS TO THE MATERIALS.
Subject to the terms of this agreement, you have the below rights, if applicable, to use the Materials solely for non-commercial, non-revenue generating, research purposes:
a) Source Code. If source code is included, you may use and modify the source code, but you may not distribute the source code. 
b) Object Code. If object code is included, you may use the object code, but you may not distribute the object code.
c) Models.  If machine learning model(s) are included, you may use the model(s), but you may not distribute the models.
d) Data. If data is included, you may use and modify the data, but your use and modification must be consistent with the consent under which the data was provided and/or gathered and you may not distribute the data or your modifications to the data.
2) SCOPE OF LICENSE. The Materials are licensed, not sold. Microsoft reserves all other rights. Unless applicable law gives you more rights despite this limitation, you will not (and have no right to):
a) work around any technical limitations in the Materials that only allow you to use it in certain ways;
b) reverse engineer, decompile or disassemble the Materials;
c) remove, minimize, block, or modify any notices of Microsoft or its suppliers in the Materials;
d) use the Materials in any way that is against the law or to create or propagate malware; or
e) share, publish, distribute or lend the Materials, provide the Materials as a stand-alone hosted solution for others to use, or transfer the Materials or this agreement to any third party.
3) PERSONAL DATA.  If the data (set forth in Section 1(c) above) includes or is found to include any data that enables any ability to identify an individual (“Personal Data”), you will not use such Personal Data for any purpose other than was authorized and consented to by the data subject/research participant.  You will not use Personal Data to contact any person.  You will keep Personal Data in strict confidence.  You will not share any Personal Data that is collected or in your possession with any third party for any reason and as required under the original consent agreement.  Further, you will destroy the Personal Data and any backup or copies, immediately upon the completion of your research.  
4) LICENSE TO MICROSOFT.  Notwithstanding the limitations in Section 1, you may distribute your modifications back to Microsoft, and if you do provide Microsoft with modifications of the Materials, you hereby grant Microsoft, without any restrictions or limitations, a non-exclusive, perpetual, irrevocable, royalty-free, assignable and sub-licensable license, to reproduce, publicly perform or display, install, use, modify, post, distribute, make and have made, sell and transfer such modifications and derivatives for any purpose.
5) PUBLICATION.  You may publish (or present papers or articles) on your results from using the Materials provided that no material or substantial portion of the Materials is included in any such publication or presentation.
6) FEEDBACK. Any feedback about the Materials provided by you to us is voluntarily given, and Microsoft shall be free to use the feedback as it sees fit without obligation or restriction of any kind, even if the feedback is designated by you as confidential.  Such feedback shall be considered a contribution and licensed to Microsoft under the terms of Section 4 above.
7) COMPLIANCE WITH TRADE LAWS. You acknowledge that the Materials may be subject to applicable trade laws in one or more countries.  You will comply with all relevant laws and regulations applicable to the import or export of the Materials, including but not limited to, trade laws such as the U.S. Export Administration Regulations or other end-user, end use, and destination restrictions by the U.S. and other governments, as well as sanctions regulations administered by the U.S. Office of Foreign Assets Control. Microsoft may suspend or terminate the agreement immediately to the extent that Microsoft reasonably concludes that continued performance would violate trade laws or put it at risk of becoming subject to sanctions or penalties under trade laws. For additional information, see www.microsoft.com/exporting.
8) SUPPORT SERVICES. Microsoft is not obligated under this agreement to provide any support services for the Materials. Any support provided is “as is”, “with all faults”, and without warranty of any kind.
9) BINDING ARBITRATION AND CLASS ACTION WAIVER. This Section applies if you live in (or, if a business, your principal place of business is in) the United States.  If you and Microsoft have a dispute, you and Microsoft agree to try for 60 days to resolve it informally. If you and Microsoft can’t, you and Microsoft agree to binding individual arbitration before the American Arbitration Association under the Federal Arbitration Act (“FAA”), and not to sue in court in front of a judge or jury. Instead, a neutral arbitrator will decide. Class action lawsuits, class-wide arbitrations, private attorney-general actions, and any other proceeding where someone acts in a representative capacity are not allowed; nor is combining individual proceedings without the consent of all parties. The complete Arbitration Agreement contains more terms and is at aka.ms/arb-agreement-1. You and Microsoft agree to these terms.
10) ENTIRE AGREEMENT. This agreement, and any other terms Microsoft may provide for supplements, updates, or third-party applications, is the entire agreement for the Materials.
11) APPLICABLE LAW AND PLACE TO RESOLVE DISPUTES. If you acquired the Materials in the United States or Canada, the laws of the state or province where you live (or, if a business, where your principal place of business is located) govern the interpretation of this agreement, claims for its breach, and all other claims (including consumer protection, unfair competition, and tort claims), regardless of conflict of laws principles, except that the FAA governs everything related to arbitration. If you acquired the Materials in any other country, its laws apply, except that the FAA governs everything related to arbitration. If U.S. federal jurisdiction exists, you and Microsoft consent to exclusive jurisdiction and venue in the federal court in King County, Washington for all disputes heard in court (excluding arbitration). If not, you and Microsoft consent to exclusive jurisdiction and venue in the Superior Court of King County, Washington for all disputes heard in court (excluding arbitration).
12) CONSUMER RIGHTS; REGIONAL VARIATIONS. This agreement describes certain legal rights. You may have other rights, including consumer rights, under the laws of your state, province, or country. Separate and apart from your relationship with Microsoft, you may also have rights with respect to the party from which you acquired the Materials. This agreement does not change those other rights if the laws of your state, province, or country do not permit it to do so. For example, if you acquired the Materials in one of the below regions, or mandatory country law applies, then the following provisions apply to you:
a) Australia. You have statutory guarantees under the Australian Consumer Law and nothing in this agreement is intended to affect those rights.
b) Canada. If you acquired this software in Canada, you may stop receiving updates by turning off the automatic update feature, disconnecting your device from the Internet (if and when you re-connect to the Internet, however, the Materials will resume checking for and installing updates), or uninstalling the Materials. The product documentation, if any, may also specify how to turn off updates for your specific device or software.
c) Germany and Austria.
 i. Warranty. The properly licensed software will perform substantially as described in any Microsoft materials that accompany the Materials. However, Microsoft gives no contractual guarantee in relation to the licensed software.
 ii. Limitation of Liability. In case of intentional conduct, gross negligence, claims based on the Product Liability Act, as well as, in case of death or personal or physical injury, Microsoft is liable according to the statutory law.
Subject to the foregoing clause (ii), Microsoft will only be liable for slight negligence if Microsoft is in breach of such material contractual obligations, the fulfillment of which facilitate the due performance of this agreement, the breach of which would endanger the purpose of this agreement and the compliance with which a party may constantly trust in (so-called "cardinal obligations"). In other cases of slight negligence, Microsoft will not be liable for slight negligence.
13) DISCLAIMER OF WARRANTY. THE MATERIALS ARE LICENSED “AS IS.” YOU BEAR THE RISK OF USING THEM. MICROSOFT GIVES NO EXPRESS WARRANTIES, GUARANTEES, OR CONDITIONS. TO THE EXTENT PERMITTED UNDER APPLICABLE LAWS, MICROSOFT EXCLUDES ALL IMPLIED WARRANTIES, INCLUDING MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE, AND NON-INFRINGEMENT.

14) LIMITATION ON AND EXCLUSION OF DAMAGES. IF YOU HAVE ANY BASIS FOR RECOVERING DAMAGES DESPITE THE PRECEDING DISCLAIMER OF WARRANTY, YOU CAN RECOVER FROM MICROSOFT AND ITS SUPPLIERS ONLY DIRECT DAMAGES UP TO U.S. $5.00. YOU CANNOT RECOVER ANY OTHER DAMAGES, INCLUDING CONSEQUENTIAL, LOST PROFITS, SPECIAL, INDIRECT OR INCIDENTAL DAMAGES.
This limitation applies to (a) anything related to the Materials, services, content (including code) on third party Internet sites, or third party applications; and (b) claims for breach of contract, warranty, guarantee, or condition; strict liability, negligence, or other tort; or any other claim; in each case to the extent permitted by applicable law.
It also applies even if Microsoft knew or should have known about the possibility of the damages. The above limitation or exclusion may not apply to you because your state, province, or country may not allow the exclusion or limitation of incidental, consequential, or other damages.
```

## Family `redis/langcache-embed-v2`

- Representative repo: https://huggingface.co/redis/langcache-embed-v2 (15,583 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `facebook/mask2former-swin-small-ade-semantic`

- Representative repo: https://huggingface.co/facebook/mask2former-swin-small-ade-semantic (15,332 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `stepfun-ai/step-5`

- Representative repo: https://huggingface.co/stepfun-ai/Step-5-Preview (15,281 downloads)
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

## Family `nvidia/eagle2.5`

- Representative repo: https://huggingface.co/nvidia/Eagle2.5-8B (14,858 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: yes

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

### Model card: License section (verbatim)

```text
- The code is released under the Apache 2.0 license as found in the [LICENSE](https://www.apache.org/licenses/LICENSE-2.0) file.
- The pretrained model weights are released under the NSCLv1 license, where user may use for academic or non-profit research purposes only.
- The service is a research preview intended for non-commercial use only, and is subject to the following licenses and terms:
  - Model License of Qwen2.5-7B-Instruct: [Apache-2.0](https://huggingface.co/Qwen/Qwen2.5-7B-Instruct/blob/main/LICENSE)
  - Model License of siglip2-so400m-patch16-512: [Apache-2.0](https://huggingface.co/datasets/choosealicense/licenses/blob/main/markdown/apache-2.0.md)
  - Models are improved using Qwen.
  - Furthermore, users are reminded to ensure that their use of the dataset and checkpoints is in compliance with all applicable laws and regulations.
```

