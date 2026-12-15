# License batch 100 (2026-12-15)

> For each model family below, classify into tiers A-E per 03_license_tiers.md (strict policy: debatable cases take the more conservative tier with a treatment_note). For each, output YAML: family, license_name, tier, conditions (list: mau_cap, attribution, naming_restriction, aup, maas_restriction, region_exclusion, output_use_restriction, copyleft_scope, non_commercial), the verbatim clause (<= 2 sentences) driving each condition, effective use-case verdicts (internal_tool, saas, on_device, finetune_redistribute, api_resale: allowed / conditional / prohibited / unclear), treatment_note, and confidence. Mark anything ambiguous E.

## Family `llava-hf/llama3-llava-next`

- Representative repo: https://huggingface.co/llava-hf/llama3-llava-next-8b-hf (1,728 downloads)
- Other repos: none
- HF license tags in family: llama3
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `skywork/skyreels-v2-df`

- Representative repo: https://huggingface.co/Skywork/SkyReels-V2-DF-14B-720P (1,116 downloads)
- Other repos: Skywork/SkyReels-V2-DF-1.3B-540P, Skywork/SkyReels-V2-DF-14B-540P
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: LICENSE
- Gated: no

### `LICENSE` (verbatim)
Source: https://huggingface.co/Skywork/SkyReels-V2-DF-14B-720P/blob/main/LICENSE

```text
---
language:
  - en
  - zh
license: other
tasks:
  - video-generation

---

<!-- markdownlint-disable first-line-h1 -->
<!-- markdownlint-disable html -->

# <span id="Terms">声明与协议/Terms and Conditions</span>

## 声明

我们在此声明，不要利用Skywork模型进行任何危害国家社会安全或违法的活动。另外，我们也要求使用者不要将 Skywork 模型用于未经适当安全审查和备案的互联网服务。我们希望所有的使用者都能遵守这个原则，确保科技的发展能在规范和合法的环境下进行。

我们已经尽我们所能，来确保模型训练过程中使用的数据的合规性。然而，尽管我们已经做出了巨大的努力，但由于模型和数据的复杂性，仍有可能存在一些无法预见的问题。因此，如果由于使用skywork开源模型而导致的任何问题，包括但不限于数据安全问题、公共舆论风险，或模型被误导、滥用、传播或不当利用所带来的任何风险和问题，我们将不承担任何责任。

We hereby declare that the Skywork model should not be used for any activities that pose a threat to national or societal security or engage in unlawful actions. Additionally, we request users not to deploy the Skywork model for internet services without appropriate security reviews and records. We hope that all users will adhere to this principle to ensure that technological advancements occur in a regulated and lawful environment.

We have done our utmost to ensure the compliance of the data used during the model's training process. However, despite our extensive efforts, due to the complexity of the model and data, there may still be unpredictable risks and issues. Therefore, if any problems arise as a result of using the Skywork open-source model, including but not limited to data security issues, public opinion risks, or any risks and problems arising from the model being misled, abused, disseminated, or improperly utilized, we will not assume any responsibility.

## 协议

社区使用Skywork模型需要遵循[《Skywork 模型社区许可协议》](https://github.com/SkyworkAI/Skywork/blob/main/Skywork%20模型社区许可协议.pdf)。Skywork模型支持商业用途，如果您计划将Skywork模型或其衍生品用于商业目的，无需再次申请， 但请您仔细阅读[《Skywork 模型社区许可协议》](https://github.com/SkyworkAI/Skywork/blob/main/Skywork%20模型社区许可协议.pdf)并严格遵守相关条款。 


The community usage of Skywork model requires [Skywork Community License](https://github.com/SkyworkAI/Skywork/blob/main/Skywork%20Community%20License.pdf). The Skywork model supports commercial use. If you plan to use the Skywork model or its derivatives for commercial purposes, you must abide by terms and conditions within [Skywork Community License](https://github.com/SkyworkAI/Skywork/blob/main/Skywork%20Community%20License.pdf).

  

[《Skywork 模型社区许可协议》》]:https://github.com/SkyworkAI/Skywork/blob/main/Skywork%20模型社区许可协议.pdf


[skywork-opensource@kunlun-inc.com]: mailto:skywork-opensource@kunlun-inc.com
```

## Family `mukaj/fin-mpnet`

- Representative repo: https://huggingface.co/mukaj/fin-mpnet-base (1,700 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `xtools-at/medgemma-2-e4b`

- Representative repo: https://huggingface.co/xtools-at/medgemma-2-E4B-it-UNCENSORED-heretic (1,697 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: https://developers.google.com/health-ai-developer-foundations/terms
- Gated: no

### `LICENSE.md` (verbatim)
Source: https://huggingface.co/xtools-at/medgemma-2-E4B-it-UNCENSORED-heretic/blob/main/LICENSE.md

```text
By using, reproducing, modifying, distributing, performing, or displaying any
portion or element of the HAI-DEF Services (as defined below), or otherwise
accepting these Health AI Developer Foundations Terms of Use (the
"**Agreement**"), you agree to be bound by this Agreement.

## Section 1: DEFINITIONS

### 1.1 Definitions

(a) "**Clinical Use**" means, any use in diagnosis or treatment of patients
(including as part of a research study).

(b) "**Distribution** " or "**Distribute** " means any transmission, publication,
or other sharing of HAI-DEF or Model Derivatives to a third party, including by
providing or making HAI-DEF or its functionality available as a hosted service
via API, web access, or any other electronic or remote means ("**Hosted
Service**").

(c) "**Google**" means Google LLC.

(d) "**Health AI Developer Foundations** " or "**HAI-DEF** " means the set of
machine learning language models, trained model weights, and parameters
identified at
[developers.google.com/health-ai-developer-foundations](https://developers.google.com/health-ai-developer-foundations.md.txt),
regardless of the source that you obtained it from.

(e) "**Health AI Developer Foundations Services** " or "**HAI-DEF Services**"
means collectively HAI-DEF or Model Derivatives, including as may be accessed or
used via a Hosted Service.

(f) "**Health Regulatory Authority**" means any regulatory authority that
oversees health-related products and services, including any national, supra
national, regional, state, or local regulatory authority, department, bureau,
commission, council, or other authority that is responsible for granting Health
Regulatory Authorizations allowing distribution of products, or overseeing the
development, use, manufacture, transport, storage, or commercialization of
products and services for the diagnosis, cure, prevention, treatment, and/or
mitigation of disorders, diseases, or conditions in humans.

(g) "**Health Regulatory Authorization**" means, with respect to any country or
jurisdiction, all approvals, registrations, licenses, or authorizations from the
relevant Regulatory Authority in a country or jurisdiction for conducting
research, Clinical Use, marketing and/or commercializing of a product or service
in such country or jurisdiction.

(h) "**Model Derivatives**" means (i) all modifications to HAI-DEF, (ii) all
works based on HAI-DEF, or (iii) any other machine learning model which is
created by transfer of patterns of the weights, parameters, operations, or
Output of HAI-DEF, to that model in order to cause that model to perform
similarly to HAI-DEF, including distillation methods that use intermediate data
representations or methods based on the generation of synthetic data Outputs by
HAI-DEF for training that model. Outputs are not deemed Model Derivatives.

(i) "**Output**" means the information content output of HAI-DEF or a Model
Derivative that results from operating or otherwise using HAI-DEF or the Model
Derivative, including via a Hosted Service.

### 1.2

In this Agreement, "**including** " means "**including but not limited to**".

## Section 2: ELIGIBILITY AND USAGE

### 2.1 Eligibility

You represent and warrant that you have the legal capacity to enter into this
Agreement (including being of sufficient age of consent). If you are accessing
or using any of the HAI-DEF Services for or on behalf of a legal entity, (a) you
are entering into this Agreement on behalf of yourself and that legal entity,
(b) you represent and warrant that you have the authority to act on behalf of
and bind that entity to this Agreement, and (c) references to "**you** " or
"**your**" in the remainder of this Agreement refers to both you (as an
individual) and that entity.

### 2.2 Use

You may use, reproduce, modify, Distribute, perform, or display any of the
HAI-DEF Services only in accordance with the terms of this Agreement, and must
not violate (or encourage or permit anyone else to violate) any term of this
Agreement. HAI-DEF's recipe source code, model inference code, model training
code, utility code, and other source code deliverables are licensed under Apache
2.0 available at
<https://www.apache.org/licenses/LICENSE-2.0>.

## Section 3: DISTRIBUTION AND RESTRICTIONS

### 3.1 Distribution and Redistribution

You may reproduce or Distribute copies of HAI-DEF or Model Derivatives if you
meet all of the following conditions:

1. You must include the use restrictions in Section 3.2 as an enforceable provision in any agreement (e.g., license agreement, terms of use, etc.) governing the use and/or Distribution of HAI-DEF or Model Derivatives and you must notify subsequent users you Distribute to that HAI-DEF or Model Derivatives are subject to the use restrictions in Section 3.2.
2. You must provide all third party recipients of HAI-DEF or Model Derivatives a copy of this Agreement.
3. You must, when applicable, seek Health Regulatory Authorization from the relevant Health Regulatory Authority.
4. You must cause any modified files to carry prominent notices stating that you modified the files.
5. All Distributions (other than through a Hosted Service) must be accompanied by a "**Notice** " text file that contains the following notice: "**HAI-DEF
   is provided under and subject to the Health AI Developer Foundations Terms
   of Use found at
   https://developers.google.com/health-ai-developer-foundations/terms**".

You may add your own intellectual property statement to your modifications and,
except as set forth in this Section, may provide additional or different terms
and conditions for use, reproduction, or Distribution of your modifications, or
for any such Model Derivatives as a whole, provided your use, reproduction,
modification, Distribution, performance, and display of HAI-DEF otherwise
complies with the terms and conditions of this Agreement. Any additional or
different terms and conditions you impose must not conflict with the terms of
this Agreement.

### 3.2 Use Restrictions

You must not use any of the HAI-DEF Services:

1. for the restricted uses described in the Health AI Developer Foundations Prohibited Use Policy at <https://developers.google.com/health-ai-developer-foundations/prohibited-use-policy> ("**Prohibited Use Policy**"), which is hereby incorporated by reference into this Agreement;
2. for any use that could cause a Health Regulatory Authority to deem Google to be a "manufacturer" of a medical device; or
3. in violation of applicable laws and regulations.

To the maximum extent permitted by law and without limiting any of Google's
other rights, Google reserves the right to restrict (remotely or otherwise)
usage of any of the HAI-DEF Services that Google reasonably believes are in
violation of this Agreement.

### 3.3 Generated Output

Google will not claim ownership over any original Outputs you generate using
HAI-DEF. You acknowledge that Google or HAI-DEF may generate the same or similar
Outputs for others, including Google, and that Google reserves all of Google's
rights in the Outputs it generates independently of you. You and your users are
solely responsible for Outputs and their subsequent uses.

## Section 4: ADDITIONAL PROVISIONS

### 4.1 Updates

Google may update HAI-DEF from time to time.

### 4.2 Trademarks

Nothing in this Agreement grants you any rights to use Google's trademarks,
trade names, logos or to otherwise suggest endorsement or misrepresent the
relationship between you and Google. Google reserves any rights not expressly
granted herein.

### 4.3 DISCLAIMER OF WARRANTY

UNLESS REQUIRED BY APPLICABLE LAW, THE HAI-DEF SERVICES AND OUTPUTS ARE PROVIDED
ON AN "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, EITHER
EXPRESS OR IMPLIED, INCLUDING ANY WARRANTIES OR CONDITIONS OF TITLE,
NON-INFRINGEMENT, MERCHANTABILITY, OR FITNESS FOR A PARTICULAR PURPOSE. YOU ARE
SOLELY RESPONSIBLE FOR DETERMINING THE APPROPRIATENESS OF USING, REPRODUCING,
MODIFYING, PERFORMING, DISPLAYING, OR DISTRIBUTING ANY OF THE HAI-DEF SERVICES
OR OUTPUTS AND ASSUME ANY AND ALL RISKS ASSOCIATED WITH YOUR USE OR DISTRIBUTION
OF ANY OF THE HAI-DEF SERVICES OR OUTPUTS AND YOUR EXERCISE OF RIGHTS AND
PERMISSIONS UNDER THIS AGREEMENT. YOU AGREE THAT GOOGLE WILL NOT BE DEEMED TO BE
FURNISHING ANY MEDICAL ADVICE OR HEALTH CARE SERVICES BY VIRTUE OF PROVIDING THE
HAI-DEF SERVICES.

### 4.4 LIMITATION OF LIABILITY

TO THE MAXIMUM EXTENT PERMITTED BY APPLICABLE LAW, IN NO EVENT AND UNDER NO
LEGAL THEORY, WHETHER IN TORT (INCLUDING NEGLIGENCE), PRODUCT LIABILITY,
CONTRACT, OR OTHERWISE, UNLESS REQUIRED BY APPLICABLE LAW, WILL GOOGLE OR ITS
AFFILIATES BE LIABLE TO YOU FOR DAMAGES, INCLUDING ANY DIRECT, INDIRECT,
SPECIAL, INCIDENTAL, EXEMPLARY, CONSEQUENTIAL, OR PUNITIVE DAMAGES, OR LOST
PROFITS OF ANY KIND ARISING FROM THIS AGREEMENT OR RELATED TO ANY OF THE HAI-DEF
SERVICES OR OUTPUTS EVEN IF GOOGLE OR ITS AFFILIATES HAVE BEEN ADVISED OF THE
POSSIBILITY OF SUCH DAMAGES.

### 4.5 Indemnification

Unless prohibited by applicable law, you will defend and indemnify Google, and
its affiliates, directors, officers, employees, and contractors against all
liabilities, damages, losses, costs, fees (including legal fees), and expenses
relating to any allegations or third-party legal proceeding (including
regulatory proceedings) to the extent arising from: (a) your violation of any
term of this Agreement; (b) damage or injury to any person or property as a
result of your use of HAI-DEF (including your modification, Distribution,
reproduction, performance, display, or adaptation of HAI-DEF); (c) your gross
negligence or willful misconduct in connection with HAI-DEF; or (d) any claim
that any modifications or combinations to HAI-DEF made by you, including Model
Derivatives, infringe or violate a third party's intellectual property or other
rights, including applicable privacy or data protection rights.

### 4.6 Term, Termination, and Survival

The term of this Agreement will commence upon your acceptance of this Agreement
(including acceptance by your use, modification, or Distribution, reproduction,
performance, or display of any portion or element of the HAI-DEF Services) and
will continue in full force and effect until terminated in accordance with the
terms of this Agreement. Google may terminate this Agreement if you are in
breach of any term of this Agreement or if Google reasonably determines that a
Health Regulatory Authority may deem that Google is, or is reasonably likely to
be considered a "manufacturer" of a medical device in connection with your use
of the HAI-DEF Services. Upon termination of this Agreement, you must delete and
cease use and Distribution of all copies of HAI-DEF and Model Derivatives in
your possession or control. Sections 1, 2.1, 3.3, and 4.2 to 4.7 will survive
the termination of this Agreement.

### 4.7 General Legal Terms

This Agreement states all terms agreed between the parties and supersedes all
other agreements between the parties relating to its subject matter. If any
provision of this Agreement is held to be invalid, illegal or unenforceable, the
rest of the Agreement will remain in effect. Google's delay or omission in
exercising any right under this Agreement will not be treated as a waiver of
that right. CALIFORNIA LAW WILL GOVERN ALL DISPUTES ARISING OUT OF OR RELATING
TO THIS AGREEMENT AND THE HAI-DEF SERVICES, REGARDLESS OF ANY CONFLICT OF LAWS
RULES. THESE DISPUTES WILL BE RESOLVED EXCLUSIVELY IN THE FEDERAL OR STATE
COURTS OF SANTA CLARA COUNTY, CALIFORNIA, USA, AND THE PARTIES CONSENT TO
PERSONAL JURISDICTION IN THOSE COURTS.
```

## Family `modal-labs/kimi-k3-dflash`

- Representative repo: https://huggingface.co/modal-labs/Kimi-K3-DFlash (1,694 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: https://huggingface.co/moonshotai/Kimi-K3/blob/main/LICENSE
- Gated: no

### `LICENSE` (verbatim)
Source: https://huggingface.co/modal-labs/Kimi-K3-DFlash/blob/main/LICENSE

```text
Kimi K3 License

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
currencies) in monthly revenue, "Kimi K3" must be prominently displayed on the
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

## Family `sakamakismile/10eros-max-beta2-nvfp4`

- Representative repo: https://huggingface.co/sakamakismile/10Eros-Max-beta2-NVFP4 (1,690 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/LICENSE
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `bigcode/starcoderbase`

- Representative repo: https://huggingface.co/bigcode/starcoderbase-1b (1,680 downloads)
- Other repos: none
- HF license tags in family: bigcode-openrail-m
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: yes

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

### Model card: License section (verbatim)

```text
The model is licensed under the BigCode OpenRAIL-M v1 license agreement. You can find the full agreement [here](https://huggingface.co/spaces/bigcode/bigcode-model-license-agreement).
```

## Family `yhavinga/gpt-neo`

- Representative repo: https://huggingface.co/yhavinga/gpt-neo-125M-dutch (1,669 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `aadel4/omniasr-ctc`

- Representative repo: https://huggingface.co/aadel4/omniASR-CTC-1B-v2 (1,665 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `dphn/dolphin-2.9.2-qwen2`

- Representative repo: https://huggingface.co/dphn/dolphin-2.9.2-qwen2-7b (867 downloads)
- Other repos: dphn/dolphin-2.9.2-qwen2-72b
- HF license tags in family: apache-2.0, other
- Current atlas tier (pre-audit): A, E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

