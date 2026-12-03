# License batch 98 (2026-12-01)

> For each model family below, classify into tiers A-E per 03_license_tiers.md (strict policy: debatable cases take the more conservative tier with a treatment_note). For each, output YAML: family, license_name, tier, conditions (list: mau_cap, attribution, naming_restriction, aup, maas_restriction, region_exclusion, output_use_restriction, copyleft_scope, non_commercial), the verbatim clause (<= 2 sentences) driving each condition, effective use-case verdicts (internal_tool, saas, on_device, finetune_redistribute, api_resale: allowed / conditional / prohibited / unclear), treatment_note, and confidence. Mark anything ambiguous E.

## Family `hcompany/holo1`

- Representative repo: https://huggingface.co/Hcompany/Holo1-3B (876 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

### `LICENSE` (verbatim)
Source: https://huggingface.co/Hcompany/Holo1-3B/blob/main/LICENSE

```text
H Product RESEARCH LICENSE AGREEMENT Release Date: [June 3rd, 2025]

By clicking to agree or by using or distributing any portion or element of the H Product Materials and/or Alibaba Materials, you will be deemed to have recognized and accepted the content of this Agreement, which is effective immediately.

The H Product was “Built with Qwen”. Qwen is licensed under the Qwen RESEARCH LICENSE AGREEMENT, Copyright (c) Alibaba Cloud. All Rights Reserved. The Qwen Research License Agreement is available here: https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct/blob/main/LICENSE (the “Qwen Research License Agreement”). 

Your use, reproduction, distribution, copy and/or modification of Alibaba Cloud Materials is subject to the Qwen Research License Agreement. In case of contradiction between the Qwen Research License Agreement and this Agreement, the Qwen Research License Agreement shall prevail with respect to Alibaba Cloud Materials.  


1. Definitions


   a. This H Product  RESEARCH LICENSE AGREEMENT (this "Agreement") shall mean the terms and conditions for use, reproduction, distribution and modification of the Materials as defined by this Agreement.


   b. "We" (or "Us") shall mean H.AI.


   c. "You" (or "Your") shall mean a natural person or legal entity exercising the rights granted by this Agreement and/or using the Materials for any purpose and in any field of use.


   d. "Third Parties" shall mean individuals or legal entities that are not under common control with us or you.
e. "H Product" shall mean the large language models, and software and algorithms, consisting of trained model weights, parameters (including optimizer states), machine-learning model code, inference-enabling code, training-enabling code, fine-tuning enabling code and other elements of the foregoing distributed by Us, and which are “Built with Qwen”.


   f. "Qwen" shall mean the large language models, and software and algorithms, consisting of trained model weights, parameters (including optimizer states), machine-learning model code, inference-enabling code, training-enabling code, fine-tuning enabling code and other elements of the foregoing distributed by Alibaba Cloud.


   g. "Materials" shall mean, collectively, H.AI's proprietary H Product and Documentation (and any portion thereof) made available under this Agreement, to the exclusion of Alibaba Cloud’s Materials.
"Alibaba Cloud Materials" shall mean, collectively, Alibaba Cloud's proprietary Qwen and Documentation (and any portion thereof) made available under Qwen Research License Agreement.


   h. "Source" form shall mean the preferred form for making modifications, including but not limited to model source code, documentation source, and configuration files.


   i. "Object" form shall mean any form resulting from mechanical transformation or translation of a Source form, including but not limited to compiled object code, generated documentation, and conversions to other media types.


   j. "Non-Commercial" shall mean for research or evaluation purposes only.
k. “Qwen Research License Agreement” shall mean the license agreement governing the use, reproduction, distribution, copy and/or modification of Alibaba Cloud Materials, and available here: https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct/blob/main/LICENSE. 


2. Grant of Rights


   a. You are granted a non-exclusive, worldwide, non-transferable and royalty-free limited license under H.AIs intellectual property or other rights owned by us embodied in the Materials to use, reproduce, distribute, copy, create derivative works of, and make modifications to the Materials FOR NON-COMMERCIAL PURPOSES ONLY.


   b. If you are commercially using the Materials, you shall request a license from us.


3. Redistribution


You may distribute copies or make the Materials, or derivative works thereof, available as part of a product or service that contains any of them, with or without modifications, and in Source or Object form, provided that you meet the following conditions:


   a. You shall give any other recipients of the Materials or derivative works a copy of this Agreement and the Qwen Research License Agreement;


   b. You shall cause any modified files to carry prominent notices stating that you changed the files;


   c. You shall retain in all copies of the Materials that you distribute the following attribution notices within a "Notice" text file distributed as a part of such copies: "Qwen is licensed under the Qwen RESEARCH LICENSE AGREEMENT, Copyright (c) Alibaba Cloud. All Rights Reserved."; and


   d. You may add your own copyright statement to your modifications and may provide additional or different license terms and conditions for use, reproduction, or distribution of your modifications, or for any such derivative works as a whole, provided your use, reproduction, and distribution of the work otherwise complies with the terms and conditions of this Agreement and the Qwen Research License Agreement.


4. Rules of use


   a. The Materials and Alibaba Cloud Materials may be subject to export controls or restrictions in China, the United States or other countries or regions. You shall comply with applicable laws and regulations in your use of the Materials and Alibaba Cloud Materials.


   b. If you use the Materials, Alibaba Cloud Materials or any outputs or results therefrom to create, train, fine-tune, or improve an AI model that is distributed or made available, you shall prominently display “Built with Qwen” or “Improved using Qwen” in the related product documentation.


5. Intellectual Property


   a. We retain ownership of all intellectual property rights in and to the Materials and derivatives made by or for us. Conditioned upon compliance with the terms and conditions of this Agreement and the Qwen Research License Agreement, with respect to any derivative works and modifications of the Materials that are made by you, you are and will be the owner of such derivative works and modifications.


   b. No trademark license is granted to use the trade names, trademarks, service marks, or product names of us, except as required to fulfill notice requirements under this Agreement or as required for reasonable and customary use in describing and redistributing the Materials.


   c. If you commence a lawsuit or other proceedings (including a cross-claim or counterclaim in a lawsuit) against us or any entity alleging that the Materials or any output therefrom, or any part of the foregoing, infringe any intellectual property or other right owned or licensable by you, then all licenses granted to you under this Agreement shall terminate as of the date such lawsuit or other proceeding is commenced or brought.


6. Disclaimer of Warranty and Limitation of Liability


   a. We are not obligated to support, update, provide training for, or develop any further version of the Materials or to grant any license thereto.


   b. THE MATERIALS ARE PROVIDED "AS IS" WITHOUT ANY EXPRESS OR IMPLIED WARRANTY OF ANY KIND INCLUDING WARRANTIES OF MERCHANTABILITY, NONINFRINGEMENT, OR FITNESS FOR A PARTICULAR PURPOSE. WE MAKE NO WARRANTY AND ASSUME NO RESPONSIBILITY FOR THE SAFETY OR STABILITY OF THE MATERIALS AND ANY OUTPUT THEREFROM.


   c. IN NO EVENT SHALL WE BE LIABLE TO YOU FOR ANY DAMAGES, INCLUDING, BUT NOT LIMITED TO ANY DIRECT, OR INDIRECT, SPECIAL OR CONSEQUENTIAL DAMAGES ARISING FROM YOUR USE OR INABILITY TO USE THE MATERIALS OR ANY OUTPUT OF IT, NO MATTER HOW IT’S CAUSED.


   d. You will defend, indemnify and hold harmless us from and against any claim by any third party arising out of or related to your use or distribution of the Materials.


7. Survival and Termination.


   a. The term of this Agreement shall commence upon your acceptance of this Agreement or access to the Materials and will continue in full force and effect until terminated in accordance with the terms and conditions herein.


   b. We may terminate this Agreement if you breach any of the terms or conditions of this Agreement. Upon termination of this Agreement, you must delete and cease use of the Materials and Alibaba Cloud Materials. Sections 6 and 8 shall survive the termination of this Agreement.


8. Governing Law and Jurisdiction.

   a. This Agreement and any dispute arising out of or relating to it will be governed by the laws of France, without regard to conflict of law principles, and the UN Convention on Contracts for the International Sale of Goods does not apply to this Agreement.


   b. The Courts of Paris shall have exclusive jurisdiction over any dispute arising out of this Agreement.


9. Other Terms and Conditions.


   a. Any arrangements, understandings, or agreements regarding the Material not stated herein are separate from and independent of the terms and conditions of this Agreement. You shall request a separate license from us, if you use the Materials in ways not expressly agreed to in this Agreement.


   b. We shall not be bound by any additional or different terms or conditions communicated by you unless expressly agreed.


```

## Family `deepseek-ai/esft-token-summary-lite`

- Representative repo: https://huggingface.co/deepseek-ai/ESFT-token-summary-lite (869 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `mo-thecreator/vit-facial-expression-recognition`

- Representative repo: https://huggingface.co/mo-thecreator/vit-Facial-Expression-Recognition (865 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `sdadas/polish-gpt2-large`

- Representative repo: https://huggingface.co/sdadas/polish-gpt2-large (863 downloads)
- Other repos: none
- HF license tags in family: lgpl
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `deepseek-ai/esft-token-code-lite`

- Representative repo: https://huggingface.co/deepseek-ai/ESFT-token-code-lite (860 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `huihui-ai/deepseek-r1-distill-qwen`

- Representative repo: https://huggingface.co/huihui-ai/DeepSeek-R1-Distill-Qwen-1.5B-abliterated (857 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `deepseek-ai/esft-token-translation-lite`

- Representative repo: https://huggingface.co/deepseek-ai/ESFT-token-translation-lite (846 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `nickmuchi/yolos-small-finetuned-license-plate-detection`

- Representative repo: https://huggingface.co/nickmuchi/yolos-small-finetuned-license-plate-detection (843 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `deepcogito/cogito-v1`

- Representative repo: https://huggingface.co/deepcogito/cogito-v1-preview-llama-3B (841 downloads)
- Other repos: none
- HF license tags in family: llama3.2
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

### Model card: License section (verbatim)

```text
This repository and the model weights are licensed under the [Llama 3.2 Community License Agreement](https://github.com/meta-llama/llama-models/blob/main/models/llama3_2/LICENSE) (Llama models' default license agreement).
```

## Family `deepseek-ai/esft-token-law-lite`

- Representative repo: https://huggingface.co/deepseek-ai/ESFT-token-law-lite (834 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

