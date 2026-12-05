# License batch 88 (2026-12-04)

> For each model family below, classify into tiers A-E per 03_license_tiers.md (strict policy: debatable cases take the more conservative tier with a treatment_note). For each, output YAML: family, license_name, tier, conditions (list: mau_cap, attribution, naming_restriction, aup, maas_restriction, region_exclusion, output_use_restriction, copyleft_scope, non_commercial), the verbatim clause (<= 2 sentences) driving each condition, effective use-case verdicts (internal_tool, saas, on_device, finetune_redistribute, api_resale: allowed / conditional / prohibited / unclear), treatment_note, and confidence. Mark anything ambiguous E.

## Family `bodhan-ai/indic-ocr`

- Representative repo: https://huggingface.co/bodhan-ai/indic-ocr (1,357 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: yes

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `facebook/chameleon`

- Representative repo: https://huggingface.co/facebook/chameleon-7b (1,353 downloads)
- Other repos: facebook/chameleon-30b
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: https://ai.meta.com/resources/models-and-libraries/chameleon-license/
- Gated: yes

### `LICENSE` (verbatim)
Source: https://huggingface.co/facebook/chameleon-7b/blob/main/LICENSE

```text
Chameleon Research License
Chameleon Version Release Date: June 18, 2024

This Chameleon Research License ("Agreement") contains the terms and conditions that govern your access and use of the Chameleon Materials (as defined below). You may not use the Chameleon Materials if you do not accept this Agreement.  By clicking "I Accept" to accept, or accessing, using, or distributing any portion or element of the Chameleon Materials you hereby agree to be bound by the terms of this Agreement.  If you are agreeing to be bound by the Agreement on behalf of your employer or other entity, you represent and warrant to Meta Platforms Ireland Limited (if you are located in or, if you are an entity, your principal place of business is in the EEA or Switzerland) and Meta Platforms, Inc. (if you are located outside of the EEA or Switzerland) ("Meta") that you have full legal authority to bind your employer or such entity to this Agreement.  If you do not have requisite authority, you may not accept the Agreement or access the Chameleon Materials on behalf of your employer or other entity.

This Agreement is effective upon the earlier of the date that you first access the Chameleon Materials or accept this Agreement ("Effective Date"), and is entered into by and between Meta, and you, or if you are entering into this Agreement on behalf of your employer or other entity (if you are entering into this Agreement on such person or entity's behalf), of the age required under applicable laws, rules, or regulations to provide legal consent and, your employer or other entity and that has legal authority to bind your employer or such other person or entity if you are entering in this Agreement on their behalf ("Licensee" or "You").

1. Definitions.
   1. "Documentation" means the specifications, manuals and documentation accompanying Chameleon distributed by Meta at https://github.com/facebookresearch/chameleon and https://ai.meta.com/resources/models-and-libraries/chameleon-downloads/.


   2. "Noncommercial Research Uses" means noncommercial research use cases related to research, development, education, processing, or analysis and in each case, is not primarily intended for commercial advantage or monetary compensation to you or others.


   3. "Chameleon" means the models and software and algorithms, including machine-learning model code, trained model weights, inference-enabling code, training-enabling code, fine-tuning enabling code, demonstration materials and other elements of the foregoing distributed by Meta at [INSERT RESOURCE HYPERLINK].


   4. "Chameleon Materials" means, collectively, Meta's proprietary Chameleon and Documentation (and any portion thereof) made available under this Agreement.


   5. "Trade Control Laws" means any applicable U.S. and non-U.S. export control and trade sanctions laws and regulations.


   6. "Acceptable Use Policy" means the Acceptable Use Policy applicable to Chameleon Materials ([INSERT Chameleon AUP HYPERLINK]) that is incorporated into this Agreement.


2. License Rights and Redistribution. Subject to Your compliance with the terms and conditions of this Agreement, Meta hereby grants you the following: 
   1. Grant of Rights. You are hereby granted a non-exclusive, worldwide, non-transferable and royalty-free limited license under Meta's intellectual property or other rights owned by Meta embodied in the Chameleon Materials to use, reproduce, distribute, copy, create derivative works of, and make modifications to the Chameleon Materials solely for Noncommercial Research Uses.
   2. Redistribution and Use.
      1. Distribution of Chameleon Materials, and any derivative works thereof, are subject to the terms of this Agreement. If you distribute or make the Chameleon Materials, or any derivative works thereof, available to a third party, you may only do so under the terms of this Agreement. You shall also provide a copy of this Agreement to such third party.
      2. If you submit for publication the results of research you perform on, using, or otherwise in connection with Chameleon Materials, you must acknowledge the use of Chameleon Materials in your publication as follows (or an equivalent acknowledgement of your choosing): "This material is based on work supported by the Chameleon Research License, Copyright (c) Meta Platforms, Inc. All Rights Reserved."
     
      3. You must retain in all copies of the Chameleon Materials that you distribute and include the following attribution notice within a "Notice" text file distributed as a part of such copies: "Chameleon is licensed under the Chameleon Research License, Copyright (c) Meta Platforms, Inc. All Rights Reserved."
      4. Your use of the Chameleon Materials must comply with applicable laws and regulations (including Trade Control Laws) and adhere to the Acceptable Use Policy for the Chameleon Materials (https://ai.meta.com/resources/models-and-libraries/chameleon-use-policy/) which is hereby incorporated by reference into this Agreement.
3. Restrictions. You will not, and will not permit, assist or cause any third party to:
   1. use the Chameleon Materials or any outputs or results of the Chameleon Materials in connection with any commercial uses or for any uses other than Noncommercial Research Uses;
   2. utilize any equipment, device, software, or other means to circumvent or remove any security or protection used by Meta in connection with the Chameleon Materials, or to circumvent or remove any usage restrictions or other safety measures, or to enable functionality disabled by Meta; 
   3. disguise your or their location through IP proxying or other methods;
   4. use or download Chameleon Materials if you or they are: (a) located in a comprehensively sanctioned jurisdiction, (b) currently listed on any U.S. or non-U.S. restricted parties list, or (c) will use Chameleon Materials for any purpose prohibited by Trade Control Laws; or
   5. directly or indirectly export, re-export, provide, or otherwise transfer Chameleon Materials: (a) to any individual, entity, or country prohibited by Trade Control Laws; (b) to anyone on U.S. or non-U.S. government restricted parties lists; or (c) for any purpose prohibited by Trade Control Laws, including nuclear, chemical or biological weapons, or missile technology applications.
4. User Support. Your Noncommercial Research Use of the Chameleon Materials is done at your own discretion; Meta does not provide any service in relation to such use.  Meta is under no obligation to provide any support services for the Chameleon Materials. Any support provided is "as is", "with all faults", and without warranty of any kind.
5. Disclaimer of Warranty. UNLESS REQUIRED BY APPLICABLE LAW, THE Chameleon MATERIALS AND ANY OUTPUT AND RESULTS THEREFROM ARE PROVIDED ON AN "AS IS" BASIS, WITHOUT WARRANTIES OF ANY KIND, EITHER EXPRESS OR IMPLIED, INCLUDING, WITHOUT LIMITATION, ANY WARRANTIES OF TITLE, NON-INFRINGEMENT, MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE, THE ABSENCE OF LATENT OR OTHER DEFECTS, ACCURACY, OR THE PRESENCE OR ABSENCE OF ERRORS, WHETHER OR NOT DISCOVERABLE. YOU ARE SOLELY RESPONSIBLE FOR DETERMINING THE APPROPRIATENESS OF USING OR REDISTRIBUTING THE Chameleon MATERIALS AND ASSUME ANY RISKS ASSOCIATED WITH YOUR USE OF THE Chameleon MATERIALS AND ANY OUTPUT AND RESULTS.
6. Limitation of Liability. IN NO EVENT WILL META OR ITS AFFILIATES BE LIABLE UNDER ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, TORT, NEGLIGENCE, PRODUCTS LIABILITY, OR OTHERWISE, ARISING OUT OF THIS AGREEMENT, FOR ANY LOST PROFITS OR ANY INDIRECT, SPECIAL, CONSEQUENTIAL, INCIDENTAL, EXEMPLARY OR PUNITIVE DAMAGES, EVEN IF META OR ITS AFFILIATES HAVE BEEN ADVISED OF THE POSSIBILITY OF ANY OF THE FOREGOING.
7. Intellectual Property.
   1. No trademark licenses are granted under this Agreement, and in connection with the Chameleon Materials, neither Meta nor Licensee may use any name or mark owned by or associated with the other or any of its affiliates, except as required for reasonable and customary use in describing and redistributing the Chameleon Materials.
   2. Subject to Meta's ownership of Chameleon Materials and derivatives made by or for Meta, with respect to any derivative works and modifications of the Chameleon Materials that are made by you, as between you and Meta, you are and will be the owner of such derivative works and modifications.
   3. If you institute litigation or other proceedings against Meta or any entity (including a cross-claim or counterclaim in a lawsuit) alleging that the Chameleon Materials or Chameleon outputs or results, or any portion of any of the foregoing, constitutes infringement of intellectual property or other rights owned or licensable by you, then any licenses and rights  granted to you under this Agreement shall terminate as of the date such litigation or claim is filed or instituted. You will indemnify and hold harmless Meta from and against any claim by any third party arising out of or related to your use or distribution of the Chameleon Materials.
8. Term and Termination. The term of this Agreement will commence upon your acceptance of this Agreement or access to the Chameleon Materials and will continue in full force and effect until terminated in accordance with the terms and conditions herein. Meta may terminate this Agreement if you are in breach of any term or condition of this Agreement. Upon termination of this Agreement, you shall delete and cease use of the Chameleon Materials. Sections 3, 4, 5, 6(c),  7,  8 and 9 shall survive the termination of this Agreement.
9. Governing Law and Jurisdiction. This Agreement will be governed and construed under the laws of the State of California without regard to choice of law principles, and the UN Convention on Contracts for the International Sale of Goods does not apply to this Agreement. The courts of California shall have exclusive jurisdiction of any dispute arising out of this Agreement.
10. Modifications and Amendments. Meta may modify this Agreement from time to time by posting a revised version at https://ai.meta.com/resources/models-and-libraries/chameleon-license/
11. ; provided that they are similar in spirit to the current version of the Agreement, but may differ in detail to address new problems or concerns. All such changes will be effective immediately. Your continued use of the Chameleon Materials after any modification to this Agreement constitutes your agreement to such modification. Except as provided in this Agreement, no other modification or addition to any provision of this Agreement will be binding unless it is in writing and signed by an authorized representative of both you and Meta.
```

### `USE_POLICY.md`: NOT FETCHED (gated or missing; set HF_TOKEN and accept the terms)
Link: https://huggingface.co/facebook/chameleon-7b/blob/main/USE_POLICY.md

### Model card: License section (verbatim)

```text
Use of this repository and related resources are governed by the [Chameleon Research License](//ai.meta.com/resources/models-and-libraries/chameleon-license) and this repository's [LICENSE](./LICENSE) file.
```

## Family `dharma-ai/dharma-ocr-lite`

- Representative repo: https://huggingface.co/Dharma-AI/Dharma-OCR-LITE (1,350 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: LICENSE
- Gated: no

### `LICENSE` (verbatim)
Source: https://huggingface.co/Dharma-AI/Dharma-OCR-LITE/blob/main/LICENSE

```text
SPDX-License-Identifier: LicenseRef-DharmaOCR-Lite-NC-2026

DharmaOCR Lite Noncommercial License 2026
Based on PolyForm Noncommercial 1.0.0, as adapted by DHARMA-AI S.A.

Copyright (c) 2026 DHARMA-AI S.A.

This license governs the use, reproduction, distribution, modification, fine-tuning,
evaluation, benchmarking, and deployment of the model weights, checkpoints, tokenizer
files, configuration files, adapters, LoRA/QLoRA files, model cards, documentation,
and related artifacts distributed by DHARMA-AI S.A. under this license
(collectively, the "Model").

By accessing, downloading, using, reproducing, modifying, fine-tuning, evaluating,
benchmarking, distributing, or otherwise exploiting the Model, you agree to be bound
by this License.

1. Definitions

1.1 "Licensor" means DHARMA-AI S.A.

1.2 "Model" means the machine learning model weights, checkpoints, tokenizer files,
configuration files, artifacts, documentation, and related files distributed under
this License.

1.3 "Derivative Model" means any modified, fine-tuned, distilled, quantized, pruned,
merged, adapted, or otherwise altered version of the Model, including adapters and
LoRA/QLoRA weights, that is substantially derived from the Model.

1.4 "Noncommercial Purpose" means use solely for personal study, private experimentation,
academic research, scientific publication, teaching, noncommercial internal evaluation,
benchmarking, or other activities that are not directly or indirectly connected to
revenue generation, paid services, monetized products, internal commercial operations
of a for-profit entity, or provision of services to third parties for consideration.

1.5 "Government Entity" means:
(a) any national, federal, state, provincial, regional, municipal, or local government
    body, ministry, department, agency, authority, public office, court, prosecution
    office, legislature, military body, or regulatory authority;
(b) any state-owned, state-controlled, or government-controlled entity;
(c) any public university, public research institution, public hospital, public safety
    entity, or other publicly administered body; and
(d) any contractor, integrator, or intermediary acting on behalf of or for the benefit
    of any entity described above.

1.6 "Commercial Use" means any use of the Model or a Derivative Model in connection
with revenue generation, paid consulting, paid pilots, internal business operations
of a for-profit entity, product development for sale or monetization, or any commercial,
governmental, or quasi-governmental deployment.

1.7 "You" means the individual or legal entity exercising rights under this License.

2. License Grant

Subject to Your compliance with this License, the Licensor grants You a limited,
non-exclusive, non-transferable, non-sublicensable, revocable license to:

(a) access, download, and use the Model;
(b) reproduce the Model for Noncommercial Purposes;
(c) fine-tune, quantize, evaluate, benchmark, and create Derivative Models for
    Noncommercial Purposes;
(d) distribute the Model or Derivative Models only as expressly permitted under
    this License.

No rights are granted except as expressly stated in this License.

3. Permitted Noncommercial Use

You may use the Model and Derivative Models only for Noncommercial Purposes.

Permitted Noncommercial Purposes include:

(a) personal projects not connected to business activity;
(b) academic and scientific research;
(c) classroom and educational use;
(d) publication of research results;
(e) benchmarking and technical evaluation;
(f) internal testing and experimentation that are not connected to commercial production,
    paid services, governmental deployment, or monetized activity.

For clarity, a use is not permitted under this Section if it is:

(i) connected to revenue generation, directly or indirectly;
(ii) conducted by or for the benefit of a for-profit entity as part of product development,
     service delivery, or internal business operations;
(iii) conducted by, for, or on behalf of a Government Entity; or
(iv) conducted to support a commercial or governmental procurement, pilot, proof of concept,
     tender, or production workflow.

4. Express Exclusion of Government Use

Notwithstanding any other provision of this License, the Model and any Derivative Model
may not be used by, for, on behalf of, or for the benefit of any Government Entity,
whether or not such use is revenue-generating.

For avoidance of doubt:

(a) government use is not deemed "noncommercial" under this License;
(b) public funding, public mission, academic status, scientific purpose, or non-profit
    status do not create an exception to this prohibition where a Government Entity
    is involved; and
(c) any access, evaluation, pilot, procurement test, production use, or integration
    involving a Government Entity requires a separate written commercial or institutional
    license from the Licensor.

5. Commercial Use Requires Separate License

Any Commercial Use of the Model or any Derivative Model requires a separate written
license from the Licensor.

Without limitation, the following require a separate written license:

(a) use in products or services offered for a fee or other consideration;
(b) internal use by a for-profit entity in support of its business operations;
(c) hosted inference, API, SaaS, managed services, or white-label offerings;
(d) use in connection with paid consulting, outsourced processing, or client work;
(e) use by or for Government Entities; and
(f) resale, OEM, embedded deployment, enterprise support, or high-volume deployment.

6. Derivative Models

6.1 You may create Derivative Models only for uses permitted by this License.

6.2 Any Derivative Model remains subject to this License.

6.3 You may not remove, circumvent, dilute, or nullify the restrictions of this License
through relabeling, packaging, technical partitioning, adapters, quantization, distillation,
or any other method.

6.4 If You distribute a Derivative Model as permitted under this License, You must:

(a) include a copy of this License;
(b) clearly identify that the Derivative Model is based on the original Model; and
(c) preserve all notices, disclaimers, attribution requirements, privacy notice,
    and restrictions.

7. Distribution Conditions

You may distribute the Model or Derivative Models only if:

(a) the distribution is solely for uses permitted by this License;
(b) the recipient is informed that access and use are subject to this License before use; and
(c) all copyright notices, attribution requirements, disclaimers, privacy notice,
    and restrictions are preserved.

You may not:

(i) sublicense the Model under different terms;
(ii) distribute the Model as if it were Your own original base model; or
(iii) weaken or remove the noncommercial, government-use, privacy, or attribution
      restrictions in this License.

8. Prohibited Uses

You may not use the Model or any Derivative Model:

(a) in violation of applicable law or regulation;
(b) to infringe third-party rights;
(c) for Commercial Use without a separate written license;
(d) by, for, on behalf of, or for the benefit of any Government Entity;
(e) to evade the restrictions of this License through affiliates, intermediaries,
    contractors, or technical partitioning;
(f) to provide hosted or managed inference to third parties, whether public or private,
    without separate written authorization; or
(g) in a manner inconsistent with applicable data protection law.

9. Attribution

If You distribute the Model or a Derivative Model, or deploy it in any user-facing
environment permitted by this License, You must provide reasonable attribution, such as:

"Powered by DharmaOCR Lite by DHARMA-AI S.A., licensed under the DharmaOCR Lite
Noncommercial License 2026."

Where attribution is not technically feasible in the interface, it must appear in
documentation, repository materials, about pages, or legal notices.

10. Privacy Notice

10.1 Training Data Statement

The Licensor states, for purposes of this release, that the training of the Model did
not use personal information as part of the released training corpus and that, according
to the information made available by the client for this release, the training inputs
were composed of proprietary and/or commercially licensed datasets, with prior
anonymization and removal of sensitive information where applicable.

10.2 Independent Use by Licensee

Any use of the Model, software, weights, checkpoints, tokenizer files, outputs,
or related artifacts by You is performed independently and under Your sole control.

The Licensor does not, by the mere licensing or distribution of the Model, perform
processing of personal data on Your behalf, jointly with You, or under Your instructions.

10.3 Compliance with Data Protection Laws

If Your use of the Model, software, weights, or artifacts involves personal data,
You are solely responsible for ensuring compliance with all applicable data protection,
privacy, secrecy, cybersecurity, and sector-specific laws and regulations in the
relevant jurisdiction(s).

This includes, where applicable:

(a) identifying and documenting an appropriate legal basis;
(b) providing required notices and transparency measures;
(c) implementing adequate technical and organizational safeguards;
(d) honoring data subject rights; and
(e) carrying out any impact assessments, contractual measures, or transfer mechanisms
    required by law.

10.4 No Data Processing by Licensor Through Mere Distribution

The mere making available, download, possession, or local execution of the Model
does not, by itself, create a processor, controller, joint-controller, fiduciary,
operator, or analogous relationship between the Licensor and You.

10.5 No Authorization for Unlawful Data Use

Nothing in this License authorizes You to input, process, transmit, or otherwise
use personal data unlawfully, nor does this License shift to the Licensor any
responsibility arising from Your independent processing activities.

11. Patent License

Subject to Your compliance with this License, the Licensor grants You a limited,
non-exclusive, non-transferable, non-sublicensable patent license, solely to the
extent of patent claims licensable by the Licensor that would necessarily be infringed
by the permitted use of the Model under this License.

This patent license does not extend to:

(a) any Commercial Use;
(b) any Government Use;
(c) any combination of the Model with other technology except as necessary for a
    permitted use under this License; or
(d) any Derivative Model except to the extent necessarily required for a use permitted
    under this License.

If You initiate patent litigation claiming that the Model or a contribution embodied
in the Model infringes a patent, any patent license granted to You under this License
terminates automatically as of the filing date of such claim.

12. No Warranty

THE MODEL IS PROVIDED "AS IS", "WITH ALL FAULTS", AND WITHOUT WARRANTIES OF ANY KIND,
WHETHER EXPRESS, IMPLIED, STATUTORY, OR OTHERWISE, INCLUDING WITHOUT LIMITATION ANY
WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE, TITLE, NON-INFRINGEMENT,
ACCURACY, PERFORMANCE, OR THAT THE MODEL WILL BE ERROR-FREE OR UNINTERRUPTED.

13. Limitation of Liability

TO THE MAXIMUM EXTENT PERMITTED BY LAW, THE LICENSOR SHALL NOT BE LIABLE FOR ANY INDIRECT,
INCIDENTAL, SPECIAL, CONSEQUENTIAL, EXEMPLARY, OR PUNITIVE DAMAGES, OR FOR ANY LOSS OF
PROFITS, REVENUE, DATA, GOODWILL, OR BUSINESS INTERRUPTION, ARISING OUT OF OR RELATING
TO THE MODEL OR THIS LICENSE.

TO THE MAXIMUM EXTENT PERMITTED BY LAW, THE MODEL IS MADE AVAILABLE FOR RESTRICTED
NONCOMMERCIAL USE, AND YOU ASSUME ALL RISKS ASSOCIATED WITH YOUR USE, MODIFICATION,
DEPLOYMENT, DISTRIBUTION, OR PROCESSING ACTIVITIES.

Nothing in this License excludes liability to the extent such exclusion is prohibited
by applicable law.

14. Termination

This License terminates automatically if You breach any term of this License.

If the Licensor notifies You of a first breach and the breach is curable, Your rights
under this License will be reinstated automatically if You cure the breach within
30 days after receipt of notice.

Upon termination, You must immediately cease all use, distribution, and deployment
of the Model and all Derivative Models unless and until You obtain a separate written
license from the Licensor.

Sections 1, 4, 5, 6.2, 6.3, 7, 8, 9, 10, 11, 12, 13, 14, and 15 survive termination.

15. Governing Law; Contact

This License shall be governed by and construed in accordance with the laws of Brazil,
excluding conflict-of-law rules.

Any dispute arising out of or relating to this License shall be submitted to the courts
of the Capital of the State of Sao Paulo, Brazil, unless applicable mandatory law
requires otherwise.

For commercial licensing, enterprise licensing, government licensing, hosted/API rights,
OEM/embedded rights, or other institutional arrangements, contact:

commercial@dharma-ai.com.br
DHARMA-AI S.A.
https://dharma-ai.com.br/

```

### `NOTICE.txt` (verbatim)
Source: https://huggingface.co/Dharma-AI/Dharma-OCR-LITE/blob/main/NOTICE.txt

```text
DHARMA-AI NOTICE

Project: DharmaOCR Lite

Copyright (c) 2026 DHARMA-AI S.A.


1. Model artifacts
Model weights, checkpoints, tokenizer files, configuration files, adapters, model cards,
and related model artifacts are licensed under:

  DharmaOCR Lite Noncommercial License 2026
  SPDX-License-Identifier: LicenseRef-DharmaOCR-Lite-NC-2026

2. Attribution
Where attribution is required for the Model, the following form is sufficient:

  "Powered by DharmaOCR Lite by DHARMA-AI S.A., licensed under the
   DharmaOCR Lite Noncommercial License 2026."

3. Important restrictions for the Model
The Model is made available only for restricted noncommercial use.
Government use is expressly excluded unless separately licensed in writing by DHARMA-AI S.A.
Commercial use, hosted/API use, OEM/embedded use, enterprise use, and other institutional
use require a separate written license.

4. Privacy notice summary
According to the release statement adopted for this repository, the released training corpus
did not use personal information as part of the released training corpus, and any independent
use of the software, weights, or artifacts must comply with applicable local data protection law.
The mere licensing or distribution of the Model does not make DHARMA-AI S.A. a controller,
processor, operator, joint controller, or equivalent with respect to downstream uses by licensees.

5. Contact
Commercial, enterprise, government, OEM/embedded, and hosted/API licensing:
commercial@dharma-ai.com.br
https://dharma-ai.com.br/

```

### Model card: License section (verbatim)

```text
This repository is licensed as follows:

- **Model artifacts** (`weights`, `checkpoints`, `tokenizer files`, `configuration files`,
  `adapters`, `model cards`, and similar artifacts):  
  **DharmaOCR Lite Noncommercial License 2026**  
  `SPDX-License-Identifier: LicenseRef-DharmaOCR-Lite-NC-2026`


See:

- `LICENSE`
- `NOTICE.txt`
```

## Family `chuanli11/llama-3.2`

- Representative repo: https://huggingface.co/chuanli11/Llama-3.2-3B-Instruct-uncensored (1,343 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `qodo/qodo-embed-1`

- Representative repo: https://huggingface.co/Qodo/Qodo-Embed-1-1.5B (1,342 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: LICENSE
- Gated: no

### `LICENSE` (verbatim)
Source: https://huggingface.co/Qodo/Qodo-Embed-1-1.5B/blob/main/LICENSE

```text
QodoAI Open RAIL++-M License
Last Updated: February 19, 2025
Section I: PREAMBLE
This Open RAIL++-M License applies to Licensor's code embedding and integrity multimodal generative AI models.  
This License strives for both the open and responsible downstream use of the Qodo Model accompanying this License. The openness here means enabling users of the Qodo Models to generally make royalty-free and subscription fee-free use of the applicable Qodo Model, modify and creative Derivatives thereof, while complying with use-based restrictions not permitting the use of the Qodo Model in very specific to ensure responsible use. While Derivatives of the Qodo Model can be released under different licensing terms, the latter will always have to include - at minimum - the same use-based restrictions as the ones in the original License.
This License governs the use of Qodo Models (and their Derivatives) and is informed by the model card associated with the relevant Qodo Model accompanying this License.
NOW THEREFORE, You and Licensor agree as follows:
1. Definitions
(a) "License" means these terms and conditions for use, reproduction, and Distribution of the Qodo Models and their Derivatives, as defined herein. For the avoidance of doubt, Data and source code are not licensed under this License. 
(b) "Data" means a collection of information and/or content extracted from the dataset used with the Qodo Model, including to train, pretrain, or otherwise evaluate the Qodo Model. The Data is not licensed under this License.
(c) "Output" means the results of operating a Qodo Model as embodied in informational content resulting therefrom.
(d) "Qodo Model" means any accompanying machine-learning based assemblies (including checkpoints), consisting of learnt weights, parameters (including optimizer states), corresponding to the model architecture as embodied in the Complementary Material, that have been trained or tuned, in whole or in part on the Data, using the Complementary Material. 
(e) "Derivatives" means all modifications to the Qodo Model, works based on the Qodo Model, or any other model which is created or initialized by transfer of patterns of the weights, parameters, activations or output of the Qodo Model, to the other model, in order to cause the other model to perform similarly to the Qodo Model, including - but not limited to - distillation methods entailing the use of intermediate data representations or methods based on the generation of synthetic data by the Qodo Model for training the other model.
(f) "Complementary Material" means the accompanying scripts used to define, run, load, benchmark or evaluate the Qodo Model, and used to prepare data for training or evaluation, if any. This includes any accompanying documentation, tutorials, examples, etc, if any.
(g) "Distribution" means any transmission, reproduction, publication or other sharing of the Qodo Model or Derivatives of the Qodo Model to a third party, including providing the Qodo Model as a hosted or cloud service made available by electronic or other remote means - e.g. API-based or web-access.
(h) "Licensor", "Qodo" or "QodoAI" means Codium Ltd. (dba Qodo), or any corporate affiliate of Qodo authorized by it that is granting this License to You. 
(i) "You" (or "Your") means an individual or legal entity exercising permissions granted by this License and/or making use of the Qodo Model for whichever purpose and in any field of use, including commercial usage of the Qodo Model in an end-use application - e.g. chatbot, translator, code generator. If You are accepting this License on behalf of a company or another legal entity, you represent that You have the authority to bind such legal entity to this License. 
(j) "Third Parties" means individuals or legal entities that are not under common control with Licensor or You.
(k) "Contribution" means any work of authorship, including the original version of the Qodo Model and any modifications or additions to that Model or Derivatives of the Qodo Model thereof, that is intentionally submitted to Licensor for inclusion in the Qodo Model by the copyright owner or by an individual or legal entity authorized to submit on behalf of the copyright owner. For the purposes of this definition, "submitted" means any form of electronic, verbal, or written communication sent to the Licensor or its representatives, including but not limited to communication on electronic mailing lists, source code control systems, and issue tracking systems that are managed by, or on behalf of, the Licensor for the purpose of discussing and improving the Qodo Model, but excluding communication that is conspicuously marked or otherwise designated in writing by the copyright owner as "Not a Contribution."
(l) "Contributor" means Licensor and any individual or legal entity on behalf of whom a Contribution has been received by Licensor and subsequently incorporated within the Qodo Model.
Section II: INTELLECTUAL PROPERTY RIGHTS
Both copyright and patent grants apply to the Qodo Model, Derivatives of the Qodo Model and Complementary Material. The Qodo Model and Derivatives of the Qodo Model are subject to additional terms as described in Section III.
2. Grant of Copyright License. Subject to the terms and conditions of this License, each Contributor hereby grants to You a perpetual, worldwide, non-exclusive, no-charge, royalty-free, copyright license to reproduce, prepare, publicly display, publicly perform, sublicense, and distribute the Complementary Material, the Qodo Model, and Derivatives of the Qodo Model.
3. Grant of Patent License. Subject to the terms and conditions of this License and where and as applicable, each Contributor hereby grants to You a perpetual, worldwide, non-exclusive, no-charge, royalty-free, (except as stated in this paragraph) patent license to make, have made, use, offer to sell, sell, import, and otherwise transfer the Qodo Model and the Complementary Material, where such license applies only to those patent claims licensable by such Contributor that are necessarily infringed by their Contribution(s) alone or by combination of their Contribution(s) with the Qodo Model to which such Contribution(s) was submitted. 
4. Termination for IP Claims. If You institute litigation against any entity (including a cross-claim or counterclaim in a lawsuit) alleging that the Qodo Model and/or Complementary Material or a Contribution incorporated within the Qodo Model and/or Complementary Material constitutes direct or contributory intellectual rights (including copyright or patent) infringement, then any licenses granted to You under this License for the Qodo Model and/or Derivatives shall terminate as of the date such litigation is asserted or filed.
       Section III: CONDITIONS OF USAGE, DISTRIBUTION AND REDISTRIBUTION
5. Distribution and Redistribution. You may host for Third Parties remote access purposes (e.g. software-as-a-service), reproduce and distribute copies of the Qodo Model or Derivatives of the Qodo Model thereof in any medium, with or without modifications, provided that You meet the following conditions:
a. Use-based restrictions as referenced in paragraph 5 MUST be included as an enforceable provision by You in any type of legal agreement (e.g. a license, customer or subscription agreement) governing the use and/or Distribution of the Qodo Model or Derivatives of the Qodo Model, and You shall give notice to subsequent users You Distribute to, that the Qodo Model or Derivatives of the Qodo Model are subject to paragraph 5. This provision does not apply to the use of Complementary Material.
b. You must give any Third Party recipients of the Qodo Model or Derivatives of the Qodo Model a copy of this License;
   c. You must cause any modified files to carry prominent notices stating that You changed the files;
d. You must retain all copyright, patent, trademark, and attribution notices excluding those notices that do not pertain to any part of the Qodo Model, Derivatives of the Qodo Model.

You may add Your own copyright statement to Your modifications and may provide additional or different license terms and conditions - respecting paragraph 4.a. - for use, reproduction, or Distribution of Your modifications, or for any such Derivatives of the Qodo Model as a whole, provided Your use, reproduction, and Distribution of the Qodo Model otherwise complies with the conditions stated in this License.
6. Use-based restrictions. The restrictions set forth in Attachment A are considered use-based restrictions. Therefore You cannot use the Qodo Model and the Derivatives of the Qodo Model for the specified restricted uses. You may use the Qodo Model subject to this License, including only for lawful purposes and in accordance with the License. Use may include creating any content with, finetuning, distillation, updating, running, training, evaluating and/or reparametrizing the Qodo Model, provided that if You use the Qodo Model, the Derivatives or Complementary Materials to create, train, fine tune, or otherwise improve an AI model, which is distributed or otherwise made available, You must include "Qodo" at the beginning of any such AI model's name . You shall require all of Your users who use the Qodo Model or a Derivative of the Qodo Model to comply with the terms of this paragraph (paragraph 5).
7. The Output You Generate. Except as set forth herein, Licensor claims no rights in the Output You generate using the Qodo Model. You are accountable for the Output you generate and its subsequent uses. No use of the output can contravene any provision as stated in the License.
Section IV: OTHER PROVISIONS
8. Updates and Runtime Restrictions. To the maximum extent permitted by law, Licensor reserves the right to restrict (remotely or otherwise) usage of the Qodo Model in violation of this License, update the Qodo Model through electronic means, or modify the Output of the Qodo Model based on updates. You shall undertake reasonable efforts to use the latest version of the Qodo Model.
9. Trademarks and related. Nothing in this License permits You to make use of Licensors' trademarks, trade names, logos or to otherwise suggest endorsement or misrepresent the relationship between the parties; and any rights not expressly granted herein are reserved by the Licensors.
10. Disclaimer of Warranty. Unless required by applicable law or agreed to in writing, Licensor provides the Qodo Model and the Complementary Material (and each Contributor provides its Contributions) on an "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied, including, without limitation, any warranties or conditions of TITLE, NON-INFRINGEMENT, MERCHANTABILITY, or FITNESS FOR A PARTICULAR PURPOSE. You are solely responsible for determining the appropriateness of using or redistributing the Qodo Model, Derivatives of the Qodo Model, and the Complementary Material and assume any risks associated with Your exercise of permissions under this License.
11. Limitation of Liability. In no event and under no legal theory, whether in tort (including negligence), contract, or otherwise, unless required by applicable law (such as deliberate and grossly negligent acts) or agreed to in writing, shall any Contributor (including Licensor) be liable to You for damages, including any direct, indirect, special, incidental, or consequential damages of any character arising as a result of this License or out of the use or inability to use the Qodo Model and the Complementary Material (including but not limited to damages for loss of goodwill, work stoppage, computer or model failure or malfunction, or any and all other commercial damages or losses), even if such Contributor has been advised of the possibility of such damages. To the extent such limitation of direct damages is restricted under the laws of Your jurisdiction, then in respect of such jurisdiction Contributor's aggregate liability under, arising out of or otherwise in connection with this License shall be capped at $100. 
12.  Indemnity. You will indemnify, defend, and hold harmless Qodo, its affiliates, and their respective shareholders, resellers, vendors, directors, employees and agents from and against all liabilities, damages, and costs (including reasonable attorneys' fees) arising out of any claim, demand, suit or proceeding by a third party arising out of or related to your use of or distribution of the Qodo Model, the Derivatives or Output.
13. Accepting Warranty or Additional Liability. While redistributing the Qodo Model, the Derivatives of the Qodo Model and the Complementary Material thereof, You may choose to offer, and charge a fee for, acceptance of support, warranty, indemnity, or other liability obligations and/or rights consistent with this License. However, in accepting such obligations, You may act only on Your own behalf and on Your sole responsibility, not on behalf of any other Contributor, and only if You agree to indemnify, defend, and hold each Contributor harmless for any liability incurred by, or claims asserted against, such Contributor by reason of your accepting any such warranty or additional liability.
14. Severability. If any provision of this License is held to be invalid, illegal or unenforceable, the remaining provisions shall be unaffected thereby and remain valid as if such provision had not been set forth herein.
15. Amendments. Qodo may update, revise or amend this License, with or without notice, at its sole discretion, including to comply with regulatory requirements and in accordance with developments in the AI field, and will post such updated version on Qodo's website and/or 3rd party code repository website(s) and/or platform(s) where the Qodo Models are made available. Qodo encourages You to regularly review these. The last revision will be reflected in the "Last Updated" heading. Your continued use of the Qodo Models, Complementary Materials and Derivatives following any such amendment will be considered your consent to the updated License terms, and to the extent You disagree with the amendment, You must cease your use and distribution of the Qodo Models, the Complementary Materials and any Derivative thereof. 
END OF TERMS AND CONDITIONS


Attachment A
Use Restrictions
You agree not to use the Qodo Model or Derivatives of the Qodo Model:
(a) In any way that violates any applicable national, federal, state, local or international law or regulation;
(b) For the purpose of exploiting, harming or attempting to exploit or harm minors in any way;
(c) To generate or disseminate verifiably false information and/or content with the purpose of harming others;
(d) To generate or disseminate personal identifiable information that can be used to harm an individual;
(e) To generate or disseminate information and/or content (e.g. images, code, posts, articles), and place the information and/or content in any context (e.g. bot generating tweets) without expressly and intelligibly disclaiming that the information and/or content is machine generated;
(f) To defame, disparage or otherwise harass others;
(g) To impersonate or attempt to impersonate (e.g. deepfakes) others without their consent;
(h) For fully automated decision making that adversely impacts an individual's legal rights or otherwise creates or modifies a binding, enforceable obligation;
(i) For any use intended to or which has the effect of discriminating against or harming individuals or groups based on online or offline social behavior or known or predicted personal or personality characteristics, or in a manner that is obscene, violent, hateful, racist or discriminatory, pornographic or is otherwise offensive;
(j) To exploit any of the vulnerabilities of a specific group of persons based on their age, social, physical or mental characteristics, in order to materially distort the behavior of a person pertaining to that group in a manner that causes or is likely to cause that person or another person physical or psychological harm;
(k) For any use intended to or which has the effect of discriminating against individuals or groups based on legally protected characteristics or categories;
(l) To provide medical advice and medical results interpretation;
(m) To generate or disseminate information for the purpose to be used for administration of justice, law enforcement, immigration or asylum processes, such as predicting an individual will commit fraud/crime commitment (e.g. by text profiling, drawing causal relationships between assertions made in documents, indiscriminate and arbitrarily-targeted use).
(n) To infringe, violate or misappropriate any patent, trademark, trade secret, copyright, or other intellectual property or other proprietary rights of any other person.
(o) To transmit or otherwise makes available any malicious code, including any virus, worm, trojan horse, time bomb, web bug, spyware, or any other malicious or harmful computer code, library, file, or program.



```

### Model card: License section (verbatim)

```text
[QodoAI-Open-RAIL-M](https://www.qodo.ai/open-rail-m-license/)
<!--
```

## Family `tencent/hunyuanvideo-foley`

- Representative repo: https://huggingface.co/tencent/HunyuanVideo-Foley (1,342 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: https://huggingface.co/tencent/HunyuanVideo-Foley/blob/main/LICENSE
- Gated: no

### `LICENSE` (verbatim)
Source: https://huggingface.co/tencent/HunyuanVideo-Foley/blob/main/LICENSE

```text
TENCENT HUNYUAN COMMUNITY LICENSE AGREEMENT
Tencent HunyuanVideo-Foley Release Date: August 28, 2025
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
j.	“Tencent Hunyuan” shall mean the large language models, text/image/video/audio/3D generation models, and multimodal large language models and their software and algorithms, including trained model weights, parameters (including optimizer states), machine-learning model code, inference-enabling code, training-enabling code, fine-tuning enabling code and other elements of the foregoing made publicly available by Us, including, without limitation to, Tencent HunyuanVideo-Foley released at [https://github.com/Tencent-Hunyuan/HunyuanVideo-Foley].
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

### `NOTICE` (verbatim)
Source: https://huggingface.co/tencent/HunyuanVideo-Foley/blob/main/NOTICE

```text
Usage and Legal Notices:

Tencent is pleased to support the open source community by making Tencent HunyuanVideo-Foley available.

Copyright (C) 2025 Tencent. All rights reserved. 

Tencent HunyuanVideo-Foley is licensed under TENCENT HUNYUAN COMMUNITY LICENSE AGREEMENT, which can be found in this repository called "LICENSE", except for the third-party components listed below. Tencent HunyuanVideo-Foley does not impose any additional limitations beyond what is outlined in the respective licenses of these third-party components. Users must comply with all terms and conditions of original licenses of these third-party components and must ensure that the usage of the third party components adheres to all relevant laws and regulations. 

For avoidance of doubts, Tencent HunyuanVideo-Foley means the large language models and their software and algorithms, including trained model weights, parameters (including optimizer states), machine-learning model code, inference-enabling code, training-enabling code, fine-tuning enabling code and other elements of the foregoing made publicly available by Tencent in accordance with the TENCENT HUNYUAN COMMUNITY LICENSE AGREEMENT.


Other dependencies and licenses:


Open Source Software Licensed under the MIT License:
--------------------------------------------------------------------
1. syncformer
Copyright (c) 2024 Vladimir Iashin


Terms of the MIT License:
--------------------------------------------------------------------
Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the "Software"), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.
```

## Family `kkt94/llama-v-jepa-lm-llama3.2`

- Representative repo: https://huggingface.co/kkt94/Llama-V-JEPA-LM-Llama3.2-1B (991 downloads)
- Other repos: kkt94/Llama-V-JEPA-LM-Llama3.2-3B
- HF license tags in family: llama3.2
- Current atlas tier (pre-audit): E
- Card license_link: https://www.llama.com/llama3_2/license/
- Gated: no

### `LICENSE` (verbatim)
Source: https://huggingface.co/kkt94/Llama-V-JEPA-LM-Llama3.2-1B/blob/main/LICENSE

```text
LLAMA 3.2 COMMUNITY LICENSE AGREEMENT
Llama 3.2 Version Release Date: September 25, 2024

“Agreement” means the terms and conditions for use, reproduction, distribution 
and modification of the Llama Materials set forth herein.

“Documentation” means the specifications, manuals and documentation accompanying Llama 3.2
distributed by Meta at https://llama.meta.com/doc/overview.

“Licensee” or “you” means you, or your employer or any other person or entity (if you are 
entering into this Agreement on such person or entity’s behalf), of the age required under
applicable laws, rules or regulations to provide legal consent and that has legal authority
to bind your employer or such other person or entity if you are entering in this Agreement
on their behalf.

“Llama 3.2” means the foundational large language models and software and algorithms, including
machine-learning model code, trained model weights, inference-enabling code, training-enabling code,
fine-tuning enabling code and other elements of the foregoing distributed by Meta at 
https://www.llama.com/llama-downloads.

“Llama Materials” means, collectively, Meta’s proprietary Llama 3.2 and Documentation (and 
any portion thereof) made available under this Agreement.

“Meta” or “we” means Meta Platforms Ireland Limited (if you are located in or, 
if you are an entity, your principal place of business is in the EEA or Switzerland) 
and Meta Platforms, Inc. (if you are located outside of the EEA or Switzerland). 


By clicking “I Accept” below or by using or distributing any portion or element of the Llama Materials,
you agree to be bound by this Agreement.


1. License Rights and Redistribution.

    a. Grant of Rights. You are granted a non-exclusive, worldwide, 
non-transferable and royalty-free limited license under Meta’s intellectual property or other rights 
owned by Meta embodied in the Llama Materials to use, reproduce, distribute, copy, create derivative works 
of, and make modifications to the Llama Materials.  

    b. Redistribution and Use.  

        i. If you distribute or make available the Llama Materials (or any derivative works thereof), 
or a product or service (including another AI model) that contains any of them, you shall (A) provide
a copy of this Agreement with any such Llama Materials; and (B) prominently display “Built with Llama”
on a related website, user interface, blogpost, about page, or product documentation. If you use the
Llama Materials or any outputs or results of the Llama Materials to create, train, fine tune, or
otherwise improve an AI model, which is distributed or made available, you shall also include “Llama”
at the beginning of any such AI model name.

        ii. If you receive Llama Materials, or any derivative works thereof, from a Licensee as part
of an integrated end user product, then Section 2 of this Agreement will not apply to you. 

        iii. You must retain in all copies of the Llama Materials that you distribute the 
following attribution notice within a “Notice” text file distributed as a part of such copies: 
“Llama 3.2 is licensed under the Llama 3.2 Community License, Copyright © Meta Platforms,
Inc. All Rights Reserved.”

        iv. Your use of the Llama Materials must comply with applicable laws and regulations
(including trade compliance laws and regulations) and adhere to the Acceptable Use Policy for
the Llama Materials (available at https://www.llama.com/llama3_2/use-policy), which is hereby 
incorporated by reference into this Agreement.
  
2. Additional Commercial Terms. If, on the Llama 3.2 version release date, the monthly active users
of the products or services made available by or for Licensee, or Licensee’s affiliates, 
is greater than 700 million monthly active users in the preceding calendar month, you must request 
a license from Meta, which Meta may grant to you in its sole discretion, and you are not authorized to
exercise any of the rights under this Agreement unless or until Meta otherwise expressly grants you such rights.

3. Disclaimer of Warranty. UNLESS REQUIRED BY APPLICABLE LAW, THE LLAMA MATERIALS AND ANY OUTPUT AND 
RESULTS THEREFROM ARE PROVIDED ON AN “AS IS” BASIS, WITHOUT WARRANTIES OF ANY KIND, AND META DISCLAIMS
ALL WARRANTIES OF ANY KIND, BOTH EXPRESS AND IMPLIED, INCLUDING, WITHOUT LIMITATION, ANY WARRANTIES
OF TITLE, NON-INFRINGEMENT, MERCHANTABILITY, OR FITNESS FOR A PARTICULAR PURPOSE. YOU ARE SOLELY RESPONSIBLE
FOR DETERMINING THE APPROPRIATENESS OF USING OR REDISTRIBUTING THE LLAMA MATERIALS AND ASSUME ANY RISKS ASSOCIATED
WITH YOUR USE OF THE LLAMA MATERIALS AND ANY OUTPUT AND RESULTS.

4. Limitation of Liability. IN NO EVENT WILL META OR ITS AFFILIATES BE LIABLE UNDER ANY THEORY OF LIABILITY, 
WHETHER IN CONTRACT, TORT, NEGLIGENCE, PRODUCTS LIABILITY, OR OTHERWISE, ARISING OUT OF THIS AGREEMENT, 
FOR ANY LOST PROFITS OR ANY INDIRECT, SPECIAL, CONSEQUENTIAL, INCIDENTAL, EXEMPLARY OR PUNITIVE DAMAGES, EVEN 
IF META OR ITS AFFILIATES HAVE BEEN ADVISED OF THE POSSIBILITY OF ANY OF THE FOREGOING.

5. Intellectual Property.

    a. No trademark licenses are granted under this Agreement, and in connection with the Llama Materials, 
neither Meta nor Licensee may use any name or mark owned by or associated with the other or any of its affiliates, 
except as required for reasonable and customary use in describing and redistributing the Llama Materials or as 
set forth in this Section 5(a). Meta hereby grants you a license to use “Llama” (the “Mark”) solely as required 
to comply with the last sentence of Section 1.b.i. You will comply with Meta’s brand guidelines (currently accessible 
at https://about.meta.com/brand/resources/meta/company-brand/). All goodwill arising out of your use of the Mark 
will inure to the benefit of Meta.

    b. Subject to Meta’s ownership of Llama Materials and derivatives made by or for Meta, with respect to any
    derivative works and modifications of the Llama Materials that are made by you, as between you and Meta,
    you are and will be the owner of such derivative works and modifications.

    c. If you institute litigation or other proceedings against Meta or any entity (including a cross-claim or
    counterclaim in a lawsuit) alleging that the Llama Materials or Llama 3.2 outputs or results, or any portion
    of any of the foregoing, constitutes infringement of intellectual property or other rights owned or licensable
    by you, then any licenses granted to you under this Agreement shall terminate as of the date such litigation or
    claim is filed or instituted. You will indemnify and hold harmless Meta from and against any claim by any third
    party arising out of or related to your use or distribution of the Llama Materials.

6. Term and Termination. The term of this Agreement will commence upon your acceptance of this Agreement or access
to the Llama Materials and will continue in full force and effect until terminated in accordance with the terms
and conditions herein. Meta may terminate this Agreement if you are in breach of any term or condition of this
Agreement. Upon termination of this Agreement, you shall delete and cease use of the Llama Materials. Sections 3,
4 and 7 shall survive the termination of this Agreement. 

7. Governing Law and Jurisdiction. This Agreement will be governed and construed under the laws of the State of 
California without regard to choice of law principles, and the UN Convention on Contracts for the International
Sale of Goods does not apply to this Agreement. The courts of California shall have exclusive jurisdiction of
any dispute arising out of this Agreement. 
```

### `LICENSE_VJEPA2` (verbatim)
Source: https://huggingface.co/kkt94/Llama-V-JEPA-LM-Llama3.2-1B/blob/main/LICENSE_VJEPA2

```text
MIT License

Copyright (c) Meta Platforms, Inc. and affiliates.

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

### `NOTICE` (verbatim)
Source: https://huggingface.co/kkt94/Llama-V-JEPA-LM-Llama3.2-1B/blob/main/NOTICE

```text
Llama 3.2 is licensed under the Llama 3.2 Community License, Copyright © Meta Platforms, Inc. All Rights Reserved.

```

### Model card: License section (verbatim)

```text
This model combines components under the following licences:

- **Language model: Llama 3.2 Community License.** The language-model weights and tokenizer are a fine-tuned derivative of [Llama-3.2-1B-Instruct](https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct) (Llama Materials), governed by the [Llama 3.2 Community License](https://www.llama.com/llama3_2/license/) (`LICENSE`) and the [Llama 3.2 Acceptable Use Policy](https://www.llama.com/llama3_2/use-policy/) (`USE_POLICY.md`). Llama 3.2 is licensed under the Llama 3.2 Community License, Copyright © Meta Platforms, Inc. All Rights Reserved. (`NOTICE`)
- **Video encoder: MIT License.** The encoder weights are the V-JEPA 2.1 ViT-L checkpoint distilled from ViT-G, `vjepa2_1_vitl_dist_vitG_384.pt` released by Meta with [facebookresearch/vjepa2](https://github.com/facebookresearch/vjepa2) (MIT, `LICENSE_VJEPA2`), unchanged (frozen). `vjepa2_1_encoder.py` is adapted from that repository under the MIT License.
- **Bridge weights and model code** are distributed together with, and subject to, the Llama 3.2 Community License as part of this Llama derivative.
- **Training datasets** remain under their own terms (see [Training data](#training-data)).
```

## Family `bigscience/bloomz-1b7`

- Representative repo: https://huggingface.co/bigscience/bloomz-1b7 (1,339 downloads)
- Other repos: none
- HF license tags in family: bigscience-bloom-rail-1.0
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `nineninesix/kani-tts`

- Representative repo: https://huggingface.co/nineninesix/kani-tts-400m-ky (1,328 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: https://www.liquid.ai/lfm-license
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `stabilityai/stablelm-2`

- Representative repo: https://huggingface.co/stabilityai/stablelm-2-12b (732 downloads)
- Other repos: stabilityai/stablelm-2-12b-chat
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

### `LICENSE.md` (verbatim)
Source: https://huggingface.co/stabilityai/stablelm-2-12b/blob/main/LICENSE.md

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

