# License batch 37 (2026-12-11)

> For each model family below, classify into tiers A-E per 03_license_tiers.md (strict policy: debatable cases take the more conservative tier with a treatment_note). For each, output YAML: family, license_name, tier, conditions (list: mau_cap, attribution, naming_restriction, aup, maas_restriction, region_exclusion, output_use_restriction, copyleft_scope, non_commercial), the verbatim clause (<= 2 sentences) driving each condition, effective use-case verdicts (internal_tool, saas, on_device, finetune_redistribute, api_resale: allowed / conditional / prohibited / unclear), treatment_note, and confidence. Mark anything ambiguous E.

## Family `lightricks/ltx-2.5-diffusers`

- Representative repo: https://huggingface.co/Lightricks/LTX-2.5-Diffusers (46,405 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: https://github.com/Lightricks/LTX-2/blob/main/LICENSE-2_x
- Gated: yes

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `radixark/qwen3.8`

- Representative repo: https://huggingface.co/RadixArk/Qwen3.8-27B-DSpark (46,337 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `bosonai/higgs-tts-3`

- Representative repo: https://huggingface.co/bosonai/higgs-tts-3-4b (46,102 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: LICENSE
- Gated: no

### `LICENSE` (verbatim, truncated)
Source: https://huggingface.co/bosonai/higgs-tts-3-4b/blob/main/LICENSE

```text
BOSON HIGGS TTS 3 RESEARCH AND NON-COMMERCIAL LICENSE AGREEMENT

Last Updated: July 8, 2026

I. INTRODUCTION

This License Agreement (the "Agreement") is entered into by and between Licensee (as defined below) and Boson AI USA, Inc. ("Boson", "we", or "us"). This Agreement governs Your use, reproduction, distribution, and modification of the Higgs Materials.

This Agreement is intended to allow Research and Non-Commercial use of the Higgs Materials free of charge. Any Commercial use of the Higgs Materials requires a separate written license from Boson. As a limited exception, Boson also grants digital creators a free, royalty-free license to create and publish creative content using the Higgs Materials, including monetized creative content, subject to an attribution requirement, as set forth in Section II-A (Creator Use Grant). For clarity, this Agreement is a research and non-commercial source-available model license and is not an open source license.

The Higgs Materials may incorporate third-party components made available under their own open source licenses. Your obligations under those third-party licenses (including, where applicable, the retention of upstream copyright, patent, trademark, and attribution notices) are addressed in a separate "NOTICE" file accompanying the Higgs Materials and are in addition to Your obligations under this Agreement. This Agreement governs the Higgs Materials and any Derivative Work as a whole.

By clicking "I Accept", or by accessing, using, or distributing any portion or element of the Higgs Materials or any Derivative Work, You agree that You have read, understood, and are bound by the terms of this Agreement. If You are acting on behalf of an entity, You represent that You are authorized to bind that entity, and "You" includes both you and that entity.

II. RESEARCH AND NON-COMMERCIAL USE LICENSE

Subject to the terms of this Agreement, Boson grants You a non-exclusive, worldwide, non-transferable, non-sublicensable, royalty-free, limited license (terminable as set forth in Section IV(h)) under Boson's intellectual property rights embodied in the Higgs Materials to use, reproduce, distribute, copy, create Derivative Works of, and make modifications to the Higgs Materials solely for a Research Purpose or a Non-Commercial Purpose.

"Research Purpose" means academic or scientific advancement that is not primarily intended for commercial advantage or monetary compensation to You or others, including peer-reviewed publication, benchmarking, and reproducibility studies. For clarity, Research Purpose may include non-production benchmarking, evaluation, security testing, and red-teaming by commercial entities, in each case to the extent expressly permitted in Section III.

"Non-Commercial Purpose" means any purpose other than a Research Purpose that is not primarily intended for commercial advantage or monetary compensation, such as personal use (i.e., hobbyist projects) or short-term evaluation and testing.

II-A. CREATOR USE GRANT (FREE FOR DIGITAL CREATORS)

In addition to the license in Section II, and notwithstanding Section III, Boson grants Digital Creators a non-exclusive, worldwide, non-transferable, non-sublicensable, royalty-free, limited license (terminable as set forth in Section IV(h)) under Boson's intellectual property rights embodied in the Higgs Materials to use the Higgs Materials to create, reproduce, publish, distribute, and monetize Creator Content, subject to the terms of this Agreement (including the Use Restrictions in Section IV(b) and the Acceptable Use Policy) and to the Creator Acknowledgment requirement in Section II-A(b).

  a. What is covered. This grant covers using the Higgs Materials to generate audio for creative works — including podcasts, videos, audiobooks, social media posts, and similar creative content — and publishing and monetizing that content on channels You own or control, whether personal or commercial, including ad-supported, sponsored, subscription, or otherwise monetized creator channels.

  b. Creator Acknowledgment (the one requirement). For any Creator Content You publish under this grant, You must acknowledge Boson AI's Higgs Audio in at least one of the following ways:

     (i)  In the audio itself — for example, "This audio was created with Boson AI's Higgs Audio."; or

     (ii) In the accompanying text, displayed prominently together with the content — such as the post body, video description, episode description, or show notes. The acknowledgment must be clearly visible to the audience and must not be hidden or buried at the bottom of the credits or annotations.

     A suggested acknowledgment string is:

        "This audio was created with Boson AI's Higgs Audio — https://www.boson.ai/higgs-audio"

     For Creator Content published under this grant, providing this Creator Acknowledgment satisfies Your attribution obligations under Section IV(a) with respect to that Creator Content. The naming and no-endorsement limitations in Sections IV(a)(iv) and IV(d)(i) continue to apply.

  c. What this grant does not cover. This grant covers creating and publishing Creator Content. It does not cover, and a separate written commercial license from Boson is required for, each of the following:

     (i)   hosting, serving, or otherwise making the Higgs Materials available to others, whether via an API, SaaS offering, plug-in, hosted tool, or end-user application;

     (ii)  redistributing, reselling, sublicensing, or otherwise distributing the Higgs Materials or any Derivative Work, or fine-tuning, distilling, or otherwise creating a Derivative Work for resale or distribution; and

     (iii) embedding or integrating the Higgs Materials in a product, application, or service made available to third parties (including a text-to-speech, voice-generation, dubbing, or content-creation product or service).

     For these uses, please contact Boson at https://boson.ai or contact@boson.ai for a commercial license.

  d. Relationship to other terms. This grant is a limited exception to Section III and does not otherwise expand Your rights. All other terms of this Agreement apply to Your use of the Higgs Materials and Your Creator Content, including the Use Restrictions in Section IV(b) (for example, the prohibitions on non-consensual voice cloning and impersonation, deceptive or fraudulent use, and undisclosed synthetic content where disclosure is required), the representations and warranties in Section IV(c), and the disclaimers and limitations of liability in Sections IV(f) and IV(g). Nothing in this grant relieves You of any consent, disclosure, or labeling obligation under Section IV(b) or applicable law. If any Creator Content or related use falls outside the scope of this grant, it remains subject to Section III and may require a separate commercial license.

III. COMMERCIAL USE

Except as expressly permitted under Section II-A (Creator Use Grant), any use of the Higgs Materials, Derivative Works, or any output generated using the foregoing for a Commercial Purpose requires a separate written license agreement from Boson. No commercial rights are granted under this Agreement except as expressly set forth in Section II-A.

"Commercial Purpose" means any purpose that is primarily intended for or directed toward commercial advantage or monetary compensation to You or others, including but not limited to: (i) production use, hosted use (including via an API, SaaS offering, plug-in, or end-user application), or any use made available to end users outside Your organization; (ii) any use in connection with a product or service for which You charge a fee, sell advertising, or otherwise generate revenue, whether directly or indirectly; (iii) Your or Your Affiliate's internal business or organizational operations beyond limited evaluation as permitted below; and (iv) any use described in Section IV(b)(i) (model training, fine-tuning, distillation, or improvement of non-Boson models), which is independently prohibited by that section absent a separate written agreement with Boson. Notwithstanding the foregoing, the creation, publication, and monetization of Creator Content by a Digital Creator is permitted without a separate commercial license to the extent expressly authorized by, and in compliance with, Section II-A.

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

        "Boson Higgs TTS 3 is licensed under the Boson Higgs TTS 3 Research and Non-Commercial License, Copyright (c) Boson AI USA, Inc. All Rights Reserved.";

  (iii) for public-facing applications or demonstrations, make a reasonable attribution such as:

        "Built with Higgs TTS 3 licensed from Boson AI USA, Inc.";

        For repositories, model cards, papers, reports, or technical documentation, attribution in the README, model card, NOTICE file, or equivalent documentation is sufficient; and

  (iv)  if You create, modify, fine-tune, distill, or otherwise improve any AI model or software using the Higgs Materials and distribute or make it available, You shall state in the model card, documentation, repository description, and distribution page that the model or software is "Derived from Higgs TTS 3, licensed from Boson AI USA, Inc." You shall not use "Higgs TTS 3" (or any confusingly similar name, including without limitation "Higgs TTS 4", "Higgs Pro", or "Boson TTS") as the leading or primary element of Your model or software name, or otherwise in a manner that suggests official status, endorsement by, affiliation with, or successor status to Boson.

For clarity, a Digital Creator publishing Creator Content under Section II-A satisfies its attribution obligations by providing the Creator Acknowledgment described in Section II-A(b), and is not required to reproduce the NOTICE file or Agreement alongside individual items of published Creator Content.

If You create a Derivative Work, You may add Your own attribution notices to the "NOTICE" text file, provided You clearly indicate which attributions apply to the Higgs Materials and state that You changed the Higgs Materials and how You modified them.

b. Use Restrictions.

Your use of the Higgs Materials and any Derivative Work, including any output or results thereof, must comply with all applicable laws and regulations (including Trade Control Laws) and must adhere to the Acceptable Use Policy, which is incorporated by reference into this Agreement. Updates to the Acceptable Use Policy apply prospectively and will not retroactively terminate rights for prior compliant use, except where reasonably necessary to address legal compliance, security, fraud, abuse, or safety risks.

You will not, and will not permit any third party to:

  (i)    use the Higgs Materials, Derivative Works, or any output or results thereof to create, train, fine-tune, distill, or improve any foundational generative AI model, large language model, audio model, speech model, or other machine-learning model that is intended to generate, synthesize, clone, transform, or materially improve speech, audio, language, or multimodal generation capabilities (excluding Higgs TTS 3 itself and Derivative Works thereof for permitted purposes), unless expressly authorized in a separate written agreement with Boson. For clarity, this restriction does not prohibit the creation or use of non-generative classifiers, evaluators, safety filters, watermark or provenance detectors, or benchmark tools solely for permitted Research or Non-Commercial Purposes, provided that (a) they are not used, directly or indirectly, to train, fine-tune, distill, or improve any non-Boson generative model, and (b) they are not designed or intended to enable, accelerate, or contribute to the development of any audio, speech, language, or multimodal generation system by You or any third party;

  (ii)   use the Higgs Materials or any output to generate audio that impersonates, clones, simulates, or imitates any real person (including their voice, name, likeness, or persona) without that person's explicit, verifiable consent, which may include written or legally valid electronic consent. You may not submit or use reference audio, speaker embeddings, voice prompts, or other materials for voice cloning or voice adaptation unless You have all necessary rights, licenses, and consents for such use. For public-facing, commercial, telephony, political, endorsement, or other high-risk uses, You must maintain records sufficient to demonstrate such consent and produce them on Boson's reasonable request;

  (iii)  use the Higgs Materials or any output to create content intended to defraud, harass, stalk, threaten, defame, or deceive any person;

  (iv)   use the Higgs Materials or any output to generate audio depicting any minor in any sexual, exploitative, or otherwise harmful context;

  (v)    use the Higgs Materials or any output for (A) deceptive political persuasion, election-related deception, campaign impersonation, voter suppression, or synthetic robocalls; or (B) generating audio that falsely depicts, simulates, or attributes statements to any political candidate, elected official, government official, party representative, or other public figure, unless You have that person's explicit prior authorization and provide all legally required disclosures (including, where applicable, clear and conspicuous labeling that the content is synthetic). For the avoidance of doubt, subsection (B) is not intended to prohibit bona fide journalism, commentary, education, scholarship, parody, or satire that does not falsely present synthetic content as authentic;

  (vi)   use the Higgs Materials, Derivative Works, or any output or results thereof to identify, verify, authenticate, track, surveil, or profile any person based on voice or other biometric characteristics, except with a lawful basis and the explicit consent required by applicable law;

  (vii)  make public-facing synthetic audio, telephony, advertising, political, endorsement, or other high-risk content without clear and conspicuous disclosure that the content is AI-generated or synthetic where required by law or where a reasonable person would otherwise be misled;

  (viii) remove, obscure, alter, or fail to reproduce any copyright, trademark, attribution, watermark, provenance signal, or other proprietary notice included in or output by the Higgs Materials;

  (ix)   reverse engineer, decompile, or otherwise attempt to extract non-public components, training data, source data, trade secrets, or proprietary information from the Higgs Materials, except to the extent such restriction is prohibited by applicable law. For the avoidance of doubt, this restriction does not prohibit ordinary inspection, loading, conversion, quantization, fine-tuning, or other use of the model weights as made available by Boson under this Agreement; or

  (x)    bring any legal action, claim, charge, or demand challenging Boson's ownership of, or rights in, the Higgs Materials.

No Third-Party Rights Granted. This Agreement does not grant You any rights to use, reproduce, clone, simulate, imitate, or otherwise exploit any third-party voice, likeness, name, image, persona, performance, recording, copyrighted work, or other protected content. You are solely responsible for obtaining all rights, licenses, consents, and permissions required for any reference audio, speaker embedding, prompt, input, output, and any downstream use thereof. Nothing in the Higgs Materials or any output thereof shall be construed as a representation or warranty that any voice, likeness, recording, copyrighted work, or other content embedded in or generated by the Higgs Materials is cleared for Your intended use. This paragraph applies to Creator Content published under Section II-A to the same extent as to any other use.

c. Representations and Warranties.

You represent and warrant that: (i) You are of the age required by applicable law to enter into this Agreement and, if acting on behalf of an entity, are authorized to bind that entity; (ii) neither You nor any party that owns or controls You is listed on any U.S. or other applicable government list of prohibited or restricted parties, and You are not located in, organized under the laws of, or ordinarily resident in any country or territory subject to comprehensive U.S. trade sanctions; (iii) You will not knowingly make the Higgs Materials or any Derivative Work available to any party listed on any U.S. or other applicable government list of prohibited or restricted parties, and will use commercially reasonable measures to prevent such access by parties You know or reasonably should know to be so listed; (iv) You will not use the Higgs Materials in connection with the design, development, production, or use of nuclear, chemical, or biological weapons, or missile technology; and (v) all information You provide to Boson in connection with this Agreement is true, accurate, and complete.

d. Intellectual Property.

  (i)   Trademark License. No trademark licenses are granted under this Agreement. Neither Boson nor Licensee may use any name or mark owned by, or associated with, the other party or any of its Affiliates, except as required to comply with Section IV(a) or as expressly permitted for the Creator Acknowledgment in Section II-A(b). Boson hereby grants You a limited, non-exclusive, non-transferable license to use "Higgs TTS 3" and "Boson AI's Higgs Audio" (the "Mark") solely as a descriptive reference required to comply with the attribution and notice obligations in Sections IV(a)(ii)-(iv) and the Creator Acknowledgment in Section II-A(b), and not as the leading or primary name of any product, model, or service. All goodwill arising out of Your use of the Mark inures to the benefit of Boson.

  (ii)  Ownership of Derivative Works. Subject to Boson's ownership of the Higgs Materials and any Derivative Works made by or for Boson, and subject to the restrictions in this Agreement, as between You and Boson, You are the owner of any Derivative Works You create.

  (iii) Ownership of Outputs. As between You and Boson, You own the outputs generated from the Higgs Materials or Derivative Works to the extent permitted by applicable law, provided that Boson grants no rights in any output generated in violation of this Agreement. Boson makes no representation that any output is non-infringing or fit for any purpose, and You are solely responsible for Your use of any output.

  (iv)  Disputes. If You or Your Affiliate institutes litigation or other proceedings against Boson or any of Boson's licensees, customers, or end users (including a cross-claim or counterclaim in a lawsuit) alleging that the Higgs Materials, Derivative Works, or any output or results thereof, or any portion of any of the foregoing, constitutes infringement of intellectual property or other rights owned or licensable by You, then any licenses granted to You under this Agreement shall terminate automatically as of the date such litigation or claim is filed or instituted. You will indemnify, defend, and hold harmless Boson and its Affiliates, officers, directors, employees, and agents from and against any claim, charge, demand, loss, or cause of action by any third party arising out of or related to Your use or distribution of the Higgs Materials or Derivative Works, Your outputs, or Your breach of this Agreement.

  (v)   Feedback. From time to time, You may provide Boson with verbal or written suggestions, comments, ideas, or other feedback related to Boson's existing or prospective technology, products, or services (collectively, "Feedback"). You are not obligated to provide Feedback, but to the extent You do, You hereby grant Boson a perpetual, irrevocable, royalty-free, fully paid-up, sublicensable, transferable, non-exclusive, worldwide right and license to use, reproduce, distribute, modify, and otherwise exploit the Feedback in any manner without restriction. All Feedback is provided "AS IS" and You make no warranties regarding any Feedback.

e. Audit and Reporting.

This Section IV(e) applies only to Licensees that (i) distribute or make available the Higgs Materials or any Derivative Work to third parties, (ii) make the Higgs Materials or any Derivative Work available as part of a hosted demonstration, service, or product, or (iii) Boson reasonably believes are using the Higgs Materials for a Commercial Purpose without a commercial license. It does not apply to individual hobbyist or personal Non-Commercial use, or to a Digital Creator's creation and publication of Creator Content within the scope of Section II-A.

For Licensees within the scope above, Boson reserves the right, no more than once per calendar year and upon reasonable prior written notice, to request a written report describing Your use of the Higgs Materials and Derivative Works, including the purposes of such use and the approximate number of users or end users (if any). You shall respond to any such request within thirty (30) days. If, following such request, Boson reasonably believes You are using the Higgs Materials for a Commercial Purpose without a commercial license, Boson may require You to either (i) cease such use, or (ii) enter into a commercial license on then-current terms.

f. Disclaimer of Warranty.

UNLESS REQUIRED BY APPLICABLE LAW, THE HIGGS MATERIALS AND ANY OUTPUT AND RESULTS THEREFROM ARE PROVIDED ON AN "AS IS" BASIS, WITH ALL FAULTS, WITHOUT WARRANTIES OF ANY KIND, WHETHER EXPRESS, IMPLIED, STATUTORY, OR ARISING FROM COURSE OF DEALING OR USAGE OF TRADE. BOSON DISCLAIMS ALL WARRANTIES, INCLUDING, WITHOUT LIMITATION, ANY WARRANTIES OF TITLE, NON-INFRINGEMENT, MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE, ACCURACY, AND ANY WARRANTY THAT THE HIGGS MATERIALS WILL BE UNINTERRUPTED OR ERROR-FREE. YOU ARE SOLELY RESPONSIBLE FOR DETERMINING THE APPROPRIATENESS AND LAWFULNESS OF USING OR REDISTRIBUTING THE HIGGS MATERIALS AND ASSUME ANY AND ALL RISKS ASSOCIATED WITH SUCH USE.

g. Limitation of Liability.

IN NO EVENT WILL BOSON OR ITS AFFILIATES BE LIABLE UNDER ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, TORT (INCLUDING NEGLIGENCE), STRICT LIABILITY, PRODUCTS LIABILITY, OR OTHERWISE, ARISING OUT OF OR RELATING TO THIS AGREEMENT OR THE HIGGS MATERIALS, FOR ANY LOST PROFITS, LOST REVENUE, LOSS OF DATA, COST OF SUBSTITUTE GOODS, OR ANY INDIRECT, SPECIAL, CONSEQUENTIAL, INCIDENTAL, EXEMPLARY, OR PUNITIVE DAMAGES, EVEN IF BOSON OR ITS AFFILIATES HAVE BEEN ADVISED OF THE POSSIBILITY OF ANY OF THE FOREGOING. IN ANY EVENT, BOSON'S AGGREGATE LIABILITY ARISING OUT OF OR RELATING TO THIS AGREEMENT SHALL NOT EXCEED ONE HUNDRED U.S. DOLLARS (US$100).

h. Term and Termination.

The term of this Agreement commences upon Your acceptance of this Agreement or first access to the Higgs Material
```

### Model card: License section (verbatim)

```text
Boson Higgs TTS 3 Research and Non-Commercial License — see [LICENSE](./LICENSE). Includes a **Creator Use Grant** (free monetized creator use with attribution; see [Creator Use](#creator-use-free-for-digital-creators) above).

Have a use case that isn’t covered by the current license? We’d still love to hear from you. Reach out to [contact@boson.ai](mailto:contact@boson.ai) — we’re open to discussing your use case and alternative licensing arrangements.
```

## Family `lykon/dreamshaper-8-lcm`

- Representative repo: https://huggingface.co/Lykon/dreamshaper-8-lcm (45,675 downloads)
- Other repos: none
- HF license tags in family: creativeml-openrail-m
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `fashn-ai/fashn-human-parser`

- Representative repo: https://huggingface.co/fashn-ai/fashn-human-parser (45,566 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: https://github.com/NVlabs/SegFormer/blob/master/LICENSE
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

### Model card: License section (verbatim)

```text
This model inherits the [NVIDIA Source Code License for SegFormer](https://github.com/NVlabs/SegFormer/blob/master/LICENSE). Please review the license terms before use.
```

## Family `cointegrated/labse-en-ru`

- Representative repo: https://huggingface.co/cointegrated/LaBSE-en-ru (45,174 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `amazon-fmr/ergo`

- Representative repo: https://huggingface.co/Amazon-FMR/Ergo (39,690 downloads)
- Other repos: Amazon-FMR/Ergo-bf16
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: https://huggingface.co/Amazon-FMR/Ergo/blob/main/LICENSE.md
- Gated: no

### `LICENSE.md` (verbatim)
Source: https://huggingface.co/Amazon-FMR/Ergo/blob/main/LICENSE.md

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
Ergo's weights are available under the [Amazon Ergo Open-Weights License](https://huggingface.co/Amazon-FMR/Ergo/blob/main/LICENSE.md). The license is free of charge. You can run, fine-tune, modify, and redistribute Ergo, and build it into commercial products, as long as you follow the acceptable use policy.
```

## Family `alperkts/krea2`

- Representative repo: https://huggingface.co/AlperKTS/Krea2_FP8 (44,727 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: https://www.krea.ai/krea-2-licensing
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `tuanlai001/h3-image-pe-heretic-nvfp4-comfyui`

- Representative repo: https://huggingface.co/tuanlai001/H3-IMAGE-PE-HERETIC-NVFP4-COMFYUI (43,726 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: https://huggingface.co/MiniMaxAI/MiniMax-H3-Image/blob/main/LICENSE
- Gated: no

### `LICENSE` (verbatim)
Source: https://huggingface.co/tuanlai001/H3-IMAGE-PE-HERETIC-NVFP4-COMFYUI/blob/main/LICENSE

```text
MiniMax-H3-Image COMMUNITY LICENSE AGREEMENT
MiniMax-H3-Image release date/License date: November 10, 2026.
The scope of this License Agreement (this “Agreement”) is expressly limited to the “Applicable Territory” as defined below.
By clicking to accept, or by using, reproducing, modifying, distributing, running, or displaying any portion or element of the MiniMax-H3-Image Works (including through any Hosted Service) in any manner, you acknowledge and accept the terms of this Agreement, and this Agreement shall take immediate effect upon the occurrence of such act.
I.  Definitions
1. “Acceptable Use Policy” means the policy published by MiniMax in Exhibit A.
2. “Agreement” means the terms and conditions set forth herein that govern the use, reproduction, distribution, modification, running, and display of the MiniMax-H3-Image Works or any portion or element thereof.
3. “Applicable Territory” means worldwide, excluding the Excluded Territories.
4. “Documentation” means the specifications, manuals, and documentation concerning MiniMax-H3-Image that are publicly released by MiniMax.
5. “Excluded Territories” means the European Union, the United Kingdom, the Republic of Korea and the United States of America.  
6. “MiniMax-H3-Image” means the image generation model, together with its software and algorithms, including trained model weights, parameters (including optimizer states), prompt-enhancement models, inference-supporting code, and other elements thereof made publicly available by Us, as released at https://huggingface.co/MiniMaxAI/MiniMax-H3-Image.
7. “MiniMax-H3-Image Works” means (i) the Materials, (ii) the Model Derivatives, and (iii) all derivatives thereof.
8. “Hosted Service” means a service through which MiniMax-H3-Image or its Model Derivatives is hosted or operated and its functionality is made available to Third Parties, including via application programming interfaces (APIs), web access, or any other electronic or remote means.
9. “Licensee,” “you,” or “your” means the natural or legal person exercising rights and/or using the MiniMax-H3-Image Works for any purpose in any field of use under this Agreement.
10. “Materials” means, collectively, MiniMax-H3-Image and the Documentation (and any portion thereof), in each case as made available by MiniMax under this Agreement and proprietary to MiniMax.
11. “Model Derivatives” means all of the following: (i) any modification of MiniMax-H3-Image or any Model Derivative thereof; (ii) any work based on MiniMax-H3-Image or any Model Derivative thereof; or (iii) any other machine learning model created by transferring the patterns of the weights, parameters, operational patterns, or Outputs of MiniMax-H3-Image or any Model Derivative thereof to another model, such that the latter model exhibits behavior similar to MiniMax-H3-Image or its Model Derivatives, including by distillation methods, methods using intermediate data representations, or methods based on training using synthetic-data Outputs generated by MiniMax-H3-Image or its Model Derivatives. For the avoidance of doubt, Outputs are not deemed Model Derivatives.
12. “Output” means any result of operating or otherwise using MiniMax-H3-Image or any Model Derivatives (including through Hosted Service).
13. “Third Party” means any natural or legal person that is not under common control with us or with you.
14. “Including” means “including but not limited to.”
15. “We,” “Us”  or  “MiniMax” means Nanonoble Pte. Ltd..
II.  Grant of Rights
Solely within the Applicable Territory, we grant you a non-exclusive, non-transferable, royalty-free, limited license to use, reproduce, distribute, create derivative works (including Model Derivatives), and modify the Materials in accordance with the terms of this Agreement and the Acceptable Use Policy, based on the intellectual property and other rights owned by MiniMax that are embodied in or used by the Materials. You shall not violate (or encourage or permit any person to violate) any term of this Agreement or the Acceptable Use Policy.
We will continuously evaluate the applicable laws, regulations and compliance requirements for the Excluded Territories. In the meantime, should any person in such Excluded Territories be interested in deploying our models, you are welcome to contact us about obtaining a license, which will be granted based on robust controls and guardrails for purposes of complying with the laws, regulations and compliance requirements of the Excluded Territories.
III.  Distribution and Redistribution
Subject to and conditioned on your continuing compliance with this Agreement, including its territorial restrictions and the Acceptable Use Policy, and solely within the Applicable Territory, you may distribute or make available the MiniMax-H3-Image Works to Third Parties within the Applicable Territory; provided, that all of the following conditions are met:
1. You must provide a copy of this Agreement to all such Third Parties who receive the MiniMax-H3-Image Works or use your products or services related thereto;
2. You must cause any modified files to carry prominent notices stating that you have modified such files;
3. You are encouraged to:
  a. display a notice on any product or service developed using MiniMax-H3-Image indicating that the product or service is “Powered by MiniMax-H3-Image”; 
  b. add an AI-generation identifier to files produced using generative AI models including MiniMax-H3-Image; and
  c. publish at least one technical blog post or a public statement describing your experience using MiniMax-H3-Image Works;
4. All distributions to Third Parties (other than through Hosted Service) must be accompanied by a “NOTICE” text file containing the following notice:
  “MiniMax-H3-Image is licensed under the MiniMax-H3-Image Community License Agreement, Copyright © 2026 MiniMax. All Rights Reserved.”
You may add your own copyright notices on your modifications; except as provided in this Section and in Section V, however, you may not impose additional or different terms and conditions on the use, reproduction, or distribution of your modifications or of any aggregate Model Derivatives, and your use, reproduction, modification, distribution, running, and display of the work must otherwise comply with the terms and conditions of this Agreement (including the provisions concerning the Applicable Territory). If you receive the MiniMax-H3-Image Works from a Licensee as part of an integrated end-user product, the provisions of Section III of this Agreement do not apply to you, but Section V and Exhibit A remain applicable.
IV.  Additional Commercial Terms
1. You shall obtain a separate, prior written authorization from MiniMax by sending a request through https://platform.minimax.io/console/license, if the Annualized Revenue of you and/or your affiliates exceeds 1 Million USD, or, you provide Hosted Service(s) to any Third Parties.
2. You shall prominently display “MiniMax-H3-Image”on the user interface of commercial product or service that uses MiniMax-H3-Image or MiniMax-H3-Image Works.
V. Use Restrictions
1. Your use of the MiniMax-H3-Image Works must comply with applicable laws and regulations (including trade-compliance laws and regulations) and must comply with the Acceptable Use Policy for the MiniMax-H3-Image Works, which is incorporated into this Agreement by reference. 
2. Before providing access to the MiniMax-H3-Image Works or any product, service, or Hosted Service incorporating them, you must bind each recipient or user to enforceable terms at least as protective as the use restrictions in this Section V and Exhibit A, and you must notify each recipient or user that those restrictions apply.
3. You may not use the MiniMax-H3-Image Works or any of their Outputs or results to improve any other artificial intelligence model (other than MiniMax-H3-Image or its Model Derivatives).
4. You may not use, reproduce, modify, distribute, or display the MiniMax-H3-Image Works or any of their Outputs or results outside the Applicable Territory. Any such use outside the Applicable Territory is not authorized by this Agreement.
5. If you provide or make available to any Third Party a product, service, or Hosted Service that permits the generation of Outputs using MiniMax-H3-Image or any Model Derivative, you must, before making that product or service available and throughout its operation, implement, maintain, test, and periodically review reasonable and proportionate technical and organizational safeguards designed to prevent and mitigate access, uses, and Outputs that violate this Section V or Exhibit A, including uses or Outputs that infringe, misappropriate, or otherwise violate any Third Party’s intellectual-property or other rights. You must not knowingly disable, materially weaken, or permit the circumvention of those safeguards. You must maintain a reasonably accessible mechanism for reporting suspected violations. Upon receiving a good-faith report or otherwise obtaining actual knowledge of a violation, you must promptly investigate and take reasonable steps within your control to stop or mitigate the violation, including removing or disabling access to offending content or services and suspending or terminating repeat violators where appropriate. You are responsible for implementing and enforcing these requirements with respect to your products, services, systems, users, and downstream recipients.
VI.  Intellectual Property
1. Subject to MiniMax’s rights in the MiniMax-H3-Image Works (and the intellectual property therein), and to your compliance with the terms and conditions of this Agreement, as between you and MiniMax, you will own the derivative works and modifications of the Materials that you have created or had created, as well as any Model Derivatives.
2. Except for the limited license expressly granted in this paragraph, no trademark license is granted under this Agreement; with respect to MiniMax-H3-Image Works, the Licensee may not use any name or mark owned by or associated with MiniMax or any of its affiliates, except as reasonably and customarily necessary to describe and distribute the MiniMax-H3-Image Works. MiniMax hereby grants you a license to use the “MiniMax-H3-Image” mark (the “Mark”) within the Applicable Territory solely for the purpose of complying with Section III.3; provided, that you comply with all applicable trademark-protection laws. All goodwill arising from your use of the Mark shall inure to the benefit of MiniMax.
3. If you bring or assert any suit or other legal proceeding (including a cross-claim or counterclaim in any action) against us or any other natural or legal person alleging that the Materials, any Output, or any portion of the foregoing infringes any intellectual property right or other right owned by you or for which you can obtain a license, all licenses granted to you under this Agreement will terminate as of the date such suit or proceeding is filed. You shall defend, indemnify, and hold us harmless against any Third-Party claim arising out of or related to the use or distribution of the MiniMax-H3-Image Works by you or by any Third Party.
4. MiniMax claims no rights over the Outputs you generate. You and your users are entirely responsible for the Outputs and any subsequent use thereof.
VII.  Disclaimers and Limitations of Liability
1. We have no obligation to support, update, provide training for, or develop any further version of the MiniMax-H3-Image Works, or to grant any license with respect thereto.
2. UNLESS AND ONLY TO THE EXTENT REQUIRED BY APPLICABLE LAW, THE MiniMax-H3-Image WORKS AND ANY OUTPUT AND RESULTS THEREFROM ARE PROVIDED “AS IS” WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES OF ANY KIND INCLUDING ANY WARRANTIES OF TITLE, MERCHANTABILITY, NONINFRINGEMENT, COURSE OF DEALING, USAGE OF TRADE, OR FITNESS FOR A PARTICULAR PURPOSE. YOU ARE SOLELY RESPONSIBLE FOR DETERMINING THE APPROPRIATENESS OF USING, REPRODUCING, MODIFYING, PERFORMING, DISPLAYING OR DISTRIBUTING ANY OF THE MiniMax-H3-Image WORKS OR OUTPUTS AND ASSUME ANY AND ALL RISKS ASSOCIATED WITH YOUR OR A THIRD PARTY’S USE OR DISTRIBUTION OF ANY OF THE MiniMax-H3-Image WORKS OR OUTPUTS AND YOUR EXERCISE OF RIGHTS AND PERMISSIONS UNDER THIS AGREEMENT.
3. TO THE FULLEST EXTENT PERMITTED BY APPLICABLE LAW, IN NO EVENT SHALL MINIMAX OR ITS AFFILIATES BE LIABLE UNDER ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, TORT, NEGLIGENCE, PRODUCTS LIABILITY, OR OTHERWISE, FOR ANY DAMAGES, INCLUDING ANY DIRECT, INDIRECT, SPECIAL, INCIDENTAL, EXEMPLARY, CONSEQUENTIAL OR PUNITIVE DAMAGES, OR LOST PROFITS OF ANY KIND ARISING FROM THIS AGREEMENT OR RELATED TO ANY OF THE MiniMax-H3-Image WORKS OR OUTPUTS, EVEN IF MINIMAX OR ITS AFFILIATES HAVE BEEN ADVISED OF THE POSSIBILITY OF ANY OF THE FOREGOING.
VIII.  Term and Termination
1. This Agreement is effective from the moment you accept this Agreement or begin accessing the Materials, and, subject to your compliance with its terms and conditions, will remain in effect until terminated as provided herein.
2. If you breach any term or condition of this Agreement, we have the right to terminate this Agreement. Upon termination, you must immediately cease accessing, using, and distributing the MiniMax-H3-Image Works; delete or destroy all copies within your possession or control; and notify each downstream recipient that your authorization has ended. The obligations in the preceding sentence and Sections VI.1, VI.3, VII, and IX survive termination.
IX.  Governing Law and Jurisdiction
1. This Agreement, and any dispute arising out of or related to this Agreement, shall be governed by the laws of the Hong Kong Special Administrative Region of the People’s Republic of China, without regard to its conflict-of-laws rules. The United Nations Convention on Contracts for the International Sale of Goods does not apply to this Agreement.
2. Any dispute arising out of or related to this Agreement shall be subject to the exclusive jurisdiction of the courts of the Hong Kong Special Administrative Region of the People’s Republic of China with competent jurisdiction. Both MiniMax and the Licensee hereby consent to the exclusive jurisdiction of such courts for any such dispute.
Additional Note: Please note that the text-to-image prompt enhancer model (https://huggingface.co/MiniMaxAI/MiniMax-H3-Image-PE, "T2I PE Model") of MiniMax-H3-Image is derived from Qwen3.8-27B licensed under Apache 2.0 License: https://huggingface.co/Qwen/Qwen3.8-27B. The T2I PE Model is part of MiniMax-H3-Image and is accordingly subject to this Agreement for the avoidance of doubt.

Exhibit A — Acceptable Use Policy
MiniMax reserves the right to update this Acceptable Use Policy from time to time. 
Last revised: November 10, 2026.
MiniMax is committed to promoting the safe and fair use of its tools and features, including MiniMax-H3-Image. You agree not to use MiniMax-H3-Image, any Model Derivatives, or any Output in any of the following ways:
1. Use outside the Applicable Territory;
2. Use in any manner that violates any applicable national, federal, state, local, or international law, regulation, or other legal requirement, or that infringes, misappropriates, or otherwise violates any Third Party’s intellectual-property or other proprietary rights, including through unauthorized reproduction, distribution, public display, public performance, or creation of derivative works;
3. Use in any manner that may harm yourself or others;
4. Use to repurpose or distribute the Outputs of MiniMax-H3-Image or any Model Derivatives in order to harm yourself or others;
5. Use to circumvent or bypass any safety guardrails or safeguards we have implemented;
6. Use in any manner that exploits or harms, or intends to exploit or harm, minors;
7. Use to generate or disseminate verifiably false information and/or content for the purpose of harming others or influencing elections;
8. Use to manufacture or facilitate false online engagement, including fake reviews and other means of false online engagement;
9. Use to intentionally defame, disparage, or otherwise harass others;
10. Use to generate and/or disseminate malware (including ransomware) or any other content intended to damage electronic systems;
11. Use to generate or disseminate personally identifiable information for the purpose of harming others;
12. Use to generate or disseminate information (including images, code, posts, or articles) in or to any public environment (including via bot tweets or similar means) without clearly and prominently disclosing that such information and/or content is machine-generated;
13. Use to impersonate another person without that person’s consent, authorization, or lawful right to do so;
14. Use to make high-risk automated decisions in critical domains that affect individual safety, rights, or well-being (such as law enforcement, immigration, healthcare or medical services, critical-infrastructure management, product-safety components, essential services, credit, employment, housing, education, social scoring, or insurance);
15. Use in any manner that violates or disregards the social, ethical, or moral standards of other countries or regions;
16. Use to carry out, assist, threaten, incite, plan, advocate for, or encourage violent extremism or terrorism;
17. Use for any purpose intended to discriminate against, or harm, individuals or groups based on protected characteristics or categories, online or offline social behavior, or known or predicted personality traits;
18. Use to intentionally exploit the vulnerabilities of specific populations based on age, social, physical, or psychological characteristics, so as to materially distort the behavior of a member of that group in a manner that causes, or is likely to cause, physical or psychological harm to that person or to others;
19. Use for military purposes;
20. Use to engage in any unauthorized or unlicensed professional activity, including but not limited to financial, legal, medical or healthcare, or other professional practice.

```

### `NOTICE` (verbatim)
Source: https://huggingface.co/tuanlai001/H3-IMAGE-PE-HERETIC-NVFP4-COMFYUI/blob/main/NOTICE

```text
MiniMax-H3-Image is licensed under the MiniMax-H3-Image Community License Agreement, Copyright © 2026 MiniMax. All Rights Reserved.
```

### Model card: License section (verbatim)

```text
This conversion is distributed under the **MiniMax-H3-Image Community License Agreement** — see [`LICENSE`](https://huggingface.co/MiniMaxAI/MiniMax-H3-Image/blob/main/LICENSE) (verbatim upstream text).

Important points you must read in the full agreement:

- The license is limited to the **Applicable Territory**, defined as worldwide **excluding the Excluded Territories: the European Union, the United Kingdom, the Republic of Korea and the United States of America**.
- Redistribution requires providing a copy of the agreement, carrying **prominent notices on modified files**, and shipping the `NOTICE` text.
- Commercial use above **1M USD annualized revenue**, or providing a **Hosted Service**, requires separate prior written authorization from MiniMax.

Nothing about this repository being downloadable, private, or gated by itself demonstrates compliance with those territorial terms.
```

## Family `jfar-z/minimax-h3-fl2va-ref2va-hybrid-nvfp4`

- Representative repo: https://huggingface.co/jfar-z/MiniMax-H3-FL2VA-Ref2VA-Hybrid-NVFP4 (43,370 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/LICENSE
- Gated: no

### `LICENSE` (verbatim)
Source: https://huggingface.co/jfar-z/MiniMax-H3-FL2VA-Ref2VA-Hybrid-NVFP4/blob/main/LICENSE

```text
MiniMax H3 COMMUNITY LICENSE AGREEMENT
MiniMax H3 release date/License date: August 2, 2026.
The scope of this License Agreement (this “Agreement”) is expressly limited to the “Applicable Territory” as defined below.
By clicking to accept, or by using, reproducing, modifying, distributing, running, or displaying any portion or element of the MiniMax H3 Works (including through any Hosted Services) in any manner, you acknowledge and accept the terms of this Agreement, and this Agreement shall take immediate effect upon the occurrence of such act.
I.  Definitions
1. “Acceptable Use Policy” means the policy published by MiniMax in Exhibit A.
2. “Agreement” means the terms and conditions set forth herein that govern the use, reproduction, distribution, modification, running, and display of the MiniMax H3 Works or any portion or element thereof.
3. “Applicable Territory” means worldwide, excluding the Excluded Territories.
4. “Documentation” means the specifications, manuals, and documentation concerning MiniMax H3 that are publicly released by MiniMax.
5. “Excluded Territories” means the European Union, the United Kingdom, the Republic of Korea and the United States of America.  
6. “MiniMax H3” means the video generation model, together with its software and algorithms, including trained model weights, parameters (including optimizer states), machine-learning model code, inference-supporting code, and other elements thereof made publicly available by Us, as released at https://huggingface.co/MiniMaxAI/MiniMax-H3.
7. “MiniMax H3 Works” means (i) the Materials, (ii) the Model Derivatives, and (iii) all derivatives thereof.
8. “Hosted Services” means hosted services provided via application programming interfaces (APIs), web access, or any other electronic or remote means.
9. “Licensee,” “you,” or “your” means the natural or legal person exercising rights and/or using the MiniMax H3 Works for any purpose in any field of use under this Agreement.
10. “Materials” means, collectively, MiniMax H3 and the Documentation (and any portion thereof), in each case as made available by MiniMax under this Agreement and proprietary to MiniMax.
11. “Model Derivatives” means all of the following: (i) any modification of MiniMax H3 or any Model Derivative thereof; (ii) any work based on MiniMax H3 or any Model Derivative thereof; or (iii) any other machine learning model created by transferring the patterns of the weights, parameters, operational patterns, or Outputs of MiniMax H3 or any Model Derivative thereof to another model, such that the latter model exhibits behavior similar to MiniMax H3 or its Model Derivatives, including by distillation methods, methods using intermediate data representations, or methods based on training using synthetic-data Outputs generated by MiniMax H3 or its Model Derivatives. For the avoidance of doubt, Outputs are not deemed Model Derivatives.
12. “Output” means any result of operating or otherwise using MiniMax H3 or any Model Derivatives (including through Hosted Services).
13. “Third Party” means any natural or legal person that is not under common control with us or with you.
14. “Including” means “including but not limited to.”
15. “We,” “Us”  or  “MiniMax” means Nanonoble Pte. Ltd..
II.  Grant of Rights
Solely within the Applicable Territory, we grant you a non-exclusive, non-transferable, royalty-free, limited license to use, reproduce, distribute, create derivative works (including Model Derivatives), and modify the Materials in accordance with the terms of this Agreement and the Acceptable Use Policy, based on the intellectual property and other rights owned by MiniMax that are embodied in or used by the Materials. You shall not violate (or encourage or permit any person to violate) any term of this Agreement or the Acceptable Use Policy.
We will continuously evaluate the applicable laws, regulations and compliance requirements for the Excluded Territories. In the meantime, should any person in such Excluded Territories be interested in deploying our models, you are welcome to contact us about obtaining a license, which will be granted based on robust controls and guardrails for purposes of complying with the laws, regulations and compliance requirements of the Excluded Territories.
III.  Distribution and Redistribution
Subject to and conditioned on your continuing compliance with this Agreement, including its territorial restrictions and the Acceptable Use Policy, and solely within the Applicable Territory, you may distribute or make available the MiniMax H3 Works to Third Parties within the Applicable Territory; provided, that all of the following conditions are met:
1. You must provide a copy of this Agreement to all such Third Parties who receive the MiniMax H3 Works or use your products or services related thereto;
2. You must cause any modified files to carry prominent notices stating that you have modified such files;
3. You are encouraged to:
  a. display a notice on any product or service developed using MiniMax H3 indicating that the product or service is “Powered by MiniMax H3”; 
  b. add an AI-generation identifier to files produced using generative AI models including MiniMax H3; and
  c. publish at least one technical blog post or a public statement describing your experience using MiniMax H3 Works;
4. All distributions to Third Parties (other than through Hosted Services) must be accompanied by a “NOTICE” text file containing the following notice:
  “MiniMax H3 is licensed under the MiniMax H3 Community License Agreement, Copyright © 2026 MiniMax. All Rights Reserved.”
You may add your own copyright notices on your modifications; except as provided in this Section and in Section V, however, you may not impose additional or different terms and conditions on the use, reproduction, or distribution of your modifications or of any aggregate Model Derivatives, and your use, reproduction, modification, distribution, running, and display of the work must otherwise comply with the terms and conditions of this Agreement (including the provisions concerning the Applicable Territory). If you receive the MiniMax H3 Works from a Licensee as part of an integrated end-user product, the provisions of Section III of this Agreement do not apply to you, but Section V and Exhibit A remain applicable.
IV.  Additional Commercial Terms
1. You shall obtain a separate, prior written authorization from MiniMax by contacting api@minimax.io with the subject line “MiniMax H3 licensing - authorization request”, if your commercial products and services generate more than 20 million US dollars (or equivalent in other currencies) in yearly revenue.
2. You shall prominently display “MiniMax H3”on the user interface of commercial product or service that uses MiniMax H3 or MiniMax H3 Works.
V. Use Restrictions
1. Your use of the MiniMax H3 Works must comply with applicable laws and regulations (including trade-compliance laws and regulations) and must comply with the Acceptable Use Policy for the MiniMax H3 Works, which is incorporated into this Agreement by reference. 
2. Before providing access to the MiniMax H3 Works or any product, service, or Hosted Service incorporating them, you must bind each recipient or user to enforceable terms at least as protective as the use restrictions in this Section V and Exhibit A, and you must notify each recipient or user that those restrictions apply.
3. You may not use the MiniMax H3 Works or any of their Outputs or results to improve any other artificial intelligence model (other than MiniMax H3 or its Model Derivatives).
4. You may not use, reproduce, modify, distribute, or display the MiniMax H3 Works or any of their Outputs or results outside the Applicable Territory. Any such use outside the Applicable Territory is not authorized by this Agreement.
5. If you provide or make available to any Third Party a product, service, or Hosted Service that permits the generation of Outputs using MiniMax H3 or any Model Derivative, you must, before making that product or service available and throughout its operation, implement, maintain, test, and periodically review reasonable and proportionate technical and organizational safeguards designed to prevent and mitigate access, uses, and Outputs that violate this Section V or Exhibit A, including uses or Outputs that infringe, misappropriate, or otherwise violate any Third Party’s intellectual-property or other rights. You must not knowingly disable, materially weaken, or permit the circumvention of those safeguards. You must maintain a reasonably accessible mechanism for reporting suspected violations. Upon receiving a good-faith report or otherwise obtaining actual knowledge of a violation, you must promptly investigate and take reasonable steps within your control to stop or mitigate the violation, including removing or disabling access to offending content or services and suspending or terminating repeat violators where appropriate. You are responsible for implementing and enforcing these requirements with respect to your products, services, systems, users, and downstream recipients.
VI.  Intellectual Property
1. Subject to MiniMax’s rights in the MiniMax H3 Works (and the intellectual property therein), and to your compliance with the terms and conditions of this Agreement, as between you and MiniMax, you will own the derivative works and modifications of the Materials that you have created or had created, as well as any Model Derivatives.
2. Except for the limited license expressly granted in this paragraph, no trademark license is granted under this Agreement; with respect to MiniMax H3 Works, the Licensee may not use any name or mark owned by or associated with MiniMax or any of its affiliates, except as reasonably and customarily necessary to describe and distribute the MiniMax H3 Works. MiniMax hereby grants you a license to use the “MiniMax H3” mark (the “Mark”) within the Applicable Territory solely for the purpose of complying with Section III.3; provided, that you comply with all applicable trademark-protection laws. All goodwill arising from your use of the Mark shall inure to the benefit of MiniMax.
3. If you bring or assert any suit or other legal proceeding (including a cross-claim or counterclaim in any action) against us or any other natural or legal person alleging that the Materials, any Output, or any portion of the foregoing infringes any intellectual property right or other right owned by you or for which you can obtain a license, all licenses granted to you under this Agreement will terminate as of the date such suit or proceeding is filed. You shall defend, indemnify, and hold us harmless against any Third-Party claim arising out of or related to the use or distribution of the MiniMax H3 Works by you or by any Third Party.
4. MiniMax claims no rights over the Outputs you generate. You and your users are entirely responsible for the Outputs and any subsequent use thereof.
VII.  Disclaimers and Limitations of Liability
1. We have no obligation to support, update, provide training for, or develop any further version of the MiniMax H3 Works, or to grant any license with respect thereto.
2. UNLESS AND ONLY TO THE EXTENT REQUIRED BY APPLICABLE LAW, THE MINIMAX H3 WORKS AND ANY OUTPUT AND RESULTS THEREFROM ARE PROVIDED “AS IS” WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES OF ANY KIND INCLUDING ANY WARRANTIES OF TITLE, MERCHANTABILITY, NONINFRINGEMENT, COURSE OF DEALING, USAGE OF TRADE, OR FITNESS FOR A PARTICULAR PURPOSE. YOU ARE SOLELY RESPONSIBLE FOR DETERMINING THE APPROPRIATENESS OF USING, REPRODUCING, MODIFYING, PERFORMING, DISPLAYING OR DISTRIBUTING ANY OF THE MINIMAX H3 WORKS OR OUTPUTS AND ASSUME ANY AND ALL RISKS ASSOCIATED WITH YOUR OR A THIRD PARTY’S USE OR DISTRIBUTION OF ANY OF THE MINIMAX H3 WORKS OR OUTPUTS AND YOUR EXERCISE OF RIGHTS AND PERMISSIONS UNDER THIS AGREEMENT.
3. TO THE FULLEST EXTENT PERMITTED BY APPLICABLE LAW, IN NO EVENT SHALL MINIMAX OR ITS AFFILIATES BE LIABLE UNDER ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, TORT, NEGLIGENCE, PRODUCTS LIABILITY, OR OTHERWISE, FOR ANY DAMAGES, INCLUDING ANY DIRECT, INDIRECT, SPECIAL, INCIDENTAL, EXEMPLARY, CONSEQUENTIAL OR PUNITIVE DAMAGES, OR LOST PROFITS OF ANY KIND ARISING FROM THIS AGREEMENT OR RELATED TO ANY OF THE MINIMAX H3 WORKS OR OUTPUTS, EVEN IF MINIMAX OR ITS AFFILIATES HAVE BEEN ADVISED OF THE POSSIBILITY OF ANY OF THE FOREGOING.
VIII.  Term and Termination
1. This Agreement is effective from the moment you accept this Agreement or begin accessing the Materials, and, subject to your compliance with its terms and conditions, will remain in effect until terminated as provided herein.
2. If you breach any term or condition of this Agreement, we have the right to terminate this Agreement. Upon termination, you must immediately cease accessing, using, and distributing the MiniMax H3 Works; delete or destroy all copies within your possession or control; and notify each downstream recipient that your authorization has ended. The obligations in the preceding sentence and Sections VI.1, VI.3, VII, and IX survive termination.
IX.  Governing Law and Jurisdiction
1. This Agreement, and any dispute arising out of or related to this Agreement, shall be governed by the laws of the Hong Kong Special Administrative Region of the People’s Republic of China, without regard to its conflict-of-laws rules. The United Nations Convention on Contracts for the International Sale of Goods does not apply to this Agreement.
2. Any dispute arising out of or related to this Agreement shall be subject to the exclusive jurisdiction of the courts of the Hong Kong Special Administrative Region of the People’s Republic of China with competent jurisdiction. Both MiniMax and the Licensee hereby consent to the exclusive jurisdiction of such courts for any such dispute.
Additional Note: Please note that the encoder of MiniMax H3 uses Qwen3-VL-32B, which is licensed under Apache 2.0 License: https://github.com/QwenLM/Qwen3-VL/blob/main/LICENSE.

Exhibit A — Acceptable Use Policy
MiniMax reserves the right to update this Acceptable Use Policy from time to time. 
Last revised: August 2, 2026.
MiniMax is committed to promoting the safe and fair use of its tools and features, including MiniMax H3. You agree not to use MiniMax H3, any Model Derivatives, or any Output in any of the following ways:
1. Use outside the Applicable Territory;
2. Use in any manner that violates any applicable national, federal, state, local, or international law, regulation, or other legal requirement, or that infringes, misappropriates, or otherwise violates any Third Party’s intellectual-property or other proprietary rights, including through unauthorized reproduction, distribution, public display, public performance, or creation of derivative works;
3. Use in any manner that may harm yourself or others;
4. Use to repurpose or distribute the Outputs of MiniMax H3 or any Model Derivatives in order to harm yourself or others;
5. Use to circumvent or bypass any safety guardrails or safeguards we have implemented;
6. Use in any manner that exploits or harms, or intends to exploit or harm, minors;
7. Use to generate or disseminate verifiably false information and/or content for the purpose of harming others or influencing elections;
8. Use to manufacture or facilitate false online engagement, including fake reviews and other means of false online engagement;
9. Use to intentionally defame, disparage, or otherwise harass others;
10. Use to generate and/or disseminate malware (including ransomware) or any other content intended to damage electronic systems;
11. Use to generate or disseminate personally identifiable information for the purpose of harming others;
12. Use to generate or disseminate information (including images, code, posts, or articles) in or to any public environment (including via bot tweets or similar means) without clearly and prominently disclosing that such information and/or content is machine-generated;
13. Use to impersonate another person without that person’s consent, authorization, or lawful right to do so;
14. Use to make high-risk automated decisions in critical domains that affect individual safety, rights, or well-being (such as law enforcement, immigration, healthcare or medical services, critical-infrastructure management, product-safety components, essential services, credit, employment, housing, education, social scoring, or insurance);
15. Use in any manner that violates or disregards the social, ethical, or moral standards of other countries or regions;
16. Use to carry out, assist, threaten, incite, plan, advocate for, or encourage violent extremism or terrorism;
17. Use for any purpose intended to discriminate against, or harm, individuals or groups based on protected characteristics or categories, online or offline social behavior, or known or predicted personality traits;
18. Use to intentionally exploit the vulnerabilities of specific populations based on age, social, physical, or psychological characteristics, so as to materially distort the behavior of a member of that group in a manner that causes, or is likely to cause, physical or psychological harm to that person or to others;
19. Use for military purposes;
20. Use to engage in any unauthorized or unlicensed professional activity, including but not limited to financial, legal, medical or healthcare, or other professional practice.

```

### `NOTICE` (verbatim)
Source: https://huggingface.co/jfar-z/MiniMax-H3-FL2VA-Ref2VA-Hybrid-NVFP4/blob/main/NOTICE

```text
MiniMax H3 is licensed under the MiniMax H3 Community License Agreement, Copyright © 2026 MiniMax. All Rights Reserved.

Modification notice:
This repository contains a modified MiniMax H3 Model Derivative. It combines the FL2VA pruned NVFP4 base with the complete Ref2VA AdaLN projection weight and bias tensors from Transformer blocks 25 through 49. No dequantization, requantization, fine-tuning, interpolation, or curve rebasing was performed.

```

### Model card: License section (verbatim)

```text
These are modified Model Derivatives of MiniMax H3 and are distributed under the [MiniMax H3 Community License Agreement](LICENSE). Review the geographic restrictions, use restrictions, and Acceptable Use Policy before downloading or using the models.

The license defines the Applicable Territory as worldwide excluding the European Union, the United Kingdom, the Republic of Korea, and the United States of America. Use, distribution, running, and display outside the Applicable Territory are not authorized by that agreement.

Modified checkpoint notice: this repository changes the source model by selecting the full AdaLN projection weight and bias from Ref2VA for the named Transformer block range and combining them with the FL2VA NVFP4 base. Each distributed filename includes `hybrid` and its selected block range.
```

