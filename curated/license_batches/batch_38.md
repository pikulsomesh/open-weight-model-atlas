# License batch 38 (2026-12-01)

> For each model family below, classify into tiers A-E per 03_license_tiers.md (strict policy: debatable cases take the more conservative tier with a treatment_note). For each, output YAML: family, license_name, tier, conditions (list: mau_cap, attribution, naming_restriction, aup, maas_restriction, region_exclusion, output_use_restriction, copyleft_scope, non_commercial), the verbatim clause (<= 2 sentences) driving each condition, effective use-case verdicts (internal_tool, saas, on_device, finetune_redistribute, api_resale: allowed / conditional / prohibited / unclear), treatment_note, and confidence. Mark anything ambiguous E.

## Family `liquidai/lfm2.5-embedding`

- Representative repo: https://huggingface.co/LiquidAI/LFM2.5-Embedding-350M (23,466 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: LICENSE
- Gated: no

### `LICENSE` (verbatim)
Source: https://huggingface.co/LiquidAI/LFM2.5-Embedding-350M/blob/main/LICENSE

```text
LFM Open License v1.0 

TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

1. Definitions.

"License" shall mean the terms and conditions for use, reproduction, and distribution as defined by this document.

"Licensor" shall mean Liquid AI, Inc.

"Legal Entity" shall mean the union of the acting entity and all other entities that control, are controlled by, or are under common control with that entity. For the purposes of this definition, "control" means (i) the power, direct or indirect, to cause the direction or management of such entity, whether by contract or otherwise, or (ii) ownership of fifty percent (50%) or more of the outstanding shares, or (iii) beneficial ownership of such entity.

"You" (or "Your") shall mean an individual or Legal Entity exercising permissions granted by this License.

"Source" form shall mean the preferred form for making modifications, including but not limited to software source code, documentation source, and configuration files.

"Object" form shall mean any form resulting from mechanical transformation or translation of a Source form, including but not limited to compiled object code, generated documentation, and conversions to other media types.

"Work" shall mean the work of authorship, whether in Source or Object form, made available under the License, as indicated by a copyright notice that is included in or attached to the work.

"Derivative Works" shall mean any work, whether in Source or Object form, that is based on (or derived from) the Work and for which the editorial revisions, annotations, elaborations, or other modifications represent, as a whole, an original work of authorship. For the purposes of this License, Derivative Works shall not include works that remain separable from, or merely link (or bind by name) to the interfaces of, the Work and Derivative Works thereof.

"Contribution" shall mean any work of authorship, including the original version of the Work and any modifications or additions to that Work or Derivative Works thereof, that is intentionally submitted to Licensor for inclusion in the Work by the copyright owner or by an individual or Legal Entity authorized to submit on behalf of the copyright owner. For the purposes of this definition, "submitted" means any form of electronic, verbal, or written communication sent to the Licensor or its representatives, including but not limited to communication on electronic mailing lists, source code control systems, and issue tracking systems that are managed by, or on behalf of, the Licensor for the purpose of discussing and improving the Work, but excluding communication that is conspicuously marked or otherwise designated in writing by the copyright owner as "Not a Contribution."

"Contributor" shall mean Licensor and any individual or Legal Entity on behalf of whom a Contribution has been received by Licensor and subsequently incorporated within the Work.

"Commercial Use" shall mean any use of the Work for direct or indirect commercial advantage or monetary compensation.

"Qualified Non-Profit Organization" shall mean a Legal Entity that is organized and operated exclusively for religious, charitable, scientific, testing for public safety, literary, or educational purposes, and which is exempt from federal income tax under Section 501(c)(3) of the United States Internal Revenue Code of 1986, as amended, or any equivalent non-profit or charitable organization in a foreign jurisdiction.

"Non-Commercial or Research Purposes" shall mean purposes that do not involve any use of the Work or a Derivative Work for Commercial Use.

"Threshold" shall mean annual revenue of 10 million United States dollars ($10,000,000) or more.

2. Grant of Copyright License. Subject to the terms and conditions of this License, including the Commercial Use limitation set forth in Section 5, each Contributor hereby grants to You a perpetual, worldwide, non-exclusive, no-charge, royalty-free, irrevocable copyright license to reproduce, prepare Derivative Works of, publicly display, publicly perform, sublicense, and distribute the Work and such Derivative Works in Source or Object form.

3. Grant of Patent License. Subject to the terms and conditions of this License, including the Commercial Use limitation set forth in Section 5, each Contributor hereby grants to You a perpetual, worldwide, non-exclusive, no-charge, royalty-free, irrevocable (except as stated in this section) patent license to make, have made, use, offer to sell, sell, import, and otherwise transfer the Work, where such license applies only to those patent claims licensable by such Contributor that are necessarily infringed by their Contribution(s) alone or by combination of their Contribution(s) with the Work to which such Contribution(s) was submitted. If You institute patent litigation against any entity (including a cross-claim or counterclaim in a lawsuit) alleging that the Work or a Contribution incorporated within the Work constitutes direct or contributory patent infringement, then any patent licenses granted to You under this License for that Work shall terminate as of the date such litigation is filed.

4. Redistribution. You may reproduce and distribute copies of the Work or Derivative Works thereof in any medium, with or without modifications, and in Source or Object form, provided that You meet the following conditions:

(a) You must give any other recipients of the Work or Derivative Works a copy of this License; and

(b) You must cause any modified files to carry prominent notices stating that You changed the files; and

(c) You must retain, in the Source form of any Derivative Works that You distribute, all copyright, patent, trademark, and attribution notices from the Source form of the Work, excluding those notices that do not pertain to any part of the Derivative Works; and

(d) If the Work includes a "NOTICE" text file as part of its distribution, then any Derivative Works that You distribute must include a readable copy of the attribution notices contained within such NOTICE file, excluding those notices that do not pertain to any part of the Derivative Works, in at least one of the following places: within a NOTICE text file distributed as part of the Derivative Works; within the Source form or documentation, if provided along with the Derivative Works; or, within a display generated by the Derivative Works, if and wherever such third-party notices normally appear. The contents of the NOTICE file are for informational purposes only and do not modify the License. You may add Your own attribution notices within Derivative Works that You distribute, alongside or as an addendum to the NOTICE text from the Work, provided that such additional attribution notices cannot be construed as modifying the License.

You may add Your own copyright statement to Your modifications and may provide additional or different license terms and conditions for use, reproduction, or distribution of Your modifications, or for any such Derivative Works as a whole, provided Your use, reproduction, and distribution of the Work otherwise complies with the conditions stated in this License.

5. Commercial Use Limitation.

(a) The rights granted under this License for Commercial Use are conditioned upon You or Your Legal Entity not exceeding the Threshold.

(b) Any Commercial Use of the Work or a Derivative Work by a Legal Entity that exceeds the Threshold is not licensed under this Agreement.

(c) The Threshold shall not apply to a Qualified Non-Profit Organization's use of the Work or a Derivative Work for Non-Commercial or Research Purposes.

6. Submission of Contributions. Unless You explicitly state otherwise, any Contribution intentionally submitted for inclusion in the Work by You to the Licensor shall be under the terms and conditions of this License, without any additional terms or conditions. Notwithstanding the above, nothing herein shall supersede or modify the terms of any separate license agreement you may have executed with Licensor regarding such Contributions.

7. Trademarks. This License does not grant permission to use the trade names, trademarks, service marks, or product names of the Licensor, except for the reasonable and customary use in describing the origin of the Work and reproducing the content of the NOTICE file.

8. Disclaimer of Warranty. Unless required by applicable law or agreed to in writing, Licensor provides the Work (and each Contributor provides its Contributions) on an "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied, including, without limitation, any warranties or conditions of TITLE, NON-INFRINGEMENT, MERCHANTABILITY, or FITNESS FOR A PARTICULAR PURPOSE. You are solely responsible for determining the appropriateness of using or redistributing the Work and assume any risks associated with Your exercise of permissions under this License.

9. Limitation of Liability. In no event and under no legal theory, whether in tort (including negligence), contract, or otherwise, unless required by applicable law (such as deliberate and grossly negligent acts) or agreed to in writing, shall any Contributor be liable to You for damages, including any direct, indirect, special, incidental, or consequential damages of any character arising as a result of this License or out of the use or inability to use the Work (including but not limited to damages for loss of goodwill, work stoppage, computer failure or malfunction, or any and all other commercial damages or losses), even if such Contributor has been advised of the possibility of such damages.

10. Accepting Warranty or Additional Liability. While redistributing the Work or Derivative Works thereof, You may choose to offer, and charge a fee for, acceptance of support, warranty, indemnity, or other liability obligations and/or rights consistent with this License. However, in accepting such obligations, You may act only on Your own behalf and on Your sole responsibility, not on behalf of any other Contributor, and only if You agree to indemnify, defend, and hold each Contributor harmless for any liability incurred by, or claims asserted against, such Contributor by reason of your accepting any such warranty or additional liability.

11. Termination. This License will terminate automatically and immediately if You fail to comply with any of its terms and conditions. Upon termination, You must cease all use of the Work and any Derivative Works and delete all copies in Your possession.

END OF TERMS AND CONDITIONS
```

## Family `indexteam/indextts-2`

- Representative repo: https://huggingface.co/IndexTeam/IndexTTS-2 (22,408 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

### `LICENSE.txt` (verbatim)
Source: https://huggingface.co/IndexTeam/IndexTTS-2/blob/main/LICENSE.txt

```text
bilibili Model Use License Agreement

By clicking “I agree” to this bilibili Model Use License Agreement (“this Agreement”) , or by otherwise using any portion or element of the Model or any Derivative Work, you will be deemed to have recognized and accepted the content of this Agreement, which is effective immediately. If you do not agree to this Agreement, you must immediately cease all use and permanently delete the Model and any Derivative Works.

1. Definitions
1.1 “This Agreement”: means the bilibili Model Use License Agreement, including all of its terms and conditions.
1.2 “We”, “us”, or “our”: means bilibili , the original right-holder of the Model.
1.3 “You”: means any natural person or legal entity exercising rights granted by this Agreement and/or using the Model for any purpose and in any field of use.
1.4 “Model”: means the artificial-intelligence model named “bilibili indextts2”, including but not limited to model weights and final code, in each case only to the extent that such components are published by us at https://github.com/index-tts/index-tts.
1.5 “Derivative Work”: means any derivative of the Model, including without limitation:
 (i) any modification of the Model, model outputs, or their derivatives;
 (ii) any work based on the Model, model outputs, or their derivatives; 
 (iii) any other machine learning model which is created by re-training, fine-tuning, quantizing, LoRA, parameter-efficient fine-tuning, or any other method involving incremental weights or merged checkpoints, in each case based on the Model, model outputs, or their derivatives.
1.6 “Use”: means downloading, copying, training, modifying, creating Derivative Works, distributing, publishing, running, fine-tuning, publicly displaying, communicating to the public, or otherwise exploiting the Model or any Derivative Work.

2. Scope of License and Restrictions
2.1 Subject to the terms and conditions of this Agreement, we grant you a worldwide, non-exclusive, non-transferable, royalty-free limited license to Use the Model or any Derivative Work based on the intellectual properties or other rights owned by Us embodied in the Model or any Derivative Work.
2.2 If You intend to Use, or have already Used, the Model or any Derivative Work, and either (i) your or any of your Affiliates’ products or services had more than 100 million monthly active users in the immediately preceding calendar month, or (ii) your or any of your Affiliates’ annual revenue in the immediately preceding calendar year exceeded RMB 1 billion, You must request a separated license from us, which We may grant to You in our sole discretion. You are not authorized to exercise any of the rights under this Agreement unless and until We have expressly granted You such rights in writing.
2.3 This Agreement is an open-source license for the Model in which we possess intellectual properties and other rights. It governs your Use of the Model only and does not limit any rights that we have regarding the Model.

3. Disclaimer and Risk Allocation
3.1 The Model and any outputs generated thereby are provided “AS IS,” without warranty of any kind, express or implied, including but not limited to warranties of merchantability, fitness for a particular purpose, non-infringement, absence of errors or omissions, continuity, accuracy, reliability, or stability. You are solely responsible for determining the appropriateness of using or redistributing the Model and assume all risks associated with exercising any rights granted under this Agreement.
3.2 You shall bear sole responsibility for any infringement, illegality, breach of contract, damages, fines, regulatory investigations, or other liabilities (including, without limitation, infringement of third-party patents, copyrights, trademarks, trade secrets, personality rights, data-protection rights, or any other rights) arising out of or related to your Use of the Model or any outputs generated thereby. We assume no joint, several, supplementary, or advance payment liability.
3.3 Under no circumstances shall we be liable to you or any third party for any direct, indirect, incidental, special, punitive, or consequential damages (including, without limitation, loss of data, business interruption, or loss of profits) arising out of or related to the Use of the Model, even if we have been advised of the possibility of such damages.
3.4 Additional Obligations for You and Downstream Recipients
a) You must ensure that any downstream recipient of the Model or any Derivative Work that you distribute complies with this Agreement, and you must impose appropriate contractual terms on such downstream recipients. If any downstream recipient breaches this Agreement, you shall be responsible for the consequences thereof.
b) You must retain all original copyright notices and a copy of this Agreement in every copy of the Model or any Derivative Work that you Use.
c) You may not Use the bilibili indextts2 or any Derivative Work to improve any AI model, except for the bilibili indextts2 itself, its Derivative Works，or non-commercial AI models.

4. Compliance Obligations
4.1 Usage Restrictions
a) If you distribute a Derivative Work, you must clearly state in the distribution page or accompanying documentation: “Any modifications made to the original model in this Derivative Work are not endorsed, warranted, or guaranteed by the original right-holder of the original model, and the original right-holder disclaims all liability related to this Derivative Work.”
b) If your Use of the Model or any Derivative Work incorporates any third-party data or weights, you must obtain all necessary authorizations on your own and bear full responsibility for compliance.
c) You may not Use the Model or any Derivative Work for any purpose that violates the laws or regulatory requirements of the jurisdiction where the outputs and/or the Model are generated or used (including, without limitation, generating false information, discriminatory content, or content that infringes privacy).
d) If the Model or any Derivative Work is capable of generating content, you must ensure that such content does not violate the laws or regulatory requirements of the applicable jurisdiction (including, without limitation, generating false information, discriminatory content, or content that infringes privacy).
4.2 Prohibited High-Risk Use
You must ensure that the Model and any Derivative Work are not deployed, directly or indirectly, in high-risk scenarios such as medical diagnosis, autonomous driving, military applications, critical-infrastructure control, large-scale biometric surveillance, or automated decision-making (e.g., credit or employment evaluations). If you insist on such deployment, you must independently complete all compliance obligations under applicable laws and regulations (including but not limited to GDPR, CCPA, HIPAA, export-control laws, and AI-specific regulations), and we shall bear no liability for any consequences arising therefrom.
4.3 Infringement Liability
Should any third party raise claims against you with respect to any Derivative Work you develop or your Use of the Model or any Derivative Work, you shall bear full and independent responsibility for defending against and resolving such claims. If your actions cause us to incur any third-party claims, administrative penalties, or other losses, you shall indemnify us for all losses we thereby suffer, including but not limited to attorney fees, litigation costs, damages, and fines, and shall take all necessary measures to eliminate any adverse impact on us.

5. Reserved Rights
5.1 We reserve the right to revoke the license granted to you under this Agreement in the event of your breach. Upon revocation, you must immediately cease all Use and permanently delete all copies of the Model and any Derivative Work. Sections 3 and 6 of this Agreement shall survive termination of this Agreement under this circumstance.
5.2 Nothing in this Agreement grants you any right to use our trade names, trademarks, service marks, or product names, except as reasonably and customarily required to describe the origin of the Model or any Derivative Work—such as reproducing the content of a NOTICE file under Section 3.4 of this Agreement.
5.3 If you or any of your Affiliates institutes or participates in any legal proceeding (including any cross-claim or counterclaim in a lawsuit) against us or any of our Affiliates, alleging that the Model or any output or any portion thereof infringes any intellectual property or other rights that you own or control, all licenses granted to you under this Agreement shall terminate automatically as of the date such proceeding is filed.

6. Governing Law and Dispute Resolution
6.1 This Agreement shall be governed by and construed in accordance with the laws of the People’s Republic of China.
6.2 In the event of any dispute arising out of or in connection with this Agreement, the parties shall first attempt to resolve such dispute through friendly negotiation. If negotiation fails, the dispute shall be submitted to the Shanghai Arbitration Commission for arbitration in accordance with its then-effective arbitration rules. The arbitration award shall be final and binding on both parties. The prevailing party shall be entitled to recover reasonable costs, including notarization and investigation fees, arbitration costs, attorneys’ fees, and travel expenses.

7. Severability
If any provision of this Agreement is held to be invalid or unenforceable, the remaining provisions shall remain in full force and effect. The invalid or unenforceable provision shall be replaced with a valid and enforceable provision that, to the maximum extent permitted by law, most closely reflects the original intent of the invalid or unenforceable provision.

8. Version Updates
We may release new versions of the AI Model Use License Agreement. Any new version will apply only to Uses occurring after the date of its release. If you obtained the Model under an earlier version, the new version will not have retroactive effect; nevertheless, you are encouraged to adopt the new version voluntarily.

9. Language Version
In the event of any discrepancy or conflict between the English-language version set forth above and the Chinese-language version of this bilibili Model Use License Agreement, the Chinese-language version shall prevail for all purposes and shall govern the rights and obligations of the parties.

```

### `LICENSE_ZH.txt` (verbatim)
Source: https://huggingface.co/IndexTeam/IndexTTS-2/blob/main/LICENSE_ZH.txt

```text
bilibili模型使用许可协议

若您点击同意《bilibili模型使用许可协议》（“本协议”），或使用我方模型或衍生品的任何部分或元素，即视为您已确认并接受本协议内容，本协议立即生效。若您不同意本协议，应立即停止使用并删除模型及衍生品。

1.定义
1.1 本协议：指《bilibili 模型使用许可协议》，包括本协议所规定的所有条款和条件。
1.2 我方：指bilibili即模型的原始权利人。
1.3 您：指行使本许可协议授予的权利和/或使用“模型”的自然人或法人实体。
1.4 模型：指名为“bilibili indextts2”的AI模型，包括模型权重、最终代码等组件，具体范围以我方在https://github.com/index-tts/index-tts发布的组件为限。
1.5 衍生品：指模型的衍生品，包括但不限于：（i）对模型、模型输出及其衍生品的修改；（ii）基于模型、模型输出及其衍生品的创作；（iii）对模型、模型输出及其衍生品再训练、微调、量化、LoRA、参数高效微调、以任何增量权重或合并的检查点等方式创建的任何模型。
1.6 使用：指通过下载、复制、训练、修改、创作衍生品、分发、发布、运行、微调、公开展示、传播或以其他方式利用本模型或其衍生品的行为。

2. 许可范围和限制
2.1 根据本协议的条款与条件，基于对模型或其衍生品中包含的我方拥有的任何知识产权和其他权利，我方特此授予您一项全球范围、非独占、不可转让、免费的使用许可。
2.2若您拟使用或者已使用我方模型或其衍生品，如果您或者您的关联方提供的产品或服务在前一自然月的月活跃用户数超过1亿，或者如果您或者您的关联方在上一自然年的年收入超过1亿人民币的，您必须向我方申请该模型或其衍生品的商业许可，我方可自行决定是否授予您该许可。您无权行使本协议项下的任何权利，除非我方另行明确授予您该等许可。
2.3 本协议作为我方享有知识产权和其他权利的模型的开源许可协议，仅约束您对我方模型的使用行为，并不限制我方对该模型享有的任何权利。

3. 免责声明与风险约定
3.1 模型及其任何输出均“按原样”提供，我方及其关联方不提供任何形式的明示或暗示的保证，包括但不限于适销性、特定用途适用性、不侵权、没有错误或疏漏、持续性、准确性、可靠性、稳定性的保证。您需自行负责判断使用或再分发本作品的适当性，并承担行使本许可证所授予权限相关的所有风险。
3.2 您因使用模型或利用其输出内容而产生的任何侵权、违法、违约、赔偿、罚款、监管调查或其他法律责任（包括但不限于侵犯第三方专利、版权、商标、商业秘密、人格权、数据保护权等），均由您独自承担。我方不承担任何连带责任、补充责任或垫付责任。
3.3 在任何情况下，我方对因使用本模型而产生的任何直接、间接、附带、特殊、惩罚性或后果性损失（包括但不限于数据丢失、业务中断、利润损失等）不承担责任，即使我方已被告知该等损失的可能性。
3.4 对您和下游用户的其他约束
a)您应确保下游用户在使用您发布的本模型或您基于本模型开发的衍生品时，同样遵守本协议的相关规定，并通过合适的协议或条款对下游用户进行约束。若下游用户违反本协议规定，您需承担相应责任。
b)您需在您使用的本模型或您基于本模型开发的衍生品的所有副本中保留原始版权声明及本使用许可协议。
c）您不得使用bilibili indextts2或其衍生品来改进任何AI模型（bilibili indextts2或其衍生品、非商业用途的AI模型除外）。

4. 合规义务
4.1使用限制
a) 若您发布模型的衍生品，必须在发布页面或附随文档中清晰声明“该衍生品对原模型所作的任何改动与原模型原始权利人无关，原始权利人对该衍生品不背书、不担保、不承担责任”。
b) 若您使用模型或模型衍生品的过程中引入任何第三方数据或权重，您须自行取得合法授权并承担全部合规责任。
c) 不得将模型及模型衍生品用于违反输出地/使用地法律或监管要求的用途（包括但不限于生成虚假信息、歧视性内容、侵犯隐私等）。
d) 若模型或模型衍生品具备生成内容功能，您须确保其输出内容不违反输出地/使用地法律或监管要求的用途（包括但不限于生成虚假信息、歧视性内容、侵犯隐私等）。
4.2 禁止高风险场景
您须自行确保不在医疗诊断、自动驾驶、军事、关键基础设施控制、大规模生物识别监控、自动化决策（如信贷、就业评估）等高风险场景直接部署本模型及其衍生品。若您坚持部署，应自行完成符合适用法规（包括 GDPR、CCPA、HIPAA、出口管制、AI 特定法规等）的全部合规要求，我方对因此产生的任何后果概不负责。
4.3 侵权责任
如第三方就您开发的模型衍生品或您使用模型或其衍生品等行为主张权利，您应独立承担全部责任。若因您的行为导致我方遭受任何第三方索赔、行政处罚或其他损失，您应负责赔偿我方因此遭受的全部损失，包括但不限于律师费、诉讼费、赔偿金、罚款等，并采取一切必要措施消除对我方的负面影响。

5. 保留权利
5.1我方保留在您违反协议的情况下撤销本协议对您授权之权利。协议撤销后，您必须立即删除并停止使用材料。在本协议终止后，本协议第3条、第6条仍然有效。
5.2 本许可证不授予使用我方的商号、商标、服务标记或产品名称的权限，除非在合理且惯例性地描述模型或衍生品的来源，例如本许可证3.4的规定，以及复制 NOTICE 文件内容时需要使用。
5.3 若您或您的关联方对我方或我方任何关联实体提起诉讼或其他程序（包括诉讼中的交叉索赔或反诉），主张模型或其任何输出结果或其任何部分侵犯了您拥有或可许可的知识产权或其他权利，则本协议授予您的所有许可自该诉讼或程序提起之日起终止。

6. 法律适用与争议解决
6.1 本协议适用中华人民共和国法律法规。
6.2 在本协议履行中，若发生争议，双方应本着友好协商的原则解决问题；如协商不成，双方均应将争议提交至上海仲裁委员会根据其仲裁规则进行仲裁，仲裁是一裁终局的，对双方均有约束力。由仲裁败诉方承担本次仲裁产生的公证调查费、仲裁费、律师费、差旅费等实际产生费用。

7. 可分割性
若本协议任何条款被认定为无效或不可执行，不影响其余条款之效力；无效部分应在法律允许的最大范围内按最接近原意的有效条款替代。

8. 协议版本更新
我方可发布新版 AI模型使用许可协议。新版仅适用于发布后新产生的使用行为，若您已按旧版获取模型，新版协议并无溯及力，但鼓励您主动更新。


```

## Family `darknight9121/flux.2-klein`

- Representative repo: https://huggingface.co/darknight9121/FLUX.2-klein-base-9B-bucket-uncensored (22,286 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

### `LICENSE.md` (verbatim)
Source: https://huggingface.co/darknight9121/FLUX.2-klein-base-9B-bucket-uncensored/blob/main/LICENSE.md

```text
FLUX Non-Commercial License v2.1

Black Forest Labs Inc. (“we” or “our” or “Company”) is pleased to make the weights, parameters, and inference code for the FLUX Model (as defined below) freely available for your non-commercial and non-production use as set forth in this FLUX Non-Commercial License (“License”).  “FLUX Model” includes, individually and collectively, the models denoted as FLUX.x [dev], where “.x” denotes the FLUX Model version number, and models made available under the License, as indicated by a license notice that is included in or attached to the work, and their elements which includes algorithms, software, checkpoints, parameters, source code (inference code, evaluation code, and if applicable, fine-tuning code) and any other materials associated with the FLUX AI models made available by Company under this License, including if any, the technical documentation, manuals, and instructions for the use and operation thereof. Note that we may also make available certain elements of what is included in the definition of “FLUX Model” under a separate license, such as the inference code, and nothing in this License will be deemed to restrict or limit any other licenses granted by us in such elements.

By downloading, accessing, using, Distributing (as defined below), or creating a Derivative (as defined below) of the FLUX Model, you agree to the terms of this License. If you do not agree to this License, then you do not have any rights to access, use, Distribute or create a Derivative of the FLUX Model and you must immediately cease using the FLUX Model. If you are agreeing to be bound by the terms of this License on behalf of your employer or other entity, you represent and warrant to us that you have full legal authority to bind your employer or such entity to this License. If you do not have the requisite authority, you may not accept the License or access the FLUX Model on behalf of your employer or other entity.

 1. Definitions.
 - a. “Derivative”  means any (i) modified version of the FLUX Model (including but not limited to any customized or fine-tuned version thereof), (ii) work based on the FLUX Model, or (iii) any other derivative work thereof. For the avoidance of doubt, Outputs are not considered Derivatives under this License.
 - b. “Distribution” or “Distribute” or “Distributing” means providing or making available, by any means, a copy of the FLUX Model and/or the Derivatives as the case may be.
 - c. “Non-Commercial Purpose” means any of the following uses, but only so far as you do not receive any direct or indirect payment arising from the use of the FLUX Model, Derivatives, or Content Filters (as defined below): (i) personal use for research, experimentation, and testing for the benefit of public knowledge, personal study, private entertainment, hobby projects, or otherwise not directly or indirectly connected to any commercial activities, business operations, or employment responsibilities; (ii) use by commercial or for-profit entities for testing, evaluation, or non-commercial research and development in a non-production environment; and (iii) use by any charitable organization for charitable purposes, or for testing or evaluation. For clarity, use (a) for revenue-generating activity, (b) in direct interactions with or that has impact on end users, or (c) to train, fine tune, or distill other models for commercial use, in each case, is not a Non-Commercial Purpose.
 - d. “Outputs” means any content generated by the operation of the FLUX Model or Derivatives from an input (such as an image input) or prompt (i.e., text instructions) provided by users. For the avoidance of doubt, Outputs do not include any components of the FLUX Model, such as any fine-tuned versions of the FLUX Model, the weights, or parameters.
 - e.   “you” or “your” means the individual or entity entering into this License with Company.

2. License Grant.
- a. License. Subject to your compliance with this License, Company grants you a non-exclusive, worldwide, non-transferable, non-sublicensable, revocable, royalty free, and limited license to access, use, create Derivatives of, and Distribute the FLUX Model and Derivatives solely for your Non-Commercial Purposes. The foregoing license is personal to you, and you may not assign or sublicense this License or any other rights or obligations under this License without Company’s prior written consent; any such assignment or sublicense will be void and will automatically and immediately terminate this License.  Any restrictions set forth herein regarding the FLUX Model also apply to any Derivative you create or that are created on your behalf.
- b. Non-Commercial Use Only.  You may only access, use, Distribute, or create Derivatives of the FLUX Model or Derivatives for Non-Commercial Purposes.  If you want to use a FLUX Model or a Derivative for any purpose that is not expressly authorized under this License, such as for a commercial activity, you must request a license from Company, which Company may grant to you in Company’s sole discretion and which additional use may be subject to a fee, royalty or other revenue share. Please see https://bfl.ai/licensing if you would like a commercial license.
- c. Reserved Rights. The grant of rights expressly set forth in this License are the complete grant of rights to use the FLUX Model, and no other licenses are granted, whether by waiver, estoppel, implication, equity, or otherwise. Company and its licensors reserve all rights not expressly granted by this License.
- d. Outputs. We claim no ownership rights in and to the Outputs. You are solely responsible for the Outputs you generate and their subsequent uses in accordance with this License. You may use Output for any purpose (including for commercial purposes), except as expressly prohibited herein. You may not use the Output to train, fine-tune, or distill a model that is competitive with a FLUX Model.
- e. You may access, use, Distribute, or create Output of the FLUX Model or Derivatives if you: (i) (A) implement and maintain content filtering measures (“Content Filters”) for your use of the FLUX Model or Derivatives to prevent the creation, display, transmission, generation, or dissemination of unlawful or infringing content, which may include Content Filters that we may make available for use with the FLUX Model (“Provided Content Filters”), or (B) ensure Output undergoes review for unlawful or infringing content before public or non-public distribution, display, transmission or dissemination; and (ii) ensure Output includes disclosure (or other indication) that the Output was generated or modified using artificial intelligence technologies to the extent required under applicable law.

3. Distribution. Subject to this License, you may Distribute copies of the FLUX Model and/or Derivatives made by you, under the following conditions:
- a. you must make available a copy of this License to third-party recipients of the FLUX Mode and/or Derivatives you Distribute, and specify that any rights to use the FLUX Model and/or Derivatives shall be directly granted by Company to said third-party recipients pursuant to this License;
- b. you must prominently display the following notice alongside the Distribution of the FLUX Model or Derivative (such as via a “Notice” text file distributed as part of such FLUX Model or Derivative) (the “Attribution Notice”):

> This FLUX Model is licensed by Black Forest Labs Inc. under the FLUX Non-Commercial License. Copyright Black Forest Labs Inc. IN NO EVENT SHALL BLACK FOREST LABS INC. BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH USE OF THIS MODEL.

- c. in the case of Distribution of Derivatives made by you: (i) you must also include in the Attribution Notice a statement that you have modified the applicable FLUX Model; (ii) any terms and conditions you impose on any third-party recipients relating to Derivatives made by or for you shall neither limit such third-party recipients’ use of the FLUX Model or any Derivatives made by or for Company in accordance with this License nor conflict with any of its terms and conditions and must include disclaimer of warranties and limitation of liability provisions that are at least as protective of Company as those set forth herein; and (iii) you must not misrepresent or imply, through any means, that the Derivatives made by or for you and/or any modified version of the FLUX Model you Distribute under your name and responsibility is an official product of the Company or has been endorsed, approved or validated by the Company, unless you are authorized by Company to do so in writing.

4. Restrictions.  You will not, and will not permit, assist or cause any third party to
- a. use, modify, copy, reproduce, create Derivatives of, or Distribute the FLUX Model (or any Derivative thereof, or any data produced by the FLUX Model), in whole or in part, (i) for any commercial or production purposes, (ii) military purposes, (iii) purposes of surveillance, including any research or development relating to surveillance, (iv) biometric processing, (v) in any manner that infringes, misappropriates, or otherwise violates (or is likely to infringe, misappropriate, or otherwise violate) any third party’s legal rights, including rights of publicity or “digital replica” rights, (vi) in any unlawful, fraudulent, defamatory, or abusive activity, (vii) to generate unlawful content, including child sexual abuse material, or non-consensual intimate images; or (viii) in any manner that violates any applicable law and any privacy or security laws, rules, regulations, directives, or governmental requirements (including the General Data Privacy Regulation (Regulation (EU) 2016/679), the California Consumer Privacy Act, any and all laws governing the processing of biometric information, and the EU Artificial Intelligence Act (Regulation (EU) 2024/1689), as well as all amendments and successor laws to any of the foregoing);
  - b. alter or remove copyright and other proprietary notices which appear on or in any portion of the FLUX Model;
  - c. utilize any equipment, device, software, or other means to circumvent or remove any security or protection used by Company in connection with the FLUX Model, or to circumvent or remove any usage restrictions, or to enable functionality disabled by FLUX  Model;
  - d. offer or impose any terms on the FLUX Model that alter, restrict, or are inconsistent with the terms of this License;
  - e. violate any applicable U.S. and non-U.S. export control and trade sanctions laws (“Export Laws”) in connection with your use or Distribution of any FLUX Model;
  - f. directly or indirectly Distribute, export, or otherwise transfer FLUX Model (i) to any individual, entity, or country prohibited by Export Laws; (ii) to anyone on U.S. or non-U.S. government restricted parties lists; (iii) for any purpose prohibited by Export Laws, including nuclear, chemical or biological weapons, or missile technology applications; (iv) use or download FLUX Model if you or they are (a) located in a comprehensively sanctioned jurisdiction, (b) currently listed on any U.S. or non-U.S. restricted parties list, or (c) for any purpose prohibited by Export Laws; and (v) will not disguise your location through IP proxying or other methods.

5. DISCLAIMERS.  THE FLUX MODEL AND PROVIDED CONTENT FILTERS ARE PROVIDED “AS IS” AND “WITH ALL FAULTS” WITH NO WARRANTY OF ANY KIND, EXPRESS OR IMPLIED. COMPANY EXPRESSLY DISCLAIMS ALL REPRESENTATIONS AND WARRANTIES, EXPRESS OR IMPLIED, WHETHER BY STATUTE, CUSTOM, USAGE OR OTHERWISE AS TO ANY MATTERS RELATED TO THE FLUX MODEL AND PROVIDED CONTENT FILTERS, INCLUDING BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE, TITLE, SATISFACTORY QUALITY, OR NON-INFRINGEMENT. COMPANY MAKES NO WARRANTIES OR REPRESENTATIONS THAT THE FLUX MODEL AND PROVIDED CONTENT FILTERS WILL BE ERROR FREE OR FREE OF VIRUSES OR OTHER HARMFUL COMPONENTS, OR PRODUCE ANY PARTICULAR RESULTS.

6. LIMITATION OF LIABILITY.  TO THE FULLEST EXTENT PERMITTED BY LAW, IN NO EVENT WILL COMPANY BE LIABLE TO YOU OR YOUR EMPLOYEES, AFFILIATES, USERS, OFFICERS OR DIRECTORS (A) UNDER ANY THEORY OF LIABILITY, WHETHER BASED IN CONTRACT, TORT, NEGLIGENCE, STRICT LIABILITY, WARRANTY, OR OTHERWISE UNDER THIS LICENSE, OR (B) FOR ANY INDIRECT, CONSEQUENTIAL, EXEMPLARY, INCIDENTAL, PUNITIVE OR SPECIAL DAMAGES OR LOST PROFITS, EVEN IF COMPANY HAS BEEN ADVISED OF THE POSSIBILITY OF SUCH DAMAGES. THE FLUX MODEL, ITS CONSTITUENT COMPONENTS, PROVIDED CONTENT FILTERS, AND ANY OUTPUT (COLLECTIVELY, “MODEL MATERIALS”) ARE NOT DESIGNED OR INTENDED FOR USE IN ANY APPLICATION OR SITUATION WHERE FAILURE OR FAULT OF THE MODEL MATERIALS COULD REASONABLY BE ANTICIPATED TO LEAD TO SERIOUS INJURY OF ANY PERSON, INCLUDING POTENTIAL DISCRIMINATION OR VIOLATION OF AN INDIVIDUAL’S PRIVACY RIGHTS, OR TO SEVERE PHYSICAL, PROPERTY, OR ENVIRONMENTAL DAMAGE (EACH, A “HIGH-RISK USE”). IF YOU ELECT TO USE ANY OF THE MODEL MATERIALS FOR A HIGH-RISK USE, YOU DO SO AT YOUR OWN RISK. YOU AGREE TO DESIGN AND IMPLEMENT APPROPRIATE DECISION-MAKING AND RISK-MITIGATION PROCEDURES AND POLICIES IN CONNECTION WITH A HIGH-RISK USE SUCH THAT EVEN IF THERE IS A FAILURE OR FAULT IN ANY OF THE MODEL MATERIALS, THE SAFETY OF PERSONS OR PROPERTY AFFECTED BY THE ACTIVITY STAYS AT A LEVEL THAT IS REASONABLE, APPROPRIATE, AND LAWFUL FOR THE FIELD OF THE HIGH-RISK USE.

7. INDEMNIFICATION. You will indemnify, defend and hold harmless Company and our subsidiaries and affiliates, and each of our respective shareholders, directors, officers, employees, agents, successors, and assigns (collectively, the “Company Parties”) from and against any losses, liabilities, damages, fines, penalties, and expenses (including reasonable attorneys’ fees) incurred by any Company Party in connection with any claim, demand, allegation, lawsuit, proceeding, or investigation (collectively, “Claims”) arising out of or related to  (a) your access to or use of the FLUX Model (including in connection with any Output, results or data generated from such access or use, or from your access or use of any Content Filters), including any High-Risk Use; (b) your Content Filters, including your failure to implement any Content Filters where required by this License such as in Section 2(e); (c) your violation of this License; or (d) your violation, misappropriation or infringement of any rights of another (including intellectual property or other proprietary rights and privacy rights). You will promptly notify the Company Parties of any such Claims, and cooperate with Company Parties in defending such Claims. You will also grant the Company Parties sole control of the defense or settlement, at Company’s sole option, of any Claims. This indemnity is in addition to, and not in lieu of, any other indemnities or remedies set forth in a written agreement between you and Company or the other Company Parties.

8. Termination; Survival.
        a. This License will automatically terminate upon any breach by you of the terms of this License.
        b. We may terminate this License, in whole or in part, at any time upon notice (including electronic) to you.
        c. If you initiate any legal action or proceedings against Company or any other entity (including a cross-claim or counterclaim in a lawsuit), alleging that the FLUX Model, any Derivative, or Provided Content Filters, or any part thereof, infringe upon intellectual property or other rights owned or licensable by you, then any licenses granted to you under this License will immediately terminate as of the date such legal action or claim is filed or initiated.
        d. Upon termination of this License, you must cease all use, access or Distribution of the FLUX Model, any Derivatives, and any Provided Content Filters.  The following sections survive termination of this License: 2(c), 2(d), 4-11.

9. Third Party Materials. The FLUX Model and Provided Content Filters may contain third-party software or other components (including free and open source software) (all of the foregoing, “Third Party Materials”), which are subject to the license terms of the respective third-party licensors. Your dealings or correspondence with third parties and your use of or interaction with any Third Party Materials are solely between you and the third party. Company does not control or endorse, and makes no representations or warranties regarding, any Third Party Materials, and your access to and use of such Third Party Materials are at your own risk.

10. Trademarks. You have not been granted any trademark license as part of this License and may not use any name, logo or trademark associated with Company without the prior written permission of Company, except to the extent necessary to make the reference required in the Attribution Notice as specified above or as is reasonably necessary in describing the FLUX Model and its creators.

11. General. This License will be governed and construed under the laws of the State of Delaware without regard to conflicts of law provisions. If any provision or part of a provision of this License is unlawful, void or unenforceable, that provision or part of the provision is deemed severed from this License, and will not affect the validity and enforceability of any remaining provisions. The failure of Company to exercise or enforce any right or provision of this License will not operate as a waiver of such right or provision. This License does not confer any third-party beneficiary rights upon any other person or entity. This License, together with the documentation, contains the entire understanding between you and Company regarding the subject matter of this License, and supersedes all other written or oral agreements and understandings between you and Company regarding such subject matter.

```

## Family `nvidia/llama-nemotron-rerank`

- Representative repo: https://huggingface.co/nvidia/llama-nemotron-rerank-1b-v2 (21,813 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: https://openmdw.ai/license/1-1/
- Gated: no

### `LICENSE` (verbatim)
Source: https://huggingface.co/nvidia/llama-nemotron-rerank-1b-v2/blob/main/LICENSE

```text
All binary model files and source code files are licensed under the OpenMDW-1.1 License.

------------
Copyright (c) 2026 NVIDIA CORPORATION & AFFILIATES. All rights reserved.


OpenMDW License Agreement, version 1.1 (OpenMDW-1.1)

By exercising rights granted to you under this agreement, you accept and agree
to its terms.

As used in this agreement, "Model Materials" means the materials provided to
you under this agreement, consisting of: (1) one or more machine learning
models (including architecture and parameters); and (2) all related artifacts
(including associated data, documentation and software) that are provided to
you hereunder.

Subject to your compliance with this agreement, permission is hereby granted,
free of charge, to deal in the Model Materials without restriction, including
under all copyright, patent, database, and trade secret rights included or
embodied therein.

If you distribute any portion of the Model Materials, you shall retain in your
distribution (1) a copy of this agreement, and (2) all copyright notices and
other notices of origin included in the Model Materials that are applicable to
your distribution.
If you file, maintain, or voluntarily participate in a lawsuit against any
person or entity asserting that the Model Materials directly or indirectly
infringe any patent or copyright, then all rights and grants made to you
hereunder are terminated, unless that lawsuit was in response to a
corresponding lawsuit first brought against you.

This agreement does not impose any restrictions or obligations with respect to
any use, modification, or sharing of any outputs generated by using the Model
Materials.

THE MODEL MATERIALS ARE PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS
OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE, TITLE, NONINFRINGEMENT, ACCURACY, OR THE
ABSENCE OF LATENT OR OTHER DEFECTS OR ERRORS, WHETHER OR NOT DISCOVERABLE, ALL
TO THE GREATEST EXTENT PERMISSIBLE UNDER APPLICABLE LAW.

YOU ARE SOLELY RESPONSIBLE FOR (1) CLEARING RIGHTS OF OTHER PERSONS THAT MAY
APPLY TO THE MODEL MATERIALS OR ANY USE THEREOF, INCLUDING WITHOUT LIMITATION
ANY PERSON'S COPYRIGHTS OR OTHER RIGHTS INCLUDED OR EMBODIED IN THE MODEL
MATERIALS; (2) OBTAINING ANY NECESSARY CONSENTS, PERMISSIONS OR OTHER RIGHTS
REQUIRED FOR ANY USE OF THE MODEL MATERIALS; OR (3) PERFORMING ANY DUE
DILIGENCE OR UNDERTAKING ANY OTHER INVESTIGATIONS INTO THE MODEL MATERIALS OR
ANYTHING INCORPORATED OR EMBODIED THEREIN.
IN NO EVENT SHALL THE PROVIDERS OF THE MODEL MATERIALS BE LIABLE FOR ANY CLAIM,
DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR
OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE MODEL MATERIALS, THE
USE THEREOF OR OTHER DEALINGS THEREIN.
```

## Family `multimodalart/higgs-audio-v3-tts`

- Representative repo: https://huggingface.co/multimodalart/higgs-audio-v3-tts-4b-transformers (21,257 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: LICENSE
- Gated: no

### `LICENSE` (verbatim, truncated)
Source: https://huggingface.co/multimodalart/higgs-audio-v3-tts-4b-transformers/blob/main/LICENSE

```text
BOSON HIGGS AUDIO v3 RESEARCH AND NON-COMMERCIAL LICENSE AGREEMENT

Last Updated: May 21, 2026

I. INTRODUCTION

This License Agreement (the "Agreement") is entered into by and between Licensee (as defined below) and Boson AI USA, Inc. ("Boson", "we", or "us"). This Agreement governs Your use, reproduction, distribution, and modification of the Higgs Materials.

This Agreement is intended to allow Research and Non-Commercial use of the Higgs Materials free of charge. Any Commercial use of the Higgs Materials requires a separate written license from Boson. For clarity, this Agreement is a research and non-commercial source-available model license and is not an open source license.

The Higgs Materials may incorporate third-party components made available under their own open source licenses. Your obligations under those third-party licenses (including, where applicable, the retention of upstream copyright, patent, trademark, and attribution notices) are addressed in a separate "NOTICE" file accompanying the Higgs Materials and are in addition to Your obligations under this Agreement. This Agreement governs the Higgs Materials and any Derivative Work as a whole.

By clicking "I Accept", or by accessing, using, or distributing any portion or element of the Higgs Materials or any Derivative Work, You agree that You have read, understood, and are bound by the terms of this Agreement. If You are acting on behalf of an entity, You represent that You are authorized to bind that entity, and "You" includes both you and that entity.

II. RESEARCH AND NON-COMMERCIAL USE LICENSE

Subject to the terms of this Agreement, Boson grants You a non-exclusive, worldwide, non-transferable, non-sublicensable, royalty-free, limited license (terminable as set forth in Section IV(h)) under Boson's intellectual property rights embodied in the Higgs Materials to use, reproduce, distribute, copy, create Derivative Works of, and make modifications to the Higgs Materials solely for a Research Purpose or a Non-Commercial Purpose.

"Research Purpose" means academic or scientific advancement that is not primarily intended for commercial advantage or monetary compensation to You or others, including peer-reviewed publication, benchmarking, and reproducibility studies. For clarity, Research Purpose may include non-production benchmarking, evaluation, security testing, and red-teaming by commercial entities, in each case to the extent expressly permitted in Section III.

"Non-Commercial Purpose" means any purpose other than a Research Purpose that is not primarily intended for commercial advantage or monetary compensation, such as personal use (i.e., hobbyist projects) or short-term evaluation and testing.

III. COMMERCIAL USE

Any use of the Higgs Materials, Derivative Works, or any output generated using the foregoing for a Commercial Purpose requires a separate written license agreement from Boson. No commercial rights are granted under this Agreement.

"Commercial Purpose" means any purpose that is primarily intended for or directed toward commercial advantage or monetary compensation to You or others, including but not limited to: (i) production use, hosted use (including via an API, SaaS offering, plug-in, or end-user application), or any use made available to end users outside Your organization; (ii) any use in connection with a product or service for which You charge a fee, sell advertising, or otherwise generate revenue, whether directly or indirectly; (iii) Your or Your Affiliate's internal business or organizational operations beyond limited evaluation as permitted below; and (iv) any use described in Section IV(b)(i) (model training, fine-tuning, distillation, or improvement of non-Boson models), which is independently prohibited by that section absent a separate written agreement with Boson.

For clarity, limited internal evaluation, benchmarking, security testing, or red-teaming of the Higgs Materials by a for-profit entity is permitted as a Research Purpose or Non-Commercial Purpose, provided that such use is (a) not deployed in production, (b) not made available to end users or customers, (c) not used to generate revenue, and (d) not used to train, fine-tune, distill, or improve any non-Boson model. Your status as a for-profit entity (including the amount of funding You have raised or revenue You have generated) does not, by itself, make Your use a Commercial Purpose.

For further clarity, the publication of research results, benchmark outputs, illustrative samples, or non-commercial demonstrations in academic papers, research reports, conference talks, blog posts, public model cards, or non-commercial repositories is not a Commercial Purpose solely because such materials are made publicly accessible, provided that such use (a) is not monetized, (b) is not used to provide a product or service, and (c) complies with the Acceptable Use Policy and the Use Restrictions in Section IV(b). Outputs generated solely for permitted evaluation, benchmarking, academic research, security testing, red-teaming, or non-commercial demonstration may be retained, displayed, and distributed as part of such permitted activity, provided they are not monetized, used in a product or service, or used to train, fine-tune, distill, or improve non-Boson models.

To obtain a commercial license, contact Boson at:

  Website: https://boson.ai
  Email:   contact@boson.ai

IV. GENERAL TERMS

Your license under this Agreement is subject to the following terms.

a. Distribution and Attribution.

If You distribute or make available the Higgs Materials or any Derivative Work to a third party, or make available any permitted non-commercial application, demonstration, repository, or service that uses any portion of the foregoing, You shall:

  (i)   provide a copy of this Agreement to that third party, together with any NOTICE file that accompanies the Higgs Materials;

  (ii)  retain the following attribution notice within a "NOTICE" text file distributed as part of such copies:

        "Boson Higgs Audio v3 is licensed under the Boson Higgs Audio v3 Research and Non-Commercial License, Copyright (c) Boson AI USA, Inc. All Rights Reserved.";

  (iii) for public-facing applications or demonstrations, make a reasonable attribution such as:

        "Built with Higgs Audio v3 licensed from Boson AI USA, Inc.";

        For repositories, model cards, papers, reports, or technical documentation, attribution in the README, model card, NOTICE file, or equivalent documentation is sufficient; and

  (iv)  if You create, modify, fine-tune, distill, or otherwise improve any AI model or software using the Higgs Materials and distribute or make it available, You shall state in the model card, documentation, repository description, and distribution page that the model or software is "Derived from Higgs Audio v3, licensed from Boson AI USA, Inc." You shall not use "Higgs Audio v3" (or any confusingly similar name, including without limitation "Higgs Audio 4", "Higgs Pro", or "Boson Audio") as the leading or primary element of Your model or software name, or otherwise in a manner that suggests official status, endorsement by, affiliation with, or successor status to Boson.

If You create a Derivative Work, You may add Your own attribution notices to the "NOTICE" text file, provided You clearly indicate which attributions apply to the Higgs Materials and state that You changed the Higgs Materials and how You modified them.

b. Use Restrictions.

Your use of the Higgs Materials and any Derivative Work, including any output or results thereof, must comply with all applicable laws and regulations (including Trade Control Laws) and must adhere to the Acceptable Use Policy, which is incorporated by reference into this Agreement. Updates to the Acceptable Use Policy apply prospectively and will not retroactively terminate rights for prior compliant use, except where reasonably necessary to address legal compliance, security, fraud, abuse, or safety risks.

You will not, and will not permit any third party to:

  (i)    use the Higgs Materials, Derivative Works, or any output or results thereof to create, train, fine-tune, distill, or improve any foundational generative AI model, large language model, audio model, speech model, or other machine-learning model that is intended to generate, synthesize, clone, transform, or materially improve speech, audio, language, or multimodal generation capabilities (excluding Higgs Audio v3 itself and Derivative Works thereof for permitted purposes), unless expressly authorized in a separate written agreement with Boson. For clarity, this restriction does not prohibit the creation or use of non-generative classifiers, evaluators, safety filters, watermark or provenance detectors, or benchmark tools solely for permitted Research or Non-Commercial Purposes, provided that (a) they are not used, directly or indirectly, to train, fine-tune, distill, or improve any non-Boson generative model, and (b) they are not designed or intended to enable, accelerate, or contribute to the development of any audio, speech, language, or multimodal generation system by You or any third party;

  (ii)   use the Higgs Materials or any output to generate audio that impersonates, clones, simulates, or imitates any real person (including their voice, name, likeness, or persona) without that person's explicit, verifiable consent, which may include written or legally valid electronic consent. You may not submit or use reference audio, speaker embeddings, voice prompts, or other materials for voice cloning or voice adaptation unless You have all necessary rights, licenses, and consents for such use. For public-facing, commercial, telephony, political, endorsement, or other high-risk uses, You must maintain records sufficient to demonstrate such consent and produce them on Boson's reasonable request;

  (iii)  use the Higgs Materials or any output to create content intended to defraud, harass, stalk, threaten, defame, or deceive any person;

  (iv)   use the Higgs Materials or any output to generate audio depicting any minor in any sexual, exploitative, or otherwise harmful context;

  (v)    use the Higgs Materials or any output for (A) deceptive political persuasion, election-related deception, campaign impersonation, voter suppression, or synthetic robocalls; or (B) generating audio that falsely depicts, simulates, or attributes statements to any political candidate, elected official, government official, party representative, or other public figure, unless You have that person's explicit prior authorization and provide all legally required disclosures (including, where applicable, clear and conspicuous labeling that the content is synthetic). For the avoidance of doubt, subsection (B) is not intended to prohibit bona fide journalism, commentary, education, scholarship, parody, or satire that does not falsely present synthetic content as authentic;

  (vi)   use the Higgs Materials, Derivative Works, or any output or results thereof to identify, verify, authenticate, track, surveil, or profile any person based on voice or other biometric characteristics, except with a lawful basis and the explicit consent required by applicable law;

  (vii)  make public-facing synthetic audio, telephony, advertising, political, endorsement, or other high-risk content without clear and conspicuous disclosure that the content is AI-generated or synthetic where required by law or where a reasonable person would otherwise be misled;

  (viii) remove, obscure, alter, or fail to reproduce any copyright, trademark, attribution, watermark, provenance signal, or other proprietary notice included in or output by the Higgs Materials;

  (ix)   reverse engineer, decompile, or otherwise attempt to extract non-public components, training data, source data, trade secrets, or proprietary information from the Higgs Materials, except to the extent such restriction is prohibited by applicable law. For the avoidance of doubt, this restriction does not prohibit ordinary inspection, loading, conversion, quantization, fine-tuning, or other use of the model weights as made available by Boson under this Agreement; or

  (x)    bring any legal action, claim, charge, or demand challenging Boson's ownership of, or rights in, the Higgs Materials.

No Third-Party Rights Granted. This Agreement does not grant You any rights to use, reproduce, clone, simulate, imitate, or otherwise exploit any third-party voice, likeness, name, image, persona, performance, recording, copyrighted work, or other protected content. You are solely responsible for obtaining all rights, licenses, consents, and permissions required for any reference audio, speaker embedding, prompt, input, output, and any downstream use thereof. Nothing in the Higgs Materials or any output thereof shall be construed as a representation or warranty that any voice, likeness, recording, copyrighted work, or other content embedded in or generated by the Higgs Materials is cleared for Your intended use.

c. Representations and Warranties.

You represent and warrant that: (i) You are of the age required by applicable law to enter into this Agreement and, if acting on behalf of an entity, are authorized to bind that entity; (ii) neither You nor any party that owns or controls You is listed on any U.S. or other applicable government list of prohibited or restricted parties, and You are not located in, organized under the laws of, or ordinarily resident in any country or territory subject to comprehensive U.S. trade sanctions; (iii) You will not knowingly make the Higgs Materials or any Derivative Work available to any party listed on any U.S. or other applicable government list of prohibited or restricted parties, and will use commercially reasonable measures to prevent such access by parties You know or reasonably should know to be so listed; (iv) You will not use the Higgs Materials in connection with the design, development, production, or use of nuclear, chemical, or biological weapons, or missile technology; and (v) all information You provide to Boson in connection with this Agreement is true, accurate, and complete.

d. Intellectual Property.

  (i)   Trademark License. No trademark licenses are granted under this Agreement. Neither Boson nor Licensee may use any name or mark owned by, or associated with, the other party or any of its Affiliates, except as required to comply with Section IV(a). Boson hereby grants You a limited, non-exclusive, non-transferable license to use "Higgs Audio v3" (the "Mark") solely as a descriptive reference required to comply with the attribution and notice obligations in Sections IV(a)(ii)-(iv), and not as the leading or primary name of any product, model, or service. All goodwill arising out of Your use of the Mark inures to the benefit of Boson.

  (ii)  Ownership of Derivative Works. Subject to Boson's ownership of the Higgs Materials and any Derivative Works made by or for Boson, and subject to the restrictions in this Agreement, as between You and Boson, You are the owner of any Derivative Works You create.

  (iii) Ownership of Outputs. As between You and Boson, You own the outputs generated from the Higgs Materials or Derivative Works to the extent permitted by applicable law, provided that Boson grants no rights in any output generated in violation of this Agreement. Boson makes no representation that any output is non-infringing or fit for any purpose, and You are solely responsible for Your use of any output.

  (iv)  Disputes. If You or Your Affiliate institutes litigation or other proceedings against Boson or any of Boson's licensees, customers, or end users (including a cross-claim or counterclaim in a lawsuit) alleging that the Higgs Materials, Derivative Works, or any output or results thereof, or any portion of any of the foregoing, constitutes infringement of intellectual property or other rights owned or licensable by You, then any licenses granted to You under this Agreement shall terminate automatically as of the date such litigation or claim is filed or instituted. You will indemnify, defend, and hold harmless Boson and its Affiliates, officers, directors, employees, and agents from and against any claim, charge, demand, loss, or cause of action by any third party arising out of or related to Your use or distribution of the Higgs Materials or Derivative Works, Your outputs, or Your breach of this Agreement.

  (v)   Feedback. From time to time, You may provide Boson with verbal or written suggestions, comments, ideas, or other feedback related to Boson's existing or prospective technology, products, or services (collectively, "Feedback"). You are not obligated to provide Feedback, but to the extent You do, You hereby grant Boson a perpetual, irrevocable, royalty-free, fully paid-up, sublicensable, transferable, non-exclusive, worldwide right and license to use, reproduce, distribute, modify, and otherwise exploit the Feedback in any manner without restriction. All Feedback is provided "AS IS" and You make no warranties regarding any Feedback.

e. Audit and Reporting.

This Section IV(e) applies only to Licensees that (i) distribute or make available the Higgs Materials or any Derivative Work to third parties, (ii) make the Higgs Materials or any Derivative Work available as part of a hosted demonstration, service, or product, or (iii) Boson reasonably believes are using the Higgs Materials for a Commercial Purpose without a commercial license. It does not apply to individual hobbyist or personal Non-Commercial use.

For Licensees within the scope above, Boson reserves the right, no more than once per calendar year and upon reasonable prior written notice, to request a written report describing Your use of the Higgs Materials and Derivative Works, including the purposes of such use and the approximate number of users or end users (if any). You shall respond to any such request within thirty (30) days. If, following such request, Boson reasonably believes You are using the Higgs Materials for a Commercial Purpose without a commercial license, Boson may require You to either (i) cease such use, or (ii) enter into a commercial license on then-current terms.

f. Disclaimer of Warranty.

UNLESS REQUIRED BY APPLICABLE LAW, THE HIGGS MATERIALS AND ANY OUTPUT AND RESULTS THEREFROM ARE PROVIDED ON AN "AS IS" BASIS, WITH ALL FAULTS, WITHOUT WARRANTIES OF ANY KIND, WHETHER EXPRESS, IMPLIED, STATUTORY, OR ARISING FROM COURSE OF DEALING OR USAGE OF TRADE. BOSON DISCLAIMS ALL WARRANTIES, INCLUDING, WITHOUT LIMITATION, ANY WARRANTIES OF TITLE, NON-INFRINGEMENT, MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE, ACCURACY, AND ANY WARRANTY THAT THE HIGGS MATERIALS WILL BE UNINTERRUPTED OR ERROR-FREE. YOU ARE SOLELY RESPONSIBLE FOR DETERMINING THE APPROPRIATENESS AND LAWFULNESS OF USING OR REDISTRIBUTING THE HIGGS MATERIALS AND ASSUME ANY AND ALL RISKS ASSOCIATED WITH SUCH USE.

g. Limitation of Liability.

IN NO EVENT WILL BOSON OR ITS AFFILIATES BE LIABLE UNDER ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, TORT (INCLUDING NEGLIGENCE), STRICT LIABILITY, PRODUCTS LIABILITY, OR OTHERWISE, ARISING OUT OF OR RELATING TO THIS AGREEMENT OR THE HIGGS MATERIALS, FOR ANY LOST PROFITS, LOST REVENUE, LOSS OF DATA, COST OF SUBSTITUTE GOODS, OR ANY INDIRECT, SPECIAL, CONSEQUENTIAL, INCIDENTAL, EXEMPLARY, OR PUNITIVE DAMAGES, EVEN IF BOSON OR ITS AFFILIATES HAVE BEEN ADVISED OF THE POSSIBILITY OF ANY OF THE FOREGOING. IN ANY EVENT, BOSON'S AGGREGATE LIABILITY ARISING OUT OF OR RELATING TO THIS AGREEMENT SHALL NOT EXCEED ONE HUNDRED U.S. DOLLARS (US$100).

h. Term and Termination.

The term of this Agreement commences upon Your acceptance of this Agreement or first access to the Higgs Materials and continues until terminated. Boson may terminate this Agreement upon Your breach of any term of this Agreement, Your violation of the Acceptable Use Policy, or Your violation of applicable law, in each case by providing You written notice (which may include notice posted at https://boson.ai or in the Higgs Materials repository). For material breaches that are capable of cure, Boson will provide You a reasonable opportunity to cure (not less than thirty (30) days) before terminating, except for breaches of Section IV(b) or violations of applicable law, which Boson may treat as non-curable. This Agreement terminates automatically and without notice upon the events specified in Section IV(d)(iv).

Boson may, at any time, discontinue making the Higgs Materials available prospectively (including by removing them from distribution channels), but such prospective discontinuation does not, by itself, terminate the rights already granted to Licensees who are then in compliance with this Agreement.

Upon termination of this Agreement, You shall (i) immediately cease all use of the Higgs Materials and Derivative Works, (ii) delete all copies of the Higgs Materials and Derivative Works from any computer, server, or storage medium under Your control, and (iii) certify such deletion in writing to Boson upon request. Sections III, IV(a)(ii), IV(b) (with respect to any prior use, any outputs generated before termination, and the No Third-Party Rights Granted paragraph), IV(c), IV(d), IV(f), IV(g), IV(h), and IV(i) shall survive any termination or expiration of this Agreement.

i. Governing Law and Jurisdiction.

This Agreement is governed by and construed in accordance with the laws of the State of California, without regard to its choice-of-law principles. The UN Convention on Contracts for the International Sale of Goods does not apply. The federal courts located in the Northern District of California and the state courts located in Santa Clara County, California shall have exclusive jurisdiction of any dispute arising out of or relating to this Agreement, and You consent to personal jurisdiction in those courts and waive any objection to venue.

j. Miscellaneous.

This Agreement, together with the Acceptable Use Policy and any NOTICE file accompanying the Higgs Materials, constitutes the entire agreement between the parties regarding the subject matter hereof and supersedes any prior or contemporaneous understandings. No waiver of any term shall be effective unless in writing and signed by Boson. If any provision of this Agreement is held unenforceable, the remainder shall remain in full force. You may not assign or transfer this Agreement, in whole or in part, without Boson's prior written consent; any attempted assignment in violation of this section is void. Boson may assign this Agreement freely.

V. DEFINITIONS

"Acceptable Use Policy" means the Boson AI Acceptable Use Policy available at https://boson.ai/acceptable-use, as updated by Boson from time to time, subject to the prospective-update limitation in Section IV(b).

"Affiliate" means, with respect to a party, any entity that directly or indirectly controls, is controlled by, or is under common control with that party, where "control" means direct or indirect ownership of more than fifty percent (50%) of the voting interests of the subject entity.

"Agreement" means this Boson Higgs Audio v3 Research and Non-Commercial License Agreement, including the incorporated Acceptable Use Policy.

"Boson" or "we" or "us" means Boson AI USA, Inc.

"Commercial Purpose" — see Section III.

"Derivative Work" means (a) any derivative work of the Higgs Materials as recognized under U.S. copyright law and (b) any modification to a Model, and any other model created or trained based on or derived from a Model or a Model's outputs, including without limitation fine-tuned models, distilled models, quantized models, converted or format-transformed models, and low-rank adaptation ("LoRA") weights. For clarity, (i) the outputs of a Model are not themselves Derivative Works; (ii) evaluation reports, benchmark results, academic papers, and other non-model analytical materials created from outputs are not Derivative Works, but in each case remain subject to the use restrictions in this Agreement; and (iii) quantized, converted, format-transformed, or optimized versions of a Model are Derivative Works and may be distributed only under this Agreement and only for a Research Purpose or Non-Commercial Purpose.

"Documentation" means any specifications, manuals, technical reports, model cards, and other written materials provided by Boson related to the Higgs Materials.

"Higgs Audio v3" means the Boson Higgs Audio v3 foundational audio language model, including model architecture, trained model weights, inference code, training code, fine-tuning code, audio tokenizer, and related elements, in each case as developed by Boson and made available at https://github.com/boson-ai/higgs-audio, https://huggingface.co/bosonai/, or otherwise.

"Higgs Materials" means, collectively, Higgs Audio v3, the Documentation, and any other materials made available 
```

## Family `breezeblue/breeze-tts-2`

- Representative repo: https://huggingface.co/BreezeBlue/Breeze-TTS-2 (20,957 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: LICENSE
- Gated: no

### `LICENSE` (verbatim)
Source: https://huggingface.co/BreezeBlue/Breeze-TTS-2/blob/main/LICENSE

```text
BREEZEBLUE RESEARCH AND NON-COMMERCIAL LICENSE AGREEMENT

Version 1.1
Last Updated: September 1, 2026

This BreezeBlue Research and Non-Commercial License Agreement (the
"Agreement") is entered into between RESONIA, INC., doing business as
BreezeBlue ("BreezeBlue," "Licensor," "we," or "us"), and the individual or
entity accessing, using, modifying, or distributing any Model Materials
("You," "Your," or "Licensee").

By accessing, downloading, using, modifying, or distributing any portion of
the Model Materials or a Derivative Model, You acknowledge that You have read,
understood, and agreed to this Agreement. If You act on behalf of an entity,
You represent that You have authority to bind that entity, and "You" includes
both You and that entity.

This Agreement permits research and non-commercial use of the Model Materials
free of charge. It does not grant any commercial rights and is not an open
source license. Commercial use requires a separate written license from
BreezeBlue.


1. DEFINITIONS

1.1 "Model" means the Breeze TTS 2 model.

1.2 "Model Materials" means the Model weights, checkpoints, parameters,
adapters, model-specific tokenizer or codec weights, embeddings, and other
machine-learning artifacts that BreezeBlue expressly makes available under
this Agreement, together with any accompanying documentation expressly
designated as part of the Model Materials.

Model Materials do not include source code expressly licensed under the
Apache License, Version 2.0, or any third-party component made available under
its own license.

1.3 "Derivative Model" means any modification, adaptation, fine-tune, LoRA,
merge, quantization, distillation, or other model that is based on or derived
from the Model Materials, including a model created using the weights,
parameters, activations, embeddings, or Outputs of the Model Materials to
replicate or materially transfer their speech or audio generation
capabilities. Outputs themselves are not Derivative Models.

1.4 "Output" means audio, speech, text, metadata, or other content generated
by the Model Materials or a Derivative Model in response to an input.

1.5 "Research Purpose" means academic or scientific research that is not
primarily intended for commercial advantage or monetary compensation,
including peer-reviewed research, reproducibility studies, benchmarking,
evaluation, security testing, and red-teaming.

1.6 "Non-Commercial Purpose" means personal, educational, hobbyist, or other
use that is not primarily intended for commercial advantage or monetary
compensation, including limited evaluation and testing.

1.7 "Commercial Purpose" means any use primarily intended for or directed
toward commercial advantage, business benefit, or monetary compensation,
whether direct or indirect. Commercial Purpose includes, without limitation:

(a) production use or use in a product, service, or business operation;

(b) hosting or making the Model Materials, a Derivative Model, or their
functionality available through an API, SaaS offering, application, plug-in,
website, or other service;

(c) creating or providing content, products, or services for a fee, for a
client, in connection with advertising, sponsorship, subscription revenue,
or any other monetized activity;

(d) using the Model Materials, a Derivative Model, or Outputs for an
organization's internal operations beyond limited evaluation; or

(e) distributing, licensing, selling, or otherwise commercializing the Model
Materials or a Derivative Model.

The status of a Licensee as a for-profit entity does not, by itself, make
limited internal research, benchmarking, evaluation, security testing, or
red-teaming a Commercial Purpose, provided that the use is not deployed in
production, made available to customers or other external end users, used to
generate revenue, or used to train or improve a non-BreezeBlue generative
model.

1.8 "Affiliate" means an entity that directly or indirectly controls, is
controlled by, or is under common control with a party, where "control" means
ownership or control of more than fifty percent (50%) of the voting interests
of that entity.


2. RESEARCH AND NON-COMMERCIAL LICENSE

Subject to Your continued compliance with this Agreement, BreezeBlue grants
You a limited, non-exclusive, worldwide, non-transferable, non-sublicensable,
royalty-free license under BreezeBlue's intellectual property rights in the
Model Materials to:

(a) access, use, reproduce, and modify the Model Materials;

(b) create Derivative Models; and

(c) distribute the Model Materials and Derivative Models as expressly
permitted by Section 4,

in each case solely for a Research Purpose or Non-Commercial Purpose.

No rights are granted except as expressly stated in this Agreement.


3. COMMERCIAL USE

No Commercial Purpose is permitted under this Agreement. Any Commercial
Purpose involving the Model Materials, a Derivative Model, or an Output
requires a separate written commercial license from BreezeBlue.

For clarity, this Agreement does not include a creator, content monetization,
small-business, revenue-threshold, or other implied commercial-use exception.

This Agreement governs only the open-weight Model Materials and their
self-hosted use. Outputs generated through BreezeBlue's hosted products or
APIs are governed by the applicable Terms of Service, plan terms, and any
separate written agreement, rather than this Agreement.

For commercial licensing inquiries, contact:

Website: https://breezeblue.ai
Email: contact@breeze.blue


4. DISTRIBUTION AND ATTRIBUTION

You may distribute the Model Materials or a Derivative Model solely for a
Research Purpose or Non-Commercial Purpose and only if You:

(a) provide every recipient with a complete copy of this Agreement and any
NOTICE file accompanying the Model Materials;

(b) retain all copyright, attribution, provenance, and proprietary notices;

(c) include the following notice in a NOTICE file distributed with the Model
Materials or Derivative Model:

"Breeze TTS 2 is licensed under the BreezeBlue Research and Non-Commercial
License Agreement. Copyright (c) 2026 RESONIA, INC. All Rights Reserved.";

(d) clearly identify any modifications You made and, for a Derivative Model,
state prominently in its model card, repository, and documentation:

"Derived from Breeze TTS 2 by BreezeBlue and licensed for research and
non-commercial use only.";

(e) license the distributed Model Materials or Derivative Model under this
Agreement without adding terms that conflict with or reduce the protections
of this Agreement.

You may not use "BreezeBlue," "Breeze TTS 2," or any confusingly similar name
as the primary name of a Derivative Model, product, or service, or in any way
that suggests endorsement, affiliation, official status, or successor status.
Reasonable descriptive attribution required by this Section is permitted.

Publication of non-commercial research results, benchmark results, and
illustrative samples in papers, reports, conference presentations, model
cards, repositories, or non-monetized demonstrations is permitted, provided
that You reasonably acknowledge Breeze TTS 2 and comply with this Agreement.


5. USE RESTRICTIONS

You will not, and will not permit any third party to:

(a) use the Model Materials, a Derivative Model, or any Output for a
Commercial Purpose without a separate written commercial license;

(b) use the Model Materials, a Derivative Model, or any Output to create,
train, fine-tune, distill, evaluate for training selection, or otherwise
improve any non-BreezeBlue foundational or generative speech, audio,
language, or multimodal model, except for creating a Derivative Model solely
for a Research Purpose or Non-Commercial Purpose under this Agreement;

(c) use the Model Materials, a Derivative Model, or any Output to clone,
simulate, imitate, or impersonate a real person's voice, identity, likeness,
or persona without that person's explicit and legally sufficient consent;

(d) submit or use reference audio, speaker embeddings, voice prompts,
recordings, performances, or other materials unless You have all rights,
licenses, permissions, and consents necessary for that use;

(e) use the Model Materials, a Derivative Model, or any Output to defraud,
deceive, harass, stalk, threaten, defame, exploit, or cause harm to any person;

(f) generate or distribute sexual, exploitative, or otherwise harmful content
involving a minor;

(g) engage in deceptive political persuasion, election interference, voter
suppression, synthetic robocalls, or false impersonation of a candidate,
public official, or other person in a political context;

(h) identify, authenticate, track, surveil, or profile a person using voice or
other biometric characteristics without a lawful basis and all consent
required by applicable law;

(i) distribute synthetic audio in circumstances where a reasonable person
would be materially misled about its origin or authenticity, or fail to make
any disclosure required by applicable law;

(j) remove, obscure, alter, or circumvent any copyright notice, attribution,
watermark, provenance signal, safety mechanism, or other proprietary notice
included in the Model Materials or Outputs;

(k) attempt to extract or reconstruct non-public training data, source data,
trade secrets, or proprietary components from the Model Materials, except to
the extent such a restriction is prohibited by applicable law; or

(l) use, export, re-export, transfer, or make available the Model Materials or
a Derivative Model in violation of any applicable law, regulation, export
control, or trade sanction.

Nothing in Section 5(k) prohibits ordinary inspection, loading, conversion,
quantization, modification, or fine-tuning of the released Model Materials as
expressly permitted by this Agreement.


6. LEGAL COMPLIANCE AND THIRD-PARTY RIGHTS

You are solely responsible for ensuring that Your use of the Model Materials,
Derivative Models, inputs, and Outputs complies with all applicable laws and
regulations and does not infringe or violate any third-party right, including
intellectual property, privacy, publicity, biometric privacy,
recording-consent, consumer-protection, election, and other applicable rights.

This Agreement grants no right to use, reproduce, clone, simulate, imitate,
or otherwise exploit any third-party voice, identity, likeness, persona,
performance, recording, copyrighted work, trademark, or other protected
material. You are solely responsible for obtaining all necessary rights,
licenses, permissions, notices, and consents.

BreezeBlue does not represent or warrant that any Model Material or Output is
cleared for Your intended use, unique, accurate, non-infringing, or suitable
for any particular purpose.


7. INTELLECTUAL PROPERTY

7.1 Model Materials. BreezeBlue and its licensors retain all right, title, and
interest in and to the Model Materials. Except for the limited license granted
in Section 2, no right or interest in the Model Materials is transferred to
You.

7.2 Derivative Models. As between You and BreezeBlue, You own the original
modifications You contribute to a Derivative Model, to the extent permitted by
applicable law. That ownership is subject to BreezeBlue's ownership of the
underlying Model Materials and to every restriction in this Agreement. A
Derivative Model remains governed by this Agreement.

7.3 Outputs. As between You and BreezeBlue, and to the extent permitted by
applicable law, You own Outputs You lawfully generate. Output ownership does
not remove or limit the non-commercial restrictions in this Agreement, grant
rights in third-party material, or authorize any use prohibited by this
Agreement.

7.4 Trademarks. No trademark license is granted except the limited right to
make accurate descriptive references required for attribution under Section
4. All goodwill arising from permitted use of BreezeBlue's marks belongs to
BreezeBlue.

7.5 Feedback. If You voluntarily provide suggestions, comments, or other
feedback about the Model Materials, You grant BreezeBlue a perpetual,
irrevocable, worldwide, royalty-free, fully paid, transferable, sublicensable,
non-exclusive license to use and exploit that feedback without restriction or
compensation.

7.6 Intellectual Property Claims. If You or Your Affiliate brings a claim or
legal proceeding alleging that the Model Materials, a Derivative Model, or an
Output infringes intellectual property rights owned or licensable by You or
Your Affiliate, the licenses granted to You under this Agreement terminate
automatically when the claim or proceeding is filed.


8. REPRESENTATIONS

You represent and warrant that:

(a) You have legal capacity and authority to enter into this Agreement;

(b) You will use and distribute the Model Materials, Derivative Models, and
Outputs only as permitted by this Agreement;

(c) You have all necessary rights and consents for Your inputs and intended
uses; and

(d) You are not prohibited from receiving or using the Model Materials under
applicable export-control, sanctions, or other laws.


9. DISCLAIMER OF WARRANTIES

TO THE MAXIMUM EXTENT PERMITTED BY APPLICABLE LAW, THE MODEL MATERIALS,
DERIVATIVE MODELS, OUTPUTS, AND ALL RELATED MATERIALS ARE PROVIDED "AS IS" AND
"AS AVAILABLE," WITH ALL FAULTS AND WITHOUT WARRANTIES OF ANY KIND, WHETHER
EXPRESS, IMPLIED, STATUTORY, OR OTHERWISE.

BREEZEBLUE DISCLAIMS ALL WARRANTIES, INCLUDING WARRANTIES OF TITLE,
NON-INFRINGEMENT, MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE,
ACCURACY, RELIABILITY, SECURITY, AND ANY WARRANTY THAT THE MODEL MATERIALS OR
OUTPUTS WILL BE ERROR-FREE, UNINTERRUPTED, UNIQUE, OR SUITABLE FOR YOUR USE.

YOU ARE SOLELY RESPONSIBLE FOR DETERMINING THE APPROPRIATENESS AND LAWFULNESS
OF YOUR USE AND ASSUME ALL RISKS ARISING FROM THAT USE.


10. LIMITATION OF LIABILITY

TO THE MAXIMUM EXTENT PERMITTED BY APPLICABLE LAW, BREEZEBLUE AND ITS
AFFILIATES, LICENSORS, OFFICERS, DIRECTORS, EMPLOYEES, CONTRACTORS, AND AGENTS
WILL NOT BE LIABLE UNDER ANY THEORY OF LIABILITY FOR ANY INDIRECT, INCIDENTAL,
SPECIAL, CONSEQUENTIAL, EXEMPLARY, OR PUNITIVE DAMAGES, OR FOR ANY LOSS OF
PROFITS, REVENUE, BUSINESS, GOODWILL, DATA, OR USE, ARISING OUT OF OR RELATING
TO THIS AGREEMENT, THE MODEL MATERIALS, ANY DERIVATIVE MODEL, OR ANY OUTPUT,
EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGES.

TO THE MAXIMUM EXTENT PERMITTED BY APPLICABLE LAW, BREEZEBLUE'S TOTAL
AGGREGATE LIABILITY ARISING OUT OF OR RELATING TO THIS AGREEMENT WILL NOT
EXCEED ONE HUNDRED U.S. DOLLARS (US$100).


11. INDEMNIFICATION

You agree to defend, indemnify, and hold harmless BreezeBlue and its
Affiliates, licensors, officers, directors, employees, contractors, and agents
from and against any third-party claim, demand, action, proceeding, damage,
loss, liability, judgment, settlement, cost, or expense, including reasonable
attorneys' fees, arising out of or relating to:

(a) Your access to, use, modification, or distribution of the Model Materials
or a Derivative Model;

(b) Your inputs or Outputs;

(c) Your violation of this Agreement or applicable law; or

(d) Your infringement, misappropriation, or violation of any third-party
right.


12. TERM AND TERMINATION

This Agreement begins when You first access or use the Model Materials and
continues until terminated.

BreezeBlue may terminate this Agreement if You materially breach it. For a
material breach that is reasonably capable of cure, BreezeBlue will provide
written notice and at least thirty (30) days to cure before termination.
BreezeBlue may terminate immediately for a breach of Section 3, Section 5, or
applicable law, or where delay would reasonably create legal, security, fraud,
or safety risk.

Upon termination, You must immediately cease using and distributing the Model
Materials and Derivative Models, delete all copies under Your control, and,
upon reasonable request, confirm deletion in writing. Termination does not
require deletion of an Output lawfully created before termination, but no
Output may be used in violation of this Agreement or applicable law.

BreezeBlue may stop distributing the Model Materials prospectively. Such
discontinuation alone does not terminate rights already granted to a Licensee
that remains in compliance with this Agreement.

Sections 3, 5, 6, 7, 9, 10, 11, 12, and 13 survive termination to the extent
necessary to give them effect.


13. GOVERNING LAW AND JURISDICTION

This Agreement is governed by and construed in accordance with the laws of the
State of Delaware, without regard to its conflict-of-laws principles. The
United Nations Convention on Contracts for the International Sale of Goods
does not apply.

To the extent permitted by applicable law, any dispute arising out of or
relating to this Agreement shall be brought exclusively in the state or
federal courts located in the State of Delaware, and each party consents to
the personal jurisdiction and venue of those courts.


14. MISCELLANEOUS

14.1 Entire Agreement. This Agreement and any NOTICE file accompanying the
Model Materials constitute the entire agreement concerning the Model
Materials and supersede prior or contemporaneous understandings concerning
the same subject matter.

14.2 Separate Software Licenses. Source code and third-party components may be
made available under separate licenses. Those separate licenses govern only
the materials expressly identified as subject to them and do not grant any
right to use the Model Materials.

14.3 Assignment. You may not assign or transfer this Agreement or any right
under it without BreezeBlue's prior written consent. BreezeBlue may assign
this Agreement in connection with a merger, acquisition, reorganization, sale
of assets, or operation of law.

14.4 Severability. If any provision is held invalid or unenforceable, it will
be enforced to the maximum extent permitted, and the remaining provisions
will remain in effect.

14.5 No Waiver. Failure to enforce a provision is not a waiver of the right to
enforce it later.

14.6 No Endorsement. Nothing in this Agreement creates an agency,
partnership, joint venture, employment, fiduciary, sponsorship, or endorsement
relationship between the parties.

14.7 Updates. BreezeBlue may publish new versions of this Agreement. A new
version applies only if You expressly accept it or access Model Materials
released under that new version. Your continued use of a previously obtained
version of the Model Materials remains governed by the version You accepted,
unless applicable law requires otherwise.


15. CONTACT

Questions and commercial licensing requests may be sent to:

RESONIA, INC., doing business as BreezeBlue
Website: https://breezeblue.ai
Email: contact@breeze.blue

```

### Model card: License section (verbatim)

```text
The source code is licensed under the [Apache License, Version 2.0](https://github.com/breezeblue-ai/breeze-tts/blob/main/LICENSE). The audio tokenizer is based on [Qwen3-TTS](https://github.com/QwenLM/Qwen3-TTS) by the Alibaba Qwen Team and is licensed under the Apache License, Version 2.0. Model weights, checkpoints, adapters, derivative models, and self-hosted outputs are governed separately by the [BreezeBlue Research and Non-Commercial License](https://huggingface.co/BreezeBlue/Breeze-TTS-2/blob/main/LICENSE). The Apache License does not grant rights to use the model commercially.

If you have an active paid subscription, outputs you generate through BreezeBlue's hosted platform or API at [breezeblue.ai](https://breezeblue.ai/) can be used commercially, subject to our [Terms of Service](https://breezeblue.ai/legal/terms). A paid subscription does not grant commercial rights to the open-weight model or self-hosted outputs.

You are responsible for complying with applicable laws and obtaining all necessary rights and consents for inputs, reference audio, voices, and outputs. Unauthorized voice cloning, impersonation, fraud, and other unlawful or harmful uses are prohibited.

The code and Model Materials are provided "AS IS," without warranties or liability to the maximum extent permitted by law. Third-party components remain subject to their respective licenses.
```

## Family `stabilityai/stablelm-zephyr`

- Representative repo: https://huggingface.co/stabilityai/stablelm-zephyr-3b (20,924 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

### `LICENSE.md` (verbatim)
Source: https://huggingface.co/stabilityai/stablelm-zephyr-3b/blob/main/LICENSE.md

```text
STABILITY AI COMMUNITY LICENSE AGREEMENT
	
Last Updated: July 5, 2024

1. INTRODUCTION

This Agreement applies to any individual person or entity (“You”, “Your” or “Licensee”) that uses or distributes any portion or element of the Stability AI Materials  or Derivative Works thereof for any Research & Non-Commercial or Commercial purpose. Capitalized terms not otherwise defined herein are defined in Section V below.

This Agreement is intended to allow research, non-commercial, and limited commercial uses of the Models free of charge. In order to ensure that certain limited commercial uses of the Models continue to be allowed, this Agreement  preserves free access to the Models for people or organizations  generating annual revenue of less than US $1,000,000 (or local currency equivalent).  

By clicking “I Accept”  or by using or distributing or using any portion or element of the Stability Materials or Derivative Works, You agree that You have read, understood and are bound by the terms of this Agreement. If You are acting on behalf of a company, organization or other entity, then “You” includes you and that entity, and You agree that You: (i) are an authorized representative of such entity with the authority to bind such entity to this Agreement, and (ii) You agree to the terms of this Agreement on that entity’s behalf. 

2. RESEARCH & NON-COMMERCIAL USE LICENSE

Subject to the terms of this Agreement, Stability AI grants You a non-exclusive, worldwide, non-transferable, non-sublicensable, revocable and royalty-free limited license under Stability AI’s intellectual property or other rights owned by Stability AI embodied in the Stability AI Materials to use, reproduce, distribute, and create Derivative Works of, and make modifications to, the Stability AI Materials for any Research or Non-Commercial Purpose. “Research Purpose” means academic or scientific advancement, and in each case, is not primarily intended for commercial advantage or monetary compensation to You or others. “Non-Commercial Purpose” means any purpose other than a Research Purpose that is not primarily intended for commercial advantage or monetary compensation to You or others, such as personal use (i.e., hobbyist) or evaluation and testing.  

3. COMMERCIAL USE LICENSE

Subject to the terms of this Agreement (including the remainder of this Section III), Stability AI grants You a non-exclusive, worldwide, non-transferable, non-sublicensable, revocable and royalty-free limited license under Stability AI’s intellectual property or other rights owned by Stability AI embodied in the Stability AI Materials to use, reproduce, distribute, and create Derivative Works of, and make modifications to, the Stability AI Materials for any Commercial Purpose. “Commercial Purpose” means any purpose other than a Research Purpose or Non-Commercial Purpose that is primarily intended for commercial advantage or monetary compensation to You or others, including but not limited to, (i) creating, modifying, or distributing Your product or service, including via a hosted service or application programming interface, and (ii) for Your business’s or organization’s internal operations. 
If You are using or distributing the Stability AI Materials for a Commercial Purpose, You must register with Stability AI at (https://stability.ai/community-license). If at any time You or Your Affiliate(s), either individually or in aggregate, generate more than USD $1,000,000 in annual revenue (or the equivalent thereof in Your local currency), regardless of whether that revenue is generated directly or indirectly from the Stability AI Materials or Derivative Works, any licenses granted to You under this Agreement shall terminate as of such date. You must request a license from Stability AI at (https://stability.ai/enterprise) , which Stability AI may grant to You in its sole discretion. If you receive Stability AI Materials, or any Derivative Works thereof, from a Licensee as part of an integrated end user product, then Section III of this Agreement will not apply to you.

4. GENERAL TERMS

Your Research, Non-Commercial, and Commercial License(s) under this Agreement are subject to the following terms.
a.  Distribution & Attribution. If You distribute or make available the Stability AI Materials or a Derivative Work to a third party, or a product or service that uses any portion of them, You shall: (i) provide a copy of this Agreement to that third party, (ii) retain the following attribution notice within a "Notice" text file distributed as a part of such copies: "This Stability AI Model is licensed under the Stability AI Community License, Copyright ©  Stability AI Ltd. All Rights Reserved”, and (iii) prominently display “Powered by Stability AI” on a related website, user interface, blogpost, about page, or product documentation.  If You create a Derivative Work, You may add your own attribution notice(s) to the “Notice” text file included with that Derivative Work, provided that You clearly indicate which attributions apply to the Stability AI Materials and state in the “Notice” text file that You changed the Stability AI Materials and how it was modified.
b.  Use Restrictions. Your use of the Stability AI Materials and Derivative Works, including any output or results of the Stability AI Materials or Derivative Works, must comply with applicable laws and regulations (including Trade Control Laws and equivalent regulations) and adhere to the Documentation and Stability AI’s AUP, which is hereby incorporated by reference. Furthermore, You will not use the Stability AI Materials or Derivative Works, or any output or results of the Stability AI Materials or Derivative Works, to create or improve any foundational generative AI model (excluding the Models or Derivative Works). 
c.  Intellectual Property. 
(i) Trademark License.  No trademark licenses are granted under this Agreement, and in connection with the Stability AI Materials or Derivative Works, You may not use any name or mark owned by or associated with Stability AI or any of its Affiliates, except as required under Section IV(a) herein.
(ii)  Ownership of Derivative Works.  As between You and Stability AI, You are the owner of Derivative Works You create, subject to Stability AI’s ownership of the Stability AI Materials and any Derivative Works made by or for Stability AI.
(iii)  Ownership of Outputs. As between You and Stability AI, You own any outputs generated from the Models or Derivative Works to the extent permitted by applicable law. 
(iv)  Disputes.  If You or Your Affiliate(s) institute litigation or other proceedings against Stability AI (including a cross-claim or counterclaim in a lawsuit) alleging that the Stability AI Materials, Derivative Works or associated outputs or results, or any portion of any of the foregoing, constitutes infringement of intellectual property or other rights owned or licensable by You, then any licenses granted to You under this Agreement shall terminate as of the date such litigation or claim is filed or instituted. You will indemnify and hold harmless Stability AI from and against any claim by any third party arising out of or related to Your use or distribution of the Stability AI Materials or Derivative Works in violation of this Agreement.
(v)  Feedback.  From time to time, You may provide Stability AI with verbal and/or written suggestions, comments or other feedback related to Stability AI’s existing or prospective technology, products or services (collectively, “Feedback”). You are not obligated to provide Stability AI with Feedback, but to the extent that You do, You hereby grant Stability AI a perpetual, irrevocable, royalty-free, fully-paid, sub-licensable, transferable, non-exclusive, worldwide right and license to exploit the Feedback in any manner without restriction. Your Feedback is provided “AS IS” and You make no warranties whatsoever about any Feedback.
d.  Disclaimer Of Warranty. UNLESS REQUIRED BY APPLICABLE LAW, THE STABILITY AI MATERIALS AND ANY OUTPUT AND RESULTS THEREFROM ARE PROVIDED ON AN "AS IS" BASIS, WITHOUT WARRANTIES OF ANY KIND, EITHER EXPRESS OR IMPLIED, INCLUDING, WITHOUT LIMITATION, ANY WARRANTIES OF TITLE, NON-INFRINGEMENT, MERCHANTABILITY, OR FITNESS FOR A PARTICULAR PURPOSE. YOU ARE SOLELY RESPONSIBLE FOR DETERMINING THE APPROPRIATENESS OR LAWFULNESS OF USING OR REDISTRIBUTING THE STABILITY AI MATERIALS, DERIVATIVE WORKS OR ANY OUTPUT OR RESULTS AND ASSUME ANY RISKS ASSOCIATED WITH YOUR USE OF THE STABILITY AI MATERIALS, DERIVATIVE WORKS AND ANY OUTPUT AND RESULTS.
e.  Limitation Of Liability. IN NO EVENT WILL STABILITY AI OR ITS AFFILIATES BE LIABLE UNDER ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, TORT, NEGLIGENCE, PRODUCTS LIABILITY, OR OTHERWISE, ARISING OUT OF THIS AGREEMENT, FOR ANY LOST PROFITS OR ANY DIRECT, INDIRECT, SPECIAL, CONSEQUENTIAL, INCIDENTAL, EXEMPLARY OR PUNITIVE DAMAGES, EVEN IF STABILITY AI OR ITS AFFILIATES HAVE BEEN ADVISED OF THE POSSIBILITY OF ANY OF THE FOREGOING.
f.  Term And Termination. The term of this Agreement will commence upon Your acceptance of this Agreement or access to the Stability AI Materials and will continue in full force and effect until terminated in accordance with the terms and conditions herein. Stability AI may terminate this Agreement if You are in breach of any term or condition of this Agreement. Upon termination of this Agreement, You shall delete and cease use of any Stability AI Materials or Derivative Works. Section IV(d), (e), and (g) shall survive the termination of this Agreement.
g.  Governing Law.  This Agreement will be governed by and constructed in accordance with the laws of the United States and the State of California without regard to choice of law principles, and the UN Convention on Contracts for International Sale of Goods does not apply to this Agreement.

5. DEFINITIONS 

“Affiliate(s)” means any entity that directly or indirectly controls, is controlled by, or is under common control with the subject entity; for purposes of this definition, “control” means direct or indirect ownership or control of more than 50% of the voting interests of the subject entity.

"Agreement" means this Stability AI Community License Agreement.

“AUP” means the Stability AI Acceptable Use Policy available at (https://stability.ai/use-policy), as may be updated from time to time.

"Derivative Work(s)” means (a) any derivative work of the Stability AI Materials as recognized by U.S. copyright laws and (b) any modifications to a Model, and any other model created which is based on or derived from the Model or the Model’s output, including “fine tune” and “low-rank adaptation” models derived from a Model or a Model’s output, but do not include the output of any Model.

“Documentation” means any specifications, manuals, documentation, and other written information provided by Stability AI related to the Software or Models.

“Model(s)" means, collectively, Stability AI’s proprietary models and algorithms, including machine-learning models, trained model weights and other elements of the foregoing listed on Stability’s Core Models Webpage available at (https://stability.ai/core-models), as may be updated from time to time.

"Stability AI" or "we" means Stability AI Ltd. and its Affiliates.

"Software" means Stability AI’s proprietary software made available under this Agreement now or in the future.

“Stability AI Materials” means, collectively, Stability’s proprietary Models, Software and Documentation (and any portion or combination thereof) made available under this Agreement. 

“Trade Control Laws” means any applicable U.S. and non-U.S. export control and trade sanctions laws and regulations.
```

## Family `apple/fastvlm`

- Representative repo: https://huggingface.co/apple/FastVLM-0.5B (20,660 downloads)
- Other repos: none
- HF license tags in family: apple-amlr
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

### `LICENSE` (verbatim)
Source: https://huggingface.co/apple/FastVLM-0.5B/blob/main/LICENSE

```text
Disclaimer: IMPORTANT: This Apple Machine Learning Research Model is
specifically developed and released by Apple Inc. ("Apple") for the sole purpose
of scientific research of artificial intelligence and machine-learning
technology. “Apple Machine Learning Research Model” means the model, including
but not limited to algorithms, formulas, trained model weights, parameters,
configurations, checkpoints, and any related materials (including
documentation).

This Apple Machine Learning Research Model is provided to You by
Apple in consideration of your agreement to the following terms, and your use,
modification, creation of Model Derivatives, and or redistribution of the Apple
Machine Learning Research Model constitutes acceptance of this Agreement. If You
do not agree with these terms, please do not use, modify, create Model
Derivatives of, or distribute this Apple Machine Learning Research Model or
Model Derivatives.

* License Scope: In consideration of your agreement to abide by the following
  terms, and subject to these terms, Apple hereby grants you a personal,
  non-exclusive, worldwide, non-transferable, royalty-free, revocable, and
  limited license, to use, copy, modify, distribute, and create Model
  Derivatives (defined below) of the Apple Machine Learning Research Model
  exclusively for Research Purposes. You agree that any Model Derivatives You
  may create or that may be created for You will be limited to Research Purposes
  as well. “Research Purposes” means non-commercial scientific research and
  academic development activities, such as experimentation, analysis, testing
  conducted by You with the sole intent to advance scientific knowledge and
  research. “Research Purposes” does not include any commercial exploitation,
  product development or use in any commercial product or service.

* Distribution of Apple Machine Learning Research Model and Model Derivatives:
  If you choose to redistribute Apple Machine Learning Research Model or its
  Model Derivatives, you must provide a copy of this Agreement to such third
  party, and ensure that the following attribution notice be provided: “Apple
  Machine Learning Research Model is licensed under the Apple Machine Learning
  Research Model License Agreement.” Additionally, all Model Derivatives must
  clearly be identified as such, including disclosure of modifications and
  changes made to the Apple Machine Learning Research Model. The name,
  trademarks, service marks or logos of Apple may not be used to endorse or
  promote Model Derivatives or the relationship between You and Apple. “Model
  Derivatives” means any models or any other artifacts created by modifications,
  improvements, adaptations, alterations to the architecture, algorithm or
  training processes of the Apple Machine Learning Research Model, or by any
  retraining, fine-tuning of the Apple Machine Learning Research Model.

* No Other License: Except as expressly stated in this notice, no other rights
  or licenses, express or implied, are granted by Apple herein, including but
  not limited to any patent, trademark, and similar intellectual property rights
  worldwide that may be infringed by the Apple Machine Learning Research Model,
  the Model Derivatives or by other works in which the Apple Machine Learning
  Research Model may be incorporated.

* Compliance with Laws: Your use of Apple Machine Learning Research Model must
  be in compliance with all applicable laws and regulations.

* Term and Termination: The term of this Agreement will begin upon your
  acceptance of this Agreement or use of the Apple Machine Learning Research
  Model and will continue until terminated in accordance with the following
  terms. Apple may terminate this Agreement at any time if You are in breach of
  any term or condition of this Agreement. Upon termination of this Agreement,
  You must cease to use all Apple Machine Learning Research Models and Model
  Derivatives and permanently delete any copy thereof. Sections 3, 6 and 7 will
  survive termination.

* Disclaimer and Limitation of Liability: This Apple Machine Learning Research
  Model and any outputs generated by the Apple Machine Learning Research Model
  are provided on an “AS IS” basis. APPLE MAKES NO WARRANTIES, EXPRESS OR
  IMPLIED, INCLUDING WITHOUT LIMITATION THE IMPLIED WARRANTIES OF
  NON-INFRINGEMENT, MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE,
  REGARDING THE APPLE MACHINE LEARNING RESEARCH MODEL OR OUTPUTS GENERATED BY
  THE APPLE MACHINE LEARNING RESEARCH MODEL. You are solely responsible for
  determining the appropriateness of using or redistributing the Apple Machine
  Learning Research Model and any outputs of the Apple Machine Learning Research
  Model and assume any risks associated with Your use of the Apple Machine
  Learning Research Model and any output and results. IN NO EVENT SHALL APPLE BE
  LIABLE FOR ANY SPECIAL, INDIRECT, INCIDENTAL OR CONSEQUENTIAL DAMAGES ARISING
  IN ANY WAY OUT OF THE USE, REPRODUCTION, MODIFICATION AND/OR DISTRIBUTION OF
  THE APPLE MACHINE LEARNING RESEARCH MODEL AND ANY OUTPUTS OF THE APPLE MACHINE
  LEARNING RESEARCH MODEL, HOWEVER CAUSED AND WHETHER UNDER THEORY OF CONTRACT,
  TORT (INCLUDING NEGLIGENCE), STRICT LIABILITY OR OTHERWISE, EVEN IF APPLE HAS
  BEEN ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.

* Governing Law: This Agreement will be governed by and construed under the laws
  of the State of California without regard to its choice of law principles. The
  Convention on Contracts for the International Sale of Goods shall not apply to
  the Agreement except that the arbitration clause and any arbitration hereunder
  shall be governed by the Federal Arbitration Act, Chapters 1 and 2. 

Copyright (C) 2025 Apple Inc. All Rights Reserved.

```

## Family `pritamdeka/biobert-mnli-snli-scinli-scitail-mednli-stsb`

- Representative repo: https://huggingface.co/pritamdeka/BioBERT-mnli-snli-scinli-scitail-mednli-stsb (19,797 downloads)
- Other repos: none
- HF license tags in family: cc-by-nc-3.0
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `nvidia/nemotron-3.5-rerank`

- Representative repo: https://huggingface.co/nvidia/Nemotron-3.5-Rerank-8B-BF16 (17,326 downloads)
- Other repos: nvidia/Nemotron-3.5-Rerank-1B-BF16
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: https://openmdw.ai/license/1-1/
- Gated: no

### `LICENSE` (verbatim)
Source: https://huggingface.co/nvidia/Nemotron-3.5-Rerank-8B-BF16/blob/main/LICENSE

```text
All binary model files and source code files are licensed under the OpenMDW-1.1 License.

------------
Copyright (c) 2026 NVIDIA CORPORATION & AFFILIATES. All rights reserved.


OpenMDW License Agreement, version 1.1 (OpenMDW-1.1)

By exercising rights granted to you under this agreement, you accept and agree
to its terms.

As used in this agreement, "Model Materials" means the materials provided to
you under this agreement, consisting of: (1) one or more machine learning
models (including architecture and parameters); and (2) all related artifacts
(including associated data, documentation and software) that are provided to
you hereunder.

Subject to your compliance with this agreement, permission is hereby granted,
free of charge, to deal in the Model Materials without restriction, including
under all copyright, patent, database, and trade secret rights included or
embodied therein.

If you distribute any portion of the Model Materials, you shall retain in your
distribution (1) a copy of this agreement, and (2) all copyright notices and
other notices of origin included in the Model Materials that are applicable to
your distribution.

If you file, maintain, or voluntarily participate in a lawsuit against any
person or entity asserting that the Model Materials directly or indirectly
infringe any patent or copyright, then all rights and grants made to you
hereunder are terminated, unless that lawsuit was in response to a
corresponding lawsuit first brought against you.

This agreement does not impose any restrictions or obligations with respect to
any use, modification, or sharing of any outputs generated by using the Model
Materials.

THE MODEL MATERIALS ARE PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS
OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE, TITLE, NONINFRINGEMENT, ACCURACY, OR THE
ABSENCE OF LATENT OR OTHER DEFECTS OR ERRORS, WHETHER OR NOT DISCOVERABLE, ALL
TO THE GREATEST EXTENT PERMISSIBLE UNDER APPLICABLE LAW.

YOU ARE SOLELY RESPONSIBLE FOR (1) CLEARING RIGHTS OF OTHER PERSONS THAT MAY
APPLY TO THE MODEL MATERIALS OR ANY USE THEREOF, INCLUDING WITHOUT LIMITATION
ANY PERSON'S COPYRIGHTS OR OTHER RIGHTS INCLUDED OR EMBODIED IN THE MODEL
MATERIALS; (2) OBTAINING ANY NECESSARY CONSENTS, PERMISSIONS OR OTHER RIGHTS
REQUIRED FOR ANY USE OF THE MODEL MATERIALS; OR (3) PERFORMING ANY DUE
DILIGENCE OR UNDERTAKING ANY OTHER INVESTIGATIONS INTO THE MODEL MATERIALS OR
ANYTHING INCORPORATED OR EMBODIED THEREIN.

IN NO EVENT SHALL THE PROVIDERS OF THE MODEL MATERIALS BE LIABLE FOR ANY CLAIM,
DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR
OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE MODEL MATERIALS, THE
USE THEREOF OR OTHER DEALINGS THEREIN.
```

### `NOTICE` (verbatim)
Source: https://huggingface.co/nvidia/Nemotron-3.5-Rerank-8B-BF16/blob/main/NOTICE

```text
mistralai/Ministral-3-8B-Instruct-2512-BF16 is licensed under the Apache-2.0 License.

- You must cause any modified files to carry prominent notices stating that You changed the files.
- You must retain, in the Source form of any Derivative Works that You distribute, all copyright, patent, trademark, and attribution notices from the Source form of the Work, excluding those notices that do not pertain to any part of the Derivative Works.
- If the Work includes a "NOTICE" text file as part of its distribution, then any Derivative Works that You distribute must include a readable copy of the attribution notices contained within such NOTICE file, excluding those notices that do not pertain to any part of the Derivative Works, in at least one of the following places: within a NOTICE text file distributed as part of the Derivative Works; within the Source form or documentation, if provided along with the Derivative Works; or, within a display generated by the Derivative Works, if and wherever such third-party notices normally appear. The contents of the NOTICE file are for informational purposes only and do not modify the License. You may add Your own attribution notices within Derivative Works that You distribute, alongside or as an addendum to the NOTICE text from the Work, provided that such additional attribution notices cannot be construed as modifying the License.
```

### Model card: License section (verbatim)

```text
**Governing Download Terms:** Use of the model is governed by the [OpenMDW License Agreement, version 1.1 (OpenMDW-1.1)](https://openmdw.ai/license/1-1/). <br>
**Additional Information:** The [Ministral-3-8B-Instruct-2512-BF16](https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16) base model is governed by the [Apache License, Version 2.0](https://www.apache.org/licenses/LICENSE-2.0.txt).
```

