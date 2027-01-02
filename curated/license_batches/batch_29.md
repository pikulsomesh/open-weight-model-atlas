# License batch 29 (2027-01-02)

> For each model family below, classify into tiers A-E per 03_license_tiers.md (strict policy: debatable cases take the more conservative tier with a treatment_note). For each, output YAML: family, license_name, tier, conditions (list: mau_cap, attribution, naming_restriction, aup, maas_restriction, region_exclusion, output_use_restriction, copyleft_scope, non_commercial), the verbatim clause (<= 2 sentences) driving each condition, effective use-case verdicts (internal_tool, saas, on_device, finetune_redistribute, api_resale: allowed / conditional / prohibited / unclear), treatment_note, and confidence. Mark anything ambiguous E.

## Family `desert-ant-labs/clear`

- Representative repo: https://huggingface.co/desert-ant-labs/clear (21,926 downloads)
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

## Family `bm-k/kosimcse-roberta-multitask`

- Representative repo: https://huggingface.co/BM-K/KoSimCSE-roberta-multitask (21,689 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `monadical-labs/minecraft-skin-generator-sdxl`

- Representative repo: https://huggingface.co/monadical-labs/minecraft-skin-generator-sdxl (21,589 downloads)
- Other repos: none
- HF license tags in family: openrail
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `facebook/mask2former-swin-small-coco-instance`

- Representative repo: https://huggingface.co/facebook/mask2former-swin-small-coco-instance (21,152 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `facebook/maskformer-swin-tiny-coco`

- Representative repo: https://huggingface.co/facebook/maskformer-swin-tiny-coco (20,786 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `facebook/mask2former-swin-small-ade-semantic`

- Representative repo: https://huggingface.co/facebook/mask2former-swin-small-ade-semantic (20,699 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `nvidia/nemotron-h`

- Representative repo: https://huggingface.co/nvidia/Nemotron-H-8B-Base-8K (19,019 downloads)
- Other repos: nvidia/Nemotron-H-4B-Instruct-128K
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-internal-scientific-research-and-development-model-license/
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

### Model card: License section (verbatim)

```text
GOVERNING TERMS: Use of this model is governed by the [NVIDIA Internal Scientific Research and Development Model License](https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-internal-scientific-research-and-development-model-license/).

**Model Developer:** NVIDIA

**Model Dates:**

October 2024 - March 2025

**Data Freshness:**

September 2024

The pretraining data has a cutoff date of September 2024.
```

## Family `breezeblue/breeze-tts-2`

- Representative repo: https://huggingface.co/BreezeBlue/Breeze-TTS-2 (20,262 downloads)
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

## Family `dicplay/rusmind-sokol-4.7`

- Representative repo: https://huggingface.co/DICPlay/RusMind-Sokol-4.7 (19,609 downloads)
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

## Family `helpingai/pixelgen`

- Representative repo: https://huggingface.co/HelpingAI/PixelGen (19,534 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: https://huggingface.co/OEvortex/vortex-3b/raw/main/LICENSE.md
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

