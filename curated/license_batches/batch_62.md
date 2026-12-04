# License batch 62 (2026-12-04)

> For each model family below, classify into tiers A-E per 03_license_tiers.md (strict policy: debatable cases take the more conservative tier with a treatment_note). For each, output YAML: family, license_name, tier, conditions (list: mau_cap, attribution, naming_restriction, aup, maas_restriction, region_exclusion, output_use_restriction, copyleft_scope, non_commercial), the verbatim clause (<= 2 sentences) driving each condition, effective use-case verdicts (internal_tool, saas, on_device, finetune_redistribute, api_resale: allowed / conditional / prohibited / unclear), treatment_note, and confidence. Mark anything ambiguous E.

## Family `deepseek-ai/deepseek-vl`

- Representative repo: https://huggingface.co/deepseek-ai/deepseek-vl-1.3b-chat (4,229 downloads)
- Other repos: deepseek-ai/deepseek-vl-7b-chat
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: LICENSE
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `google/recurrentgemma`

- Representative repo: https://huggingface.co/google/recurrentgemma-2b-it (2,882 downloads)
- Other repos: google/recurrentgemma-9b, google/recurrentgemma-2b, google/recurrentgemma-9b-it
- HF license tags in family: gemma
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: yes

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `ai-coustics/rook-multi-speaker`

- Representative repo: https://huggingface.co/ai-coustics/rook-multi-speaker (6,338 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: https://ai-coustics.com/legal/model-license
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `meina/meinamix-v11`

- Representative repo: https://huggingface.co/Meina/MeinaMix_V11 (6,244 downloads)
- Other repos: none
- HF license tags in family: creativeml-openrail-m
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `datalab-to/surya-layout2`

- Representative repo: https://huggingface.co/datalab-to/surya_layout2 (6,229 downloads)
- Other repos: none
- HF license tags in family: openrail
- Current atlas tier (pre-audit): E
- Card license_link: LICENSE
- Gated: no

### `LICENSE` (verbatim)
Source: https://huggingface.co/datalab-to/surya_layout2/blob/main/LICENSE

```text
                   AI PUBS OPEN RAIL-M LICENSE (MODIFIED)

Version 0.1, March 2, 2023 (Modified)
http://licenses.ai/

PLEASE READ THESE TERMS CAREFULLY BEFORE USING THE MODEL OR A DERIVATIVE WORKS OF THE MODEL MADE AVAILABLE IN CONNECTION WITH THESE TERMS.  BY DOWNLOADING, REPRODUCING, DISTRIBUTING OR USING THE MODEL OR A DERIVATIVE WORK OF THE MODEL IN ANY MANNER, YOU (“YOU”) AGREE TO BE BOUND BY THESE TERMS (THE “AGREEMENT”) TO THE EXCLUSION OF ALL OTHER TERMS. YOU REPRESENT AND WARRANT THAT YOU HAVE THE AUTHORITY TO ENTER INTO THIS AGREEMENT; IF YOU ARE ENTERING INTO THIS AGREEMENT ON BEHALF OF AN ORGANIZATION OR ENTITY, REFERENCES TO AND “YOU” IN THIS AGREEMENT, REFER TO THAT ORGANIZATION OR ENTITY. IF YOU DO NOT AGREE TO ALL OF THE FOLLOWING, YOU MAY NOT DOWNLOAD, REPRODUCE, DISTRIBUTE OR USE THE MODEL OR A DERIVATIVE WORK OF THE MODEL IN ANY MANNER. 
 Section  I:  PREAMBLE
This OpenRAIL-M License, as modified, is generally applicable to any machine-learning Model.
The “Open” nomenclature indicates that the licensed Model is be freely accessible to downstream and other users.  The “RAIL” nomenclature indicates that there are use restrictions prohibiting the use of the Model. These restrictions are intended to avoid potential misuse. This License specifies that the  use restrictions in the original License must apply to such derivatives.
NOW THEREFORE, You and Licensor agree as follows:
1. Definitions 
(a) “Complementary Material” means the applicable source code and scripts used to define, run, load, benchmark or evaluate the Model, and used to prepare data for training or evaluation, if any. This includes any accompanying documentation, tutorials, examples, and any related information, if any. Complementary Material is not licensed under this License.
(b) "Contribution" means any work, including the original version of the Model and any modifications or additions to that Model or Derivatives of the Model thereof, that is intentionally submitted to Licensor for inclusion in the Model by the rights owner or by an individual or legal entity authorized to submit on behalf of the rights owner. For the purposes of this definition, “submitted” means any form of electronic, verbal, or written communication sent to the Licensor or its representatives, including but not limited to communication on electronic mailing lists, source code control systems, and issue tracking systems that are managed by, or on behalf of, the Licensor for the purpose of discussing and improving the Model, but excluding communication that is conspicuously marked or otherwise designated in writing by the rights owner as "Not a Contribution." 
(c) "Contributor"  means Licensor and any individual or legal entity on behalf of whom a Contribution has been received by Licensor and subsequently incorporated within the Model.
(d) “Data” means a collection of information and/or content extracted from the dataset used with the Model, including to train, pretrain, or otherwise evaluate the Model. The Data is not licensed under this License. 
(e) “Derivatives of the Model” means all modifications to the Model, works based on the Model, or any other model which is created or initialized by transfer of patterns of the weights, parameters, activations or output of the Model, to the other model, in order to cause the other model to perform similarly to the Model, including - but not limited to - distillation methods entailing the use of intermediate data representations or methods based on the generation of synthetic data by the Model for training the other model.
(f) “Distribution” means any transmission, reproduction, publication, distribution, or other sharing of the Model or Derivatives of the Model to a third party, including providing the Model as a hosted service made available by electronic or other remote means, including but not limited to API-based or web access. 
(g) “Harm” includes but is not limited to physical, mental, psychological, financial and reputational damage, pain, or loss
(h) "License" means the terms and conditions for use, reproduction, and Distribution as defined in this document.
(i) “Licensor” means the rights owner or entity authorized by the rights owner that is granting the License, including the persons or entities that may have rights in the Model and/or distributing the Model.
(j) “Model” means any accompanying machine-learning based assemblies (including checkpoints), consisting of learnt weights, parameters (including optimizer states), corresponding to the model architecture as embodied in the Complementary Material, that have been trained or tuned, in whole or in part on the Data, using the Complementary Material. 
(k) “Output” means the results of operating a Model as embodied in informational content resulting therefrom.
(l) “Third Parties” means individuals or legal entities that are not under common control with Licensor or You.
(m) "You" (or "Your")  means an individual or legal entity exercising permissions granted by this License and/or making use of the Model for whichever purpose and in any field of use, including usage of the Model in an end-use application, including but not limited to a chatbot, translator, or image generator.
                                              Section II:   INTELLECTUAL PROPERTY RIGHTS
Both copyright and patent grants may apply to the Model and Derivatives of the Model. The Model and Derivatives of the Model are subject to additional terms as described in Section III, which shall govern the use of the Model and Derivatives of the Model even in the event Section II is held unenforceable.
2. Grant of Copyright License. Subject to the terms and conditions of this License, each Contributor hereby grants to You a perpetual, worldwide, non-exclusive, no-charge, royalty-free, irrevocable copyright license to reproduce, prepare, publicly display, publicly perform, sublicense, and distribute the Model and Derivatives of the Model.
3. Grant of Patent License. Subject to the terms and conditions of this License and where and as applicable, each Contributor hereby grants to You a perpetual, worldwide, non-exclusive, no-charge, royalty-free, irrevocable (except as stated in this paragraph) patent license to make, have made, use, offer to sell, sell, import, and otherwise transfer the Model and/or Derivatives of the Model where such license applies only to those patent claims licensable by such Contributor that are necessarily infringed by their Contribution(s) alone or by combination of their Contribution(s) with the Model or Derivatives of the Model to which such Contribution(s) was submitted. If You institute patent litigation against any entity (including a cross-claim or counterclaim in a lawsuit) alleging that the Model or Derivative of the Model and/or a Contribution incorporated within the Model or Derivative of the Model constitutes direct or contributory patent infringement, then any patent licenses granted to You under this License for the Model and/or Derivative of the Model shall terminate as of the date such litigation is asserted or filed.
Section III: CONDITIONS OF USAGE, DISTRIBUTION AND REDISTRIBUTION
4. Distribution and Redistribution. You may host the Model or Derivatives of the Model for remote access by Third Parties, including but not limited to  software-as-a-service, reproduce,  or Distribute copies of the Model or Derivatives of the Model thereof in any medium, with or without modifications, provided that You meet the conditions in this Section III:
(a) Use-based restrictions in paragraph 5 MUST be included as an enforceable provision by You in any type of legal agreement (for example, a license) governing the use and/or distribution of the Model or Derivatives of the Model, and You shall give notice to subsequent users You Distribute to, that the Model and Derivatives of the Model are subject to paragraph 5; 
(b) You must give any Third Party recipients of the Model or Derivatives of the Model a copy of this License; 
(c) You must cause any modified files to carry prominent notices stating that You changed the files; and
(d) You must retain all copyright, patent, trademark, and attribution notices excluding those notices that do not pertain to any part of the Model or  Derivatives of the Model.
You may add Your own copyright statement to Your modifications and may provide additional or different license terms and conditions, consistent with paragraph 4.a., for use, reproduction, or Distribution of Your modifications, or for any such Derivatives of the Model as a whole, provided Your use, reproduction, and Distribution of the Model otherwise complies with the conditions stated in this License.
5. Use-based restrictions. The restrictions set forth in Attachment A are considered Use-based restrictions. Accordingly, You cannot use the Model or the Derivatives of the Model in violation of such restrictions. You may use the Model subject to this License, including only for lawful purposes and in accordance with the License. Use may include creating any content with, fine-tuning, updating, running, training, evaluating and/or re-parametrizing the Model. You shall require all of Your users who use the Model or a Derivative of the Model to comply with the terms of this paragraph 5. 
6.  The Output You Generate. Except as set forth herein, Licensor claims no rights in the Output You generate using the Model. You are solely responsible for the Output you generate and its subsequent uses. No use of the Output can contravene any provision as stated in the License. 
7.  Attribution.  In connection with any Output, or use of Distribution of any Model or Derivatives of the Model, You agree to give appropriate credit and attribution to Licensor, provide a link to the original Model or Derivatives of the Model, provide a copy of this License, and identify any changes You have made to the Model or Derivatives of the Model (collectively, the “Attribution”).  The Attribution must not suggest endorsement by any Licensor.  
8.  Share-a-Like.  As a condition to the license and authorizations herein, You agree to apply this License (to the exclusion of all others) to any and all copies of the Model, Derivatives of the Model, any changes or improvements to the Model or Derivatives of the Model, and to the Output and any derivatives, changes or improvements to or of the Output.
Section IV: OTHER PROVISIONS
9. Updates and Runtime Restrictions. To the maximum extent permitted by law, Licensor reserves the right to restrict (remotely or otherwise) usage of the Model in violation of this License, update the Model through electronic means, or cause modification to the Output resulting from updates to the Model based. 
10. Trademarks and related. Nothing in this License permits You to make use of Licensors’ trademarks, trade names, logos or to otherwise suggest endorsement or misrepresent the relationship between the parties; and any rights not expressly granted herein are reserved by the Licensors.
11. Disclaimer of Warranty. Unless required by applicable law or agreed to in writing, Licensor provides the Model (and each Contributor provides its Contributions) on an "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied, including, without limitation, any warranties or conditions of TITLE, NON-INFRINGEMENT, MERCHANTABILITY, or FITNESS FOR A PARTICULAR PURPOSE. You are solely responsible for determining the appropriateness of using or redistributing the Model and Derivatives of the Model, and assume any risks associated with Your exercise of permissions under this License.
12. Limitation of Liability. In no event and under no legal theory, whether in tort (including negligence), contract, or otherwise, unless required by applicable law (such as deliberate and grossly negligent acts) or agreed to in writing, shall any Contributor be liable to You for damages, including any direct, indirect, special, incidental, or consequential damages of any character arising as a result of this License or out of the use or inability to use the Model (including but not limited to damages for loss of goodwill, work stoppage, computer failure or malfunction, or any and all other commercial damages or losses), even if such Contributor has been advised of the possibility of such damages.
13. Accepting Warranty or Additional Liability. While Distributing the Model or Derivatives of the Model, You may choose to charge a fee in exchange for support, warranty, indemnity, or other obligations and/or rights consistent with this License. However, in accepting such obligations, You may act only on Your own behalf and on Your sole responsibility, not on behalf of any other Contributor or Licensor, and only if You agree to indemnify, defend, and hold each Contributor and the Licensor harmless for any liability incurred by, or claims asserted against, such Contributor or Licensor by reason of your accepting any such warranty or additional liability.
14. If any provision of this License is held to be invalid, illegal or unenforceable, the remaining provisions shall be unaffected thereby and remain valid as if such provision had not been set forth herein.
END OF TERMS AND CONDITIONS

 Attachment A
USE RESTRICTIONS
As conditions to the Licenses set forth in this Agreement, You agree not to use, reproduce, modify, create or Distribute the Model, Derivatives of the Model, or Output (collectively, “Use”)  in any of the following ways:
1. Legal: 
(a) In any way that violates any applicable national, federal, state, local or international law or regulation; or
(b) to directly or indirectly infringe or misappropriate any third party intellectual property rights (including those of Licensor or any Contributor)
2. Commercial:
(a) for any purpose if You (your employer, or the entity you are affiliated with) generated more than five million US Dollars ($5,000,000) in gross revenue in the prior year, except where Your Use is limited to personal use or research purposes; 
(b) for any purpose if You (your employer, or the entity you are affiliated with) has raised more than five million US dollars ($5,000,000) in total equity or debt funding from any source, except where Your Use is limited to personal use or research purposes; or
(c)  for any purpose if You (your employer, or the entity you are affiliated with) provides or otherwise makes available any product or service that competes with any product or service offered by or made available by Licensor or any of its affiliates.
Commercial and broader use licenses may be available from Licensor at the following URL: https://www.datalab.to/
```

### Model card: License section (verbatim)

```text
Released under the AI Pubs OpenRAIL-M license (see `LICENSE`) — the same
license as the [surya-ocr-2](https://huggingface.co/datalab-to/surya-ocr-2)
model weights.
```

## Family `retro-diffusion/rd-flow-64`

- Representative repo: https://huggingface.co/Retro-Diffusion/rd-flow-64 (6,207 downloads)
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

## Family `kyutai/hibiki-zero`

- Representative repo: https://huggingface.co/kyutai/hibiki-zero-3b-pytorch-bf16 (6,172 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `uminosachi/realisticvisionv51-v51vae-inpainting`

- Representative repo: https://huggingface.co/Uminosachi/realisticVisionV51_v51VAE-inpainting (6,124 downloads)
- Other repos: none
- HF license tags in family: creativeml-openrail-m
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `nvidia/mambavision-t`

- Representative repo: https://huggingface.co/nvidia/MambaVision-T-1K (6,124 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: LICENSE
- Gated: no

### `LICENSE` (verbatim)
Source: https://huggingface.co/nvidia/MambaVision-T-1K/blob/main/LICENSE

```text
Copyright (c) 2024, NVIDIA Corporation. All rights reserved.

Nvidia Source Code License-NC

1. Definitions

“Licensor” means any person or entity that distributes its Work.

“Work” means (a) the original work of authorship made available under this license, which may include software, documentation,
or other files, and (b) any additions to or derivative works  thereof  that are made available under this license.

The terms “reproduce,” “reproduction,” “derivative works,” and “distribution” have the meaning as provided under U.S. 
copyright law; provided, however, that for the purposes of this license, derivative works shall not include works that 
remain separable from, or merely link (or bind by name) to the interfaces of, the Work.

Works are “made available” under this license by including in or with the Work either (a) a copyright notice referencing 
the applicability of this license to the Work, or (b) a copy of this license.

2. License Grant

2.1 Copyright Grant. Subject to the terms and conditions of this license, each Licensor grants to you a perpetual, 
worldwide, non-exclusive, royalty-free, copyright license to use, reproduce, prepare derivative works of, publicly 
display, publicly perform, sublicense and distribute its Work and any resulting derivative works in any form.

3. Limitations

3.1 Redistribution. You may reproduce or distribute the Work only if (a) you do so under this license, (b) you include a 
complete copy of this license with your distribution, and (c) you retain without modification any copyright, patent, 
trademark, or attribution notices that are present in the Work.

3.2 Derivative Works. You may specify that additional or different terms apply to the use, reproduction, and distribution
of your derivative works of the Work (“Your Terms”) only if (a) Your Terms provide that the use limitation in Section 3.3
applies to your derivative works, and (b) you identify the specific derivative works that are subject to Your Terms. 
Notwithstanding Your Terms, this license (including the redistribution requirements in Section 3.1) will continue to apply 
to the Work itself.

3.3 Use Limitation. The Work and any derivative works thereof only may be used or intended for use non-commercially. 
Notwithstanding the foregoing, NVIDIA Corporation and its affiliates may use the Work and any derivative works commercially. 
As used herein, “non-commercially” means for research or evaluation purposes only.

3.4 Patent Claims. If you bring or threaten to bring a patent claim against any Licensor (including any claim, cross-claim
or counterclaim in a lawsuit) to enforce any patents that you allege are infringed by any Work, then your rights under 
this license from such Licensor (including the grant in Section 2.1) will terminate immediately.

3.5 Trademarks. This license does not grant any rights to use any Licensor’s or its affiliates’ names, logos, or trademarks,
except as necessary to reproduce the notices described in this license.

3.6 Termination. If you violate any term of this license, then your rights under this license (including the grant in Section 2.1)
will terminate immediately.

4. Disclaimer of Warranty.

THE WORK IS PROVIDED “AS IS” WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, EITHER EXPRESS OR IMPLIED, INCLUDING WARRANTIES 
OR CONDITIONS OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE, TITLE OR NON-INFRINGEMENT. YOU BEAR THE RISK OF UNDERTAKING 
ANY ACTIVITIES UNDER THIS LICENSE. 

5. Limitation of Liability.

EXCEPT AS PROHIBITED BY APPLICABLE LAW, IN NO EVENT AND UNDER NO LEGAL THEORY, WHETHER IN TORT (INCLUDING NEGLIGENCE), CONTRACT, 
OR OTHERWISE SHALL ANY LICENSOR BE LIABLE TO YOU FOR DAMAGES, INCLUDING ANY DIRECT, INDIRECT, SPECIAL, INCIDENTAL, OR CONSEQUENTIAL 
DAMAGES ARISING OUT OF OR RELATED TO THIS LICENSE, THE USE OR INABILITY TO USE THE WORK (INCLUDING BUT NOT LIMITED TO LOSS OF GOODWILL, 
BUSINESS INTERRUPTION, LOST PROFITS OR DATA, COMPUTER FAILURE OR MALFUNCTION, OR ANY OTHER DAMAGES OR LOSSES), EVEN IF THE LICENSOR 
HAS BEEN ADVISED OF THE POSSIBILITY OF SUCH DAMAGES.

```

### Model card: License section (verbatim)

```text
[NVIDIA Source Code License-NC](https://huggingface.co/nvidia/MambaVision-T-1K/blob/main/LICENSE)
```

## Family `lykon/dreamshaper-xl-1-0`

- Representative repo: https://huggingface.co/Lykon/dreamshaper-xl-1-0 (6,030 downloads)
- Other repos: none
- HF license tags in family: openrail++
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

