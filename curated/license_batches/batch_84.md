# License batch 84 (2026-12-16)

> For each model family below, classify into tiers A-E per 03_license_tiers.md (strict policy: debatable cases take the more conservative tier with a treatment_note). For each, output YAML: family, license_name, tier, conditions (list: mau_cap, attribution, naming_restriction, aup, maas_restriction, region_exclusion, output_use_restriction, copyleft_scope, non_commercial), the verbatim clause (<= 2 sentences) driving each condition, effective use-case verdicts (internal_tool, saas, on_device, finetune_redistribute, api_resale: allowed / conditional / prohibited / unclear), treatment_note, and confidence. Mark anything ambiguous E.

## Family `google/pegasus-large`

- Representative repo: https://huggingface.co/google/pegasus-large (3,461 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `swap-uniba/llamantino-2`

- Representative repo: https://huggingface.co/swap-uniba/LLaMAntino-2-7b-hf-ITA (3,453 downloads)
- Other repos: none
- HF license tags in family: llama2
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `vsevolod/company-names-similarity-sentence-transformer`

- Representative repo: https://huggingface.co/Vsevolod/company-names-similarity-sentence-transformer (3,448 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `zai-org/glm-edge`

- Representative repo: https://huggingface.co/zai-org/glm-edge-4b-chat (1,743 downloads)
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

## Family `deepmount00/llama-3.1`

- Representative repo: https://huggingface.co/DeepMount00/Llama-3.1-8b-ITA (3,428 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `jbetker/wav2vec2-large-robust-ft-libritts-voxpopuli`

- Representative repo: https://huggingface.co/jbetker/wav2vec2-large-robust-ft-libritts-voxpopuli (3,403 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `5cd-ai/vintern`

- Representative repo: https://huggingface.co/5CD-AI/Vintern-1B-v3_5 (2,536 downloads)
- Other repos: 5CD-AI/Vintern-3B-beta, 5CD-AI/Vintern-1B-v2
- HF license tags in family: cc-by-nc-4.0, other
- Current atlas tier (pre-audit): D, E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `nvidia/minimax-m3-dspark`

- Representative repo: https://huggingface.co/nvidia/MiniMax-M3-DSpark (3,367 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

### Model card: License section (verbatim)

```text
Governing Terms: Use of this model is governed by the [NVIDIA Open Model License](https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/).

**ADDITIONAL INFORMATION** : [MiniMax Community License](https://huggingface.co/MiniMaxAI/MiniMax-M3/blob/main/LICENSE). **MiniMax-M3** .
```

## Family `nousresearch/deephermes-3-llama-3`

- Representative repo: https://huggingface.co/NousResearch/DeepHermes-3-Llama-3-8B-Preview (3,364 downloads)
- Other repos: none
- HF license tags in family: llama3
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `amazon-fmr/ergo-mxfp8`

- Representative repo: https://huggingface.co/Amazon-FMR/Ergo-mxfp8 (3,338 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: https://huggingface.co/Amazon-FMR/Ergo-mxfp8/blob/main/LICENSE.md
- Gated: no

### `LICENSE.md` (verbatim)
Source: https://huggingface.co/Amazon-FMR/Ergo-mxfp8/blob/main/LICENSE.md

```text
# Amazon Ergo Open-Weights License

Amazon hereby grants permission, free of charge, to any person (the “Licensee”) accessing or obtaining a copy of this model and associated documentation, including the model weights and configuration files (the “Model”), to use, run, deploy, copy, fine-tune or otherwise modify, merge, publish, distribute, sublicense, and/or sell copies of the Model, and permit persons to whom the Model is furnished to do the same, subject to the following conditions:

1. Licensee shall include this license in all copies or substantial portions of the Model.

2. Licensee's use of the Model must comply with all applicable laws, rules, and regulations and adhere to the Acceptable Use Policy attached as Exhibit A.

3. If Licensee or any of its affiliates operates a Model as a Service business (defined below), and the aggregate gross revenue of Licensee and its affiliates exceeds US$20,000,000 (or the equivalent in other currencies) during any consecutive 12 month period, Licensee must enter into a separate written agreement with Amazon before offering the Model or any customized versions as part of that Model as a Service business. **“Model as a Service business”** means providing third parties with access to artificial intelligence models for inference or fine-tuning, via API or hosted endpoint, where the third parties control the inputs and/or training data provided to, and receive the outputs of, such models. This Section 3 does not apply to (a) Licensee's internal use, research, or any commercial activity that is not part of a Model as a Service business, or (b) Licensee's use of the Model as a component to power features of the Licensee's own product or service that is not part of a Model as a Service business.

4. Licensee must not use, or facilitate others to use, Amazon Ergo to attempt to reverse engineer or reconstruct the data used to train Amazon Ergo

5. To the maximum extent permitted by applicable law, the Model and any outputs are provided on an "as is" basis, without warranty of any kind, express of implied, including but not limited to the warranties of merchantability, fitness for a particular purpose, and noninfringement. Licensee is solely responsible for determining the appropriateness of using or redistributing the Model and any outputs and assumes any risks associated with its use of the same.

6. In no event and under no legal theory, whether in tort (including negligence), contract, or otherwise, unless required by applicable law (such as deliberate and grossly negligent acts) or agreed to in writing, will Amazon or its affiliates be liable to Licensee for damages, including any direct, indirect, special, incidental, or consequential damages of any character arising as a result of this license or out of the use or inability to use the Model (including but not limited to damages for loss of goodwill, work stoppage, computer failure or malfunction, or any and all other commercial damages or losses), even if such Licensee has been advised of the possibility of such damages.

“Amazon” means Amazon Media EU S.à r.l. if Licensee is located in the EEA, Switzerland, or United Kingdom, and Amazon.com Services LLC if Licensee is located anywhere else.

## EXHIBIT A - Acceptable Use Policy

Dated: December 1, 2026

This Policy applies to Licensee's use of Amazon Ergo including any customized versions.

### Prohibitions.

Licensee may not use, or facilitate or allow others to use, Amazon Ergo:

- for any illegal or fraudulent activity;
- for intentional disinformation or deception;
- to violate the rights or privacy of others, including by unlawful tracking, monitoring, and identification;
- to threaten, incite, promote, facilitate, or actively encourage violence, terrorism, suicide, self-harm, or other serious harm;
- for harm or abuse of a minor, including grooming and child sexual exploitation or the creation of any content that promotes or facilitates the same;
- to harass, harm, abuse, or encourage the harm of individuals or specific groups;
- to violate the security, integrity, or availability of any user, network, computer or communications system, software application, or network or computing device;
- to infringe or misappropriate the intellectual property rights of others;
- to distribute, publish, send, or facilitate the sending of unsolicited mass email or other messages, promotions, advertising, or solicitations (or “spam”);
- to intentionally circumvent safety measures or model alignment to enable model functionality disabled by Amazon or that otherwise violates this Policy.

### Responsible AI Requirements

It is Licensee's obligation to ensure that Amazon Ergo is used and deployed in a safe and responsible manner with appropriate additional guardrails for its use case. Amazon Ergo is not intended for individuals under the age of 18. It is Licensee's duty to disclose the risks associated with its use of Amazon Ergo to end users.

Licensee and its end users are responsible for all decisions made, advice given, actions taken, and failures to take action based on use of Amazon Ergo. Output generated by a machine learning model is probabilistic, and generative AI may produce inaccurate or inappropriate content. Outputs should be evaluated for accuracy and appropriateness for each use case.

Amazon Ergo is not intended to be used for any prohibited practices under the EU AI Act or other applicable laws, and is not intended, designed, or validated for any use classified as high-risk under Article 6 of the EU AI Act.

If Licensee or its end users use Amazon Ergo to make consequential decisions, Licensee must evaluate the potential risks of its use case and implement appropriate human oversight, testing, and other use case-specific safeguards to mitigate such risks. Consequential decisions include those impacting a person’s fundamental rights, health, or safety (e.g., medical diagnosis, judicial proceedings, access to critical benefits like housing or government benefits, opportunities like education, decisions to hire or terminate employees, or access to lending/credit, and providing legal, financial, or medical advice).

It’s Licensee's responsibility to ensure compliance with any laws, rules, and regulations applicable to its use of Amazon Ergo including by providing any legally adequate notices and obtaining any necessary consents.

```

### Model card: License section (verbatim)

```text
Ergo's weights are available under the [Amazon Ergo Open-Weights License](https://huggingface.co/Amazon-FMR/Ergo-mxfp8/blob/main/LICENSE.md). The license is free of charge. You can run, fine-tune, modify, and redistribute Ergo, and build it into commercial products, as long as you follow the acceptable use policy.
```

