# License batch 75 (2027-01-02)

> For each model family below, classify into tiers A-E per 03_license_tiers.md (strict policy: debatable cases take the more conservative tier with a treatment_note). For each, output YAML: family, license_name, tier, conditions (list: mau_cap, attribution, naming_restriction, aup, maas_restriction, region_exclusion, output_use_restriction, copyleft_scope, non_commercial), the verbatim clause (<= 2 sentences) driving each condition, effective use-case verdicts (internal_tool, saas, on_device, finetune_redistribute, api_resale: allowed / conditional / prohibited / unclear), treatment_note, and confidence. Mark anything ambiguous E.

## Family `epfl-vilab/4m-7-b-cc12m`

- Representative repo: https://huggingface.co/EPFL-VILAB/4M-7_B_CC12M (447 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: LICENSE
- Gated: no

### `LICENSE` (verbatim)
Source: https://huggingface.co/EPFL-VILAB/4M-7_B_CC12M/blob/main/LICENSE

```text
Sample Code License
Version: 1.1
 
IMPORTANT:  This software is supplied to you by École Polytechnique Fédérale de Lausanne (“EPFL”) and Apple Inc. ("Apple") in consideration of your agreement to the following terms, and your use, installation, modification or redistribution of this software constitutes acceptance of these terms.  If you do not agree with these terms, please do not use, install, modify or redistribute this software.
 
In consideration of your agreement to abide by the following terms, and subject to these terms, EPFL and Apple (collectively, “Licensor”) grant you a personal, non-exclusive license, under Licensor’s copyrights in this original software (the " Software"), to use, reproduce, modify and redistribute the Software, with or without modifications, in source and/or binary forms for non-commercial use; provided that if you redistribute the Software in its entirety and without modifications, you must retain this notice and the following text and disclaimers in all such redistributions of the Software. Neither the name, trademarks, service marks or logos of Licensor may be used to endorse or promote products derived from the Software without specific prior written permission from Licensor.  Except as expressly stated in this notice, no other rights or licenses, express or implied, are granted by Licensor herein, including but not limited to any patent rights that may be infringed by your derivative works or by other works in which the Software may be incorporated.
 
The Software is provided by Licensor on an "AS IS" basis.  LICENSOR MAKES NO WARRANTIES, EXPRESS OR IMPLIED, INCLUDING WITHOUT LIMITATION THE IMPLIED WARRANTIES OF NON-INFRINGEMENT, MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE, REGARDING THE SOFTWARE OR ITS USE AND OPERATION ALONE OR IN COMBINATION WITH YOUR PRODUCTS. IN NO EVENT SHALL LICENSOR BE LIABLE FOR ANY SPECIAL, INDIRECT, INCIDENTAL OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) ARISING IN ANY WAY OUT OF THE USE, REPRODUCTION, MODIFICATION AND/OR DISTRIBUTION OF THE SOFTWARE, HOWEVER CAUSED AND WHETHER UNDER THEORY OF CONTRACT, TORT (INCLUDING NEGLIGENCE), STRICT LIABILITY OR OTHERWISE, EVEN IF LICENSOR HAS BEEN ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.
 
Copyright (C) 2024. All Rights Reserved.
```

### Model card: License section (verbatim)

```text
The model weights in this repository are released under the Sample Code license as found in the [LICENSE](LICENSE) file.
```

## Family `ytu-ce-cosmos/culturlu-gemma4-e2b`

- Representative repo: https://huggingface.co/ytu-ce-cosmos/CulTURLU-Gemma4-E2B (446 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

### Model card: License section (verbatim)

```text
TODO: Gemma 4 lisans metnini ekle.
```

## Family `tencent/hy-worldplay`

- Representative repo: https://huggingface.co/tencent/HY-WorldPlay (438 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: https://github.com/Tencent-Hunyuan/HY-WorldPlay/blob/main/License.txt
- Gated: no

### `License.txt` (verbatim)
Source: https://huggingface.co/tencent/HY-WorldPlay/blob/main/License.txt

```text
TENCENT HY-WORLDPLAY COMMUNITY LICENSE AGREEMENT
Tencent HY-WorldPlay Release Date: December 17, 2025
THIS LICENSE AGREEMENT DOES NOT APPLY IN THE EUROPEAN UNION, UNITED KINGDOM AND SOUTH KOREA AND IS EXPRESSLY LIMITED TO THE TERRITORY, AS DEFINED BELOW.
By clicking to agree or by using, reproducing, modifying, distributing, performing or displaying any portion or element of the Tencent HY-WorldPlay Works, including via any Hosted Service, You will be deemed to have recognized and accepted the content of this Agreement, which is effective immediately.
1.	DEFINITIONS.
a.	“Acceptable Use Policy” shall mean the policy made available by Tencent as set forth in the Exhibit A.
b.	“Agreement” shall mean the terms and conditions for use, reproduction, distribution, modification, performance and displaying of Tencent HY-WorldPlay Works or any portion or element thereof set forth herein.
c.	“Documentation” shall mean the specifications, manuals and documentation for Tencent HY-WorldPlay made publicly available by Tencent.
d.	“Hosted Service” shall mean a hosted service offered via an application programming interface (API), web access, or any other electronic or remote means.
e.	“Licensee,” “You” or “Your” shall mean a natural person or legal entity exercising the rights granted by this Agreement and/or using the Tencent HY-WorldPlay Works for any purpose and in any field of use.
f.	“Materials” shall mean, collectively, Tencent’s proprietary Tencent HY-WorldPlay and Documentation (and any portion thereof) as made available by Tencent under this Agreement.
g.	“Model Derivatives” shall mean all: (i) modifications to Tencent HY-WorldPlay or any Model Derivative of Tencent HY-WorldPlay; (ii) works based on Tencent HY-WorldPlay or any Model Derivative of Tencent HY-WorldPlay; or (iii) any other machine learning model which is created by transfer of patterns of the weights, parameters, operations, or Output of Tencent HY-WorldPlay or any Model Derivative of Tencent HY-WorldPlay, to that model in order to cause that model to perform similarly to Tencent HY-WorldPlay or a Model Derivative of Tencent HY-WorldPlay, including distillation methods, methods that use intermediate data representations, or methods based on the generation of synthetic data Outputs by Tencent HY-WorldPlay or a Model Derivative of Tencent HY-WorldPlay for training that model. For clarity, Outputs by themselves are not deemed Model Derivatives.
h.	“Output” shall mean the information and/or content output of Tencent HY-WorldPlay or a Model Derivative that results from operating or otherwise using Tencent HY-WorldPlay or a Model Derivative, including via a Hosted Service.
i.	“Tencent,” “We” or “Us” shall mean the applicable entity or entities in the Tencent corporate family that own(s) intellectual property or other rights embodied in or utilized by the Materials..
j.	“Tencent HY-WorldPlay” shall mean the 3D generation models and their software and algorithms, including trained model weights, parameters (including optimizer states), machine-learning model code, inference-enabling code, training-enabling code, fine-tuning enabling code and other elements of the foregoing made publicly available by Us at [https://github.com/Tencent-Hunyuan/HY-WorldPlay].
k.	“Tencent HY-WorldPlay Works” shall mean: (i) the Materials; (ii) Model Derivatives; and (iii) all derivative works thereof.
l.	“Territory” shall mean the worldwide territory, excluding the territory of the European Union, United Kingdom and South Korea. 
m.	“Third Party” or “Third Parties” shall mean individuals or legal entities that are not under common control with Us or You.
n.	“including” shall mean including but not limited to.
2.	GRANT OF RIGHTS.
We grant You, for the Territory only, a non-exclusive, non-transferable and royalty-free limited license under Tencent’s intellectual property or other rights owned by Us embodied in or utilized by the Materials to use, reproduce, distribute, create derivative works of (including Model Derivatives), and make modifications to the Materials, only in accordance with the terms of this Agreement and the Acceptable Use Policy, and You must not violate (or encourage or permit anyone else to violate) any term of this Agreement or the Acceptable Use Policy.
3.	DISTRIBUTION.
You may, subject to Your compliance with this Agreement, distribute or make available to Third Parties the Tencent HY-WorldPlay Works, exclusively in the Territory, provided that You meet all of the following conditions:
a.	You must provide all such Third Party recipients of the Tencent HY-WorldPlay Works or products or services using them a copy of this Agreement;
b.	You must cause any modified files to carry prominent notices stating that You changed the files;
c.	You are encouraged to: (i) publish at least one technology introduction blogpost or one public statement expressing Your experience of using the Tencent HY-WorldPlay Works; and (ii) mark the products or services developed by using the Tencent HY-WorldPlay Works to indicate that the product/service is “Powered by Tencent Hunyuan”; and
d.	All distributions to Third Parties (other than through a Hosted Service) must be accompanied by a “Notice” text file that contains the following notice: “Tencent HY-WorldPlay is licensed under the Tencent HY-WorldPlay Community License Agreement, Copyright © 2025 Tencent. All Rights Reserved. The trademark rights of “Tencent Hunyuan” are owned by Tencent or its affiliate.”
You may add Your own copyright statement to Your modifications and, except as set forth in this Section and in Section 5, may provide additional or different license terms and conditions for use, reproduction, or distribution of Your modifications, or for any such Model Derivatives as a whole, provided Your use, reproduction, modification, distribution, performance and display of the work otherwise complies with the terms and conditions of this Agreement (including as regards the Territory). If You receive Tencent HY-WorldPlay Works from a Licensee as part of an integrated end user product, then this Section 3 of this Agreement will not apply to You.
4.	ADDITIONAL COMMERCIAL TERMS.
If, on the Tencent HY-WorldPlay version release date, the monthly active users of all products or services made available by or for Licensee is greater than 1 million monthly active users in the preceding calendar month, You must request a license from Tencent, which Tencent may grant to You in its sole discretion, and You are not authorized to exercise any of the rights under this Agreement unless or until Tencent otherwise expressly grants You such rights. 
Subject to Tencent's written approval, you may request a license for the use of Tencent HY-WorldPlay by submitting the following information to hunyuan3d@tencent.com:
a.	Your company’s name and associated business sector that plans to use Tencent HY-WorldPlay.
b.	Your intended use case and the purpose of using Tencent HY-WorldPlay.
c.	Your plans to modify Tencent HY-WorldPlay or create Model Derivatives.
5.	RULES OF USE.
a.	Your use of the Tencent HY-WorldPlay Works must comply with applicable laws and regulations (including trade compliance laws and regulations) and adhere to the Acceptable Use Policy for the Tencent HY-WorldPlay Works, which is hereby incorporated by reference into this Agreement. You must include the use restrictions referenced in these Sections 5(a) and 5(b) as an enforceable provision in any agreement (e.g., license agreement, terms of use, etc.) governing the use and/or distribution of Tencent HY-WorldPlay Works and You must provide notice to subsequent users to whom You distribute that Tencent HY-WorldPlay Works are subject to the use restrictions in these Sections 5(a) and 5(b).
b.	You must not use the Tencent HY-WorldPlay Works or any Output or results of the Tencent HY-WorldPlay Works to improve any other AI model (other than Tencent HY-WorldPlay or Model Derivatives thereof).
c.	You must not use, reproduce, modify, distribute, or display the Tencent HY-WorldPlay Works, Output or results of the Tencent HY-WorldPlay Works outside the Territory. Any such use outside the Territory is unlicensed and unauthorized under this Agreement.
6.	INTELLECTUAL PROPERTY.
a.	Subject to Tencent’s ownership of Tencent HY-WorldPlay Works made by or for Tencent and intellectual property rights therein, conditioned upon Your compliance with the terms and conditions of this Agreement, as between You and Tencent, You will be the owner of any derivative works and modifications of the Materials and any Model Derivatives that are made by or for You.
b.	No trademark licenses are granted under this Agreement, and in connection with the Tencent HY-WorldPlay Works, Licensee may not use any name or mark owned by or associated with Tencent or any of its affiliates, except as required for reasonable and customary use in describing and distributing the Tencent HY-WorldPlay Works. Tencent hereby grants You a license to use “Tencent Hunyuan” (the “Mark”) in the Territory solely as required to comply with the provisions of Section 3(c), provided that You comply with any applicable laws related to trademark protection. All goodwill arising out of Your use of the Mark will inure to the benefit of Tencent.
c.	If You commence a lawsuit or other proceedings (including a cross-claim or counterclaim in a lawsuit) against Us or any person or entity alleging that the Materials or any Output, or any portion of any of the foregoing, infringe any intellectual property or other right owned or licensable by You, then all licenses granted to You under this Agreement shall terminate as of the date such lawsuit or other proceeding is filed. You will defend, indemnify and hold harmless Us from and against any claim by any Third Party arising out of or related to Your or the Third Party’s use or distribution of the Tencent HY-WorldPlay Works.
d.	Tencent claims no rights in Outputs You generate. You and Your users are solely responsible for Outputs and their subsequent uses.
7.	DISCLAIMERS OF WARRANTY AND LIMITATIONS OF LIABILITY.
a.	We are not obligated to support, update, provide training for, or develop any further version of the Tencent HY-WorldPlay Works or to grant any license thereto.
b.	UNLESS AND ONLY TO THE EXTENT REQUIRED BY APPLICABLE LAW, THE TENCENT HY-WORLDPLAY WORKS AND ANY OUTPUT AND RESULTS THEREFROM ARE PROVIDED “AS IS” WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES OF ANY KIND INCLUDING ANY WARRANTIES OF TITLE, MERCHANTABILITY, NONINFRINGEMENT, COURSE OF DEALING, USAGE OF TRADE, OR FITNESS FOR A PARTICULAR PURPOSE. YOU ARE SOLELY RESPONSIBLE FOR DETERMINING THE APPROPRIATENESS OF USING, REPRODUCING, MODIFYING, PERFORMING, DISPLAYING OR DISTRIBUTING ANY OF THE TENCENT HY-WORLDPLAY WORKS OR OUTPUTS AND ASSUME ANY AND ALL RISKS ASSOCIATED WITH YOUR OR A THIRD PARTY’S USE OR DISTRIBUTION OF ANY OF THE TENCENT HY-WORLDPLAY WORKS OR OUTPUTS AND YOUR EXERCISE OF RIGHTS AND PERMISSIONS UNDER THIS AGREEMENT.
c.	TO THE FULLEST EXTENT PERMITTED BY APPLICABLE LAW, IN NO EVENT SHALL TENCENT OR ITS AFFILIATES BE LIABLE UNDER ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, TORT, NEGLIGENCE, PRODUCTS LIABILITY, OR OTHERWISE, FOR ANY DAMAGES, INCLUDING ANY DIRECT, INDIRECT, SPECIAL, INCIDENTAL, EXEMPLARY, CONSEQUENTIAL OR PUNITIVE DAMAGES, OR LOST PROFITS OF ANY KIND ARISING FROM THIS AGREEMENT OR RELATED TO ANY OF THE TENCENT HY-WORLDPLAY WORKS OR OUTPUTS, EVEN IF TENCENT OR ITS AFFILIATES HAVE BEEN ADVISED OF THE POSSIBILITY OF ANY OF THE FOREGOING.
8.	SURVIVAL AND TERMINATION.
a.	The term of this Agreement shall commence upon Your acceptance of this Agreement or access to the Materials and will continue in full force and effect until terminated in accordance with the terms and conditions herein.
b.	We may terminate this Agreement if You breach any of the terms or conditions of this Agreement. Upon termination of this Agreement, You must promptly delete and cease use of the Tencent HY-WorldPlay Works. Sections 6(a), 6(c), 7 and 9 shall survive the termination of this Agreement.
9.	GOVERNING LAW AND JURISDICTION.
a.	This Agreement and any dispute arising out of or relating to it will be governed by the laws of the Hong Kong Special Administrative Region of the People’s Republic of China, without regard to conflict of law principles, and the UN Convention on Contracts for the International Sale of Goods does not apply to this Agreement.
b.	Exclusive jurisdiction and venue for any dispute arising out of or relating to this Agreement will be a court of competent jurisdiction in the Hong Kong Special Administrative Region of the People’s Republic of China, and Tencent and Licensee consent to the exclusive jurisdiction of such court with respect to any such dispute.
 
EXHIBIT A
ACCEPTABLE USE POLICY

Tencent reserves the right to update this Acceptable Use Policy from time to time.
Last modified: November 5, 2024

Tencent endeavors to promote safe and fair use of its tools and features, including Tencent HY-WorldPlay. You agree not to use Tencent HY-WorldPlay or Model Derivatives:
1.	Outside the Territory;
2.	In any way that violates any applicable national, federal, state, local, international or any other law or regulation;
3.	To harm Yourself or others;
4.	To repurpose or distribute output from Tencent HY-WorldPlay or any Model Derivatives to harm Yourself or others; 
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

## Family `anindya121/llama-nova`

- Representative repo: https://huggingface.co/Anindya121/Llama-Nova-1B-Chat (434 downloads)
- Other repos: none
- HF license tags in family: apache-2.0
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `human-centered-summarization/financial-summarization-pegasus`

- Representative repo: https://huggingface.co/human-centered-summarization/financial-summarization-pegasus (434 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `a-r-r-o-w/ltx-video-0.9.1-diffusers`

- Representative repo: https://huggingface.co/a-r-r-o-w/LTX-Video-0.9.1-diffusers (432 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `dedeprogames/kiyo-1.3-vl`

- Representative repo: https://huggingface.co/DedeProGames/Kiyo-1.3-VL (430 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

### Model card: License section (verbatim)

```text
<hr style="margin: -0.7em 0 1.2em 0; border: 0; border-top: 1px solid rgba(127, 127, 127, 0.3);" />

Kiyo-1.3-VL combines [Kiyo-1.3](https://huggingface.co/DedeProGames/Kiyo-1.3) (Apache-2.0),
[SigLIP2](https://huggingface.co/google/siglip2-base-patch16-384) (Apache-2.0) and image-text training data taken from
[FineVision](https://huggingface.co/datasets/HuggingFaceM4/FineVision), a collection of public datasets that each keep
their own license. **Several of them are non-commercial** (for example LLaVA-Instruct-150K and ShareGPT4V are
CC BY-NC 4.0) and several contain captions or answers written by GPT-4, GPT-4V and other proprietary or open models.
For that reason the **weights of Kiyo-1.3-VL are released for research and non-commercial use**; the code in this
repository is Apache-2.0. Check the license of the sources before any other use. We did not audit which model wrote
each source, and unlike the text models of the Kiyo-1.3 family we make no claim about it.

- **Sources used** (training splits only; no validation or test split of any benchmark, and images that match a
  benchmark image were removed): ShareGPT4V, DenseFusion, Image Textualization, Localized Narratives, TextCaps,
  LAION-GPT4V, VQAv2, A-OKVQA, COCO-QA, TallyQA, Visual7W, LLaVA-Instruct-150K, LRV, SpatialSense, VSR, IDK, MMEvol,
  Cambrian (filtered), TextVQA, ST-VQA, OCR-VQA, SROIE, TextOCR (GPT-4V), UReader QA, ChartQA, DVQA, FigureQA, PlotQA,
  UniChart, MMC-Instruct, MapQA, RobuT (WTQ, WikiSQL), TabMWP, IconQA, VisText, FinQA, ScienceQA, TQA, AI2D,
  Geo170K, MAVIS, plus text-only replay from the Kiyo-1.3 SFT data (see the Kiyo-1.3 card).
- **Left out on purpose:** the CoSyn-400k synthetic sets (their rendering code was written by Claude) and
  VisualWebInstruct (Gemini-written answers).
- Some source datasets were built with models in the Qwen family: **Built with Qwen**.
```

## Family `adit-jain/soccana`

- Representative repo: https://huggingface.co/Adit-jain/soccana (429 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `manina-ai/manina`

- Representative repo: https://huggingface.co/manina-ai/Manina-4B-HD-1.0 (428 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: LICENSE
- Gated: no

### `LICENSE` (verbatim)
Source: https://huggingface.co/manina-ai/Manina-4B-HD-1.0/blob/main/LICENSE

```text
MANINA RESEARCH LICENSE AGREEMENT
Version 1.0 — November 2026

Copyright (c) 2026 Holomix Inc. (d/b/a Manina AI). All rights reserved.

This Manina Research License Agreement ("Agreement") governs your access to,
download, installation, copying, modification, distribution, and use of the
Manina-4B-HD-1.0 model weights, parameters, configuration files, inference
code, and accompanying documentation (collectively, the "Model Materials")
made available by Holomix Inc., doing business as Manina AI ("Manina AI",
"Licensor", "we", or "us").

By downloading, accessing, copying, modifying, distributing, or using any
portion of the Model Materials, you ("Licensee" or "you") agree to be bound
by the terms and conditions of this Agreement. If you are entering into this
Agreement on behalf of an organization, university, laboratory, or other legal
entity, you represent and warrant that you have authority to bind that entity,
and "you" includes that entity. If you do not agree to every term of this
Agreement, do not access, download, or use the Model Materials.

1. DEFINITIONS

1.1 "Commercial Use" means any use of the Model Materials, Derivative Works,
    or Outputs that is primarily intended for or directed toward commercial
    advantage, monetary compensation, or business operations, including without
    limitation:
    (a) deploying, hosting, or integrating the Model Materials or Derivative
        Works in any production system, commercial software, mobile
        application, hardware device, cloud service, or paid API;
    (b) using the Model Materials, Derivative Works, or Outputs for internal
        business operations, commercial automation, quality assurance, customer
        support, or consulting services of any for-profit entity; or
    (c) offering managed hosting, inference-as-a-service, or any fee-bearing,
        ad-supported, or subscription-gated access to the Model Materials or
        Derivative Works.

1.2 "Derivative Works" means any modification, fine-tuned checkpoint, quantized
    variant, adapter, merged model, format conversion, or other work based upon
    or incorporating all or any portion of the Model Materials.

1.3 "Non-Commercial Research Use" means use solely for:
    (a) academic or scientific research conducted at an accredited educational
        or non-profit research institution, or for peer-reviewed publication;
    (b) personal study, self-education, and non-commercial experimentation by
        individual developers or students;
    (c) reproducible, non-commercial benchmark evaluation and academic
        comparison; or
    (d) non-commercial security, safety, robustness, interpretability, and
        red-teaming research.

1.4 "Outputs" means any predictions, coordinates, bounding boxes, presence or
    confidence scores, embeddings, logits, hidden states, synthetic labels, or
    other data generated by or extracted from the Model Materials or Derivative
    Works.

2. GRANT OF NON-COMMERCIAL RESEARCH LICENSE

Subject to your continuous compliance with the terms and conditions of this
Agreement, Manina AI hereby grants you a worldwide, non-exclusive,
non-transferable, non-sublicensable, royalty-free, revocable license under
Manina AI's applicable intellectual property rights in the Model Materials to
access, download, reproduce, modify, create Derivative Works of, and
redistribute the Model Materials solely for Non-Commercial Research Use.

3. PROHIBITED USES AND RESTRICTIONS

You shall NOT, directly or indirectly (or permit or assist any third party to):

3.1 No Commercial Use. Use the Model Materials, Derivative Works, or Outputs
    for any Commercial Use. Commercial use requires a separate written
    commercial license from Manina AI or access through the official paid API
    at https://manina.ai.

3.2 No Commercial Training, Distillation, or Competing Products. Use the Model
    Materials, Derivative Works, model weights, intermediate activations,
    logits, or Outputs (including predicted coordinates, bounding boxes, or
    confidence scores) to train, pre-train, post-train, fine-tune, distill,
    align, synthetic-label, filter, score, reward-model, or otherwise develop
    or improve any machine learning model, dataset, algorithm, or software that
    is intended for Commercial Use or that competes with any commercial product
    or service offered by Manina AI.

3.3 No Circumvention or Misrepresentation. Remove, obscure, or alter any
    copyright, attribution, or license notices contained in the Model
    Materials, or imply that Manina AI endorses your Derivative Works or
    research findings without prior written permission.

3.4 Acceptable Use and Legal Compliance. Use the Model Materials in violation
    of any applicable law, regulation, privacy right, or third-party terms of
    service, including unauthorized access to computer systems or accounts,
    surveillance without consent, or deceptive or harmful automation.

4. REDISTRIBUTION AND ATTRIBUTION

If you distribute or make available the Model Materials or any Derivative Works
for Non-Commercial Research Use, you must:
(a) provide a complete copy of this Agreement (as a `LICENSE` file) and retain
    all copyright, attribution, and third-party notices set forth in Section 8;
(b) cause any modified files or Derivative Works to carry prominent notices
    stating that you changed the files and clearly indicating that the work is
    derived from Manina-4B-HD-1.0 (https://huggingface.co/manina-ai/Manina-4B-HD-1.0);
    and
(c) ensure that any recipient of the Model Materials or Derivative Works is
    subject to the terms of this Agreement (you may not relicense the Model
    Materials or Derivative Works under Apache-2.0, MIT, CC-BY, or any other
    license that permits Commercial Use).

5. INTELLECTUAL PROPERTY AND RESERVATION OF RIGHTS

Except for the limited Non-Commercial Research Use license expressly granted in
Section 2, Manina AI retains all right, title, and interest in and to the Model
Materials. No trademark rights are granted under this Agreement in the names
"Manina", "Manina AI", or "Holomix". All rights not expressly granted herein
are reserved by Manina AI.

For commercial licensing inquiries or production API access, visit:
https://manina.ai

6. DISCLAIMER OF WARRANTIES AND LIMITATION OF LIABILITY

THE MODEL MATERIALS AND OUTPUTS ARE PROVIDED "AS IS" AND "AS AVAILABLE",
WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING WITHOUT LIMITATION
ANY WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE, TITLE,
ACCURACY, OR NON-INFRINGEMENT. TO THE MAXIMUM EXTENT PERMITTED BY APPLICABLE
LAW, IN NO EVENT SHALL HOLOMIX INC. OR ITS CONTRIBUTORS BE LIABLE FOR ANY
DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, CONSEQUENTIAL, OR PUNITIVE
DAMAGES (INCLUDING LOSS OF PROFITS, DATA, OR BUSINESS INTERRUPTION) ARISING OUT
OF OR RELATING TO THIS AGREEMENT OR THE USE OF OR INABILITY TO USE THE MODEL
MATERIALS, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGES.

7. TERMINATION AND GOVERNING LAW

This Agreement and the rights granted hereunder terminate automatically without
notice if you breach any term of this Agreement. Upon termination, you must
cease all use of and delete all copies of the Model Materials and Derivative
Works in your possession or control. Sections 1, 3, 5, 6, 7, and 8 shall
survive termination. This Agreement shall be governed by and construed in
accordance with the laws of the State of Delaware, United States, without
regard to its conflict-of-laws principles.

8. THIRD-PARTY BASE MODEL NOTICE (APACHE LICENSE 2.0 ATTRIBUTION)

Built with Qwen.

Manina-4B-HD-1.0 is built upon and modifies the `Qwen/Qwen3.5-4B` base model
developed by Alibaba Cloud (Copyright (c) Alibaba Cloud), which is originally
licensed under the Apache License, Version 2.0 (the "Apache-2.0 License"). You
may obtain a copy of the Apache-2.0 License at:

    http://www.apache.org/licenses/LICENSE-2.0

In accordance with Section 4 of the Apache-2.0 License:
- The underlying `Qwen/Qwen3.5-4B` base architecture originates from Alibaba
  Cloud under the Apache-2.0 License and is provided on an "AS IS" BASIS,
  WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND.
- The fine-tuned model weights, spatial readout parameters, configuration
  files, and modifications introduced in `Manina-4B-HD-1.0` were created by
  Holomix Inc. (Manina AI) and are licensed solely under the Manina Research
  License Agreement v1.0 above.

```

### Model card: License section (verbatim)

```text
Released under the [Manina Research License 1.0](./LICENSE) (built on `Qwen/Qwen3.5-4B`).

Technical report: [arXiv:2612.00985](https://arxiv.org/abs/2612.00985).

ʼʼʼbibtex
@misc{yuan2026manina4bhd,
  title         = {Manina-4B-HD-1.0: Single-Pass Mobile GUI Grounding at a 1,280-Token Visual Budget},
  author        = {Henry Yuan},
  year          = {2026},
  eprint        = {2612.00985},
  archivePrefix = {arXiv},
  primaryClass  = {cs.CV},
  url           = {https://arxiv.org/abs/2612.00985}
}
ʼʼʼ
```

## Family `shitao/bge-m3`

- Representative repo: https://huggingface.co/Shitao/bge-m3 (424 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

