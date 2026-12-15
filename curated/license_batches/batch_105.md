# License batch 105 (2026-12-15)

> For each model family below, classify into tiers A-E per 03_license_tiers.md (strict policy: debatable cases take the more conservative tier with a treatment_note). For each, output YAML: family, license_name, tier, conditions (list: mau_cap, attribution, naming_restriction, aup, maas_restriction, region_exclusion, output_use_restriction, copyleft_scope, non_commercial), the verbatim clause (<= 2 sentences) driving each condition, effective use-case verdicts (internal_tool, saas, on_device, finetune_redistribute, api_resale: allowed / conditional / prohibited / unclear), treatment_note, and confidence. Mark anything ambiguous E.

## Family `iapp/openthai2.1-asr-edge-20261205`

- Representative repo: https://huggingface.co/iapp/OpenThai2.1-ASR-Edge-20261205 (1,408 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: LICENSE
- Gated: no

### `LICENSE` (verbatim)
Source: https://huggingface.co/iapp/OpenThai2.1-ASR-Edge-20261205/blob/main/LICENSE

```text
# OpenThai Community License

Version 1.1 — 10 December 2026

Licensor: iApp Technology Co., Ltd., 80/359 Moo 3, Soi Klong Luang 26, Phahonyothin Road, Klong Nueng, Klong Luang, Pathum Thani 12120, Thailand ("iApp").

## In short (this summary is not part of the License)

- Anyone may use, copy, change and share the Model for research, teaching, personal use and testing, at no charge. Non-commercial evaluation and testing are also permitted. Large Enterprises may evaluate and test the Model on a non-commercial basis for up to ninety (90) days from their first use.
- Individuals and organisations whose combined Annual Revenue, including the Annual Revenue of their Affiliates, is **USD 10 million a year or less** may also use it commercially, at no charge.
- A Large Enterprise whose Annual Revenue, including the Annual Revenue of its Affiliates, exceeds **USD 10 million a year** must obtain an Enterprise License from iApp before using the Model commercially. The ninety (90)-day period under Section 4.4 applies only if Your Annual Revenue rises above this threshold while You are already using the Model commercially.
- Keep the notices, say what you changed, and pass the Model on under this same License, subject to any applicable third-party licences.
- No warranty.

## 1. Definitions

"License" means this document.

"Model" means the model weights and parameters, configuration, tokenizer, code and documentation that iApp makes available under this License, in any format.

"Derivative" means any model or other work that is based on the Model, including a fine-tuned, quantised, converted, pruned, merged or distilled version of it. A model trained mainly on Outputs in order to reproduce the Model's abilities is a Derivative.

"Output" means text, timestamps and any other data produced by running the Model or a Derivative on an input. An Output is not a Derivative.

"You" means the person or legal entity exercising rights under this License. If You act for an employer or another entity, "You" also means that entity, and You represent and warrant that You are duly authorised to act on behalf of and bind that entity to this License.

"Affiliate" means any entity that controls You, is controlled by You, or is under common control with You, where "control" means owning more than fifty percent of the voting interests or otherwise directing the entity's management.

"Annual Revenue" means the gross revenue from all sources of You and all Your Affiliates together during the twelve months before the day in question, converted to United States dollars at an exchange rate published by the Bank of Thailand on the last business day of those twelve months, calculated on a consolidated basis and excluding transactions between You and Your Affiliates. For the avoidance of doubt, Annual Revenue shall be calculated before deduction of expenses and costs. For a government body, a public institution, a non-profit organisation or any other organisation that is funded mainly by a budget rather than by revenue, Annual Revenue means its total budget or its total expenditure for those twelve months, whichever is larger.

"Large Enterprise" means a person or entity whose Annual Revenue is more than ten million United States dollars (USD 10,000,000).

"Commercial Use" means any use of the Model or a Derivative in or for a business, trade or other activity carried on for revenue or commercial advantage. It includes use inside any organisation's own operations, including those of a government body, a public institution or a non-profit organisation, and use in a product or service offered to others, whether or not a fee is charged for it. A use that is Non-Commercial Use is not Commercial Use.

"Non-Commercial Use" means use for research, teaching, personal purposes, or evaluation and testing that does not serve production work or support any business or commercial activity. Evaluation and testing by a Large Enterprise is Non-Commercial Use for at most ninety (90) days from its first use of the Model. For the purposes of this definition, the ninety (90)-day period shall commence on the first use of the Model by You or any of Your Affiliates and shall not restart by reason of any subsequent use by another Affiliate or any update, modification, replacement or Derivative of the same Model. Upon expiry of such period, any continued evaluation or testing by a Large Enterprise shall constitute Commercial Use for the purposes of this License.

"Enterprise License" means a separate written agreement with iApp that permits use beyond this License.

## 2. Copyright licence

Subject to this License, iApp grants You a perpetual, worldwide, non-exclusive, no-charge, royalty-free licence to use, reproduce, modify, prepare Derivatives of, publicly display, publicly perform and distribute the Model and Derivatives, but only to the extent that iApp owns or is authorised to license the relevant rights in the Model. iApp may end this licence only as Section 10 provides.

Except for the rights expressly granted under this License, iApp reserves all rights in and to the Model to the extent owned or controlled by iApp. No rights are granted by implication, estoppel or otherwise.

## 3. Patent licence

Subject to this License, iApp grants You a perpetual, worldwide, non-exclusive, no-charge, royalty-free patent licence to make, use, offer to sell, sell, import and otherwise transfer the Model, limited to patent claims that iApp can license and that the Model necessarily infringes. If You start patent litigation against anyone alleging that the Model infringes a patent, the patent licences granted to You for the Model end on the day the litigation is filed. For the avoidance of doubt, the termination of the patent licences under this paragraph shall not apply to any cross-claim or counterclaim brought solely in defence of a patent infringement claim first brought against You.

## 4. Commercial use and the revenue threshold

4.1 Non-Commercial Use is permitted to everyone.

4.2 Commercial Use is permitted, at no charge, to any person or entity that is not a Large Enterprise.

4.3 Subject to Section 4.4, a Large Enterprise must enter into and maintain a valid Enterprise License with iApp before any Commercial Use of the Model or a Derivative.

4.4 If Your Annual Revenue rises above the threshold while You use the Model or a Derivative commercially, You may continue such Commercial Use for a period not exceeding ninety (90) days from the date on which Your Annual Revenue first exceeds the threshold. If You have not entered into an Enterprise License by the expiry of such period, You must immediately cease all Commercial Use of the Model and any Derivative.

4.5 Running the Model or a Derivative for one Large Enterprise, inside its systems or in a deployment dedicated to it, is Commercial Use by that Large Enterprise, whoever operates it. Offering Your own product or service to many customers is Your use, even when some customers are Large Enterprises.

4.6 This License places no restriction on Outputs that were produced in compliance with it. iApp claims no rights in Outputs as between iApp and You. For the avoidance of doubt, nothing in this Section shall be construed as granting You any rights in third-party materials, personal data or other materials incorporated into or reflected in any Output, or as relieving You of any obligation to comply with applicable laws.

4.7 Enterprise License enquiries: sale@iapp.co.th.

4.8 You shall maintain records reasonably sufficient to verify Your Annual Revenue and, upon iApp's reasonable written request, provide a written certification and supporting documentation reasonably necessary to verify whether You meet the requirements for Commercial Use under this License.

Any information provided under this Section shall be treated as confidential by iApp and used solely for the purpose of verifying Your eligibility under this License, except where disclosure is required by applicable law.

## 5. Redistribution

You may distribute the Model or Derivatives, changed or unchanged, in any format, if You meet all of these conditions:

(a) You give every recipient a copy of this License and any applicable third-party licences and notices accompanying the Model or Derivative.

(b) Every recipient receives the Model or Derivative under this License, subject to the applicable third-party licences as set out in Section 6. You may add terms for Your own additions, but they may not remove, weaken or contradict any part of this License, in particular Section 4. Nothing in this Section shall restrict any rights granted to recipients under the applicable third-party licences in respect of the relevant third-party materials.

(c) You keep all copyright, patent, trademark, attribution and third-party notices that came with the Model, including the contents of any NOTICE file.

(d) A Derivative carries a clear statement that You changed the Model, and its documentation says: "Based on [name of the Model] made available by iApp Technology Co., Ltd. under the OpenThai Community License 1.1. Modified by [name of the party making the modifications]."

A person who only uses a service that You host does not receive the Model or any Derivative solely by reason of using such service, provided that no copy of the Model or Derivative is made available to such person.

## 6. Third-party materials

The Model may contain or be built on materials from others, such as a base model. Those materials are identified in the NOTICE file together with their own applicable licences. Those licences continue to govern the relevant third-party materials and any modifications or derivative works thereof, to the extent required by the applicable third-party licences, and nothing here limits rights they give You.

## 7. Names and marks

This License gives no right to use the names "OpenThai", "Chinda" or "iApp", or any logo of iApp, except to state the origin of the Model as Section 5(d) requires. You may not suggest that iApp endorses Your Derivative, product or service.

## 8. Lawful use

You are responsible for Your use of the Model and of Outputs, including compliance with the laws that apply to recording, transcribing and processing speech and personal data. You shall ensure that You have all rights, permissions and lawful bases required to submit any input to the Model and to use or distribute any Output. Nothing in this License shall exclude or transfer any obligation imposed on iApp or You under applicable law. Where iApp processes Personal Data on Your behalf in connection with a separate service, the parties shall enter into a separate data processing agreement where required by applicable law.

## 9. No warranty; limitation of liability

Unless the law requires otherwise or iApp has agreed in writing, the Model is provided "AS IS", WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, express or implied, including warranties of title, non-infringement, merchantability, accuracy and fitness for a particular purpose. You alone decide whether the Model is suitable for Your use and You bear the risks of using it.

To the fullest extent the law allows, iApp and its contributors are not liable to You for any direct, indirect, special, incidental or consequential damages arising from this License or from the use of, or inability to use, the Model or Outputs, even if told that such damages were possible. Nothing in this Section shall exclude or limit any liability to the extent that such exclusion or limitation is prohibited by applicable law, including liability arising from fraud or gross negligence under Section 373 of the Thai Civil and Commercial Code.

## 10. Termination

10.1 If You breach this License and do not cure the breach within thirty (30) days after iApp notifies You, Your rights under it end. Notwithstanding the foregoing, iApp may immediately suspend Your rights to use or distribute the Model or any Derivative by written notice where reasonably necessary to prevent continued unauthorised Commercial Use or distribution, or where the breach is incapable of remedy.

10.2 When Your rights end, You must stop using and distributing the Model and Derivatives and promptly delete or destroy all copies of the Model and Derivatives in Your possession or control, including copies stored in Your systems or backups, to the extent reasonably practicable, except to the extent that retention is required by applicable law. Recipients who received them from You in accordance with this License keep their rights as long as they comply with this License.

10.3 Sections 1, 4.6, 6, 7, 8, 9, 10 and 11 survive termination.

## 11. General

11.1 iApp may publish new versions of this License. You may keep using the Model under the version it was released under.

11.2 This License is governed by the laws of Thailand, and the courts of Thailand have jurisdiction over disputes arising from it.

11.3 If any part of this License cannot be enforced, the rest remains in force. A failure by iApp to enforce a right is not a waiver of it.

11.4 Nothing in this License stops You and iApp from making a separate agreement. In the event of any conflict between this License and such separate agreement, the terms of the separate agreement shall prevail solely to the extent of such conflict and in respect of the Model or use expressly covered by that separate agreement.

```

### `NOTICE` (verbatim)
Source: https://huggingface.co/iapp/OpenThai2.1-ASR-Edge-20261205/blob/main/NOTICE

```text
OpenThai2.1 ASR Edge
Copyright 2026 iApp Technology Co., Ltd.

Released under the OpenThai Community License, version 1.1 (see LICENSE).
Enterprise License enquiries: sale@iapp.co.th

This model was trained by iApp from random weights. It has no base model and contains no third-party weights.

Third-party materials used to build and run it. Each stays under its own licence, and nothing in the OpenThai
Community License limits the rights those licences give.

1. NVIDIA NeMo Speech (https://github.com/NVIDIA-NeMo/Speech), Copyright NVIDIA Corporation, Apache License 2.0.
   The network (a FastConformer encoder with a TDT head and a CTC head, class EncDecHybridRNNTCTCBPEModel) was
   trained with NeMo, and the .nemo file loads with it. NeMo is not redistributed here.
   onnx/edge_onnx.py re-implements NeMo's log-mel features and its greedy TDT decoding in NumPy so that the ONNX
   files run without PyTorch.

2. SentencePiece (https://github.com/google/sentencepiece), Apache License 2.0. The tokenizer model inside the
   .nemo file and in onnx/tokenizer.model was trained with it.

3. ONNX Runtime (https://github.com/microsoft/onnxruntime), MIT License. Used by onnx/edge_onnx.py; not
   redistributed here.

Training data is described in README.md. No training audio and no training transcripts are redistributed here.
benchmark/ holds this model's own outputs on public test sets (file names and output text only).

```

## Family `tiiuae/falcon3-mamba`

- Representative repo: https://huggingface.co/tiiuae/Falcon3-Mamba-7B-Instruct (784 downloads)
- Other repos: tiiuae/Falcon3-Mamba-7B-Base
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: https://falconllm.tii.ae/falcon-terms-and-conditions.html
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `hippotes/ace-music-v1-flash-comfyui`

- Representative repo: https://huggingface.co/Hippotes/ACE-Music-V1-Flash-ComfyUI (1,399 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: https://huggingface.co/ACE-Music/ACE-Music-V1-Flash/blob/main/LICENSE
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `infgrad/stella-large-zh-v2`

- Representative repo: https://huggingface.co/infgrad/stella-large-zh-v2 (1,375 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `xenova/llama2.c-stories110m`

- Representative repo: https://huggingface.co/Xenova/llama2.c-stories110M (1,365 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `dealignai/kimi-k3.1-pro-cyber-jangt`

- Representative repo: https://huggingface.co/dealignai/Kimi-K3.1-Pro-CYBER-JANGT (1,363 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: LICENSE
- Gated: no

### `LICENSE` (verbatim)
Source: https://huggingface.co/dealignai/Kimi-K3.1-Pro-CYBER-JANGT/blob/main/LICENSE

```text
## License — DealignAI Community Model License v0.3

Copyright © 2026 Eric Jinho Jang (DealignAI), solely with respect to the DealignAI Contributions described below. Upstream copyright: Baidu, Inc. and its licensors.

**You may download, modify, redistribute and use this model personally or within your own business, subject to the terms below and the upstream license. This public license does not permit providing hosted inference to third parties, whether paid or free.**

### 1. Licensor and covered materials

"Licensor" means **Eric Jinho Jang, operating as DealignAI**. Licensing contact: **eric@dealign.ai**.

"You" means the individual or single legal entity exercising permissions under this License. Common ownership does not automatically include separate affiliates.

"DealignAI Contributions" means the modifications and accompanying materials identified in the release record below for which Licensor controls the applicable rights. It excludes unchanged upstream materials, independently created downstream additions and model outputs. Identifying a contribution does not create rights that do not otherwise exist.

"Covered Model" means the identified release, and any further adaptation, only to the extent it incorporates DealignAI Contributions subject to rights Licensor controls. This includes fine-tunes, ablated variants, adapters, quantizations, conversions and merges to that extent. Renaming or changing a format does not remove applicable conditions. Similar behavior alone does not establish incorporation.

"Upstream Materials" means Baidu's base model and other third-party weights, code, documentation and materials supplied with or incorporated into the release. Their respective licenses continue to apply.

### 2. Permitted uses

Subject to this License and applicable upstream terms, Licensor grants You a worldwide, nonexclusive, royalty-free license under the rights Licensor controls in the DealignAI Contributions to:

- Download, copy, run, study, research, evaluate and benchmark the Covered Model.
- Use it personally and for internal business activities, including paid coding, analysis and professional work.
- Modify, fine-tune, ablate, quantize, convert, create adapters for and merge it.
- Redistribute it, with or without a fee, subject to Section 5.
- Use outputs from permitted activities commercially, subject to Section 7.

These permissions do not include operating a Hosted Model Service. Rights not expressly granted are reserved. No rights beyond Licensor's authority are implied.

### 3. Hosted inference rights are reserved

A "Hosted Model Service" is a deployment through which persons other than You can submit prompts, inputs, requests or processing jobs, directly or through an application or intermediary, and receive inference results from a Covered Model. Access solely on Your behalf under Section 4 is excluded.

**This public License grants no permission to operate, sell, resell, sublicense access to or otherwise provide a Hosted Model Service.**

This reservation applies to APIs, chatbots, bots, batch inference, public demonstrations, white-label services, model routers, marketplace inference and inference embedded in a customer-facing product or workflow. It applies whether access is paid, free, promotional, subscription-based or advertising-supported. Academic or research purposes do not create an exception for an endpoint accepting outside requests.

Serving outputs without providing weights does not avoid this reservation. Neither redistribution nor further modification grants hosted-service rights in incorporated DealignAI Contributions.

Any hosted-service permission must arise under an applicable separate written agreement with the party authorized to grant it. This public License does not grant, amend, supersede, terminate or expand rights under any existing separate written agreement. It does not offer hosting rights inconsistent with an existing exclusive grant. No upstream hosting or commercial permission substitutes for necessary permission concerning DealignAI Contributions, and no DealignAI permission waives upstream obligations.

### 4. Internal deployments, contractors and finished work

You may run the Covered Model on Your own or rented hardware, including cloud infrastructure, for otherwise permitted personal, research or internal business use.

Your employees and contractors may access that deployment solely to perform work on Your behalf. Infrastructure providers may install, operate and maintain it solely on Your behalf, provided they do not independently offer others access to that deployment. Paying for infrastructure or such work does not by itself make the arrangement a Hosted Model Service.

A separate affiliate may obtain its own compliant copy for its own permitted activities. Access to Your deployment is permitted under this Section only when the affiliate acts solely on Your behalf, rather than for its independent business activities.

You may use the model internally to produce finished client deliverables, such as software, reports or analysis, and charge for that work. A client commissioning a finished professional deliverable does not by itself receive hosted model access. This permission does not extend to giving clients an interface, integration or service for submitting inference requests or processing jobs and receiving results. Delayed delivery or human review alone does not exempt an inference service.

### 5. Redistribution

When redistributing a Covered Model or incorporated DealignAI Contributions, You must:

1. Include this License, its original release record, and the applicable complete upstream licenses and required notices.
2. Preserve applicable copyright, permission and attribution notices, and identify DealignAI as the source of the DealignAI Contributions with a link to the original release.
3. Clearly identify Your material changes and their authorship, without attributing them to Licensor or Baidu.
4. Preserve this License for the incorporated DealignAI Contributions, including the hosting reservation. Do not represent that recipients receive broader rights from Licensor.

Recipients obtain permissions in the DealignAI Contributions directly from Licensor under this License. You may license Your own additions separately, but cannot remove conditions applying to incorporated DealignAI Contributions or Upstream Materials. Your additions are not assigned to Licensor by this License.

Publishing downloadable weights does not waive the hosting reservation. Attribution must not suggest endorsement by Licensor, DealignAI or Baidu.

### 6. Upstream rights and Baidu conditions

The upstream basis of this release is [baidu/ERNIE-5.5-Flash-Preview](https://huggingface.co/baidu/ERNIE-5.5-Flash-Preview), distributed by Baidu under the **Apache License, Version 2.0**. The upstream LICENSE must be preserved alongside any redistribution of the Covered Model, and all of its conditions continue to apply to the Upstream Materials.

You must comply with the Apache-2.0 terms in addition to this License. Among other things, Apache-2.0 requires You to:

- Preserve upstream copyright, patent, trademark and attribution notices in copies or substantial portions.
- If You modify the upstream work, carry prominent notices in modified files stating that You changed them.
- Include a copy of the Apache-2.0 License in any redistribution of upstream source form or substantial portions.
- Retain any `NOTICE` text file supplied with the upstream work and include its contents in derivative-work NOTICE files where applicable.

The Apache-2.0 upstream grant permits commercial use of the Upstream Materials independent of this License, subject only to Apache-2.0's own conditions. This License does not restrict rights You have under Apache-2.0 to the Upstream Materials themselves; it governs only the DealignAI Contributions. The hosting reservation in Section 3 applies solely to the DealignAI Contributions; it does not restrict Hosted Model Service operation of unmodified Upstream Materials under Apache-2.0.

Licensor claims no ownership of Baidu's base weights and does not revoke independently granted upstream permissions. This License does not restrict independently obtained upstream models, independent adaptations without licensed DealignAI Contributions, or rights available under applicable law.

### 7. Outputs and names

Licensor claims no ownership of outputs solely because the Covered Model generated them. You may use and commercialize outputs from permitted use, subject to applicable law, upstream terms and third-party rights. This does not establish copyrightability or grant rights in copied protected material appearing in an output.

Outputs alone do not bring an independently trained model under this License. Receiving outputs rather than weights does not authorize hosted inference.

No trademark rights are granted beyond the limited use needed for required attribution and accurate identification of origin. No endorsement is implied.

### 8. Termination and cure

This License continues while You comply. Licensor may terminate Your rights under it for a material breach not remedied within 30 days after You receive written notice identifying the breach.

Upon termination, stop exercising the granted rights in the affected DealignAI Contributions. Independently granted upstream rights and the rights of compliant downstream recipients remain unaffected. This cure provision does not modify upstream remedies or any separate agreement.

Upstream-rights protections, ownership provisions, disclaimers, liability limits and protection of compliant recipients survive as applicable; survival does not continue a terminated permission.

### 9. Disclaimer and liability

To the fullest extent permitted by law, the Covered Model and DealignAI Contributions are provided **"AS IS," without warranties or conditions of any kind**, including accuracy, merchantability, fitness for a particular purpose, title and noninfringement. You are responsible for evaluating the model and its results.

To the fullest extent permitted by law, Licensor is not liable for damages arising from use, modification, distribution or inability to use the Covered Model or DealignAI Contributions, whether in contract, tort or otherwise. This does not exclude liability that applicable law prohibits excluding. Applicable upstream disclaimers remain in effect.

### 10. Versions and effect

A later license or release notice does not retroactively change the terms applicable to a copy previously received under this version. Changes or additional permissions require an authorized written agreement and remain subject to existing agreements and upstream rights.

This License states permissions and conditions within Licensor's authority; it does not deem mere website visitation to constitute contractual assent. If a provision is unenforceable, the remainder continues to the extent permitted by law. No governing law or forum is selected here.

This hosting-restricted license is not represented as an OSI-approved open-source license, Apache License, MIT License or SPDX-approved license.

### Release record

| Field | Entry |
|---|---|
| Licensor | Eric Jinho Jang (DealignAI) |
| Licensing contact | eric@dealign.ai |
| DealignAI model name | ERNIE-5.5-Flash-Preview-UNCENSORED-MXFP4 |
| DealignAI release URL | https://huggingface.co/dealignai/ERNIE-5.5-Flash-Preview-UNCENSORED-MXFP4 |
| DealignAI Contributions | Modifications to upstream model weights and the accompanying model card |
| Not covered by this License | Unchanged upstream weights, tokenizer, upstream code, runtime and model outputs |
| Upstream model | https://huggingface.co/baidu/ERNIE-5.5-Flash-Preview |
| Upstream license | Apache License, Version 2.0 |
| Upstream license location | https://huggingface.co/baidu/ERNIE-5.5-Flash-Preview/blob/main/LICENSE |

```

### `LICENSE.upstream` (verbatim)
Source: https://huggingface.co/dealignai/Kimi-K3.1-Pro-CYBER-JANGT/blob/main/LICENSE.upstream

```text
Kimi K3.1-Pro License

Copyright (c) 2026 Moonshot AI

Permission is hereby granted, free of charge, to any person (the "Licensee")
obtaining a copy of this software — including the model weights, parameters,
configuration files, inference and training code, and associated documentation
(collectively, the "Software") — to deal in the Software without restriction.
This includes, without limitation, the rights to use, copy, modify, merge,
publish, distribute, sublicense, and/or sell copies of the Software; to run,
deploy, fine-tune, or otherwise modify the Software and create derivative works
from it; and to permit persons to whom the Software is furnished to do so, in
each case subject to the following conditions:

1. The above copyright notice and this permission notice shall be included in
all copies or substantial portions of the Software. Licensee's use of the
Software must comply with applicable laws and regulations.

2. "Model as a Service" means giving a third party access to language model
inference or fine-tuning (e.g., via API) in a manner that allows such third
party to exercise meaningful control over the inputs, parameters, or training
data. This does not include (a) end-user products with model capabilities solely
embedded within specific features or harnesses, or (b) mere relaying of requests
to models hosted by others.

If the Licensee or any of its affiliates operates a Model as a Service business,
and the aggregate revenue of the Licensee and its affiliates exceeds 20 million
US dollars (or the equivalent in other currencies) in total over any consecutive
12 months, the Licensee must enter into a separate agreement with Moonshot AI
before using the Software or its derivative works for any commercial purpose. 

3. If the Software (or any derivative works thereof) is used for any of the
Licensee's commercial products or services that have more than 100 million
monthly active users, or more than 20 million US dollars (or equivalent in other
currencies) in monthly revenue, "Kimi K3.1-Pro" must be prominently displayed on the
user interface of such product or service.

4. The requirements set forth in Sections 2 and 3 do not apply to: (a) internal
use of the Software, defined as any use that does not make the Software, its
outputs, or its underlying capabilities available to third parties; or (b) any
use of the Software accessed through Moonshot AI's official products or
certified inference partners.

5. THE SOFTWARE AND ANY OUTPUT AND RESULTS THEREFROM ARE PROVIDED ON AN “AS IS”
BASIS, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT
LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE
AND NONINFRINGEMENT. IN NO EVENT SHALL MOONSHOT AI OR ITS AFFILIATES OR
COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER
IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN
CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.

For any questions regarding this license, please contact <license@moonshot.ai>.
```

### Model card: License section (verbatim)

```text
Released under the **DealignAI Community License v0.3** (`LICENSE`), inheriting upstream terms from the [Kimi K3.1-Pro License](LICENSE.upstream).
```

## Family `guoyww/animatediff-sparsectrl-rgb`

- Representative repo: https://huggingface.co/guoyww/animatediff-sparsectrl-rgb (1,353 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `drbaph/breeze-tts-2-comfyui`

- Representative repo: https://huggingface.co/drbaph/Breeze-TTS-2-comfyui (1,352 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: https://huggingface.co/BreezeBlue/Breeze-TTS-2/blob/main/LICENSE
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

### Model card: License section (verbatim)

```text
- **Weights**: the Breeze TTS 2 model weights, these derivative files, and self-hosted outputs are
  governed by the BreezeBlue Research and Non-Commercial License (see `license_link`). Commercial
  use requires written authorization from RESONIA, INC.
- **Node-pack code**: [ComfyUI-Breeze-TTS-2](https://github.com/saganaki22/ComfyUI-Breeze-TTS-2)
  is Apache-2.0. The Breeze TTS source code is also Apache-2.0.
```

## Family `xtuner/llava-llama-3`

- Representative repo: https://huggingface.co/xtuner/llava-llama-3-8b-v1_1-transformers (1,254 downloads)
- Other repos: xtuner/llava-llama-3-8b-v1_1
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `nvidia/segformer-b4-finetuned-cityscapes-1024-1024`

- Representative repo: https://huggingface.co/nvidia/segformer-b4-finetuned-cityscapes-1024-1024 (1,328 downloads)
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

