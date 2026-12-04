# License batch 44 (2026-12-04)

> For each model family below, classify into tiers A-E per 03_license_tiers.md (strict policy: debatable cases take the more conservative tier with a treatment_note). For each, output YAML: family, license_name, tier, conditions (list: mau_cap, attribution, naming_restriction, aup, maas_restriction, region_exclusion, output_use_restriction, copyleft_scope, non_commercial), the verbatim clause (<= 2 sentences) driving each condition, effective use-case verdicts (internal_tool, saas, on_device, finetune_redistribute, api_resale: allowed / conditional / prohibited / unclear), treatment_note, and confidence. Mark anything ambiguous E.

## Family `nvidia/diar-streaming-sortformer-4spk-v2.1`

- Representative repo: https://huggingface.co/nvidia/diar_streaming_sortformer_4spk-v2.1 (20,006 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `pritamdeka/biobert-mnli-snli-scinli-scitail-mednli-stsb`

- Representative repo: https://huggingface.co/pritamdeka/BioBERT-mnli-snli-scinli-scitail-mednli-stsb (19,861 downloads)
- Other repos: none
- HF license tags in family: cc-by-nc-3.0
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `breezeblue/breeze-tts-2`

- Representative repo: https://huggingface.co/BreezeBlue/Breeze-TTS-2 (19,462 downloads)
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

## Family `lovis93/testllm`

- Representative repo: https://huggingface.co/lovis93/testllm (19,222 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: LICENSE.md
- Gated: no

### `LICENSE.md` (verbatim)
Source: https://huggingface.co/lovis93/testllm/blob/main/LICENSE.md

```text
**FLUX.1 \[dev\] Non-Commercial License** 

Black Forest Labs, Inc. (“**we**” or “**our**” or “**Company**”) is pleased to make available the weights, parameters and inference code for the FLUX.1 \[dev\] Model (as defined below) freely available for your non-commercial and non-production use as set forth in this FLUX.1 \[dev\] Non-Commercial License (“**License**”).  The “**FLUX.1 \[dev\] Model**” means the FLUX.1 \[dev\] text-to-image AI model and its elements which includes algorithms, software, checkpoints, parameters, source code (inference code, evaluation code, and if applicable, fine-tuning code) and any other materials associated with the FLUX.1 \[dev\] AI model made available by Company under this License, including if any, the technical documentation, manuals and instructions for the use and operation thereof (collectively, “**FLUX.1 \[dev\] Model**”). 

By downloading, accessing, use, Distributing (as defined below), or creating a Derivative (as defined below) of the FLUX.1 \[dev\] Model, you agree to the terms of this License. If you do not agree to this License, then you do not have any rights to access, use, Distribute or create a Derivative of the FLUX.1 \[dev\] Model and you must immediately cease using the FLUX.1 \[dev\] Model. If you are agreeing to be bound by the terms of this License on behalf of your employer or other entity, you represent and warrant to us that you have full legal authority to bind your employer or such entity to this License. If you do not have the requisite authority, you may not accept the License or access the FLUX.1 \[dev\] Model on behalf of your employer or other entity.

1. **Definitions**. Capitalized terms used in this License but not defined herein have the following meanings:

   1. “**Derivative**”  means any (i) modified version of the FLUX.1 \[dev\] Model (including but not limited to any customized or fine-tuned version thereof), (ii) work based on the FLUX.1 \[dev\] Model, or (iii) any other derivative work thereof. For the avoidance of doubt, Outputs are not considered Derivatives under this License. 

   1. “**Distribution**” or “**Distribute**” or “**Distributing**” means providing or making available, by any means, a copy of the FLUX.1 \[dev\] Models and/or the Derivatives as the case may be. 

   1. “**Non-Commercial Purpose**” means any of the following uses, but only so far as you do not receive any direct or indirect payment arising from the use of the model or its output: (i) personal use for research, experiment, and testing for the benefit of public knowledge, personal study, private entertainment, hobby projects, or otherwise not directly or indirectly connected to any commercial activities, business operations, or employment responsibilities; (ii) use by commercial or for-profit entities for testing, evaluation, or non-commercial research and development in a non-production environment, (iii) use by any charitable organization for charitable purposes, or for testing or evaluation. For clarity, use for revenue-generating activity or direct interactions with or impacts on end users, or use to train, fine tune or distill other models for commercial use is not a Non-Commercial purpose.

   1. “**Outputs**” means any content generated by the operation of the FLUX.1 \[dev\] Models or the Derivatives from a prompt (i.e., text instructions) provided by users. For the avoidance of doubt, Outputs do not include any components of a FLUX.1 \[dev\] Models, such as any fine-tuned versions of the FLUX.1 \[dev\] Models, the weights, or parameters. 

   1.   “**you**” or “**your**” means the individual or entity entering into this License with Company.

1. **License Grant**.

   1. License. Subject to your compliance with this License, Company grants you a non-exclusive, worldwide, non-transferable, non-sublicensable, revocable, royalty free and limited license to access, use, create Derivatives of, and Distribute the FLUX.1 \[dev\] Models solely for your Non-Commercial Purposes. The foregoing license is personal to you, and you may not assign or sublicense this License or any other rights or obligations under this License without Company’s prior written consent; any such assignment or sublicense will be void and will automatically and immediately terminate this License.  Any restrictions set forth herein in regarding the FLUX.1 \[dev\] Model also applies to any Derivative you create or that are created on your behalf.

   1. Non-Commercial Use Only.  You may only access, use, Distribute, or creative Derivatives of or the FLUX.1 \[dev\] Model or Derivatives for Non-Commercial Purposes.  If You want to use a FLUX.1 \[dev\] Model a Derivative for any purpose that is not expressly authorized under this License, such as for a commercial activity, you must request a license from Company, which Company may grant to you in Company’s sole discretion and which additional use may be subject to a fee, royalty or other revenue share. Please contact Company at the following e-mail address if you want to discuss such a license: info@blackforestlabs.ai. 

   1. Reserved Rights. The grant of rights expressly set forth in this License are the complete grant of rights to you in the FLUX.1 \[dev\] Model, and no other licenses are granted, whether by waiver, estoppel, implication, equity or otherwise. Company and its licensors reserve all rights not expressly granted by this License. 

   1. Outputs. We claim no ownership rights in and to the Outputs. You are solely responsible for the Outputs you generate and their subsequent uses in accordance with this License.  You may use Output for any purpose (including for commercial purposes), except as expressly prohibited herein.  You may not use the Output to train, fine-tune or distill a model that is competitive with the FLUX.1 \[dev\] Model.

1. **Distribution**. Subject to this License, you may Distribute copies of the FLUX.1 \[dev\] Model and/or Derivatives made by you, under the following conditions: 

   1. you must make available a copy of this License to third-party recipients of the FLUX.1 \[dev\] Models and/or Derivatives you Distribute, and specify that any rights to use the FLUX.1 \[dev\] Models and/or Derivatives shall be directly granted by Company to said third-party recipients pursuant to this License; 

   1. you must make prominently display the following notice alongside the Distribution of the FLUX.1 \[dev\] Model or Derivative (such as via a “Notice” text file distributed as part of such FLUX.1 \[dev\] Model or Derivative) (the “**Attribution Notice**”): 

      “The FLUX.1 \[dev\] Model is licensed by Black Forest Labs. Inc. under the FLUX.1 \[dev\] Non-Commercial License. Copyright Black Forest Labs. Inc. 

      IN NO EVENT SHALL BLACK FOREST LABS, INC. BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH USE OF THIS MODEL.”

   1. in the case of Distribution of Derivatives made by you, you must also include in the Attribution Notice a statement that you have modified the applicable FLUX.1 \[dev\] Model; and

   1. in the case of Distribution of Derivatives made by you, any terms and conditions you impose on any third-party recipients relating to Derivatives made by or for you shall neither limit such third-party recipients’ use of the FLUX.1 \[dev\] Model or any Derivatives made by or for Company in accordance with this License nor conflict with any of its terms and conditions. 

   1. In the case of Distribution of Derivatives made by you, you must not misrepresent or imply, through any means, that the Derivatives made by or for you and/or any modified version of the FLUX.1 \[dev\] Model you Distribute under your name and responsibility is an official product of the Company or has been endorsed, approved or validated by the Company, unless you are authorized by Company to do so in writing.

1. **Restrictions**.  You will not, and will not permit, assist or cause any third party to 

   1. use, modify, copy, reproduce, create Derivatives of, or Distribute the FLUX.1 \[dev\] Model (or any Derivative thereof, or any data produced by the FLUX.1 \[dev\] Model), in whole or in part, for (i) any commercial or production purposes, (ii) military purposes, (iii) purposes of surveillance, including any research or development relating to surveillance, (iv) biometric processing, (v) in any manner that infringes, misappropriates, or otherwise violates any third-party rights, or (vi) in any manner that violates any applicable law and violating any privacy or security laws, rules, regulations, directives, or governmental requirements (including the General Data Privacy Regulation (Regulation (EU) 2016/679), the California Consumer Privacy Act, and any and all laws governing the processing of biometric information), as well as all amendments and successor laws to any of the foregoing;

   1. alter or remove copyright and other proprietary notices which appear on or in any portion of the FLUX.1 \[dev\] Model;

   1. utilize any equipment, device, software, or other means to circumvent or remove any security or protection used by Company in connection with the FLUX.1 \[dev\] Model, or to circumvent or remove any usage restrictions, or to enable functionality disabled by FLUX.1 \[dev\] Model; or

   1. offer or impose any terms on the FLUX.1 \[dev\] Model that alter, restrict, or are inconsistent with the terms of this License.

   1. violate any applicable U.S. and non-U.S. export control and trade sanctions laws (“**Export Laws**”) in connection with your use or Distribution of any FLUX.1 \[dev\] Model;

   1. directly or indirectly Distribute, export, or otherwise transfer FLUX.1 \[dev\] Model  (a) to any individual, entity, or country prohibited by Export Laws; (b) to anyone on U.S. or non-U.S. government restricted parties lists; or (c) for any purpose prohibited by Export Laws, including nuclear, chemical or biological weapons, or missile technology applications; 3\) use or download FLUX.1 \[dev\] Model if you or they are  (a) located in a comprehensively sanctioned jurisdiction, (b) currently listed on any U.S. or non-U.S. restricted parties list, or (c) for any purpose prohibited by Export Laws; and (4) will not disguise your location through IP proxying or other methods.

1. **DISCLAIMERS**.  THE FLUX.1 \[dev\] MODEL IS PROVIDED “AS IS” AND “WITH ALL FAULTS” WITH NO WARRANTY OF ANY KIND, EXPRESS OR IMPLIED. COMPANY EXPRESSLY DISCLAIMS ALL REPRESENTATIONS AND WARRANTIES, EXPRESS OR IMPLIED, WHETHER BY STATUTE, CUSTOM, USAGE OR OTHERWISE AS TO ANY MATTERS RELATED TO THE FLUX.1 \[dev\] MODEL, INCLUDING BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE, TITLE, SATISFACTORY QUALITY, OR NON-INFRINGEMENT. COMPANY MAKES NO WARRANTIES OR REPRESENTATIONS THAT THE FLUX.1 \[dev\] MODEL WILL BE ERROR FREE OR FREE OF VIRUSES OR OTHER HARMFUL COMPONENTS, OR PRODUCE ANY PARTICULAR RESULTS.

1. **LIMITATION OF LIABILITY**.  TO THE FULLEST EXTENT PERMITTED BY LAW, IN NO EVENT WILL COMPANY BE LIABLE TO YOU OR YOUR EMPLOYEES, AFFILIATES, USERS, OFFICERS OR DIRECTORS (A) UNDER ANY THEORY OF LIABILITY, WHETHER BASED IN CONTRACT, TORT, NEGLIGENCE, STRICT LIABILITY, WARRANTY, OR OTHERWISE UNDER THIS LICENSE, OR (B) FOR ANY INDIRECT, CONSEQUENTIAL, EXEMPLARY, INCIDENTAL, PUNITIVE OR SPECIAL DAMAGES OR LOST PROFITS, EVEN IF COMPANY HAS BEEN ADVISED OF THE POSSIBILITY OF SUCH DAMAGES. THE FLUX.1 \[dev\] MODEL, ITS CONSTITUENT COMPONENTS, AND ANY OUTPUT (COLLECTIVELY, “MODEL MATERIALS”) ARE NOT DESIGNED OR INTENDED FOR USE IN ANY APPLICATION OR SITUATION WHERE FAILURE OR FAULT OF THE MODEL MATERIALS COULD REASONABLY BE ANTICIPATED TO LEAD TO SERIOUS INJURY OF ANY PERSON, INCLUDING POTENTIAL DISCRIMINATION OR VIOLATION OF AN INDIVIDUAL’S PRIVACY RIGHTS, OR TO SEVERE PHYSICAL, PROPERTY, OR ENVIRONMENTAL DAMAGE (EACH, A “**HIGH-RISK USE**”). IF YOU ELECT TO USE ANY OF THE MODEL MATERIALS FOR A HIGH-RISK USE, YOU DO SO AT YOUR OWN RISK. YOU AGREE TO DESIGN AND IMPLEMENT APPROPRIATE DECISION-MAKING AND RISK-MITIGATION PROCEDURES AND POLICIES IN CONNECTION WITH A HIGH-RISK USE SUCH THAT EVEN IF THERE IS A FAILURE OR FAULT IN ANY OF THE MODEL MATERIALS, THE SAFETY OF PERSONS OR PROPERTY AFFECTED BY THE ACTIVITY STAYS AT A LEVEL THAT IS REASONABLE, APPROPRIATE, AND LAWFUL FOR THE FIELD OF THE HIGH-RISK USE.

1. **INDEMNIFICATION**

   You will indemnify, defend and hold harmless Company and our subsidiaries and affiliates, and each of our respective shareholders, directors, officers, employees, agents, successors, and assigns (collectively, the “**Company Parties**”) from and against any losses, liabilities, damages, fines, penalties, and expenses (including reasonable attorneys’ fees) incurred by any Company Party in connection with any claim, demand, allegation, lawsuit, proceeding, or investigation (collectively, “**Claims**”) arising out of or related to  (a) your access to or use of the FLUX.1 \[dev\] Model (as well as any Output, results or data generated from such access or use), including any High-Risk Use (defined below); (b) your violation of this License; or (c) your violation, misappropriation or infringement of any rights of another (including intellectual property or other proprietary rights and privacy rights). You will promptly notify the Company Parties of any such Claims, and cooperate with Company Parties in defending such Claims. You will also grant the Company Parties sole control of the defense or settlement, at Company’s sole option, of any Claims. This indemnity is in addition to, and not in lieu of, any other indemnities or remedies set forth in a written agreement between you and Company or the other Company Parties.

1. **Termination; Survival**.

   1. This License will automatically terminate upon any breach by you of the terms of this License.

   1. We may terminate this License, in whole or in part, at any time upon notice (including electronic) to you.

   1. If You initiate any legal action or proceedings against Company or any other entity (including a cross-claim or counterclaim in a lawsuit), alleging that the FLUX.1 \[dev\] Model or any Derivative, or any part thereof, infringe upon intellectual property or other rights owned or licensable by you, then any licenses granted to you under this License will immediately terminate as of the date such legal action or claim is filed or initiated.

   1. Upon termination of this License, you must cease all use, access or Distribution of the FLUX.1 \[dev\] Model and any Derivatives.  The following sections survive termination of this License  2(c), 2(d), 4-11.  

1. **Third Party Materials**. The FLUX.1 \[dev\] Model may contain third-party software or other components (including free and open source software) (all of the foregoing, “**Third Party Materials**”), which are subject to the license terms of the respective third-party licensors. Your dealings or correspondence with third parties and your use of or interaction with any Third Party Materials are solely between you and the third party. Company does not control or endorse, and makes no representations or warranties regarding, any Third Party Materials, and your access to and use of such Third Party Materials are at your own risk.

1. **Trademarks**. You have not been granted any trademark license as part of this License and may not use any name or mark associated with Company without the prior written permission of Company, except to the extent necessary to make the reference required in the Attribution Notice as specified above or as is reasonably necessary in describing the FLUX.1 \[dev\] Model and its creators.  

1. **General**. This License will be governed and construed under the laws of the State of Delaware without regard to conflicts of law provisions. If any provision or part of a provision of this License is unlawful, void or unenforceable, that provision or part of the provision is deemed severed from this License, and will not affect the validity and enforceability of any remaining provisions. The failure of Company to exercise or enforce any right or provision of this License will not operate as a waiver of such right or provision. This License does not confer any third-party beneficiary rights upon any other person or entity. This License, together with the Documentation, contains the entire understanding between you and Company regarding the subject matter of this License, and supersedes all other written or oral agreements and understandings between you and Company regarding such subject matter. No change or addition to any provision of this License will be binding unless it is in writing and signed by an authorized representative of both you and Company.


```

### Model card: License section (verbatim)

```text
This model falls under the [`FLUX.1 [dev]` Non-Commercial License](https://huggingface.co/black-forest-labs/FLUX.1-dev/blob/main/LICENSE.md).
```

## Family `lightblue/suzume-llama-3`

- Representative repo: https://huggingface.co/lightblue/suzume-llama-3-8B-multilingual (9,908 downloads)
- Other repos: lightblue/suzume-llama-3-8B-multilingual-orpo-borda-half
- HF license tags in family: cc-by-nc-4.0, other
- Current atlas tier (pre-audit): D, E
- Card license_link: https://huggingface.co/meta-llama/Meta-Llama-3-8B-Instruct/raw/main/LICENSE
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `dphn/dolphin-2.9.1-llama-3`

- Representative repo: https://huggingface.co/dphn/dolphin-2.9.1-llama-3-8b (9,610 downloads)
- Other repos: dphn/dolphin-2.9.1-llama-3-70b
- HF license tags in family: llama3, other
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `abacusai/smaug`

- Representative repo: https://huggingface.co/abacusai/Smaug-72B-v0.1 (9,407 downloads)
- Other repos: abacusai/Smaug-34B-v0.1
- HF license tags in family: apache-2.0, other
- Current atlas tier (pre-audit): A, E
- Card license_link: https://github.com/QwenLM/Qwen/blob/main/Tongyi%20Qianwen%20LICENSE%20AGREEMENT
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `seallms/seallm`

- Representative repo: https://huggingface.co/SeaLLMs/SeaLLM-7B-v2.5 (9,385 downloads)
- Other repos: SeaLLMs/SeaLLM-7B-v2
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: https://huggingface.co/SeaLLMs/SeaLLM-13B-Chat/blob/main/LICENSE
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `black-forest-labs/flux.2-dev-nvfp4`

- Representative repo: https://huggingface.co/black-forest-labs/FLUX.2-dev-NVFP4 (18,604 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: https://huggingface.co/black-forest-labs/FLUX.2-dev/blob/main/LICENSE.txt
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `mlabonne/chimerallama-3`

- Representative repo: https://huggingface.co/mlabonne/ChimeraLlama-3-8B-v3 (9,219 downloads)
- Other repos: mlabonne/ChimeraLlama-3-8B-v2
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

