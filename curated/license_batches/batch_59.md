# License batch 59 (2026-12-15)

> For each model family below, classify into tiers A-E per 03_license_tiers.md (strict policy: debatable cases take the more conservative tier with a treatment_note). For each, output YAML: family, license_name, tier, conditions (list: mau_cap, attribution, naming_restriction, aup, maas_restriction, region_exclusion, output_use_restriction, copyleft_scope, non_commercial), the verbatim clause (<= 2 sentences) driving each condition, effective use-case verdicts (internal_tool, saas, on_device, finetune_redistribute, api_resale: allowed / conditional / prohibited / unclear), treatment_note, and confidence. Mark anything ambiguous E.

## Family `fastino/glide`

- Representative repo: https://huggingface.co/fastino/GLiDE-2B (8,335 downloads)
- Other repos: fastino/GLiDE-9B, fastino/GLiDE-0.8B
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: https://huggingface.co/fastino/GLiDE-2B/blob/main/LICENSE
- Gated: no

### `LICENSE` (verbatim)
Source: https://huggingface.co/fastino/GLiDE-2B/blob/main/LICENSE

```text
Fastino Community License

Copyright (c) 2026 Fastino Inc.

GLiDE is a modified version of Qwen3.5-2B, developed by Alibaba Cloud and licensed under the Apache License, Version 2.0. Qwen3.5-2B and any other third-party components included with the Software remain subject to their original licenses, and nothing in this license limits any rights granted under those licenses. This license applies only to the modifications, model weights, and other contributions made by Fastino Inc.

This license applies to versions of the Software first released by Fastino Inc. on or after September 30, 2026.

Permission is hereby granted, free of charge, to any person obtaining a copy of the GLiDE model, including its weights and associated software and documentation (the "Software"), to deal in the Software, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or provide copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:

1. The above copyright notice and this permission notice, together with a copy of the Apache License, Version 2.0 and all copyright and NOTICE files accompanying Qwen3.5-2B, shall be included in all copies or substantial portions of the Software.

2. If the Software (or any Derivative Work thereof) is used in Production for any Commercial Use by an entity whose Annual Revenue exceeds 10,000,000 US dollars (or the equivalent in other currencies), such entity shall obtain a separate written commercial agreement from Fastino Inc. by contacting hello@fastino.ai with the subject line "GLiDE licensing: commercial agreement request".

3. Annual Revenue is measured over the preceding twelve (12) months and reassessed at the end of each fiscal quarter. An entity that first exceeds the threshold in Section 2 while already using the Software in Production may continue such use for ninety (90) days after the end of the quarter in which the threshold was exceeded, during which it shall request a commercial agreement. If no commercial agreement is in place at the end of that period, the entity's right to use the Software in Production for Commercial Use terminates.

4. If the Software (or any Derivative Work thereof) is used for any Commercial Use, you shall prominently display "Built with Fastino GLiDE" on a related website, user interface, about page, or product documentation.

5. If you create, distribute, or otherwise make available any Derivative Work:

   a. you shall include a copy of this license with such Derivative Work;

   b. you shall distribute such Derivative Work only under the terms of this license, and any recipient or user of such Derivative Work shall be bound by Sections 2 through 4 as a condition of its use; and

   c. Sections 2 through 4 shall apply to any use of a Derivative Work, regardless of whether such Derivative Work was created, modified, or hosted by you or by a third party.

6. For purposes of this license:

   a. "Commercial Use" means any use of the Software or any Derivative Work that is primarily intended for commercial advantage or monetary compensation, including without limitation: (i) offering products or services to third parties for a fee which utilize, incorporate, or rely on the Software or its Derivative Works; (ii) the commercial use of APIs provided by or for the Software or its Derivative Works, whether in a cloud-based, hosted, or other similar environment; and (iii) the use of the Software or its Derivative Works in the internal operations of a for-profit entity.

   b. "Production" means any deployment of the Software or a Derivative Work that serves end users, customers, or employees, or supports business operations, whether offered for a fee or free of charge, including internal tools and customer-facing services. Production does not include evaluation, testing, benchmarking, or research, or a pilot lasting no more than ninety (90) days that does not serve paying customers.

   c. "Annual Revenue" means the aggregate, consolidated gross revenue of an entity and all of its Affiliates over the preceding twelve (12) months.

   d. "Affiliate" means any entity that directly or indirectly controls, is controlled by, or is under common control with another entity, where "control" means ownership of more than fifty percent (50%) of the voting interests of an entity or the power to direct its management and policies.

   e. "Derivative Work" means any modification of, or work based on, the Software, including without limitation fine-tuned, instruction-tuned, merged, quantized, or pruned versions of its model weights, and any model distilled using its model weights.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.

```

### `NOTICE` (verbatim)
Source: https://huggingface.co/fastino/GLiDE-2B/blob/main/NOTICE

```text
GLiDE
Developed by Fastino Inc.
https://fastino.ai
https://huggingface.co/fastino/GLiDE-2B

GLiDE 2B is a modified version of Qwen3.5-2B developed by Alibaba Cloud.
Fastino modified the base model for decision modeling. Fastino contributions
are subject to the Fastino Community License in LICENSE.

Qwen3.5-2B: Copyright 2026 Alibaba Cloud.
The original upstream license is preserved in licenses/Qwen3.5-2B-LICENSE.
Qwen and other third-party components remain subject to their original licenses.

```

### Model card: License section (verbatim)

```text
GLiDE’s Fastino contributions are licensed under the <a href="https://huggingface.co/fastino/GLiDE-2B/blob/main/LICENSE" target="_blank" rel="noopener noreferrer">Fastino Community License</a>. Third-party components retain their original licenses; see the <a href="https://huggingface.co/fastino/GLiDE-2B/blob/main/NOTICE" target="_blank" rel="noopener noreferrer">NOTICE</a> for attribution.
```

## Family `timm/mobilevitv2-050.cvnets-in1k`

- Representative repo: https://huggingface.co/timm/mobilevitv2_050.cvnets_in1k (12,017 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `desert-ant-labs/clear`

- Representative repo: https://huggingface.co/desert-ant-labs/clear (11,941 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: https://license.desertant.com/
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

### Model card: License section (verbatim)

```text
[Desert Ant Labs Source-Available License](https://license.desertant.com/). Free for most
apps, and a commercial license is required at scale. Full terms are at the link.
Licensing: <licensing@desertant.com>.

Third-party notices for the weights: [`THIRD_PARTY_NOTICES.md`](https://huggingface.co/desert-ant-labs/clear/blob/main/THIRD_PARTY_NOTICES.md).
```

## Family `redis/langcache-embed-v2`

- Representative repo: https://huggingface.co/redis/langcache-embed-v2 (11,916 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `segmind/tiny-sd`

- Representative repo: https://huggingface.co/segmind/tiny-sd (11,870 downloads)
- Other repos: none
- HF license tags in family: creativeml-openrail-m
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `zai-org/glm-4v`

- Representative repo: https://huggingface.co/zai-org/glm-4v-9b (11,846 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: https://huggingface.co/THUDM/glm-4v-9b/blob/main/LICENSE
- Gated: no

### `LICENSE` (verbatim)
Source: https://huggingface.co/zai-org/glm-4v-9b/blob/main/LICENSE

```text
The glm-4-9b License

1. 定义

“许可方”是指分发其软件的 glm-4-9b 模型团队。
“软件”是指根据本许可提供的 glm-4-9b 模型参数。

2. 许可授予

根据本许可的条款和条件，许可方特此授予您非排他性、全球性、不可转让、不可再许可、可撤销、免版税的版权许可。
本许可允许您免费使用本仓库中的所有开源模型进行学术研究，对于希望将模型用于商业目的的用户，需在[这里](https://open.bigmodel.cn/mla/form)完成登记。经过登记的用户可以免费使用本模型进行商业活动，但必须遵守本许可的所有条款和条件。
上述版权声明和本许可声明应包含在本软件的所有副本或重要部分中。
如果您分发或提供 THUDM / 智谱AI 关于 glm-4 开源模型的材料（或其任何衍生作品），或使用其中任何材料（包括 glm-4 系列的所有开源模型）的产品或服务，您应:

(A) 随任何此类 THUDM / 智谱AI 材料提供本协议的副本；
(B) 在相关网站、用户界面、博客文章、关于页面或产品文档上突出显示 “Built with glm-4”。
如果您使用 THUDM / 智谱AI的 glm-4 开源模型的材料来创建、训练、微调或以其他方式改进已分发或可用的 AI 模型，您还应在任何此类 AI 模型名称的开头添加 “glm-4”。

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

“Licensor” means the glm-4-9b Model Team that distributes its Software.
“Software” means the glm-4-9b model parameters made available under this license.

2. License

Under the terms and conditions of this license, the Licensor hereby grants you a non-exclusive, worldwide, non-transferable, non-sublicensable, revocable, royalty-free copyright license.
This license allows you to use all open source models in this repository for free for academic research. For users who wish to use the models for commercial purposes, please do so [here](https://open.bigmodel.cn/mla/form)
Complete registration. Registered users are free to use this model for commercial activities, but must comply with all terms and conditions of this license.
The copyright notice and this license notice shall be included in all copies or substantial portions of the Software.
If you distribute or provide THUDM / Zhipu AI materials on the glm-4 open source model (or any derivative works thereof), or products or services that use any materials therein (including all open source models of the glm-4 series), you should:

(A) Provide a copy of this Agreement with any such THUDM/Zhipu AI Materials;
(B) Prominently display "Built with glm-4" on the relevant website, user interface, blog post, related page or product documentation.
If you use materials from THUDM/Zhipu AI's glm-4 model to create, train, operate, or otherwise improve assigned or available AI models, you should also add "glm-4" to the beginning of any such AI model name.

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

## Family `lykon/absolutereality`

- Representative repo: https://huggingface.co/Lykon/AbsoluteReality (11,805 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `unsloth/llama-2`

- Representative repo: https://huggingface.co/unsloth/llama-2-7b (11,720 downloads)
- Other repos: none
- HF license tags in family: apache-2.0
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `phaimodellab/phai-m1`

- Representative repo: https://huggingface.co/PhaiModelLab/Phai-M1 (11,700 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

### `LICENSE` (verbatim, truncated)
Source: https://huggingface.co/PhaiModelLab/Phai-M1/blob/main/LICENSE

```text
                  LTX-2.x Community License Agreement
                     License date: August 11, 2026
                     As amended: November 11, 2026


   By downloading, using, accessing or distributing any portion or
   element of LTX-2.x, you agree that you have read and accepted to be
   bound by this Agreement.

   1. Definitions

      1.1 "Agreement" means the terms and conditions for this LTX-2.x
          Community License Agreement and the exhibits, attachments, and
          Complementary Materials, as specified in this document.

      1.2 "Complementary Materials" means the accompanying
          documentation, tutorials, examples, configuration files and
          other materials made available by Licensor together with the
          LTX-2.x model weights and parameters, in each case as
          distributed by Licensor, but excluding the Apache Code.

      1.3 "Control" means the direct or indirect ownership of more than
          fifty percent (50%) of the voting securities or other
          ownership interests, or the power to direct the management and
          policies of such Entity through voting rights, contract, or
          otherwise.

      1.4 "Data" means a collection of information and/or content
          extracted from the dataset used with LTX-2.x, including to
          train, pretrain, or otherwise evaluate LTX-2.x. The Data is
          not licensed under this Agreement.

      1.5 "Derivatives of LTX-2.x" means all modifications to LTX-2.x,
          works based on LTX-2.x, or any other model which is created or
          initialized by transfer of patterns of the weights,
          parameters, activations or output of LTX-2.x, to the other
          model, in order to cause the other model to perform similarly
          to LTX-2.x, including - but not limited to - distillation
          methods entailing the use of intermediate data representations
          or methods based on the generation of synthetic data by
          LTX-2.x for training the other model. For clarity, Derivatives
          of LTX-2.x include: (i) any fine-tuned or adapted weights,
          parameters, or checkpoints derived from LTX-2.x; (ii)
          derivative model architectures that incorporate or are based
          upon LTX-2.x's architecture; and (iii) any modified or
          extended versions of the Complementary Materials. Derivatives
          of LTX-2.x do not include the Apache Code or any
          modification of it, which are governed solely by the Apache
          License.

      1.6 "Entity" means any individual, corporation, partnership,
          limited liability company, or other legal entity. For purposes
          of this Agreement, an Entity shall be deemed to include, on an
          aggregative basis, all subsidiaries, affiliates, and other
          companies under common Control with such Entity. When
          determining whether an Entity meets any threshold under this
          Agreement (including revenue thresholds in Section 2.1), all
          subsidiaries, affiliates, and companies under common Control
          shall be considered collectively.

      1.7 "Harm" includes but is not limited to physical, mental,
          psychological, financial and reputational damage, pain, or
          loss.

      1.8 "Licensor" or "LTX" means the owner that is granting the
          license under this Agreement. For the purposes of this
          Agreement, the Licensor is Lightricks Ltd.

      1.9 "LTX-2.x" means the large generative models,
          text/image/video/audio/3D generation models, and multimodal
          large language models and their software and algorithms,
          including trained model weights, parameters (including
          optimizer states), machine-learning model code,
          inference-enabling code, training-enabling code, fine-tuning
          enabling code, accompanying source code, scripts, and all
          other elements of the foregoing distributed and made publicly
          available by LTX (including, for example, at
          https://github.com/Lightricks/LTX-2, but excluding the
          Apache Code). This license is applicable to all LTX-2.5
          versions released since August 11, 2026, and all future
          releases of LTX-2.x under this license.

      1.10 "Output" means the results of operating LTX-2.x as embodied
           in informational content resulting therefrom.

      1.11 "you" (or "your") means an individual or legal Entity
           licensing LTX-2.x in accordance with this Agreement and/or
           otherwise downloading, accessing, distributing or using
           LTX-2.x for whichever purpose and in any field of use,
           including usage of LTX-2.x in an end-use application - e.g.
           chatbot, translator, image generator.

      1.12 "Apache Code" means the source code made available by
           Licensor that (a) loads and runs LTX-2.x for inference or (b)
           trains or fine-tunes LTX-2.x, consisting solely of
           https://github.com/lightricks/ltx-2 and identified by
           Licensor as licensed under the Apache License. The Apache Code does not include trained
           model weights, parameters, or any other element of LTX-2.x.

      1.13 "Apache License" means the Apache License, Version 2.0
           (https://www.apache.org/licenses/LICENSE-2.0).

   2. Grant of License.

      2.1 Subject to your compliance with the terms and conditions of
          this Agreement, you are granted a non-exclusive, worldwide,
          non-transferable and royalty-free limited license under
          Licensor's intellectual property or other rights owned by
          Licensor embodied in LTX-2.x to use, reproduce, prepare,
          distribute, publicly display, publicly perform, sublicense,
          copy, create derivative works of, and make modifications to
          LTX-2.x, for any purpose, subject to the restrictions set
          forth in Attachment A; provided however, that Entities with
          annual revenues of at least $10,000,000 (the "Commercial
          Entities") are required to obtain a paid license for any use
          (excluding use solely for a Non-Commercial Purpose as set
          forth in Section 2.2) of LTX-2.x and Derivatives of LTX-2.x
          (such paid license referred to herein as a "Commercial Use
          Agreement"), as will be provided by the Licensor. Commercial
          Entities interested in such a commercial license are required
          to contact Licensor (licensing@ltx.io). Any use of LTX-2.x or
          Derivatives of LTX-2.x by Commercial Entities not in
          accordance with this Agreement and/or the Commercial Use
          Agreement is strictly prohibited and shall be deemed a
          material breach of this Agreement. In the event of such
          material breach, and without limiting Licensor's right to
          terminate the Agreement or to pursue any other remedies
          available at law or in equity, you shall pay Licensor the
          license fees owed for the period such Commercial Entity used
          LTX-2.x (calculated at Licensor's standard commercial license
          fees, in effect during the relevant period or, absent
          published standard fees, a reasonable market rate for a
          comparable license), within thirty (30) days of Licensor's
          written demand.

      2.2 Notwithstanding the foregoing or anything to the contrary in
          this Agreement, a Commercial Entity may download and use
          LTX-2.x and Derivatives of LTX-2.x without obtaining the
          Commercial Use Agreement solely for a Non-Commercial Purpose.
          "Non-Commercial Purpose" means any of the following uses, but
          only so far as such Commercial Entity does not receive any
          direct or indirect payment arising from the use of LTX-2.x or
          Derivatives of LTX-2.x: (i) use by an individual acting in a
          personal capacity for research, experimentation, learning,
          private study, hobby or recreational projects, or personal
          entertainment, in each case where such use is not connected,
          directly or indirectly, to any commercial activity, business
          operation, or the performance of duties for an employer or any
          other Entity; and (ii) use by a Commercial Entity for testing,
          evaluation, or non-commercial research and development in a
          non-production or development environment. For clarity, use
          (a) for revenue-generating activity in any manner, whether
          direct or indirect, (b) in direct interactions with or that
          has impact on end users, or (c) to train, fine-tune, or
          distill any model (including any Derivative of LTX-2.x) for
          commercial use, in each case, is not a Non-Commercial Purpose
          and requires all Commercial Entities to obtain a paid license
          under the Commercial Use Agreement prior to such use. For the
          avoidance of doubt, the permission granted under this Section
          2.2 is a limited right of use only and does not convey or
          transfer any ownership right, title, or interest in or to
          LTX-2.x or any Derivatives of LTX-2.x, and all Derivatives of
          LTX-2.x created or used pursuant to this Section 2.2 remain
          subject to the terms of this Agreement, including Section 1.5.

      2.3 Apache Code. The Apache Code is not licensed under this
          Agreement. It is licensed to you separately under the Apache
          License, and nothing in this Agreement limits your rights in
          the Apache Code under the Apache License. The Apache License
          grants no right in LTX-2.x. Any use of LTX-2.x, including use
          together with the Apache Code or any modified version of it
          (for example, to run, train or fine-tune LTX-2.x), remains
          subject to this Agreement, including Sections 2, 4 and 6 and
          Attachment A.

   3. Distribution and Redistribution. You may host for third parties
      remote access purposes (e.g. software-as-a-service), reproduce and
      distribute copies of LTX-2.x or Derivatives of LTX-2.x thereof in
      any medium, with or without modifications, provided that you meet
      the following conditions:

      3.1 Use-based restrictions as referenced in Section 4 and all
          provisions of Attachment A MUST be included as an enforceable
          provision by you in any type of legal agreement (e.g. a
          license) governing the use and/or distribution of LTX-2.x or
          Derivatives of LTX-2.x, and you shall give notice to
          subsequent users you distribute to, that LTX-2.x or
          Derivatives of LTX-2.x are subject to Section 4 and Attachment
          A in their entirety, including all use restrictions and
          acceptable use policies;

      3.2 You must provide any third-party recipients of LTX-2.x or
          Derivatives of LTX-2.x a copy of this Agreement, including all
          attachments and use policies. Any Derivative of LTX-2.x (as
          defined in Section 1.5, including but not limited to
          fine-tuned weights, models trained on Outputs, or any other
          derivative) must be distributed
          exclusively under the terms of this Agreement, subject to
          Section 3.6, with a complete copy of this Agreement included;

      3.3 You must cause any modified files to carry prominent notices
          stating that you changed the files;

      3.4 You must retain all copyright, patent, trademark, and
          attribution notices excluding those notices that do not
          pertain to any part of LTX-2.x, Derivatives of LTX-2.x.

      3.5 Transfer of Derivatives. No transfer of any Derivative of
          LTX-2.x (including any fine-tuned weights, LoRA adapters, or
          similar adaptations) to a third party shall grant such third
          party any right, title, license, or authorization to access,
          use, reproduce, distribute, or exploit LTX-2.x, or any
          Derivative of LTX-2.x beyond the rights granted under this
          Agreement. If the transferee is a Commercial Entity (as
          defined in Section 2), it must obtain a paid license from
          Licensor prior to any use of any Derivative of LTX-2.x,
          regardless of who created such Derivative. Prior to or at the
          time of any such transfer, you shall notify the transferee in
          writing that (i) use of such Derivative of LTX-2.x is subject
          to the terms of this Agreement, and (ii) if the transferee is
          a Commercial Entity, it must obtain a separate paid license to
          LTX-2.x from Licensor. You shall not transfer any Derivative
          of LTX-2.x to a Commercial Entity unless such Commercial
          Entity has obtained the required paid license from Licensor
          prior to any use, and unless the proposed transferee has been
          so informed. You and the transferee shall each be responsible
          for ensuring the transferee obtains the required license from
          Licensor prior to any use of LTX-2.x or Derivative of LTX-2.x.
          Nothing in this Section 3.5 shall require a Commercial Entity
          to obtain a paid license for use solely for a Non-Commercial
          Purpose as permitted under Section 2.2.

      3.6 You may add your own copyright statement to your modifications
          and may provide additional license terms and conditions -
          respecting Section 3.1 - for use, reproduction, or
          distribution of your modifications, or for any such
          Derivatives of LTX-2.x as a whole, provided your use,
          reproduction, and distribution of LTX-2.x otherwise complies
          with the conditions stated in this Agreement, and you provide
          a complete copy of this Agreement with any such use,
          reproduction and distribution of LTX-2.x and any Derivatives
          thereof; provided that any such additional terms shall be
          additive only and shall not derogate from, conflict with,
          waive, or purport to modify any term of this Agreement, and
          this Agreement shall govern in the event of any conflict.

   4. Use-based restrictions. The restrictions set forth in Attachment A
      are considered Use-based restrictions. Therefore, you cannot use
      LTX-2.x and the Derivatives of LTX-2.x in violation of the
      specified restricted uses. You may use LTX-2.x subject to this
      Agreement, only for lawful purposes and in accordance with the
      Agreement. "Use" may include creating any content with,
      fine-tuning, updating, running, training, evaluating and/or
      re-parametrizing LTX-2.x. You shall require all of your users who
      use LTX-2.x or a Derivative of LTX-2.x to comply with the terms of
      this Section 4.

   5. The Output You Generate. Except as set forth herein, Licensor
      claims no rights in the Output you generate using LTX-2.x. You are
      accountable for input you insert into LTX-2.x, the Output you
      generate and its subsequent uses. No use of the Output can
      contravene any provision as stated in the Agreement.

   6. Updates and Runtime Restrictions; AI Regulations. To the maximum
      extent permitted by law, Licensor reserves the right to restrict
      (remotely or otherwise) usage of LTX-2.x in violation of this
      Agreement, update LTX-2.x through electronic means, or modify the
      Output of LTX-2.x based on updates. You shall undertake reasonable
      efforts to use the latest version of LTX-2.x. Any use of the
      non-current version of LTX-2.x is done solely at your risk. To the
      extent applicable to you, you shall comply with all laws and
      regulations governing artificial intelligence that apply to your
      use, deployment, or distribution of LTX-2.x, Derivatives of
      LTX-2.x, or Outputs, including Regulation (EU) 2024/1689 (the "EU
      AI Act") and the California AI Transparency Act (Cal. Bus. & Prof.
      Code § 22757 et seq.), each as amended from time to time and any
      other applicable laws, regulations, or binding guidance relating
      to artificial intelligence, transparency, content provenance, or
      synthetic media, together with any documentation made available by
      Licensor regarding compliance with the same (collectively, "AI
      Regulations"). You shall maintain (including within any
      application or service through which LTX-2.x, any Derivative of
      LTX-2.x, or any Output is made available), and shall not remove,
      disable, alter, or circumvent, any safety or security measures,
      disclosures, metadata, watermarking, content provenance, latent
      disclosure, or other transparency features or functionalities
      included or embedded within LTX-2.x or any Derivative of LTX-2.x
      (including where implemented in the Apache Code or any
      other software through which LTX-2.x is run), or applied to any
      Output, in furtherance of AI Regulations,
      including any capability of LTX-2.x to include latent disclosures
      in Outputs, and you shall include equivalent obligations in any
      agreement governing your distribution of LTX-2.x or any Derivative
      of LTX-2.x. You are solely responsible for any transparency,
      disclosure, marking, or labeling obligations applicable to you
      under AI Regulations as a provider or deployer of LTX-2.x, any
      Derivative of LTX-2.x, or any system incorporating any of the
      foregoing, including any obligation to disclose that content is
      artificially generated or manipulated. If Licensor knows or
      reasonably believes that you have modified LTX-2.x or any
      Derivative of LTX-2.x such that it is no longer capable of
      including any disclosure required by AI Regulations in Outputs, or
      that you have otherwise removed, disabled, or circumvented any
      feature or functionality described in this Section, Licensor may
      in its sole discretion revoke the license granted under this
      Agreement effective immediately upon notice to you, and upon such
      revocation you shall immediately cease all use of LTX-2.x and
      Derivatives of LTX-2.x. Licensor makes no representation or
      warranty that LTX-2.x, any Derivative of LTX-2.x, or any Output
      complies with any AI Regulations applicable to your specific use
      case or deployment, and you are solely responsible for determining
      the applicability of, and ensuring your compliance with, all AI
      Regulations. You shall indemnify, defend, and hold harmless
      Licensor and its affiliates from and against any and all claims,
      liabilities, losses, damages, costs, and expenses (including
      reasonable attorneys' fees) arising out of or relating to your
      use, deployment, distribution, or modification of LTX-2.x, any
      Derivative of LTX-2.x, or any Output in violation of, or your
      other failure to comply with, any AI Regulations.

      For purposes of the EU AI Act, Licensor makes LTX-2.x openly
      available under this community license and intends that LTX-2.x be
      treated as a free and open-source general purpose AI model within
      the meaning of Article 53(2) of the EU AI Act. You acknowledge and
      agree that (a) to the extent the free and open source derogations
      under Article 53(2) of the EU AI Act apply, Licensor's obligations
      under the EU AI Act with respect to LTX-2.x are limited to those
      applicable to providers of free and open source general purpose AI
      models (it being acknowledged that such derogations do not extend
      to the obligations under Article 53(1)(c) and (d)), (b) you
      acknowledge that LTX-2.x is not intended to be integrated into a
      high risk AI system, and shall be fully and solely responsible for
      any obligation resulting from such integration, (c) if you
      integrate LTX-2.x or any Derivative of LTX-2.x into a high-risk AI
      system you shall be solely responsible for all provider
      obligations that would otherwise apply to Licensor under the EU AI
      Act, and (d) you shall not take any action, or omit to take any
      action, that would cause Licensor to lose the benefit of the free
      and open source derogations under the EU AI Act, and you shall
      indemnify and hold Licensor harmless from any liability, costs, or
      expenses arising from your breach of this Section.

   7. Export Controls and Sanctions Compliance. You acknowledge that
      LTX-2.x, Derivatives of LTX-2.x may be subject to export control
      laws and regulations, including but not limited to the U.S. Export
      Administration Regulations and sanctions programs administered by
      the Office of Foreign Assets Control (OFAC). You represent and
      warrant that you and any users of LTX-2.x are not (i) located in,
      organized under the laws of, or ordinarily resident in any country
      or territory subject to comprehensive sanctions; (ii) identified
      on any U.S. government restricted party list, including the
      Specially Designated Nationals and Blocked Persons List; or (iii)
      otherwise prohibited from receiving LTX-2.x under applicable law.
      You shall not export, re-export, or transfer LTX-2.x, directly or
      indirectly, in violation of any applicable export control or
      sanctions laws or regulations. You agree to comply with all
      applicable trade control laws and shall indemnify and hold
      Licensor harmless from any claims arising from your failure to
      comply with such laws.

   8. Trademarks; Reservation of Rights. Nothing in this Agreement
      permits you to make use of Licensor's trademarks, trade names,
      logos or to otherwise suggest endorsement or misrepresent the
      relationship between the parties; and any rights not expressly
      granted herein are reserved by the Licensor. Except as expressly
      set forth in this Agreement, Licensor does not grant, directly or
      by implication, estoppel, statute or otherwise, any right or
      license in its, or its affiliates', intellectual property rights
      or other proprietary rights. For avoidance of doubt, all
      intellectual property rights in Derivatives of LTX-2.x shall be
      subject to the terms of this Agreement, and you acquire no right,
      title, or interest in or to LTX-2.x itself, which is and remains
      the exclusive property of Licensor. You shall not assert any
      ownership or other right in LTX-2.x or any Derivative of LTX-2.x
      in any manner that restricts, encumbers, or is inconsistent with
      the rights retained by Licensor or granted to other licensees
      under this Agreement.

   9. Disclaimer of Warranty. Unless required by applicable law or
      agreed to in writing, Licensor provides LTX-2.x on an "AS IS"
      BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either
      express or implied, including, without limitation, any warranties
      or conditions of TITLE, NON-INFRINGEMENT, MERCHANTABILITY, or
      FITNESS FOR A PARTICULAR PURPOSE. You are solely responsible for
      determining the appropriateness of using or redistributing LTX-2.x
      and Derivatives of LTX-2.x and assume any risks associated with
      your exercise of permissions under this Agreement.

   10. Limitation of Liability. To the fullest extent permitted by
       applicable law, in no event and under no legal theory, whether in
       tort (including negligence), contract, or otherwise, unless
       required by applicable law (such as deliberate and grossly
       negligent acts) or agreed to in writing, shall Licensor be liable
       to you or any other individual or Entity for damages, including
       any direct, indirect, special, incidental, or consequential
       damages of any character arising as a result of this Agreement or
       out of the use of, or inability to use LTX-2.x or any Derivative
       of LTX-2.x (including but not limited to damages for loss of
       goodwill, work stoppage, computer failure or malfunction, or any
       and all other commercial damages or losses), even if Licensor has
       been advised of the possibility of such damages.

   11. Accepting Warranty or Additional Liability. While redistributing
       LTX-2.x and Derivatives of LTX-2.x, you may, provided you do not
       violate the terms of this Agreement, choose to offer and charge a
       fee for, acceptance of support, warranty, indemnity, or other
       liability obligations. However, in accepting such obligations,
       you may act only on your own behalf and on your sole
       responsibility, not on behalf of Licensor, and only if you agree
       to indemnify, defend, and hold Licensor harmless for any
```

## Family `aida-upm/mstsb-paraphrase-multilingual-mpnet`

- Representative repo: https://huggingface.co/AIDA-UPM/mstsb-paraphrase-multilingual-mpnet-base-v2 (11,635 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

