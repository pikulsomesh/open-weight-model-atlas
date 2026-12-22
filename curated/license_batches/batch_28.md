# License batch 28 (2026-12-22)

> For each model family below, classify into tiers A-E per 03_license_tiers.md (strict policy: debatable cases take the more conservative tier with a treatment_note). For each, output YAML: family, license_name, tier, conditions (list: mau_cap, attribution, naming_restriction, aup, maas_restriction, region_exclusion, output_use_restriction, copyleft_scope, non_commercial), the verbatim clause (<= 2 sentences) driving each condition, effective use-case verdicts (internal_tool, saas, on_device, finetune_redistribute, api_resale: allowed / conditional / prohibited / unclear), treatment_note, and confidence. Mark anything ambiguous E.

## Family `qwen/qwen-vl`

- Representative repo: https://huggingface.co/Qwen/Qwen-VL-Chat (17,739 downloads)
- Other repos: Qwen/Qwen-VL
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `facebook/mask2former-swin-small-coco-instance`

- Representative repo: https://huggingface.co/facebook/mask2former-swin-small-coco-instance (26,936 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `qwen/qwen3.8-2.4t`

- Representative repo: https://huggingface.co/Qwen/Qwen3.8-2.4T-A95B (25,277 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: LICENSE
- Gated: no

### `LICENSE` (verbatim)
Source: https://huggingface.co/Qwen/Qwen3.8-2.4T-A95B/blob/main/LICENSE

```text
Qwen3.8-Max License

Copyright (c) 2026 Qwen

Permission is hereby granted, free of charge, to any person obtaining a copy of this software, including the model weights, parameters, configuration files, inference code and associated documentation files (collectively, the "Software"), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, sell, deploy, host, fine-tune, and create derivative works from (collectively, "Use" or "Using") copies of the Software; and to permit persons to whom the Software is furnished to do so, subject to the following conditions:

1. The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software. If the Software (or any derivative works thereof) is Used for any of the licensee's commercial products or services that have more than 100,000,000 monthly active users or US$ 20,000,000 (or equivalent in other currencies) monthly revenue, respective model name must be prominently displayed on the user interface of such product or service; and,

2. If the licensee or any of its affiliates conducts a Model as a Service or AI Work Assistant business, and the aggregate revenue of the licensee and its affiliates exceeds US$50,000,000 (or the equivalent amount in any other currencies) during any consecutive twelve (12) months, the licensee shall obtain a separate license from Qwen before Using the Software or its derivative works for any commercial purpose. The foregoing requirement shall not apply to the licensee's internal Use of the Software, provided that such Use does not make the Software, its outputs, or its underlying model capabilities available to any third party.

"Model as a Service" means giving a third party access to language model inference or fine-tuning (e.g., via API or a hosted endpoint) in a manner that allows such third parties to exercise meaningful control over the inputs, parameters, or training data. This does not include the mere relaying of requests to models hosted by other third parties. 
“AI Work Assistant” means an independent AI-powered product primarily designed for AI-assisted coding or office productivity (e.g., Qoder and QwenWork). It does not include: (a) a single-purpose AI tool (such as an AI translation tool); (b) an AI assistant primarily designed for a domain other than coding or office productivity (such as Taobao AI Shopping Assistant or AMap AI Chat); or (c) an AI assistant that is a feature of a product whose primary purpose is not AI-assisted coding or office productivity.

THE SOFTWARE AND ANY OUTPUT AND RESULTS THEREFROM ARE PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL QWEN, ITS AFFILIATES OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE. THE USE OF THE SOFTWARE MUST COMPLY WITH APPLICABLE LAWS AND REGULATIONS, AND MUST NOT INFRINGE THE INTELLECTUAL PROPERTY RIGHTS OF ANY THIRD PARTY.

For any questions regarding this license, please contact model-business@notice.qwencloud.com.
```

## Family `dicplay/rusmind-sokol-4.7`

- Representative repo: https://huggingface.co/DICPlay/RusMind-Sokol-4.7 (24,843 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: LICENSE
- Gated: no

### `LICENSE` (verbatim)
Source: https://huggingface.co/DICPlay/RusMind-Sokol-4.7/blob/main/LICENSE

```text
# RusMind License (DICPlay)

Версия 1.0 · 11 октября 2026 г.

© 2026 DICPlay (ДИС ИТ-Технологии). Все права защищены.

Настоящая лицензия распространяется на модели RusMind (Моментум, Вспышка, Знание и другие), их веса во всех форматах и вариантах сжатия, а также на сопровождающие файлы (далее — «Модель»). Скачивая или используя Модель, вы принимаете условия лицензии.

## 1. Что разрешено бесплатно

1.1. Личное некоммерческое использование: запуск Модели на своих устройствах для себя, своей семьи, учёбы.

1.2. Исследования и оценка: тестирование, сравнение, бенчмарки, научная работа, в том числе с публикацией результатов при указании названия «RusMind» и правообладателя DICPlay.

1.3. Некоммерческое использование в образовательных организациях, если обучающиеся не платят за доступ к самой Модели.

## 2. Что запрещено без письменного договора с DICPlay

2.1. Любое коммерческое использование: платные сервисы, продукты и приложения, реклама, оказание услуг за плату, внутреннее использование в коммерческой организации.

2.2. Продажа, сдача в аренду, перепродажа и иная передача Модели за плату.

2.3. Распространение изменённых, дообученных, слитых или перепакованных версий Модели, а также производных моделей, созданных на её основе (в том числе через дистилляцию).

2.4. Встраивание Модели в продукты и сервисы, доступные третьим лицам.

2.5. Удаление или изменение указаний на правообладателя, название RusMind и эту лицензию.

## 3. Распространение без изменений

Неизменённые файлы Модели можно передавать другим лицам бесплатно, только вместе с этой лицензией и приложенными к Модели файлами лицензий, без взимания платы.

## 4. Коммерческие лицензии

Для коммерческого использования, встраивания в продукты и распространения изменённых версий нужна отдельная лицензия. Запросы — в DICPlay, на сайте [rusmind.ru](https://rusmind.ru).

## 5. Отказ от гарантий

Модель предоставляется «как есть», без каких-либо гарантий, явных или подразумеваемых, включая гарантии точности ответов и пригодности для конкретной цели. DICPlay не несёт ответственности за любой ущерб, возникший при использовании Модели. Ответы Модели носят справочный характер и не заменяют консультацию специалиста.

## 6. Открытые компоненты

Модель может включать компоненты третьих лиц, распространяемые по открытым лицензиям. Тексты этих лицензий приложены к Модели отдельными файлами. Настоящая лицензия распространяется на изменения и дополнения, внесённые DICPlay, и не ограничивает права, которые открытые лицензии предоставляют в отношении самих компонентов.

## 7. Прекращение

При нарушении условий право на использование Модели прекращается автоматически.

---

# RusMind License (DICPlay) — English

Version 1.0 · 11 October 2026 · © 2026 DICPlay. All rights reserved.

This license covers the RusMind models (Momentum, Vspyshka, Znanie and others), their weights in all formats and quantizations, and accompanying files (the "Model"). By downloading or using the Model you accept these terms.

**Permitted free of charge:** personal non-commercial use; research and evaluation, including publishing results with attribution to "RusMind" and DICPlay; non-commercial use in education.

**Not permitted without a written agreement with DICPlay:** any commercial use; selling, renting or reselling the Model; distributing modified, fine-tuned, merged, repackaged or derivative versions (including via distillation); embedding the Model into products or services available to third parties; removing attribution or this license.

**Redistribution:** unmodified files may be shared free of charge only together with this license and the license files supplied with the Model.

**Commercial licenses** are available on request from DICPlay at [rusmind.ru](https://rusmind.ru).

**No warranty.** The Model is provided "as is", without warranties of any kind. DICPlay is not liable for any damages arising from its use.

**Open components.** The Model may include third-party components distributed under open licenses; their license texts are supplied with the Model as separate files. This license applies to DICPlay's modifications and additions and does not restrict rights granted by those open licenses for the components themselves.

**Termination.** Any breach of these terms automatically terminates your right to use the Model.

```

### `LICENSE-APACHE-2.0.txt` (verbatim)
Source: https://huggingface.co/DICPlay/RusMind-Sokol-4.7/blob/main/LICENSE-APACHE-2.0.txt

```text

                                 Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

      "License" shall mean the terms and conditions for use, reproduction,
      and distribution as defined by Sections 1 through 9 of this document.

      "Licensor" shall mean the copyright owner or entity authorized by
      the copyright owner that is granting the License.

      "Legal Entity" shall mean the union of the acting entity and all
      other entities that control, are controlled by, or are under common
      control with that entity. For the purposes of this definition,
      "control" means (i) the power, direct or indirect, to cause the
      direction or management of such entity, whether by contract or
      otherwise, or (ii) ownership of fifty percent (50%) or more of the
      outstanding shares, or (iii) beneficial ownership of such entity.

      "You" (or "Your") shall mean an individual or Legal Entity
      exercising permissions granted by this License.

      "Source" form shall mean the preferred form for making modifications,
      including but not limited to software source code, documentation
      source, and configuration files.

      "Object" form shall mean any form resulting from mechanical
      transformation or translation of a Source form, including but
      not limited to compiled object code, generated documentation,
      and conversions to other media types.

      "Work" shall mean the work of authorship, whether in Source or
      Object form, made available under the License, as indicated by a
      copyright notice that is included in or attached to the work
      (an example is provided in the Appendix below).

      "Derivative Works" shall mean any work, whether in Source or Object
      form, that is based on (or derived from) the Work and for which the
      editorial revisions, annotations, elaborations, or other modifications
      represent, as a whole, an original work of authorship. For the purposes
      of this License, Derivative Works shall not include works that remain
      separable from, or merely link (or bind by name) to the interfaces of,
      the Work and Derivative Works thereof.

      "Contribution" shall mean any work of authorship, including
      the original version of the Work and any modifications or additions
      to that Work or Derivative Works thereof, that is intentionally
      submitted to Licensor for inclusion in the Work by the copyright owner
      or by an individual or Legal Entity authorized to submit on behalf of
      the copyright owner. For the purposes of this definition, "submitted"
      means any form of electronic, verbal, or written communication sent
      to the Licensor or its representatives, including but not limited to
      communication on electronic mailing lists, source code control systems,
      and issue tracking systems that are managed by, or on behalf of, the
      Licensor for the purpose of discussing and improving the Work, but
      excluding communication that is conspicuously marked or otherwise
      designated in writing by the copyright owner as "Not a Contribution."

      "Contributor" shall mean Licensor and any individual or Legal Entity
      on behalf of whom a Contribution has been received by Licensor and
      subsequently incorporated within the Work.

   2. Grant of Copyright License. Subject to the terms and conditions of
      this License, each Contributor hereby grants to You a perpetual,
      worldwide, non-exclusive, no-charge, royalty-free, irrevocable
      copyright license to reproduce, prepare Derivative Works of,
      publicly display, publicly perform, sublicense, and distribute the
      Work and such Derivative Works in Source or Object form.

   3. Grant of Patent License. Subject to the terms and conditions of
      this License, each Contributor hereby grants to You a perpetual,
      worldwide, non-exclusive, no-charge, royalty-free, irrevocable
      (except as stated in this section) patent license to make, have made,
      use, offer to sell, sell, import, and otherwise transfer the Work,
      where such license applies only to those patent claims licensable
      by such Contributor that are necessarily infringed by their
      Contribution(s) alone or by combination of their Contribution(s)
      with the Work to which such Contribution(s) was submitted. If You
      institute patent litigation against any entity (including a
      cross-claim or counterclaim in a lawsuit) alleging that the Work
      or a Contribution incorporated within the Work constitutes direct
      or contributory patent infringement, then any patent licenses
      granted to You under this License for that Work shall terminate
      as of the date such litigation is filed.

   4. Redistribution. You may reproduce and distribute copies of the
      Work or Derivative Works thereof in any medium, with or without
      modifications, and in Source or Object form, provided that You
      meet the following conditions:

      (a) You must give any other recipients of the Work or
          Derivative Works a copy of this License; and

      (b) You must cause any modified files to carry prominent notices
          stating that You changed the files; and

      (c) You must retain, in the Source form of any Derivative Works
          that You distribute, all copyright, patent, trademark, and
          attribution notices from the Source form of the Work,
          excluding those notices that do not pertain to any part of
          the Derivative Works; and

      (d) If the Work includes a "NOTICE" text file as part of its
          distribution, then any Derivative Works that You distribute must
          include a readable copy of the attribution notices contained
          within such NOTICE file, excluding those notices that do not
          pertain to any part of the Derivative Works, in at least one
          of the following places: within a NOTICE text file distributed
          as part of the Derivative Works; within the Source form or
          documentation, if provided along with the Derivative Works; or,
          within a display generated by the Derivative Works, if and
          wherever such third-party notices normally appear. The contents
          of the NOTICE file are for informational purposes only and
          do not modify the License. You may add Your own attribution
          notices within Derivative Works that You distribute, alongside
          or as an addendum to the NOTICE text from the Work, provided
          that such additional attribution notices cannot be construed
          as modifying the License.

      You may add Your own copyright statement to Your modifications and
      may provide additional or different license terms and conditions
      for use, reproduction, or distribution of Your modifications, or
      for any such Derivative Works as a whole, provided Your use,
      reproduction, and distribution of the Work otherwise complies with
      the conditions stated in this License.

   5. Submission of Contributions. Unless You explicitly state otherwise,
      any Contribution intentionally submitted for inclusion in the Work
      by You to the Licensor shall be under the terms and conditions of
      this License, without any additional terms or conditions.
      Notwithstanding the above, nothing herein shall supersede or modify
      the terms of any separate license agreement you may have executed
      with Licensor regarding such Contributions.

   6. Trademarks. This License does not grant permission to use the trade
      names, trademarks, service marks, or product names of the Licensor,
      except as required for reasonable and customary use in describing the
      origin of the Work and reproducing the content of the NOTICE file.

   7. Disclaimer of Warranty. Unless required by applicable law or
      agreed to in writing, Licensor provides the Work (and each
      Contributor provides its Contributions) on an "AS IS" BASIS,
      WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or
      implied, including, without limitation, any warranties or conditions
      of TITLE, NON-INFRINGEMENT, MERCHANTABILITY, or FITNESS FOR A
      PARTICULAR PURPOSE. You are solely responsible for determining the
      appropriateness of using or redistributing the Work and assume any
      risks associated with Your exercise of permissions under this License.

   8. Limitation of Liability. In no event and under no legal theory,
      whether in tort (including negligence), contract, or otherwise,
      unless required by applicable law (such as deliberate and grossly
      negligent acts) or agreed to in writing, shall any Contributor be
      liable to You for damages, including any direct, indirect, special,
      incidental, or consequential damages of any character arising as a
      result of this License or out of the use or inability to use the
      Work (including but not limited to damages for loss of goodwill,
      work stoppage, computer failure or malfunction, or any and all
      other commercial damages or losses), even if such Contributor
      has been advised of the possibility of such damages.

   9. Accepting Warranty or Additional Liability. While redistributing
      the Work or Derivative Works thereof, You may choose to offer,
      and charge a fee for, acceptance of support, warranty, indemnity,
      or other liability obligations and/or rights consistent with this
      License. However, in accepting such obligations, You may act only
      on Your own behalf and on Your sole responsibility, not on behalf
      of any other Contributor, and only if You agree to indemnify,
      defend, and hold each Contributor harmless for any liability
      incurred by, or claims asserted against, such Contributor by reason
      of your accepting any such warranty or additional liability.

   END OF TERMS AND CONDITIONS

   APPENDIX: How to apply the Apache License to your work.

      To apply the Apache License to your work, attach the following
      boilerplate notice, with the fields enclosed by brackets "[]"
      replaced with your own identifying information. (Don't include
      the brackets!)  The text should be enclosed in the appropriate
      comment syntax for the file format. We also recommend that a
      file or class name and description of purpose be included on the
      same "printed page" as the copyright notice for easier
      identification within third-party archives.

   Copyright [yyyy] [name of copyright owner]

   Licensed under the Apache License, Version 2.0 (the "License");
   you may not use this file except in compliance with the License.
   You may obtain a copy of the License at

       http://www.apache.org/licenses/LICENSE-2.0

   Unless required by applicable law or agreed to in writing, software
   distributed under the License is distributed on an "AS IS" BASIS,
   WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
   See the License for the specific language governing permissions and
   limitations under the License.

```

## Family `facebook/maskformer-swin-tiny-coco`

- Representative repo: https://huggingface.co/facebook/maskformer-swin-tiny-coco (23,920 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `taylorai/bge-micro`

- Representative repo: https://huggingface.co/TaylorAI/bge-micro (23,487 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `sentence-transformers/multi-qa-distilbert-cos-v1`

- Representative repo: https://huggingface.co/sentence-transformers/multi-qa-distilbert-cos-v1 (23,289 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `facebook/mask2former-swin-large-coco-panoptic`

- Representative repo: https://huggingface.co/facebook/mask2former-swin-large-coco-panoptic (23,204 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `chatrlabs/chatrxl-uncensored`

- Representative repo: https://huggingface.co/chatrlabs/ChatrXL-Uncensored (21,574 downloads)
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

## Family `microsoft/trocr-small-printed`

- Representative repo: https://huggingface.co/microsoft/trocr-small-printed (21,264 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

