# License batch 24 (2026-12-26)

> For each model family below, classify into tiers A-E per 03_license_tiers.md (strict policy: debatable cases take the more conservative tier with a treatment_note). For each, output YAML: family, license_name, tier, conditions (list: mau_cap, attribution, naming_restriction, aup, maas_restriction, region_exclusion, output_use_restriction, copyleft_scope, non_commercial), the verbatim clause (<= 2 sentences) driving each condition, effective use-case verdicts (internal_tool, saas, on_device, finetune_redistribute, api_resale: allowed / conditional / prohibited / unclear), treatment_note, and confidence. Mark anything ambiguous E.

## Family `facebook/sapiens2-seg`

- Representative repo: https://huggingface.co/facebook/sapiens2-seg-0.4b (19,954 downloads)
- Other repos: facebook/sapiens2-seg-5b, facebook/sapiens2-seg-1b, facebook/sapiens2-seg-0.8b
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: https://github.com/facebookresearch/sapiens2/blob/main/LICENSE.md
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

### Model card: License section (verbatim)

```text
Released under the [Sapiens2 License](https://github.com/facebookresearch/sapiens2/blob/main/LICENSE.md).
```

## Family `ai-growth-lab/patentsberta`

- Representative repo: https://huggingface.co/AI-Growth-Lab/PatentSBERTa (47,788 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `sentence-transformers/msmarco-distilbert-cos-v5`

- Representative repo: https://huggingface.co/sentence-transformers/msmarco-distilbert-cos-v5 (45,787 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `state-spaces/mamba`

- Representative repo: https://huggingface.co/state-spaces/mamba-130m-hf (35,584 downloads)
- Other repos: state-spaces/mamba-2.8b-hf, state-spaces/mamba-370m-hf, state-spaces/mamba-1.4b-hf, state-spaces/mamba-790m-hf
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `internlm/internlm`

- Representative repo: https://huggingface.co/internlm/internlm-chat-7b (43,464 downloads)
- Other repos: internlm/internlm-7b
- HF license tags in family: (none)
- Current atlas tier (pre-audit): B, E
- Card license_link: https://huggingface.co/internlm/internlm2_5-7b-chat#open-source-license
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `onethink/onethinker`

- Representative repo: https://huggingface.co/OneThink/OneThinker-8B (44,007 downloads)
- Other repos: OneThink/OneThinker-SFT-Qwen3-8B
- HF license tags in family: (none), apache-2.0
- Current atlas tier (pre-audit): A, E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `digiplay/majicmix-realistic-v7`

- Representative repo: https://huggingface.co/digiplay/majicMIX_realistic_v7 (43,863 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `katanemo/arch-router`

- Representative repo: https://huggingface.co/katanemo/Arch-Router-1.5B (43,850 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: https://huggingface.co/katanemo/Arch-Router-1.5B/blob/main/LICENSE
- Gated: no

### `LICENSE` (verbatim)
Source: https://huggingface.co/katanemo/Arch-Router-1.5B/blob/main/LICENSE

```text
# KATANEMO COMMUNITY LICENSE AGREEMENT  
**Version Release Date:** April 2, 2026  

This KATANEMO COMMUNITY LICENSE AGREEMENT is based on the Llama 3.2 Community License Agreement (https://www.llama.com/llama3_2/license/), which has been adapted for terms specific to the distribution and use of proprietary Katanemo Materials (defined below) provided by DigitalOcean, LLC.

---

1.Definitions
  a. "Agreement": The terms and conditions for use, reproduction, distribution, and modification of the Katanemo Materials set forth herein.
  b. "Documentation": The specifications, manuals, and documentation accompanying Katanemo Models.
  c. "Licensee" or "you”: The individual or entity entering into this Agreement, including your employer if you are acting on their behalf.
  d. "Katanemo Model(s)": The foundational large language models and model software and algorithms, including machine-learning model code, trained model weights, inference-enabling code, training-enabling code, fine-tuning enabling code and other elements of the foregoing distributed by DigitalOcean at https://huggingface.co/katanemolabs.
  e. "Katanemo Materials": Collectively, Katanemo's proprietary models (including Katanemo Models) and Documentation. 
  f. “DigitalOcean” or "we": DigitalOcean, LLC, a Delaware, USA Corporation.

---

2. 
By clicking "I Accept" below or by using or distributing any portion or element of the Katanemo Materials, you agree to be bound by this Agreement.

---

3. LICENSE RIGHTS AND REDISTRIBUTION
  a. Grant of Rights  
  Subject to Section 4, you are granted a non-exclusive, worldwide, non-transferable, and royalty-free license under DigitalOcean’s intellectual property or other rights owned by DigitalOcean embodied in the Katanemo Materials to:
  - Use, reproduce, distribute, copy, creative derivative works of, and make modifications to the Katanemo Materials, and 
  - Create derivative works based on the Katanemo Materials.
  
  b. Redistribution and Use  
  i. If you distribute the Katanemo Materials or or make available the Katanemo Materials (or any derivative works thereof), or a product or service (including another AI model) that contains any of them, you shall:
  (A) provide a copy of this Agreement with any such Katanemo Materials; and
  (B) prominently display “Built with DigitalOcean” on a related website, user interface, blogpost, about page, or product documentation. If you use the Katanemo Materials or any outputs or results of the Katanemo Materials to create, train, fine tune, or otherwise improve any AI model, which is distributed or made available, you shall also include “DigitalOcean” at the beginning of any such AI model name.
  
 ii. If you receive Katanemo Materials, or any derivative works thereof, from a Licensee as part of an integrated end user product, then Section 4 of this Agreement will not apply to you.

iii. You must retain in all copies of the Katanemo Materials that you distribute the following attribution notice within a “Notice” text file distributed as a part of such copies: “Katanemo Models are licensed under the DigitalOcean Community License, Copyright 2026 DigitalOcean, LLC. All Rights Reserved.”

iv. Your use of the Katanemo Materials must comply with applicable laws and regulations (including trade compliance laws and regulations) and adhere to the Acceptable Use Policy for the Katanemo Materials (available at https://www.digitalocean.com/legal/acceptable-use-policy), which is hereby incorporated by reference into this Agreement.

---

4. ADDITIONAL COMMERCIAL TERMS

If you use, reproduce, modify, distribute, and create derivative works from the Katanemo Materials for commercial purposes, you must obtain a separate commercial license from DigitalOcean, which DigitalOcean may grant to you in its sole discretion, and you are not authorized to exercise any of the rights under this Agreement unless or until DigitalOcean otherwise expressly grants you such rights.

---

5. Disclaimer of Warranty  
UNLESS REQUIRED BY APPLICABLE LAW, THE KATANEMO MATERIALS AND ANY OUTPUT AND RESULTS THEREFROM ARE PROVIDED ON AN “AS IS” BASIS, WITHOUT WARRANTIES OF ANY KIND, AND DIGITALOCEAN DISCLAIMS ALL WARRANTIES OF ANY KIND, BOTH EXPRESS AND IMPLIED, INCLUDING, WITHOUT LIMITATION, ANY WARRANTIES OF TITLE, NON-INFRINGEMENT, MERCHANTABILITY, OR FITNESS FOR A PARTICULAR PURPOSE. YOU ARE SOLELY RESPONSIBLE FOR DETERMINING THE APPROPRIATENESS OF USING OR REDISTRIBUTING THE KATANEMO MATERIALS AND ASSUME ANY RISKS ASSOCIATED WITH YOUR USE OF THE KATANEMO MATERIALS AND ANY OUTPUT AND RESULTS.

---

6. Limitation of Liability  
IN NO EVENT WILL DIGITALOCEAN OR ITS AFFILIATES BE LIABLE UNDER ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, TORT, NEGLIGENCE, PRODUCTS LIABILITY, OR OTHERWISE, ARISING OUT OF THIS AGREEMENT, FOR ANY LOST PROFITS OR ANY INDIRECT, SPECIAL, CONSEQUENTIAL, INCIDENTAL, EXEMPLARY OR PUNITIVE DAMAGES, EVEN IF DIGITALOCEAN OR ITS AFFILIATES HAVE BEEN ADVISED OF THE POSSIBILITY OF ANY OF THE FOREGOING.

---

7. Intellectual Property
  a. Trademarks  
  No trademark licenses are granted under this Agreement, and in connection with the Katanemo Materials, neither DigitalOcean nor you may use any name or mark owned by or associated with the other or any of its affiliates, except as required for reasonable and customary use in describing and redistributing the Katanemo Materials or as set forth in this Section 7(a). DigitalOcean hereby grants you a limited license to use “Katanemo” (the “Mark”) solely as required to comply with the last sentence of Section 3.b.i. You will comply with DigitalOcean’s brand guidelines as may be provided by DigitalOcean. All goodwill arising out of your use of the Mark will inure to the benefit of DigitalOcean.

  b. Ownership  
  Subject to DigitalOcean’s ownership of Katanemo Materials and derivatives made by or for DigitalOcean, with respect to any derivative works and modifications of the Katanemo Materials that are made by you, as between you and DigitalOcean, you are and will be the owner of such derivative works and modifications.

  c. Litigation  
  If you institute litigation or other proceedings against DigitalOcean or any entity (including a cross-claim or counterclaim in a lawsuit) alleging that the Katanemo Materials or Katanemo Model outputs or results, or any portion of any of the foregoing, constitutes infringement of intellectual property or other rights owned or licensable by you, then any licenses granted to you under this Agreement shall terminate as of the date such litigation or claim is filed or instituted. You will indemnify and hold harmless DigitalOcean from and against any claim by any third party arising out of or related to your use or distribution of the Katanemo Materials.

---

8. Term and Termination  
The term of this Agreement will commence upon your acceptance of this Agreement or access to the Katanemo Materials and will continue in full force and effect until terminated in accordance with the terms and conditions herein. DigitalOcean may terminate this Agreement if you are in breach of any term or condition of this Agreement. Upon termination of this Agreement, you shall delete and cease use of the Katanemo Materials. Sections 5, 6, 7.b and 9 shall survive the termination of this Agreement.

---

9. Governing Law and Jurisdiction  
This Agreement is governed by the laws of the State of Colorado, USA without regard to choice of law principles, and the UN Convention on Contracts for the International Sale of Goods does not apply to this Agreement. The courts of Denver County, Colorado, shall have exclusive jurisdiction of any dispute arising out of this Agreement.

```

### Model card: License section (verbatim)

```text
Katanemo Arch-Router model is distributed under the [Katanemo license](https://huggingface.co/katanemo/Arch-Router-1.5B/blob/main/LICENSE).

GitHub: https://github.com/katanemo/arch
```

## Family `theimposterimposters/lustify-v2.0`

- Representative repo: https://huggingface.co/TheImposterImposters/LUSTIFY-v2.0 (43,321 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `chatrlabs/chatrxl-uncensored`

- Representative repo: https://huggingface.co/chatrlabs/ChatrXL-Uncensored (43,252 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: LICENSE
- Gated: no

### `LICENSE` (verbatim)
Source: https://huggingface.co/chatrlabs/ChatrXL-Uncensored/blob/main/LICENSE

```text
CHATR LABS MODEL LICENSE 1.0
Copyright (c) 2026 ChatR Labs. All rights reserved.

1. Grant of Rights

Subject to the terms of this License, ChatR Labs grants you a perpetual,
worldwide, non-exclusive, royalty-free license to use, reproduce, distribute,
modify, and create derivative works of the ChatrXL Uncensored model weights and the
accompanying documentation (together, the "Model"), including for commercial
purposes.

2. Conditions

a. You must retain this License and the NOTICE file in all copies or
   substantial portions of the Model.

b. You must provide recipients of the Model with a copy of this License.

c. If you modify the Model, you must cause the modified files to carry
   prominent notices stating that you changed the files.

d. You may not use the names "Chatr Labs", "ChatrXL Uncensored", or any associated
   names or logos to endorse or promote products derived from the Model
   without prior written permission from ChatR Labs.

3. Acceptable Use

You may not use the Model to:

a. violate any applicable law or regulation;

b. create, distribute, or promote child sexual abuse material;

c. create or distribute non-consensual intimate imagery, or deepfakes of
   real people without their consent;

d. harass, threaten, defame, or intentionally harm any person or group;

e. infringe the intellectual property, privacy, or publicity rights of
   others.

4. No Warranty

THE MODEL IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE, AND NONINFRINGEMENT. YOU BEAR ALL RISK
ARISING FROM YOUR USE OF THE MODEL.

5. Limitation of Liability

IN NO EVENT SHALL CHATR LABS BE LIABLE FOR ANY CLAIM, DAMAGES, OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT, OR OTHERWISE, ARISING
FROM, OUT OF, OR IN CONNECTION WITH THE MODEL OR THE USE OR OTHER DEALINGS
IN THE MODEL.

6. Termination

Your rights under this License terminate automatically if you breach any of
its terms. Upon termination, you must cease all use and distribution of the
Model and destroy any copies you hold.

7. Contact

Licensing questions: hello@chatrlabs.com

```

### `NOTICE` (verbatim)
Source: https://huggingface.co/chatrlabs/ChatrXL-Uncensored/blob/main/NOTICE

```text
ChatrXL Uncensored is released by ChatR Labs.
Copyright (c) 2026 ChatR Labs. All rights reserved.

Base model: Babes by Stable Yogi (SDXL), custom build.
Acquired and relicensed by ChatR Labs.

Licensed under the Chatr Labs Model License 1.0 (see LICENSE).

Model page: https://huggingface.co/chatrlabs/ChatrXL-Uncensored
Code and examples: https://github.com/chatrlabs/ChatrXL-Uncensored
Contact: hello@chatrlabs.com

```

### Model card: License section (verbatim)

```text
Released by **Chatr Labs**.

Distributed under the [Chatr Labs Model License 1.0](./LICENSE). Commercial use and derivative works are permitted; attribution and the acceptable-use terms apply. See [Notice](./Notice) for attribution.

Licensing questions: [hello@chatrlabs.com](mailto:hello@chatrlabs.com)
```

