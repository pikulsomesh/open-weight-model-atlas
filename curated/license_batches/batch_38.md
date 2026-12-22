# License batch 38 (2026-12-22)

> For each model family below, classify into tiers A-E per 03_license_tiers.md (strict policy: debatable cases take the more conservative tier with a treatment_note). For each, output YAML: family, license_name, tier, conditions (list: mau_cap, attribution, naming_restriction, aup, maas_restriction, region_exclusion, output_use_restriction, copyleft_scope, non_commercial), the verbatim clause (<= 2 sentences) driving each condition, effective use-case verdicts (internal_tool, saas, on_device, finetune_redistribute, api_resale: allowed / conditional / prohibited / unclear), treatment_note, and confidence. Mark anything ambiguous E.

## Family `facebook/sapiens2-matting`

- Representative repo: https://huggingface.co/facebook/sapiens2-matting-1b (7,366 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: https://github.com/facebookresearch/sapiens2/blob/main/LICENSE.md
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

### Model card: License section (verbatim)

```text
Released under the [Sapiens2 License](https://github.com/facebookresearch/sapiens2/blob/main/LICENSE.md).
```

## Family `annawegmann/style-embedding`

- Representative repo: https://huggingface.co/AnnaWegmann/Style-Embedding (7,351 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `ebanlee/kobart-summary-v3`

- Representative repo: https://huggingface.co/EbanLee/kobart-summary-v3 (7,317 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `audarai/audar-tts-v1-flash`

- Representative repo: https://huggingface.co/audarai/Audar-TTS-V1-Flash (7,274 downloads)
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

## Family `tencent/hunyuanimage-3.0`

- Representative repo: https://huggingface.co/tencent/HunyuanImage-3.0 (3,920 downloads)
- Other repos: tencent/HunyuanImage-3.0-Instruct, tencent/HunyuanImage-3.0-Instruct-Distil
- HF license tags in family: other
- Current atlas tier (pre-audit): B, E
- Card license_link: https://huggingface.co/tencent/HunyuanOCR/blob/main/LICENSE
- Gated: no

### `LICENSE` (verbatim)
Source: https://huggingface.co/tencent/HunyuanImage-3.0/blob/main/LICENSE

```text
TENCENT HUNYUAN COMMUNITY LICENSE AGREEMENT
Tencent Hunyuan Image 3.0 Release Date: September 28, 2025
THIS LICENSE AGREEMENT DOES NOT APPLY IN THE EUROPEAN UNION, UNITED KINGDOM AND SOUTH KOREA AND IS EXPRESSLY LIMITED TO THE TERRITORY, AS DEFINED BELOW.
By clicking to agree or by using, reproducing, modifying, distributing, performing or displaying any portion or element of the Tencent Hunyuan Works, including via any Hosted Service, You will be deemed to have recognized and accepted the content of this Agreement, which is effective immediately.
1.	DEFINITIONS.
a.	“Acceptable Use Policy” shall mean the policy made available by Tencent as set forth in the Exhibit A.
b.	“Agreement” shall mean the terms and conditions for use, reproduction, distribution, modification, performance and displaying of Tencent Hunyuan Works or any portion or element thereof set forth herein.
c.	“Documentation” shall mean the specifications, manuals and documentation for Tencent Hunyuan made publicly available by Tencent.
d.	“Hosted Service” shall mean a hosted service offered via an application programming interface (API), web access, or any other electronic or remote means.
e.	“Licensee,” “You” or “Your” shall mean a natural person or legal entity exercising the rights granted by this Agreement and/or using the Tencent Hunyuan Works for any purpose and in any field of use.
f.	“Materials” shall mean, collectively, Tencent’s proprietary Tencent Hunyuan and Documentation (and any portion thereof) as made available by Tencent under this Agreement.
g.	“Model Derivatives” shall mean all: (i) modifications to Tencent Hunyuan or any Model Derivative of Tencent Hunyuan; (ii) works based on Tencent Hunyuan or any Model Derivative of Tencent Hunyuan; or (iii) any other machine learning model which is created by transfer of patterns of the weights, parameters, operations, or Output of Tencent Hunyuan or any Model Derivative of Tencent Hunyuan, to that model in order to cause that model to perform similarly to Tencent Hunyuan or a Model Derivative of Tencent Hunyuan, including distillation methods, methods that use intermediate data representations, or methods based on the generation of synthetic data Outputs by Tencent Hunyuan or a Model Derivative of Tencent Hunyuan for training that model. For clarity, Outputs by themselves are not deemed Model Derivatives.
h.	“Output” shall mean the information and/or content output of Tencent Hunyuan or a Model Derivative that results from operating or otherwise using Tencent Hunyuan or a Model Derivative, including via a Hosted Service.
i.	“Tencent,” “We” or “Us” shall mean the applicable entity or entities in the Tencent corporate family that own(s) intellectual property or other rights embodied in or utilized by the Materials.
j.	“Tencent Hunyuan” shall mean the large language models, text/image/video/audio/3D generation models, and multimodal large language models and their software and algorithms, including trained model weights, parameters (including optimizer states), machine-learning model code, inference-enabling code, training-enabling code, fine-tuning enabling code and other elements of the foregoing made publicly available by Us, including, without limitation to, Tencent Hunyuan Image 2.1 released at [
https://github.com/Tencent-Hunyuan/HunyuanImage-3.0;https://huggingface.co/tencent/HunyuanImage-3.0;https://huggingface.co/tencent/HunyuanImage-3.0-Instruct;https://modelscope.cn/models/Tencent-Hunyuan HunyuanImage-3.0/;https://ai.gitcode.com/tencent_hunyuan/HunyuanImage-3.0].
k.	“Tencent Hunyuan Works” shall mean: (i) the Materials; (ii) Model Derivatives; and (iii) all derivative works thereof.
l.	“Territory” shall mean the worldwide territory, excluding the territory of the European Union, United Kingdom and South Korea. 
m.	“Third Party” or “Third Parties” shall mean individuals or legal entities that are not under common control with Us or You.
n.	“including” shall mean including but not limited to.
2.	GRANT OF RIGHTS.
We grant You, for the Territory only, a non-exclusive, non-transferable and royalty-free limited license under Tencent’s intellectual property or other rights owned by Us embodied in or utilized by the Materials to use, reproduce, distribute, create derivative works of (including Model Derivatives), and make modifications to the Materials, only in accordance with the terms of this Agreement and the Acceptable Use Policy, and You must not violate (or encourage or permit anyone else to violate) any term of this Agreement or the Acceptable Use Policy.
3.	DISTRIBUTION.
You may, subject to Your compliance with this Agreement, distribute or make available to Third Parties the Tencent Hunyuan Works, exclusively in the Territory, provided that You meet all of the following conditions:
a.	You must provide all such Third Party recipients of the Tencent Hunyuan Works or products or services using them a copy of this Agreement;
b.	You must cause any modified files to carry prominent notices stating that You changed the files;
c.	You are encouraged to: (i) publish at least one technology introduction blogpost or one public statement expressing Your experience of using the Tencent Hunyuan Works; and (ii) mark the products or services developed by using the Tencent Hunyuan Works to indicate that the product/service is “Powered by Tencent Hunyuan”; and
d.	All distributions to Third Parties (other than through a Hosted Service) must be accompanied by a “Notice” text file that contains the following notice: “Tencent Hunyuan is licensed under the Tencent Hunyuan Community License Agreement, Copyright © 2025 Tencent. All Rights Reserved. The trademark rights of “Tencent Hunyuan” are owned by Tencent or its affiliate.”
You may add Your own copyright statement to Your modifications and, except as set forth in this Section and in Section 5, may provide additional or different license terms and conditions for use, reproduction, or distribution of Your modifications, or for any such Model Derivatives as a whole, provided Your use, reproduction, modification, distribution, performance and display of the work otherwise complies with the terms and conditions of this Agreement (including as regards the Territory). If You receive Tencent Hunyuan Works from a Licensee as part of an integrated end user product, then this Section 3 of this Agreement will not apply to You.
e.  In the event that You use, integrate, implement, or otherwise deploy the Tencent Hunyuan Works, in whole or in part, to provide, enable, or support any service, product, or functionality to third parties, You shall clearly, accurately, and prominently disclose to all end users the full legal name and entity of the actual provider of such service, product, or functionality. You shall expressly and conspicuously state that Tencent is not affiliated with, associated with, sponsoring, or endorsing any such service, product, or functionality. You shall not use or display any name, logo, trademark, trade name, or other indicia of Tencent in any manner that could be construed as, or be likely to create, confusion, deception, or a false impression regarding any relationship, affiliation, sponsorship, or endorsement by Tencent. 

4.	ADDITIONAL COMMERCIAL TERMS.
If, on the Tencent Hunyuan version release date, the monthly active users of all products or services made available by or for Licensee is greater than 100 million monthly active users in the preceding calendar month, You must request a license from Tencent, which Tencent may grant to You in its sole discretion, and You are not authorized to exercise any of the rights under this Agreement unless or until Tencent otherwise expressly grants You such rights.
5.	RULES OF USE.
a.	Your use of the Tencent Hunyuan Works must comply with applicable laws and regulations (including trade compliance laws and regulations) and adhere to the Acceptable Use Policy for the Tencent Hunyuan Works, which is hereby incorporated by reference into this Agreement. You must include the use restrictions referenced in these Sections 5(a) and 5(b) as an enforceable provision in any agreement (e.g., license agreement, terms of use, etc.) governing the use and/or distribution of Tencent Hunyuan Works and You must provide notice to subsequent users to whom You distribute that Tencent Hunyuan Works are subject to the use restrictions in these Sections 5(a) and 5(b).
b.	You must not use the Tencent Hunyuan Works or any Output or results of the Tencent Hunyuan Works to improve any other AI model (other than Tencent Hunyuan or Model Derivatives thereof).
c.	You must not use, reproduce, modify, distribute, or display the Tencent Hunyuan Works, Output or results of the Tencent Hunyuan Works outside the Territory. Any such use outside the Territory is unlicensed and unauthorized under this Agreement.
6.	INTELLECTUAL PROPERTY.
a.	Subject to Tencent’s ownership of Tencent Hunyuan Works made by or for Tencent and intellectual property rights therein, conditioned upon Your compliance with the terms and conditions of this Agreement, as between You and Tencent, You will be the owner of any derivative works and modifications of the Materials and any Model Derivatives that are made by or for You.
b.	No trademark licenses are granted under this Agreement, and in connection with the Tencent Hunyuan Works, Licensee may not use any name or mark owned by or associated with Tencent or any of its affiliates, except as required for reasonable and customary use in describing and distributing the Tencent Hunyuan Works. Tencent hereby grants You a license to use “Tencent Hunyuan” (the “Mark”) in the Territory solely as required to comply with the provisions of Section 3(c), provided that You comply with any applicable laws related to trademark protection. All goodwill arising out of Your use of the Mark will inure to the benefit of Tencent.
c.	If You commence a lawsuit or other proceedings (including a cross-claim or counterclaim in a lawsuit) against Us or any person or entity alleging that the Materials or any Output, or any portion of any of the foregoing, infringe any intellectual property or other right owned or licensable by You, then all licenses granted to You under this Agreement shall terminate as of the date such lawsuit or other proceeding is filed. You will defend, indemnify and hold harmless Us from and against any claim by any Third Party arising out of or related to Your or the Third Party’s use or distribution of the Tencent Hunyuan Works.
d.	Tencent claims no rights in Outputs You generate. You and Your users are solely responsible for Outputs and their subsequent uses.
7.	DISCLAIMERS OF WARRANTY AND LIMITATIONS OF LIABILITY.
a.	We are not obligated to support, update, provide training for, or develop any further version of the Tencent Hunyuan Works or to grant any license thereto.
b.	UNLESS AND ONLY TO THE EXTENT REQUIRED BY APPLICABLE LAW, THE TENCENT HUNYUAN WORKS AND ANY OUTPUT AND RESULTS THEREFROM ARE PROVIDED “AS IS” WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES OF ANY KIND INCLUDING ANY WARRANTIES OF TITLE, MERCHANTABILITY, NONINFRINGEMENT, COURSE OF DEALING, USAGE OF TRADE, OR FITNESS FOR A PARTICULAR PURPOSE. YOU ARE SOLELY RESPONSIBLE FOR DETERMINING THE APPROPRIATENESS OF USING, REPRODUCING, MODIFYING, PERFORMING, DISPLAYING OR DISTRIBUTING ANY OF THE TENCENT HUNYUAN WORKS OR OUTPUTS AND ASSUME ANY AND ALL RISKS ASSOCIATED WITH YOUR OR A THIRD PARTY’S USE OR DISTRIBUTION OF ANY OF THE TENCENT HUNYUAN WORKS OR OUTPUTS AND YOUR EXERCISE OF RIGHTS AND PERMISSIONS UNDER THIS AGREEMENT.
c.	TO THE FULLEST EXTENT PERMITTED BY APPLICABLE LAW, IN NO EVENT SHALL TENCENT OR ITS AFFILIATES BE LIABLE UNDER ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, TORT, NEGLIGENCE, PRODUCTS LIABILITY, OR OTHERWISE, FOR ANY DAMAGES, INCLUDING ANY DIRECT, INDIRECT, SPECIAL, INCIDENTAL, EXEMPLARY, CONSEQUENTIAL OR PUNITIVE DAMAGES, OR LOST PROFITS OF ANY KIND ARISING FROM THIS AGREEMENT OR RELATED TO ANY OF THE TENCENT HUNYUAN WORKS OR OUTPUTS, EVEN IF TENCENT OR ITS AFFILIATES HAVE BEEN ADVISED OF THE POSSIBILITY OF ANY OF THE FOREGOING.
8.	SURVIVAL AND TERMINATION.
a.	The term of this Agreement shall commence upon Your acceptance of this Agreement or access to the Materials and will continue in full force and effect until terminated in accordance with the terms and conditions herein.
b.	We may terminate this Agreement if You breach any of the terms or conditions of this Agreement. Upon termination of this Agreement, You must promptly delete and cease use of the Tencent Hunyuan Works. Sections 6(a), 6(c), 7 and 9 shall survive the termination of this Agreement.
9.	GOVERNING LAW AND JURISDICTION.
a.	This Agreement and any dispute arising out of or relating to it will be governed by the laws of the Hong Kong Special Administrative Region of the People’s Republic of China, without regard to conflict of law principles, and the UN Convention on Contracts for the International Sale of Goods does not apply to this Agreement.
b.	Exclusive jurisdiction and venue for any dispute arising out of or relating to this Agreement will be a court of competent jurisdiction in the Hong Kong Special Administrative Region of the People’s Republic of China, and Tencent and Licensee consent to the exclusive jurisdiction of such court with respect to any such dispute.
 
EXHIBIT A
ACCEPTABLE USE POLICY

Tencent reserves the right to update this Acceptable Use Policy from time to time.
Last modified: November 5, 2024

Tencent endeavors to promote safe and fair use of its tools and features, including Tencent Hunyuan. You agree not to use Tencent Hunyuan or Model Derivatives:
1.	Outside the Territory;
2.	In any way that violates any applicable national, federal, state, local, international or any other law or regulation;
3.	To harm Yourself or others;
4.	To repurpose or distribute output from Tencent Hunyuan or any Model Derivatives to harm Yourself or others; 
5.	To override or circumvent the safety guardrails and safeguards We have put in place;
6.	For the purpose of exploiting, harming or attempting to exploit or harm minors in any way;
7.	To generate or disseminate verifiably false information and/or content with the purpose of harming others or influencing elections;
8.	To generate or facilitate false online engagement, including fake reviews and other means of fake online engagement;
9.	To intentionally defame, disparage or otherwise harass others;
10.	To generate and/or disseminate malware (including ransomware) or any other content to be used for the purpose of harming electronic systems;
11.	To generate or disseminate personal identifiable information with the purpose of harming others;
12.	To generate or disseminate information (including images, code, posts, articles), and place the information in any public context (including –through the use of bot generated tweets), without expressly and conspicuously identifying that the information and/or content is machine generated;
13.	To impersonate another individual without consent, authorization, or legal right;
14.	To make high-stakes automated decisions in domains that affect an individual’s safety, rights or wellbeing (e.g., law enforcement, migration, medicine/health, management of critical infrastructure, safety components of products, essential services, credit, employment, housing, education, social scoring, or insurance);
15.	In a manner that violates or disrespects the social ethics and moral standards of other countries or regions;
16.	To perform, facilitate, threaten, incite, plan, promote or encourage violent extremism or terrorism;
17.	For any use intended to discriminate against or harm individuals or groups based on protected characteristics or categories, online or offline social behavior or known or predicted personal or personality characteristics;
18.	To intentionally exploit any of the vulnerabilities of a specific group of persons based on their age, social, physical or mental characteristics, in order to materially distort the behavior of a person pertaining to that group in a manner that causes or is likely to cause that person or another person physical or psychological harm;
19.	For military purposes;
20.	To engage in the unauthorized or unlicensed practice of any profession including, but not limited to, financial, legal, medical/health, or other professional practices.

```

## Family `kkonjeong/wav2vec2`

- Representative repo: https://huggingface.co/Kkonjeong/wav2vec2-base-korean (7,173 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `cartesia/azzurra-voice`

- Representative repo: https://huggingface.co/cartesia/azzurra-voice (7,078 downloads)
- Other repos: none
- HF license tags in family: cc
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

### Model card: License section (verbatim)

```text
This model is licensed under the **Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International License (CC BY-NC-SA 4.0)**.

This means:

  * **You are free to:**
      * **Share** — copy and redistribute the material in any medium or format.
      * **Adapt** — remix, transform, and build upon the material.
  * **Under the following terms:**
      * **Attribution** — You must give appropriate credit, provide a link to the license, and indicate if changes were made.
      * **NonCommercial** — You may not use the material for commercial purposes.
      * **ShareAlike** — If you remix, transform, or build upon the material, you must distribute your contributions under the same license as the original.

For the full license text, please visit: [https://creativecommons.org/licenses/by-nc-sa/4.0/](https://creativecommons.org/licenses/by-nc-sa/4.0/)
```

## Family `sarvamai/sarvam-1`

- Representative repo: https://huggingface.co/sarvamai/sarvam-1 (7,046 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

### `LICENSE.md` (verbatim)
Source: https://huggingface.co/sarvamai/sarvam-1/blob/main/LICENSE.md

```text
# Sarvam AI Research License

If You want to use a Sarvam Model, a Derivative or an Output for any purpose that is not expressly authorized under this Agreement, You must request a license from Sarvam AI, which Sarvam AI may grant to You in Sarvam AI's sole discretion. To discuss such a license, please contact Sarvam AI via the website contact form: https://sarvam.ai/contact-us/

## 1. Scope and acceptance

**1.1. Scope of the Agreement.** This Agreement applies to any use, modification, or Distribution of any Sarvam Model by You, regardless of the source You obtained a copy of such Sarvam Model. 

**1.2. Acceptance.** By accessing, using, modifying, Distributing a Sarvam Model, or by creating, using or distributing a Derivative of the Sarvam Model, You agree to be bound by this Agreement. 

**1.3. Acceptance on behalf of a third-party.** If You accept this Agreement on behalf of Your employer or another person or entity, You warrant and represent that You have the authority to act and accept this Agreement on their behalf. In such a case, the word "You" in this Agreement will refer to Your employer or such other person or entity.

## 2. License 

**2.1. Grant of rights**.  Subject to Section 3 below, Sarvam AI hereby grants You a non-exclusive, royalty-free, worldwide, non-sublicensable, non-transferable, limited license to use, copy, modify, and Distribute under the conditions provided in Section 2.2 below, the Sarvam Model and any Derivatives made by or for Sarvam AI and to create Derivatives of the Sarvam Model for non-commercial and research purposes only.

**2.2. Distribution of Sarvam Model and Derivatives made by or for Sarvam AI.** Subject to Section 3 below, You may Distribute copies of the Sarvam Model and/or Derivatives made by or for Sarvam AI, under the following conditions: 
You must make available a copy of this Agreement to third-party recipients of the Sarvam Models and/or Derivatives made by or for Sarvam AI you Distribute, it being specified that any rights to use the Sarvam Models and/or Derivatives made by or for Sarvam AI shall be directly granted by Sarvam AI to said third-party recipients pursuant to the Sarvam AI Research License agreement executed between these parties;  
You must retain in all copies of the Sarvam Models the following attribution notice within a "Notice" text file distributed as part of such copies: "Licensed by Sarvam AI under the Sarvam AI Research License".  

**2.3. Distribution of Derivatives made by or for You.** Subject to Section 3 below, You may Distribute any Derivatives made by or for You under additional or different terms and conditions, provided that:
In any event, the use and modification of Sarvam Model and/or Derivatives made by or for Sarvam AI shall remain governed by the terms and conditions of this Agreement;
You include in any such Derivatives made by or for You prominent notices stating that You modified the concerned Sarvam Model; and
Any terms and conditions You impose on any third-party recipients relating to Derivatives made by or for You shall neither limit such third-party recipients' use of the Sarvam Model or any Derivatives made by or for Sarvam AI in accordance with the Sarvam AI Research License nor conflict with any of its terms and conditions.

**2.4. Commercial Use.**Any use of the Sarvam Model, Derivatives, or Outputs for commercial purposes requires explicit written permission from Sarvam AI. To request such permission, please contact Sarvam AI via the website contact form: https://sarvam.ai/contact-us/

## 3. Limitations

**3.1. Misrepresentation.** You must not misrepresent or imply, through any means, that the Derivatives made by or for You and/or any modified version of the Sarvam Model You Distribute under your name and responsibility is an official product of Sarvam AI or has been endorsed, approved or validated by Sarvam AI, unless You are authorized by Us to do so in writing. 

**3.2. Usage Limitation.** You shall only use the Sarvam Models, Derivatives (whether or not created by Sarvam AI) and Outputs for non-commercial and Research Purposes, unless you have obtained explicit written permission from Sarvam AI for commercial use.

## 4. Intellectual Property

**4.1. Trademarks.** No trademark licenses are granted under this Agreement, and in connection with the Sarvam Models, You may not use any name or mark owned by or associated with Sarvam AI or any of its affiliates, except (i) as required for reasonable and customary use in describing and Distributing the Sarvam Models and Derivatives made by or for Sarvam AI and (ii) for attribution purposes as required by this Agreement.

**4.2. Outputs.** We claim no ownership rights in and to the Outputs. You are solely responsible for the Outputs You generate and their subsequent uses in accordance with this Agreement. Any Outputs shall be subject to the restrictions set out in Section 3 of this Agreement.

**4.3. Derivatives.** By entering into this Agreement, You accept that any Derivatives that You may create or that may be created for You shall be subject to the restrictions set out in Section 3 of this Agreement. 

## 5. Liability

**5.1. Limitation of liability.** In no event, unless required by applicable law (such as deliberate and grossly negligent acts) or agreed to in writing, shall Sarvam AI be liable to You for damages, including any direct, indirect, special, incidental, or consequential damages of any character arising as a result of this Agreement or out of the use or inability to use the Sarvam Models and Derivatives (including but not limited to damages for loss of data, loss of goodwill, loss of expected profit or savings, work stoppage, computer failure or malfunction, or any damage caused by malware or security breaches), even if  Sarvam AI has been advised of the possibility of such damages. 

**5.2. Indemnification.** You agree to indemnify and hold harmless Sarvam AI from and against any claims, damages, or losses arising out of or related to Your use or Distribution of the Sarvam Models and Derivatives.

## 6. Warranty

**6.1. Disclaimer.** Unless required by applicable law or prior agreed to by Sarvam AI in writing, Sarvam AI provides the Sarvam Models and Derivatives on an "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied, including, without limitation, any warranties or conditions of TITLE, NON-INFRINGEMENT, MERCHANTABILITY, or FITNESS FOR A PARTICULAR PURPOSE. Sarvam AI does not represent nor warrant that the Sarvam Models and Derivatives will be error-free, meet Your or any third party's requirements, be secure or will allow You or any third party to achieve any kind of result or generate any kind of content. You are solely responsible for determining the appropriateness of using or Distributing the Sarvam Models and Derivatives and assume any risks associated with Your exercise of rights under this Agreement.

## 7. Termination

**7.1. Term.** This Agreement is effective as of the date of your acceptance of this Agreement or access to the concerned Sarvam Models or Derivatives and will continue until terminated in accordance with the following terms. 

**7.2. Termination.** Sarvam AI may terminate this Agreement at any time if You are in breach of this Agreement. Upon termination of this Agreement, You must cease to use all Sarvam Models and Derivatives and shall permanently delete any copy thereof. The following provisions, in their relevant parts, will survive any termination or expiration of this Agreement, each for the duration necessary to achieve its own intended purpose (e.g. the liability provision will survive until the end of the applicable limitation period):Sections 5 (Liability), 6(Warranty), 7 (Termination) and 8 (General Provisions). 

**7.3. Litigation.** If You initiate any legal action or proceedings against Us or any other entity (including a cross-claim or counterclaim in a lawsuit), alleging that the Model or a Derivative, or any part thereof, infringe upon intellectual property or other rights owned or licensable by You, then any licenses granted to You under this Agreement will immediately terminate as of the date such legal action or claim is filed or initiated.

## 8. General provisions

**8.1. Governing laws.** This Agreement will be governed by the laws of India, without regard to choice of law principles, and the UN Convention on Contracts for the International Sale of Goods does not apply to this Agreement. 

**8.2. Competent jurisdiction.** The courts of Karnataka, Bangalore, India shall have exclusive jurisdiction of any dispute arising out of this Agreement.

**8.3. Severability.** If any provision of this Agreement is held to be invalid, illegal or unenforceable, the remaining provisions shall be unaffected thereby and remain valid as if such provision had not been set forth herein.

## 9. Definitions 

"Agreement": means this Sarvam AI Research License agreement governing the access, use, and Distribution of the Sarvam Models, Derivatives and Outputs. 

"Derivative": means any (i) modified version of the Sarvam Model (including but not limited to any customized or fine-tuned version thereof), (ii) work based on the Sarvam Model, or (iii) any other derivative work thereof. 

"Distribution", "Distributing", "Distribute" or "Distributed": means supplying, providing or making available, by any means, a copy of the Sarvam Models and/or the Derivatives as the case may be, subject to Section 3 of this Agreement. 

"Sarvam AI", "We" or "Us": means Sarvam AI, a Private Limited registered under the Indian Companies Act, 1956 having it's registered office at Sarvam AI, 2nd Floor, 732 Urban Vault, CMH Road, Bangalore 560036. 

"Sarvam Model": means the foundational large language model(s), and its elements which include algorithms, software, instructed checkpoints, parameters, source code (inference code, evaluation code and, if applicable, fine-tuning code) and any other elements associated thereto made available by Sarvam AI under this Agreement, including, if any, the technical documentation, manuals and instructions for the use and operation thereof. 

"Research Purposes": means any use of a Sarvam Model, Derivative, or Output that is solely for (a) personal, scientific or academic research, and (b) for non-profit and non-commercial purposes. For illustration purposes, Research Purposes does not include (1) any usage of the Sarvam Model, Derivative or Output by individuals or contractors employed in or engaged by companies in the context of (a) their daily tasks, or (b) any activity (including but not limited to any testing or proof-of-concept) that is intended to generate revenue, nor (2) any Distribution by a commercial entity of the Sarvam Model, Derivative or Output whether in return for payment or free of charge, in any medium or form, including but not limited to through a hosted or managed service (e.g. SaaS, cloud instances, etc.), or behind a software layer. Any such commercial use requires explicit written permission from Sarvam AI.

"Outputs": means any content generated by the operation of the Sarvam Models or the Derivatives from  a prompt (i.e., text instructions) provided by users. For the avoidance of doubt, Outputs do not include any components of a Sarvam Models, such as any fine-tuned versions of the Sarvam Models, the weights, or parameters. 

"You": means the individual or entity entering into this Agreement with Sarvam AI.
```

### Model card: License section (verbatim)

```text
Sarvam non-commercial license: See the [LICENSE](LICENSE.md) file
```

## Family `bigcode/santacoder`

- Representative repo: https://huggingface.co/bigcode/santacoder (6,770 downloads)
- Other repos: none
- HF license tags in family: bigcode-openrail-m
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

### Model card: License section (verbatim)

```text
The model is licensed under the BigCode OpenRAIL-M v1 license agreement. You can find the full agreement [here](https://huggingface.co/spaces/bigcode/bigcode-model-license-agreement).
```

## Family `facebook/mask2former-swin-tiny-ade-semantic`

- Representative repo: https://huggingface.co/facebook/mask2former-swin-tiny-ade-semantic (6,722 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

