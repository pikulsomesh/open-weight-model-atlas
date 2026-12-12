# License batch 76 (2026-12-12)

> For each model family below, classify into tiers A-E per 03_license_tiers.md (strict policy: debatable cases take the more conservative tier with a treatment_note). For each, output YAML: family, license_name, tier, conditions (list: mau_cap, attribution, naming_restriction, aup, maas_restriction, region_exclusion, output_use_restriction, copyleft_scope, non_commercial), the verbatim clause (<= 2 sentences) driving each condition, effective use-case verdicts (internal_tool, saas, on_device, finetune_redistribute, api_resale: allowed / conditional / prohibited / unclear), treatment_note, and confidence. Mark anything ambiguous E.

## Family `nvidia/nemotron-labs-image`

- Representative repo: https://huggingface.co/nvidia/Nemotron-Labs-Image-30B-A3B (4,969 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: LICENSE
- Gated: no

### `LICENSE` (verbatim)
Source: https://huggingface.co/nvidia/Nemotron-Labs-Image-30B-A3B/blob/main/LICENSE

```text
                              NVIDIA License

1. Definitions

“Licensor” means any person or entity that distributes its Work.

“Work” means (a) the original work of authorship made available under this license, 
which may include software, documentation, or other files, and (b) any additions to or 
derivative works  thereof  that are made available under this license.

The terms “reproduce,” “reproduction,” “derivative works,” and “distribution” have the 
meaning as provided under U.S. copyright law; provided, however, that for the purposes 
of this license, derivative works shall not include works that remain separable from, or 
merely link (or bind by name) to the interfaces of, the Work.

Works are “made available” under this license by including in or with the Work either 
(a) a copyright notice referencing the applicability of this license to the Work, or 
(b) a copy of this license.

2. License Grant

2.1 Copyright Grant. Subject to the terms and conditions of this license, each Licensor 
grants to you a perpetual, worldwide, non-exclusive, royalty-free, copyright license to 
use, reproduce, prepare derivative works of, publicly display, publicly perform, 
sublicense and distribute its Work and any resulting derivative works in any form.

3. Limitations

3.1 Redistribution. You may reproduce or distribute the Work only if (a) you do so under 
this license, (b) you include a complete copy of this license with your distribution, 
and (c) you retain without modification any copyright, patent, trademark, or attribution 
notices that are present in the Work.

3.2 Derivative Works. You may specify that additional or different terms apply to the 
use, reproduction, and distribution of your derivative works of the Work (“Your Terms”) 
only if (a) Your Terms provide that the use limitation in Section 3.3 applies to your 
derivative works, and (b) you identify the specific derivative works that are subject 
to Your Terms. Notwithstanding Your Terms, this license (including the redistribution 
requirements in Section 3.1) will continue to apply to the Work itself.

3.3 Use Limitation. The Work and any derivative works thereof only may be used or 
intended for use non-commercially. Notwithstanding the foregoing, NVIDIA Corporation 
and its affiliates may use the Work and any derivative works commercially. As used 
herein, “non-commercially” means for research or evaluation purposes only.

3.4 Patent Claims. If you bring or threaten to bring a patent claim against any 
Licensor (including any claim, cross-claim or counterclaim in a lawsuit) to enforce any 
patents that you allege are infringed by any Work, then your rights under this license 
from such Licensor (including the grant in Section 2.1) will terminate immediately.

3.5 Trademarks. This license does not grant any rights to use any Licensor’s or its 
affiliates’ names, logos, or trademarks, except as necessary to reproduce the notices 
described in this license.

3.6 Termination. If you violate any term of this license, then your rights under this 
license (including the grant in Section 2.1) will terminate immediately.

4. Disclaimer of Warranty.

THE WORK IS PROVIDED “AS IS” WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, EITHER 
EXPRESS OR IMPLIED, INCLUDING WARRANTIES OR CONDITIONS OF MERCHANTABILITY, FITNESS FOR 
A PARTICULAR PURPOSE, TITLE OR NON-INFRINGEMENT. YOU BEAR THE RISK OF UNDERTAKING ANY 
ACTIVITIES UNDER THIS LICENSE. 

5. Limitation of Liability.

EXCEPT AS PROHIBITED BY APPLICABLE LAW, IN NO EVENT AND UNDER NO LEGAL THEORY, WHETHER 
IN TORT (INCLUDING NEGLIGENCE), CONTRACT, OR OTHERWISE SHALL ANY LICENSOR BE LIABLE TO 
YOU FOR DAMAGES, INCLUDING ANY DIRECT, INDIRECT, SPECIAL, INCIDENTAL, OR CONSEQUENTIAL 
DAMAGES ARISING OUT OF OR RELATED TO THIS LICENSE, THE USE OR INABILITY TO USE THE WORK 
(INCLUDING BUT NOT LIMITED TO LOSS OF GOODWILL, BUSINESS INTERRUPTION, LOST PROFITS OR 
DATA, COMPUTER FAILURE OR MALFUNCTION, OR ANY OTHER DAMAGES OR LOSSES), EVEN IF THE 
LICENSOR HAS BEEN ADVISED OF THE POSSIBILITY OF SUCH DAMAGES.

```

### `NOTICE` (verbatim)
Source: https://huggingface.co/nvidia/Nemotron-Labs-Image-30B-A3B/blob/main/NOTICE

```text
Nemotron-Labs-Image-30B-A3B
Copyright and Source Attribution Notices

NVIDIA-developed visual tokenizer
--------------------------------
Files:
  Nemotron-Labs-Image-Tokenizer/configuration_l24sq_vit.py
  Nemotron-Labs-Image-Tokenizer/modeling_l24sq_vit.py

Copyright (c) 2026 NVIDIA CORPORATION & AFFILIATES. All rights reserved.
SPDX-License-Identifier: LicenseRef-NvidiaProprietary
Use of these files is governed by the NVIDIA License in the repository root
(LICENSE).

Source files carrying Apache-2.0 notices
---------------------------------------
The following copyright and license notices are reproduced from the named
source files. Their existing license and attribution headers are retained.
The Apache License, Version 2.0 text is included in licenses/Apache-2.0.txt.

configuration_nemotron_h.py
  Copyright 2024 AI21 Labs Ltd. and the HuggingFace Inc. team. All rights reserved.
  Copyright (c) 2025, NVIDIA CORPORATION. All rights reserved.
  Licensed under the Apache License, Version 2.0.

modeling_nemotron_h.py
  Copyright 2024 HuggingFace Inc. team.
  Copyright (c) 2025, NVIDIA CORPORATION. All rights reserved.
  Licensed under the Apache License, Version 2.0.

tokenization_unitron_lazy_vision.py
  Copyright (c) 2026, NVIDIA CORPORATION. All rights reserved.
  Licensed under the Apache License, Version 2.0.

```

### Model card: License section (verbatim)

```text
GOVERNING TERMS: This model is licensed for non-commercial research and evaluation under the [NVIDIA License](https://developer.download.nvidia.com/licenses/NVIDIA-OneWay-Noncommercial-License-22Mar2022.pdf?t=eyJscyI6ImdzZW8iLCJsc2QiOiJodHRwczovL3d3dy5nb29nbGUuY29tLyJ). A copy is included in [LICENSE](LICENSE).

---
```

## Family `inferact/kimi-k3-dspark`

- Representative repo: https://huggingface.co/Inferact/Kimi-K3-DSpark (4,952 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

### `LICENSE` (verbatim)
Source: https://huggingface.co/Inferact/Kimi-K3-DSpark/blob/main/LICENSE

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

## Family `kblueleaf/dantaggen-beta`

- Representative repo: https://huggingface.co/KBlueLeaf/DanTagGen-beta (4,941 downloads)
- Other repos: none
- HF license tags in family: openrail
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `audarai/audar-tts-v1-flash`

- Representative repo: https://huggingface.co/audarai/Audar-TTS-V1-Flash (4,929 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: https://www.audarai.com/license/audarai-open-license-v1.0/
- Gated: no

### `LICENSE` (verbatim)
Source: https://huggingface.co/audarai/Audar-TTS-V1-Flash/blob/main/LICENSE

```text
AudarAI Open License, Version 1.0

Copyright (c) 2026 AUDARAI PTE. LTD. All rights reserved except as licensed below.

This AudarAI Open License, Version 1.0, is a legal agreement between AUDARAI PTE. LTD., a
company incorporated in Singapore with Unique Entity Number 202320529M and registered office at
160 ROBINSON ROAD, #14-04, SINGAPORE BUSINESS FEDERATION CENTER, SINGAPORE 068914 ("AudarAI,"
"Licensor," "we," or "us") and the individual or entity exercising rights under this License
("You" or "Licensee").

This License may be applied to a GitHub project, software repository, package, model repository,
release archive, documentation set, source-code file, object-code artifact, model artifact, or
other material by including this License or an express notice that the material is released under
the AudarAI Open License, Version 1.0.

By downloading, accessing, copying, cloning, forking, compiling, running, using, modifying,
distributing, hosting, or otherwise exercising rights in the Licensed Materials, You agree to this
License. If You do not agree, You must not access or use the Licensed Materials.

Contents
1. Definitions
2. License Grant
3. Patent License
4. Ownership, Outputs, and Data
5. Redistribution Conditions
6. Contributions
7. GitHub and Repository Notices
8. Trademarks and Branding
9. Compliance With Law
10. Third-Party Components
11. No Support or Maintenance
12. No Warranty
13. Limitation of Liability
14. Indemnity by Licensee
15. Termination
16. Versioning
17. Governing Law and Venue
18. Miscellaneous
Schedule A - Repository Notice Template

1. Definitions

1.1 Licensed Materials. means the Software Materials, Model Materials, Documentation, examples,
configuration files, test files, evaluation files, release files, package metadata, repository
files, and other materials that AudarAI expressly releases under this License. Licensed Materials
do not include third-party components except to the extent AudarAI has rights to license them
under this License.

1.2 Software Materials. means source code, object code, executable code, libraries, application
programming interfaces, software development kits, command-line tools, scripts, notebooks,
examples, templates, tests, build files, package manifests, Dockerfiles, container files,
deployment files, continuous-integration files, configuration files, and other software or code
artifacts released by AudarAI under this License.

1.3 Model Materials. means model weights, parameters, checkpoints, tensors, tokenizers,
vocabulary files, model configuration files, model cards, inference configuration files, adapter
files, evaluation files, and other machine-learning model artifacts released by AudarAI under
this License.

1.4 Documentation. means README files, manuals, comments, specifications, model cards, data
cards, governance notes, examples, technical notes, release notes, and other explanatory
materials included with or referenced by the Licensed Materials.

1.5 Modified Materials. means any modification, adaptation, derivative work, improvement,
translation, port, fork, patch, compiled version, linked version, customized version, fine-tune,
quantization, pruning, merge, adapter, low-rank adaptation, delta, distillation, conversion,
optimization, or other modified version of the Licensed Materials created by or for You.

1.6 Integrated Product. means any software, service, application, platform, device, workflow,
dataset, package, repository, product, or service that incorporates, calls, embeds, links to,
hosts, deploys, or otherwise uses the Licensed Materials or Modified Materials.

1.7 Output. means text, audio, image, video, code, embeddings, classifications, predictions,
recommendations, analyses, or other content generated by use of the Licensed Materials, Modified
Materials, or an Integrated Product.

1.8 Repository. means a GitHub repository, GitLab repository, package registry, model hub,
container registry, code archive, release page, or other public or private distribution location
where Licensed Materials are made available.

1.9 Redistribution. means making Licensed Materials or Modified Materials available to any third
party, including by download, publication, public repository, private transfer, fork, mirror,
package registry, model hub, marketplace, container image, bundled software, hosted copy, or
other distribution method.

1.10 Contribution. means any code, model artifact, patch, pull request, issue content,
documentation, test, evaluation, dataset metadata, comment, suggestion, or other material
intentionally submitted to AudarAI for inclusion in, improvement of, or evaluation of the
Licensed Materials.

1.11 Affiliate. means any entity that controls, is controlled by, or is under common control
with a party, where "control" means ownership of more than fifty percent of voting power or the
power to direct management.

2. License Grant

Subject to Your compliance with this License, AudarAI grants You a worldwide, royalty-free,
non-exclusive, perpetual, irrevocable except as stated in Section 15, sublicensable as permitted
in this License, and transferable only as part of a lawful Redistribution, license to exercise
the rights below in the Licensed Materials.

2.1 Software Rights. Use, reproduce, copy, clone, fork, compile, build, link, execute, display,
perform, host, deploy, test, benchmark, modify, prepare derivative works of, and distribute
Software Materials in source-code, object-code, executable, package, container, or other form.

2.2 Model Rights. Use, reproduce, load, run, host, deploy, evaluate, benchmark, modify,
fine-tune, quantize, prune, merge, adapt, distill, optimize, and distribute Model Materials and
Modified Materials.

2.3 Commercial Rights. Use the Licensed Materials, Modified Materials, Outputs, and Integrated
Products for commercial or non-commercial purposes, including paid products, hosted services,
internal business use, consulting, enterprise deployment, embedded products, revenue-generating
applications, and resale of Integrated Products.

2.4 Distribution Rights. Redistribute Licensed Materials and Modified Materials, alone or as part
of an Integrated Product, subject to Section 5.

2.5 Development Rights. Use the Licensed Materials, Modified Materials, Outputs, and related
technical information to train, fine-tune, distill, evaluate, benchmark, improve, or develop
other models, software, products, systems, or services.

2.6 No Commercial Cap. No revenue cap, user cap, field-of-use restriction, royalty, or reporting
obligation applies under this License.

2.7 Reservation of Rights. All rights not expressly granted in this License are reserved by
AudarAI and its licensors.

3. Patent License

Subject to Your compliance with this License, AudarAI grants You a worldwide, royalty-free,
non-exclusive patent license under patent claims owned or controlled by AudarAI that are
necessarily infringed by Your authorized use, reproduction, modification, distribution, or
operation of the unmodified Licensed Materials as released by AudarAI.

This patent license does not include claims infringed only by:
(a) Your modifications;
(b) combinations of the Licensed Materials with other technology;
(c) hardware, infrastructure, deployment environments, prompts, datasets, applications,
    dependencies, or services not provided by AudarAI; or
(d) any implementation not necessarily required to use the Licensed Materials as released.

If You initiate a patent infringement claim alleging that the Licensed Materials or any use
authorized by this License infringes a patent, then any patent license granted to You under this
License terminates as of the date such claim is filed.

4. Ownership, Outputs, and Data

4.1 AudarAI Ownership. AudarAI and its licensors retain all right, title, and interest in and to
the Licensed Materials, including all copyrights, patent rights, trade secret rights, database
rights, know-how, model rights, software rights, and other intellectual property rights not
expressly granted in this License.

4.2 Your Materials. Subject to AudarAI's ownership of the underlying Licensed Materials, You
retain ownership of Your pre-existing materials and any independent intellectual property rights
You create in Your prompts, datasets, code, applications, workflows, business logic,
modifications, and Integrated Products.

4.3 Modified Materials. Modified Materials remain subject to this License to the extent they
include, are based on, or are derived from the Licensed Materials. You may not use Modified
Materials to avoid the obligations, restrictions, or upgrade requirements of this License.

4.4 Outputs. As between You and AudarAI, AudarAI does not claim ownership of Outputs generated by
Your permitted use of the Licensed Materials or Modified Materials. You are responsible for
determining whether Outputs are protectable, usable, accurate, non-infringing, and compliant with
applicable law. Similar or identical Outputs may be generated for other users, and no exclusive
rights in Outputs are granted by AudarAI.

4.5 No Training Data Rights. This License does not grant rights in any training data, evaluation
data, third-party datasets, third-party content, or data sources used to develop any model unless
such materials are expressly included in the Licensed Materials and released under this License.

5. Redistribution Conditions

You may Redistribute Licensed Materials or Modified Materials only if You comply with all of the
following conditions.

5.1 License Copy. You must provide a copy of this License with any Redistribution of Licensed
Materials or Modified Materials, including in any repository, package, container image, model
archive, or distributed source-code or object-code bundle.

5.2 Notices. You must retain copyright, attribution, license, disclaimer, patent, trademark,
safety, provenance, and notice files included with the Licensed Materials, including LICENSE,
NOTICE, README, model card, data card, and third-party notices where present.

5.3 Modification Notice. If You Redistribute Modified Materials, You must include a reasonable
notice stating that You modified the Licensed Materials. The notice must not imply that AudarAI
created, approved, certified, endorsed, or maintains Your Modified Materials unless AudarAI has
expressly agreed in writing.

5.4 No Misrepresentation. You must not represent Modified Materials, forks, packages, containers,
model artifacts, or Integrated Products as official AudarAI releases, products, services,
certifications, or endorsements unless authorized in writing.

5.5 Additional Terms. You may apply additional terms to Your Modified Materials or Integrated
Products, including commercial terms, provided those terms do not restrict any recipient's rights
to the original unmodified Licensed Materials under this License.

5.6 Recipient Rights. Recipients of the unmodified Licensed Materials receive rights under this
License directly from AudarAI. Your additional terms may govern only Your independent
contributions, Modified Materials, Integrated Products, services, and commercial relationship
with the recipient.

5.7 Object Code and Containers. If You distribute Software Materials in object-code, executable,
minified, packaged, or containerized form, You must include this License and any required notices
in a location reasonably accessible to recipients, such as a LICENSE file, NOTICE file,
documentation page, about box, or package metadata.

6. Contributions

Unless You and AudarAI have signed a separate contributor license agreement, by intentionally
submitting a Contribution to AudarAI, You represent that You have the right to submit it and You
grant AudarAI and recipients of the Licensed Materials a worldwide, perpetual, irrevocable,
non-exclusive, sublicensable, transferable, royalty-free license to use, reproduce, modify,
display, perform, distribute, make, sell, import, and otherwise exploit the Contribution as part
of AudarAI products, services, repositories, model materials, documentation, and related
offerings.

Your Contribution may be used by AudarAI under this License, under future versions of this
License, or under other AudarAI licensing programs, including commercial and enterprise programs.
You are not entitled to compensation, attribution beyond ordinary repository history or notices,
or approval rights unless AudarAI separately agrees in writing.

To the extent Your Contribution would necessarily infringe patent claims You own or control, You
grant AudarAI and recipients a worldwide, royalty-free, non-exclusive patent license to exercise
the rights granted in this Section for that Contribution.

7. GitHub and Repository Notices

A repository, package, file header, release note, model card, or NOTICE file may specify that
this License applies to all Licensed Materials in that location or only to identified components.
If a component-specific license notice conflicts with a general repository notice, the
component-specific notice controls for that component.

Forking, mirroring, packaging, or publishing a repository is permitted under this License,
provided You keep required notices, identify modifications, and do not imply official AudarAI
status.

8. Trademarks and Branding

This License does not grant any rights to use the names, marks, logos, trade dress, product
names, domain names, or branding of AudarAI or its Affiliates.

You may use the name "AudarAI" or the applicable repository, package, or model name solely to
make accurate, non-misleading factual statements such as "based on AudarAI materials," "compatible
with AudarAI software," or "evaluated against an AudarAI model," provided You do not imply
sponsorship, endorsement, certification, partnership, official status, or maintenance by AudarAI
unless AudarAI has expressly agreed in writing.

All goodwill arising from use of AudarAI marks belongs to AudarAI.

9. Compliance With Law

You are solely responsible for using the Licensed Materials, Modified Materials, Integrated
Products, and Outputs in compliance with all applicable laws and regulations, including laws
relating to privacy, data protection, intellectual property, consumer protection, export
controls, sanctions, cybersecurity, biometrics, employment, healthcare, financial services,
education, housing, insurance, criminal justice, anti-discrimination, and artificial intelligence.

You must not use, export, re-export, transfer, or make available the Licensed Materials in
violation of applicable sanctions, export-control, import-control, or trade-control laws.

You are responsible for all prompts, inputs, datasets, personal data, confidential information,
regulated data, and other information You process using the Licensed Materials or Modified
Materials.

10. Third-Party Components

The Licensed Materials may reference, include, interoperate with, or depend on third-party
software, open-source packages, models, datasets, fonts, libraries, APIs, or other components.
Third-party components are licensed by their respective owners under their own terms. This License
does not override, supersede, or grant rights inconsistent with those third-party terms.

You are responsible for reviewing package manifests, notices, dependency files, container layers,
model cards, data cards, and other documentation to identify third-party obligations that may
apply to Your use, modification, or distribution.

11. No Support or Maintenance

AudarAI has no obligation under this License to provide support, maintenance, updates, security
patches, hosting, training, documentation, indemnity, professional services, or continued
availability of any Licensed Materials unless a separate written agreement states otherwise.

12. No Warranty

THE LICENSED MATERIALS ARE PROVIDED "AS IS," "WITH ALL FAULTS," AND "AS AVAILABLE." TO THE MAXIMUM
EXTENT PERMITTED BY LAW, AUDARAI DISCLAIMS ALL WARRANTIES, WHETHER EXPRESS, IMPLIED, STATUTORY, OR
OTHERWISE, INCLUDING WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE, TITLE,
NON-INFRINGEMENT, ACCURACY, SECURITY, RELIABILITY, AVAILABILITY, PERFORMANCE, AND THAT OUTPUTS
WILL BE SAFE, LAWFUL, ACCURATE, COMPLETE, OR ERROR-FREE.

You acknowledge that software may contain bugs, vulnerabilities, dependency issues, or
compatibility problems, and that machine-learning models may generate inaccurate, biased,
offensive, unsafe, unlawful, or unexpected Outputs. You are solely responsible for testing,
validating, monitoring, securing, and supervising Your use.

13. Limitation of Liability

TO THE MAXIMUM EXTENT PERMITTED BY LAW, AUDARAI WILL NOT BE LIABLE FOR ANY INDIRECT, INCIDENTAL,
SPECIAL, CONSEQUENTIAL, EXEMPLARY, PUNITIVE, OR ENHANCED DAMAGES, OR FOR LOST PROFITS, LOST
REVENUE, LOST DATA, BUSINESS INTERRUPTION, GOODWILL LOSS, SECURITY INCIDENTS, PROCUREMENT OF
SUBSTITUTE GOODS OR SERVICES, OR CLAIMS ARISING FROM OUTPUTS, EVEN IF AUDARAI HAS BEEN ADVISED OF
THE POSSIBILITY OF SUCH DAMAGES.

TO THE MAXIMUM EXTENT PERMITTED BY LAW, AUDARAI'S TOTAL LIABILITY ARISING OUT OF OR RELATING TO
THIS LICENSE OR THE LICENSED MATERIALS WILL NOT EXCEED USD $100, UNLESS A SEPARATE WRITTEN
AGREEMENT EXPRESSLY STATES OTHERWISE.

14. Indemnity by Licensee

You will defend, indemnify, and hold harmless AudarAI, its Affiliates, and their officers,
directors, employees, contractors, licensors, and agents from and against any claims, damages,
liabilities, losses, costs, and expenses, including reasonable attorneys' fees, arising out of or
relating to:
(a) Your use, modification, distribution, deployment, or commercialization of the Licensed
    Materials, Modified Materials, Integrated Products, or Outputs;
(b) Your violation of this License;
(c) Your violation of applicable law or third-party rights;
(d) Your data, prompts, instructions, modifications, fine-tunes, applications, services,
    products, security practices, or business practices; or
(e) any representation, warranty, guarantee, or commitment You make to any third party regarding
    the Licensed Materials, Modified Materials, Integrated Products, or Outputs.

15. Termination

This License is effective until terminated. Your rights under this License terminate automatically
if You materially breach this License and fail to cure the breach within thirty days after
becoming aware of it or receiving written notice from AudarAI.

Upon termination, You must stop using and distributing the Licensed Materials and any Modified
Materials to the extent they depend on the licensed rights granted by this License. Sections
intended to survive, including ownership, disclaimers, limitations of liability, indemnity,
termination consequences, governing law, and miscellaneous provisions, survive termination.

Recipients who received the Licensed Materials or Modified Materials from You in compliance with
this License before termination may continue to use them under this License.

16. Versioning

AudarAI may publish new versions of this License. Each release of Licensed Materials will identify
the applicable license version. AudarAI will not retroactively change the license terms applicable
to Licensed Materials already released under this License, except where required by law or where
You separately agree.

17. Governing Law and Venue

This License is governed by the laws of Singapore, excluding its conflict-of-laws rules. Any
dispute arising out of or relating to this License will be brought exclusively in the courts of
Singapore, and the parties consent to personal jurisdiction and venue there.

18. Miscellaneous

This License is the entire agreement between You and AudarAI regarding the Licensed Materials
released under it. If any provision is held unenforceable, the remaining provisions remain in
effect. Failure to enforce a provision is not a waiver. You may not assign this License except in
connection with a merger, acquisition, corporate reorganization, or sale of substantially all
assets, provided the assignee agrees to this License. AudarAI may assign this License without
restriction.

Schedule A - Repository Notice Template

The following optional notice may be placed in a LICENSE, README, NOTICE, package metadata, model
card, or repository root. Tailor it for each repository before publication.

  This repository and the files in it are licensed under the AudarAI Open License, Version 1.0,
  except for third-party components or files that include a different license notice.
  Copyright (c) 2026 AUDARAI PTE. LTD. All rights reserved except as licensed under the AudarAI
  Open License, Version 1.0.

Copyright © 2026 AUDARAI PTE. LTD.
AudarAI Open License, Version 1.0
Last updated: 2026-07-01

```

## Family `ekacare/parrotlet-a-2.5-pro`

- Representative repo: https://huggingface.co/ekacare/parrotlet-a-2.5-pro (4,853 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: https://developers.google.com/health-ai-developer-foundations/terms
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

### Model card: License section (verbatim)

```text
This model combines three components:

- **Audio encoder** — derived from [`openai/whisper-large-v3`](https://huggingface.co/openai/whisper-large-v3) (Apache-2.0).
- **Projector layers** — trained from scratch by Eka Care (Apache-2.0).
- **Decoder** — a fine-tune of [`google/medgemma-4b-it`](https://huggingface.co/google/medgemma-4b-it), a model derivative under Google's
  [Health AI Developer Foundations Terms of Use](https://developers.google.com/health-ai-developer-foundations/terms).

The combined weights are therefore distributed under the **Health AI
Developer Foundations Terms of Use** — by downloading or using this model
you agree to those terms, including their use restrictions and the
requirement that further derivatives carry the same terms.
```

## Family `seesee21/anisee`

- Representative repo: https://huggingface.co/SeeSee21/AniSee (4,822 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: https://huggingface.co/circlestone-labs/Anima/blob/main/LICENSE.md
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `lsx-uniwue/moderngbert`

- Representative repo: https://huggingface.co/LSX-UniWue/ModernGBERT_134M (4,819 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

### `license.md` (verbatim)
Source: https://huggingface.co/LSX-UniWue/ModernGBERT_134M/blob/main/license.md

```text
~~~
Generated on: 2024-11-15 08:52:22.151000+00:00
License ID: 0b3ca1f8-7fa5-4733-ad10-b7f0399c0961
License Template Version: cfdfad24589013bace51f03eb06cb0f461bc12e5
~~~

### **ModernGBERT RESEARCH-ONLY RAIL-M**

Licensed Artifact(s):

- Model

The model has been trained on data from CommonCrawl, so their terms may apply: <https://commoncrawl.org/terms-of-use>

**Section I: PREAMBLE**

This Research-Only RAIL License is generally applicable to the Artifact(s) identified above.

For valuable consideration, You and Licensor agree as follows:

**1. Definitions**

(a) “**Application**” refers to a sequence of instructions or statements written in machine code language, including object code (that is the product of a compiler), binary code (data using a two-symbol system) or an intermediate language (such as register transfer language).

(b) “**Artifact**” refers to a software application (in either binary or source code format), Model, and/or Source Code, in accordance with what is specified above as the “Licensed Artifact”.

(c) ”**Contribution**" means any work, including any modifications or additions to an Artifact, that is intentionally submitted to Licensor for inclusion or incorporation in the Artifact directly or indirectly by the rights owner. For the purposes of this definition, “**submitted**” means any form of electronic, verbal, or written communication sent to the Licensor or its representatives, including but not limited to communication on electronic mailing lists, source code control systems, and issue tracking systems that are managed by, or on behalf of, the Licensor for the purpose of discussing, sharing and improving the Artifact, but excluding communication that is conspicuously marked or otherwise designated in writing by the contributor as "**Not a Contribution.**"

(d) "**Contributor**" means Licensor or any other individual or legal entity that creates or owns a Contribution that is added to or incorporated into an Artifact or its Derivative.

(e) **“Data”** means a collection of information and/or content extracted from the dataset used with a given Model, including to train, pretrain, or otherwise evaluate the Model. The Data is not licensed under this License.

(f) **“Derivative**” means a work derived from or based upon an Artifact, and includes all modified versions of such Artifact.

(g) **“Distribution”** means any transmission, reproduction, publication or other sharing of an Artifact or Derivative to a third party, including providing a hosted service incorporating the Artifact, which is made available by electronic or other remote means - e.g. API-based or web access.

(h) “**Harm**” includes but is not limited to physical, mental, psychological, financial and reputational damage, pain, or loss.

(i) "**License**" means the terms and conditions for use, reproduction, and Distribution as defined in this document.

(j) “**Licensor**” means the rights owner (by virtue of creation or documented transfer of ownership) or entity authorized by the rights owner (e.g., exclusive licensee) that is granting the rights in this License.

(k) “**Model**” means any machine-learning based assembly or assemblies (including checkpoints), consisting of learnt weights, parameters (including optimizer states), corresponding to the model architecture as embodied in the Source Code.

(l) **“Output”** means the results of operating a Model as embodied in informational content resulting therefrom.

(m) “**Permitted Purpose**” means for academic or research purposes only.

(n) “**Source Code**” means any collection of text written using human-readable programming language, including the code and scripts used to define, run, load, benchmark or evaluate a Model or any component thereof, and/or used to prepare data for training or evaluation, if any. Source Code includes any accompanying documentation, tutorials, examples, etc, if any. For clarity, the term “Source Code” as used in this License includes any and all Derivatives of such Source Code.

(o) “**Third Parties**” means individuals or legal entities that are not under common control with Licensor or You.

(p) **“Use”** includes accessing, using, copying, modifying, and/or distributing an Artifact; in connection with a Model as Artifact, Use also includes creating content, fine-tuning, updating, running, training, evaluating and/or re-parametrizing such Model.

(q) "**You**" (or "**Your**") means an individual or legal entity receiving and exercising permissions granted by this License and/or making use of the Artifact for permitted purposes and in any permitted field of use, including usage of the Artifact in an end-use application - e.g. chatbot, translator, image generator, etc.

**Section II: INTELLECTUAL PROPERTY RIGHTS**

Both copyright and patent grants may apply to the Artifact. The Artifact is subject to additional terms as described in Section III below, which govern the use of the Artifact in the event that Section II is held unenforceable or inapplicable.

**2. Grant of Copyright License**. Conditioned upon compliance with Section III below and subject to the terms and conditions of this License, each Contributor hereby grants to You, only in connection with the Permitted Purpose, a worldwide, non-exclusive, royalty-free copyright license to reproduce, use, publicly display, publicly perform, sublicense, and distribute the Artifact and Derivatives thereof.

**3. Grant of Patent License**. Conditioned upon compliance with Section III below and subject to the terms and conditions of this License, and only where and as applicable, each Contributor hereby grants to You, only in connection with the Permitted Purpose, a worldwide, non-exclusive, royalty-free, irrevocable (except as stated in this paragraph) patent license to make, have made, use, sell, offer to sell, import, and otherwise transfer the Artifact where such license applies only to those patent claims licensable by such Contributor that are necessarily infringed by their Contribution(s) alone or by combination of their Contribution(s) with the Artifact to which such Contribution(s) was submitted. If You institute patent litigation against any entity (including a cross-claim or counterclaim in a lawsuit) alleging that the Artifact and/or a Contribution incorporated within the Artifact constitutes direct or contributory patent infringement, then any patent licenses granted to You under this License in connection with the Artifact shall terminate as of the date such litigation is asserted or filed.

Licensor and Contributor each have the right to grant the licenses above.

**Section III: CONDITIONS OF USAGE, DISTRIBUTION AND REDISTRIBUTION**

**4. Use-based restrictions.** The restrictions set forth in Attachment A are mandatory Use-based restrictions. Therefore You may not Use the Artifact in violation of such restrictions. You may Use the Artifact only subject to this License. You shall require all of Your users who use the Artifact or its Derivative to comply with the terms of this paragraph and only for the Permitted Purpose.

**5. The Output You Generate with a Model (as Artfact).** Except as set forth herein, Licensor claims no rights in the Output You generate. You are accountable for the Output You generate and its subsequent uses. No use of the Output may contravene any provision as stated in this License.

**6. Distribution and Redistribution**. You may host for Third Party remote access purposes (e.g. software-as-a-service), reproduce and distribute copies of the Artifact or its Derivatives in any medium, with or without modifications, provided that You meet the following conditions:

1. Use-based restrictions in paragraph 4 MUST be included as a condition precedent to effect any type of legal agreement (e.g. a license) governing the use and/or distribution of the Artifact or its Derivatives, and You shall give such notice to any subsequent Third Party recipients;
2. You shall give any Third Party recipients of the Artifact or its Derivatives a copy of this License;
3. You shall cause any modified files to carry prominent notices stating that You changed the files;
4. You shall retain all copyright, patent, trademark, and attribution notices excluding those notices that do not pertain to any part of the Artifact or its Derivatives.
5. You and any Third Party recipients of the Artifact or its Derivative shall adhere to the Permitted Purpose.

You may add Your own copyright statement to Your modifications and may provide additional or different license terms and conditions with respect to paragraph **6.1.,** to govern the use, reproduction, or Distribution of Your modifications, or for any Derivative, **provided that** Your use, reproduction, and Distribution of the Artifact or its Derivative otherwise complies with the conditions stated in this License. In other words, the Use-based restrictions in Attachment A form the minimum set of terms for You to license to Third Parties any Artifact or its Derivative, but You may add more restrictive terms if You deem it necessary.

**Section IV: OTHER PROVISIONS**

**7. Updates and Runtime Restrictions.** To the maximum extent permitted by law, Licensor reserves the right to restrict (remotely or otherwise) usage of the Artifact in violation of this License or update the Artifact through electronic means.

**8. Trademarks and related.** Nothing in this License permits You to make use of Licensors’ trademarks, trade names, logos or to otherwise suggest endorsement or misrepresent the relationship between the parties; and any rights not expressly granted herein are reserved by the Licensors.

**9. Disclaimer of Warranty**. Unless required by applicable law or agreed to in writing, Licensor provides the Artifact (and each Contributor provides its Contributions) on an "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied, including, without limitation, any warranties or conditions of TITLE, NON-INFRINGEMENT, MERCHANTABILITY, or FITNESS FOR A PARTICULAR PURPOSE. You are solely responsible for determining the appropriateness of using the Artifact, and assume any risks associated with Your exercise of permissions under this License.

**10. Limitation of Liability**. In no event and under no legal theory, whether in tort (including negligence), contract, or otherwise, unless required by applicable law (such as deliberate and grossly negligent acts) or agreed to in writing, shall any Contributor be liable to You for damages, including any direct, indirect, special, incidental, or consequential damages of any character arising as a result of this License or out of the use or inability to use the Artifact (including but not limited to damages for loss of goodwill, work stoppage, computer failure or malfunction, or any and all other commercial damages or losses), even if such Contributor has been advised of the possibility of such damages.

**11.** If any provision of this License is held to be invalid, illegal or unenforceable, the remaining provisions shall be unaffected thereby and remain valid as if such provision had not been set forth herein.

**12.** **Term and Termination.** The term of this License will commence upon the earlier of (a) Your acceptance of this License or (b) accessing the Artifact; and will continue in full force and effect until terminated in accordance with the terms and conditions herein. Licensor may terminate this License if You are in breach of any term or condition of this Agreement. Upon termination of this Agreement, You shall delete and cease use of the Artifact. Section 10 shall survive the termination of this License.

END OF TERMS AND CONDITIONS

**Attachment A**

### **USE RESTRICTIONS**

You agree not to use the Artifact or its Derivatives in any of the following ways:

1. Discrimination

   (a) To discriminate or exploit individuals or groups based on legally protected characteristics and/or vulnerabilities.

   (b) For purposes of administration of justice, law enforcement, immigration, or asylum processes, such as predicting that a natural person will commit a crime or the likelihood thereof.

   (c) To engage in, promote, incite, or facilitate discrimination or other unlawful or harmful conduct in the provision of employment, employment benefits, credit, housing, or other essential goods and services.

2. Military

   (a) For weaponry or warfare.

3. Legal

   (a) To engage or enable fully automated decision-making that adversely impacts a natural person\'s legal rights without expressly and intelligibly disclosing the impact to such natural person and providing an appeal process.

   (b) To engage or enable fully automated decision-making that creates, modifies or terminates a binding, enforceable obligation between entities; whether these include natural persons or not.

4. Disinformation

   (a) To create, present or disseminate verifiably false or misleading information for economic gain or to intentionally deceive the public, including creating false impersonations of natural persons.

   (b) To synthesize or modify a natural person\'s appearance, voice, or other individual characteristics, unless prior informed consent of said natural person is obtained.

   (c) To autonomously interact with a natural person, in text or audio format, unless disclosure and consent is given prior to interaction that the system engaging in the interaction is not a natural person.

   (d) To defame or harm a natural person\'s reputation, such as by generating, creating, promoting, or spreading defamatory content (statements, images, or other content).

5. Privacy

   (a) To utilize personal information to infer additional personal information about a natural person, including but not limited to legally protected characteristics, vulnerabilities or categories; unless informed consent from the data subject to collect said inferred personal information for a stated purpose and defined duration is received.

6. Health

   (a) To provide medical advice or make clinical decisions without necessary (external) accreditation of the system; unless the use is (i) in an internal research context with independent and accountable oversight and/or (ii) with medical professional oversight that is accompanied by any related compulsory certification and/or safety/quality standard for the implementation of the technology.

7. General

   (a) To defame, disparage or otherwise harass others.

   (b) To Intentionally deceive or mislead others, including failing to appropriately disclose to end users any known dangers of your system.

```

### Model card: License section (verbatim)

```text
We release the ModernGBERT models under a research-only RAIL-M license. See [license.md](./license.md) for details.
[Data Take Down](https://www.informatik.uni-wuerzburg.de/datascience/projects/nlp/llammlein/)
```

## Family `cornlogic/10eros-int8`

- Representative repo: https://huggingface.co/CornLogic/10EROS-INT8 (4,792 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `bigscience/bloom-1b1`

- Representative repo: https://huggingface.co/bigscience/bloom-1b1 (4,791 downloads)
- Other repos: none
- HF license tags in family: bigscience-bloom-rail-1.0
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

### `LICENSE` (verbatim)
Source: https://huggingface.co/bigscience/bloom-1b1/blob/main/LICENSE

```text
BigScience RAIL License v1.0
dated May 19, 2022




This is a license (the “License”) between you (“You”) and the participants of BigScience (“Licensor”). Whereas the Apache 2.0 license was applicable to resources used to develop the Model, the licensing conditions have been modified for the access and distribution of the Model. This has been done to further BigScience’s aims of promoting not just open-access to its artifacts, but also a responsible use of these artifacts. Therefore, this Responsible AI License (RAIL)[1] aims at having an open and permissive character while striving for responsible use of the Model.


                                                                    Section  I:  PREAMBLE


BigScience is a collaborative open innovation project aimed at the responsible development and use of large multilingual datasets and Large Language Models (“LLM”), as well as, the documentation of best practices and tools stemming from this collaborative effort. Further, BigScience participants wish to promote collaboration and sharing of research artifacts - including the Model - for the benefit of society, pursuant to this License.


The development and use of LLMs, and broadly artificial intelligence (“AI”), does not come without concerns. The world has witnessed how just a few companies/institutions are able to develop LLMs, and moreover, how Natural Language Processing techniques might, in some instances, become a risk for the public in general. Concerns might come in many forms, from racial discrimination to the treatment of sensitive information. 


BigScience believes in the intersection between open and responsible AI development, thus, this License aims to strike a balance between both in order to enable responsible open-science for large language models and future NLP techniques. 
This License governs the use of the BigScience BLOOM models (and their derivatives) and is informed by both the BigScience Ethical Charter and the model cards associated with the BigScience BLOOM models. BigScience has set forth its Ethical Charter representing the values of  its community. Although the BigScience community does not aim to impose its values on potential users of this Model, it is determined to take tangible steps towards protecting the community from inappropriate uses of the work being developed by BigScience.
Furthermore, the model cards for the BigScience BLOOM models will inform the user about the limitations of the Model, and thus serves as the basis of some of the use-based restrictions in this License (See Part II).




NOW THEREFORE, You and Licensor agree as follows:


1. Definitions 


1. "License" shall mean the terms and conditions for use, reproduction, and Distribution as defined in this document.
2. “Data” means a collection of texts extracted from the BigScience Corpus used with the Model, including to train, pretrain, or otherwise evaluate the Model. The Data is not licensed under this License. The BigScience Corpus is a collection of existing sources of language data documented on the BigScience website.
3. “Output” means the results of operating a Model as embodied in informational content resulting therefrom.
4. “Model” means any accompanying machine-learning based assemblies (including checkpoints), consisting of learnt weights, parameters (including optimizer states), corresponding to the BigScience BLOOM model architecture as embodied in the Complementary Material, that have been trained or tuned, in whole or in part, on the Data using the Complementary Material. 
5. “Derivatives of the Model” means all modifications to the Model, works based on the Model, or any other model which is created or initialized by transfer of patterns of the weights, parameters, activations or output of the Model, to the other model, in order to cause the other model to perform similarly to the Model, including - but not limited to - distillation methods entailing the use of intermediate data representations or methods based on the generation of synthetic data by the Model for training the other model.
6. “Complementary Material” shall mean the accompanying source code and scripts used to define, run, load, benchmark or evaluate the Model, and used to prepare data for training or evaluation. This includes any accompanying documentation, tutorials, examples etc.
7. “Distribution” means any transmission, reproduction, publication or other sharing of the Model or Derivatives of the Model to a third party, including providing the Model as a hosted service made available by electronic or other remote means - e.g. API-based or web access. 
8. “Licensor” means the copyright owner or entity authorized by the copyright owner that is granting the License, including the persons or entities that may have rights in the Model and/or distributing the Model.
9. "You" (or "Your") shall mean an individual or Legal Entity exercising permissions granted by this License and/or making use of the Model for whichever purpose and in any field of use, including usage of the Model in an end-use application - e.g. chatbot, translator.
10. “Third Parties” means individuals or legal entities that are not under common control with Licensor or You.
11. "Contribution" shall mean any work of authorship, including the original version of the Model and any modifications or additions to that Model or Derivatives of the Model thereof, that is intentionally submitted to Licensor for inclusion in the Model by the copyright owner or by an individual or Legal Entity authorized to submit on behalf of the copyright owner. For the purposes of this definition, “submitted” means any form of electronic, verbal, or written communication sent to the Licensor or its representatives, including but not limited to communication on electronic mailing lists, source code control systems, and issue tracking systems that are managed by, or on behalf of, the Licensor for the purpose of discussing and improving the Model, but excluding communication that is conspicuously marked or otherwise designated in writing by the copyright owner as "Not a Contribution." 
12. "Contributor" shall mean Licensor and any individual or Legal Entity on behalf of whom a Contribution has been received by Licensor and subsequently incorporated within the Model.


                                              Section II:   INTELLECTUAL PROPERTY RIGHTS
Both copyright and patent grants apply to the Model, Derivatives of the Model and Complementary Material. The Model and Derivatives of the Model are subject to additional terms as described in Section III.
2. Grant of Copyright License. Subject to the terms and conditions of this License, each Contributor hereby grants to You a perpetual, worldwide, non-exclusive, no-charge, royalty-free, irrevocable copyright license to reproduce, prepare, publicly display, publicly perform, sublicense, and distribute the Complementary Material, the Model, and Derivatives of the Model.
3. Grant of Patent License. Subject to the terms and conditions of this License, each Contributor hereby grants to You a perpetual, worldwide, non-exclusive, no-charge, royalty-free, irrevocable (except as stated in this paragraph) patent license to make, have made, use, offer to sell, sell, import, and otherwise transfer the Model and the Complementary Material, where such license applies only to those patent claims licensable by such Contributor that are necessarily infringed by their Contribution(s) alone or by combination of their Contribution(s) with the Model to which such Contribution(s) was submitted. If You institute patent litigation against any entity (including a cross-claim or counterclaim in a lawsuit) alleging that the Model and/or Complementary Material or a Contribution incorporated within the Model and/or Complementary Material constitutes direct or contributory patent infringement, then any patent licenses granted to You under this License for the Model and/or Work shall terminate as of the date such litigation is filed.


Section III: CONDITIONS OF USAGE, DISTRIBUTION AND REDISTRIBUTION


4. Distribution and Redistribution. You may host for Third Party remote access purposes (e.g. software-as-a-service), reproduce and distribute copies of the Model or Derivatives of the Model thereof in any medium, with or without modifications, provided that You meet the following conditions:
1. Use-based restrictions as referenced in paragraph 5 MUST be included as an enforceable provision by You in any type of legal agreement (e.g. a license) governing the use and/or distribution of the Model or Derivatives of the Model, and You shall give notice to subsequent users You Distribute to, that the Model or Derivatives of the Model are subject to paragraph 5. This provision does not apply to the use of Complementary Material.
2. You must give any Third Party recipients of the Model or Derivatives of the Model a copy of this License; 
3. You must cause any modified files to carry prominent notices stating that You changed the files; 
4. You must retain all copyright, patent, trademark, and attribution notices excluding those notices that do not pertain to any part of the Model, Derivatives of the Model.
You may add Your own copyright statement to Your modifications and may provide additional or different license terms and conditions - respecting paragraph 4.a. - for use, reproduction, or Distribution of Your modifications, or for any such Derivatives of the Model as a whole, provided Your use, reproduction, and Distribution of the Model otherwise complies with the conditions stated in this License.
5. Use-based restrictions. The restrictions set forth in Attachment A are considered Use-based restrictions. Therefore You cannot use the Model and the Derivatives of the Model for the specified restricted uses. You may use the Model subject to this License, including only for lawful purposes and in accordance with the License. Use may include creating any content with, finetuning, updating, running, training, evaluating and/or reparametrizing the Model. You shall require all of Your users who use the Model or a Derivative of the Model to comply with the terms of this paragraph (paragraph 5). 
6.  The Output You Generate. Except as set forth herein, Licensor claims no rights in the Output You generate using the Model. You are accountable for the Output you generate and its subsequent uses. No use of the output can contravene any provision as stated in the License. 


Section IV: OTHER PROVISIONS
7. Updates and Runtime Restrictions. To the maximum extent permitted by law, Licensor reserves the right to restrict (remotely or otherwise) usage of the Model in violation of this License, update the Model through electronic means, or modify the Output of the Model based on updates. You shall undertake reasonable efforts to use the latest version of the Model.
8. Trademarks and related. Nothing in this License permits You to make use of Licensors’ trademarks, trade names, logos or to otherwise suggest endorsement or misrepresent the relationship between the parties; and any rights not expressly granted herein are reserved by the Licensors.
9. Disclaimer of Warranty. Unless required by applicable law or agreed to in writing, Licensor provides the Model and the Complementary Material (and each Contributor provides its Contributions) on an "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied, including, without limitation, any warranties or conditions of TITLE, NON-INFRINGEMENT, MERCHANTABILITY, or FITNESS FOR A PARTICULAR PURPOSE. You are solely responsible for determining the appropriateness of using or redistributing the Model, Derivatives of the Model, and the Complementary Material and assume any risks associated with Your exercise of permissions under this License.
10. Limitation of Liability. In no event and under no legal theory, whether in tort (including negligence), contract, or otherwise, unless required by applicable law (such as deliberate and grossly negligent acts) or agreed to in writing, shall any Contributor be liable to You for damages, including any direct, indirect, special, incidental, or consequential damages of any character arising as a result of this License or out of the use or inability to use the Model and the Complementary Material (including but not limited to damages for loss of goodwill, work stoppage, computer failure or malfunction, or any and all other commercial damages or losses), even if such Contributor has been advised of the possibility of such damages.
11. Accepting Warranty or Additional Liability. While redistributing the Model, Derivatives of the Model and the Complementary Material thereof, You may choose to offer, and charge a fee for, acceptance of support, warranty, indemnity, or other liability obligations and/or rights consistent with this License. However, in accepting such obligations, You may act only on Your own behalf and on Your sole responsibility, not on behalf of any other Contributor, and only if You agree to indemnify, defend, and hold each Contributor harmless for any liability incurred by, or claims asserted against, such Contributor by reason of your accepting any such warranty or additional liability.
12. If any provision of this License is held to be invalid, illegal or unenforceable, the remaining provisions shall be unaffected thereby and remain valid as if such provision had not been set forth herein.
END OF TERMS AND CONDITIONS




















































Attachment A
Use Restrictions
You agree not to use the Model or Derivatives of the Model:
1. In any way that violates any applicable national, federal, state, local or international law or regulation;
2. For the purpose of exploiting, harming or attempting to exploit or harm minors in any way;
3. To generate or disseminate verifiably false information with the purpose of harming others;
4. To generate or disseminate personal identifiable information that can be used to harm an individual;
5. To generate or disseminate information or content, in any context (e.g. posts, articles, tweets, chatbots or other kinds of automated bots) without expressly and intelligibly disclaiming that the text is machine generated; 
6. To defame, disparage or otherwise harass others;
7. To impersonate or attempt to impersonate others;
8. For fully automated decision making that adversely impacts an individual’s legal rights or otherwise creates or modifies a binding, enforceable obligation;
9. For any use intended to or which has the effect of discriminating against or harming individuals or groups based on online or offline social behavior or known or predicted personal or personality characteristics
10. To exploit any of the vulnerabilities of a specific group of persons based on their age, social, physical or mental characteristics, in order to materially distort the behavior of a person pertaining to that group in a manner that causes or is likely to cause that person or another person physical or psychological harm;
11. For any use intended to or which has the effect of discriminating against individuals or groups based on legally protected characteristics or categories;
12. To provide medical advice and medical results interpretation; 
13. To generate or disseminate information for the purpose to be used for administration of justice, law enforcement, immigraton or asylum processes, such as predicting an individual will commit fraud/crime commitment (e.g. by text profiling, drawing causal relationships between assertions made in documents, indiscriminate and arbitrarily-targeted use).


________________
[1] https://arxiv.org/pdf/2011.03116.pdf
```

## Family `nvidia/nemotron-labs-unified-asr`

- Representative repo: https://huggingface.co/nvidia/nemotron-labs-unified-asr-0.6b (4,744 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: https://github.com/OpenMDW/OpenMDW/blob/main/1.1/LICENSE.OpenMDW-1.1
- Gated: no

### `LICENSE.md` (verbatim)
Source: https://huggingface.co/nvidia/nemotron-labs-unified-asr-0.6b/blob/main/LICENSE.md

```text
[PRIMARY MODEL LICENSE]

Use of this model is governed by the OpenMDWv1.1 License.
A copy of the OpenMDWv1.1 License is included below for convenience.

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

### Model card: License section (verbatim)

```text
GOVERNING TERMS: Use of this model is governed by the [OpenMDW License Agreement, Version 1.1](https://github.com/OpenMDW/OpenMDW/blob/main/1.1/LICENSE.OpenMDW-1.1).

This model is ready for commercial/non-commercial use.
```

