# License batch 91 (2026-12-01)

> For each model family below, classify into tiers A-E per 03_license_tiers.md (strict policy: debatable cases take the more conservative tier with a treatment_note). For each, output YAML: family, license_name, tier, conditions (list: mau_cap, attribution, naming_restriction, aup, maas_restriction, region_exclusion, output_use_restriction, copyleft_scope, non_commercial), the verbatim clause (<= 2 sentences) driving each condition, effective use-case verdicts (internal_tool, saas, on_device, finetune_redistribute, api_resale: allowed / conditional / prohibited / unclear), treatment_note, and confidence. Mark anything ambiguous E.

## Family `kkt94/llama-v-jepa-lm-llama3.2`

- Representative repo: https://huggingface.co/kkt94/Llama-V-JEPA-LM-Llama3.2-1B (945 downloads)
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

## Family `tencent/hunyuanvideo-foley`

- Representative repo: https://huggingface.co/tencent/HunyuanVideo-Foley (1,278 downloads)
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

## Family `dharma-ai/dharma-ocr-lite`

- Representative repo: https://huggingface.co/Dharma-AI/Dharma-OCR-LITE (1,267 downloads)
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

## Family `apple/lensvlm`

- Representative repo: https://huggingface.co/apple/LensVLM-9B (1,258 downloads)
- Other repos: none
- HF license tags in family: apple-amlr
- Current atlas tier (pre-audit): E
- Card license_link: https://huggingface.co/apple/LensVLM-9B/blob/main/LICENSE
- Gated: no

### `LICENSE` (verbatim)
Source: https://huggingface.co/apple/LensVLM-9B/blob/main/LICENSE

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

* Term and Termination: The term of this Agreement will begin upon your
  acceptance of this Agreement or use of the Apple Machine Learning Research
  Model and will continue until terminated in accordance with the following
  terms. Apple may terminate this Agreement at any time if You are in breach of
  any term or condition of this Agreement. Upon termination of this Agreement,
  You must cease to use all Apple Machine Learning Research Models and Model
  Derivatives and permanently delete any copy thereof. Sections 3, 6 and 7 will
  survive termination.

* Disclaimer and Limitation of Liability: This Apple Machine Learning Research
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

* Governing Law: This Agreement will be governed by and construed under the laws
  of the State of California without regard to its choice of law principles. The
  Convention on Contracts for the International Sale of Goods shall not apply to
  the Agreement except that the arbitration clause and any arbitration hereunder
  shall be governed by the Federal Arbitration Act, Chapters 1 and 2. 

Copyright (C) 2026 Apple Inc. All Rights Reserved.

```

### `NOTICE` (verbatim)
Source: https://huggingface.co/apple/LensVLM-9B/blob/main/NOTICE

```text
NOTICE
======

LensVLM
Copyright (C) 2026 Apple Inc. All Rights Reserved.

This NOTICE file accompanies both this source repository and the LensVLM-9B
model weights distributed at https://huggingface.co/apple/LensVLM-9B.


-------------------------------------------------------------------------------
1. Apple-authored source code
-------------------------------------------------------------------------------

The source code in this repository was authored by Apple Inc. and is released
under the Apple Sample Code License. See the accompanying LICENSE file.

This source code is not derived from, and contains no code copied from, the
third-party work identified in Section 3 below.


-------------------------------------------------------------------------------
2. LensVLM-9B model weights
-------------------------------------------------------------------------------

The LensVLM-9B model weights are released under the Apple Machine Learning
Research Model License.

    Apple Machine Learning Research Model is licensed under the Apple Machine
    Learning Research Model License Agreement.

That license limits use of the weights to non-commercial Research Purposes.
Applying these terms to the weights as a whole is permitted by Section 4 of the
Apache License, Version 2.0, which governs the original work identified in
Section 3 below.


-------------------------------------------------------------------------------
3. Third-party material: Qwen3.5-9B (Apache License, Version 2.0)
-------------------------------------------------------------------------------

The LensVLM-9B model is a Derivative Work of the following third-party work,
which is licensed under the Apache License, Version 2.0:

    Work:      Qwen3.5-9B
    Source:    https://huggingface.co/Qwen/Qwen3.5-9B
    Copyright: Copyright 2026 Alibaba Cloud
    License:   Apache License, Version 2.0

A complete copy of the Apache License, Version 2.0 -- reproduced verbatim as
received with the original work -- is provided in the accompanying file:

    ACKNOWLEDGEMENTS

You may also obtain a copy of the License at:

    http://www.apache.org/licenses/LICENSE-2.0

Unless required by applicable law or agreed to in writing, software distributed
under the License is distributed on an "AS IS" BASIS, WITHOUT WARRANTIES OR
CONDITIONS OF ANY KIND, either express or implied. See the License for the
specific language governing permissions and limitations under the License.

Attribution notices retained from the original work:

    @misc{qwen3.5,
        title  = {{Qwen3.5}: Towards Native Multimodal Agents},
        author = {{Qwen Team}},
        month  = {February},
        year   = {2026},
        url    = {https://qwen.ai/blog?id=qwen3.5}
    }

The original work does not include a "NOTICE" text file as part of its
distribution. Accordingly, there are no upstream NOTICE attribution notices to
reproduce. All copyright, patent, trademark, and attribution notices that are
present in the original work are retained above and in ACKNOWLEDGEMENTS.

"Qwen" is a trademark of Alibaba Group. Its use here is solely to identify the
origin of the original work, as permitted by Section 6 of the Apache License,
Version 2.0. Neither Alibaba Cloud nor the Qwen Team endorses LensVLM.


-------------------------------------------------------------------------------
4. Statement of modifications -- NOT A CONTRIBUTION
-------------------------------------------------------------------------------

NOT A CONTRIBUTION.

Apple Inc. has changed files of the original work identified in Section 3. All
such modifications are Copyright (C) 2026 Apple Inc. All Rights Reserved, and
are expressly designated in writing as "NOT A CONTRIBUTION" within the meaning
of Section 1 of the Apache License, Version 2.0. Nothing in this distribution
is intentionally submitted to Alibaba Cloud, the Qwen Team, or any other
licensor for inclusion in the original work, and no Contribution as defined by
Section 1 of the Apache License, Version 2.0 is made or intended.

The files listed below were changed by Apple Inc. Because these files are
binary tensor archives or JSON documents, neither of which supports embedded
comments, the prominent notice required by Section 4(b) of the Apache License,
Version 2.0 is given here and in the accompanying model card.

Files CHANGED by Apple Inc. (relative to Qwen/Qwen3.5-9B):

    model.safetensors        Model weights fine-tuned by Apple Inc. for
                             selective context expansion over compressed page
                             images. Changed. NOT A CONTRIBUTION.

    config.json              Re-serialized by a newer version of the
                             Transformers library and updated with Apple
                             training/inference settings. The model
                             architecture, hidden size, layer count, layer
                             types, and vocabulary size are unchanged from the
                             original work. Changed. NOT A CONTRIBUTION.

    tokenizer.json           Re-serialized by a newer version of the
    tokenizer_config.json    Transformers library (tokenizer class
                             "Qwen2Tokenizer" to "TokenizersBackend"). The
                             vocabulary is byte-for-byte identical to the
                             original work; no tokens were added, removed, or
                             remapped. Changed. NOT A CONTRIBUTION.

    generation_config.json   Decoding defaults set by Apple Inc.
    processor_config.json    Image/video preprocessing defaults set by Apple
                             Inc. for compressed-page rendering. Changed.
                             NOT A CONTRIBUTION.

Files redistributed UNMODIFIED from the original work:

    chat_template.jinja      Byte-for-byte identical to the original work.

No file of the original work was removed from the distribution in a way that
would strip a copyright, patent, trademark, or attribution notice.


-------------------------------------------------------------------------------
5. Other third-party material
-------------------------------------------------------------------------------

Additional third-party material bundled with this repository, including the
DejaVu fonts used for deterministic page rendering, is identified in the
accompanying ACKNOWLEDGEMENTS file.

```

### Model card: License section (verbatim)

```text
All ML model files in this repository, including Apple's modifications to the Qwen
model, are provided under the terms of the
[Apple Machine Learning Research Model License](https://huggingface.co/apple/LensVLM-9B/blob/main/LICENSE).

The source code that accompanies this model is distributed separately and is provided
under the terms of the Apple Sample Code License.
```

## Family `argosa/d-fine-seg`

- Representative repo: https://huggingface.co/ArgoSA/D-FINE-seg (1,256 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: https://github.com/ArgoHA/D-FINE-seg#license
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

### Model card: License section (verbatim)

```text
- The code and the COCO-pretrained checkpoints (detection, instance segmentation, person keypoints) are Apache-2.0.
- The Cityscapes semantic-segmentation checkpoints (`dfine_sem_*_cityscapes.pt`) are derivative works of the [Cityscapes dataset](https://www.cityscapes-dataset.com/) and inherit its [terms of use](https://www.cityscapes-dataset.com/license/): non-commercial purposes only (academic research, teaching, scientific publications, personal experimentation), no commercial gain. Train on your own data and the resulting model is yours to ship - the code stays Apache-2.0 (no AGPL).
```

## Family `desert-ant-labs/eye`

- Representative repo: https://huggingface.co/desert-ant-labs/eye (1,230 downloads)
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

Third-party notices for the weights: [`THIRD_PARTY_NOTICES.md`](https://huggingface.co/desert-ant-labs/eye/blob/main/THIRD_PARTY_NOTICES.md).
```

## Family `ise-uiuc/magicoder-s-ds`

- Representative repo: https://huggingface.co/ise-uiuc/Magicoder-S-DS-6.7B (1,227 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

### `LICENSE` (verbatim)
Source: https://huggingface.co/ise-uiuc/Magicoder-S-DS-6.7B/blob/main/LICENSE

```text
DEEPSEEK LICENSE AGREEMENT

Version 1.0, 23 October 2023

Copyright (c) 2023 DeepSeek

Section I: PREAMBLE 

Large generative models are being widely adopted and used, and have the potential to transform the way individuals conceive and benefit from AI or ML technologies. 

Notwithstanding the current and potential benefits that these artifacts can bring to society at large, there are also concerns about potential misuses of them, either due to their technical limitations or ethical considerations. 

In short, this license strives for both the open and responsible downstream use of the accompanying model. When it comes to the open character, we took inspiration from open source permissive licenses regarding the grant of IP rights. Referring to the downstream responsible use, we added use-based restrictions not permitting the use of the model in very specific scenarios, in order for the licensor to be able to enforce the license in case potential misuses of the Model may occur. At the same time, we strive to promote open and responsible research on generative models for content generation. 

Even though downstream derivative versions of the model could be released under different licensing terms, the latter will always have to include - at minimum - the same use-based restrictions as the ones in the original license (this license). We believe in the intersection between open and responsible AI development; thus, this agreement aims to strike a balance between both in order to enable responsible open-science in the field of AI. 

This License governs the use of the model (and its derivatives) and is informed by the model card associated with the model. 

NOW THEREFORE, You and DeepSeek agree as follows: 

1. Definitions 
"License" means the terms and conditions for use, reproduction, and Distribution as defined in this document. 
"Data" means a collection of information and/or content extracted from the dataset used with the Model, including to train, pretrain, or otherwise evaluate the Model. The Data is not licensed under this License.
"Output" means the results of operating a Model as embodied in informational content resulting therefrom. 
"Model" means any accompanying machine-learning based assemblies (including checkpoints), consisting of learnt weights, parameters (including optimizer states), corresponding to the model architecture as embodied in the Complementary Material, that have been trained or tuned, in whole or in part on the Data, using the Complementary Material. 
"Derivatives of the Model" means all modifications to the Model, works based on the Model, or any other model which is created or initialized by transfer of patterns of the weights, parameters, activations or output of the Model, to the other model, in order to cause the other model to perform similarly to the Model, including - but not limited to - distillation methods entailing the use of intermediate data representations or methods based on the generation of synthetic data by the Model for training the other model. 
"Complementary Material" means the accompanying source code and scripts used to define, run, load, benchmark or evaluate the Model, and used to prepare data for training or evaluation, if any. This includes any accompanying documentation, tutorials, examples, etc, if any. 
"Distribution" means any transmission, reproduction, publication or other sharing of the Model or Derivatives of the Model to a third party, including providing the Model as a hosted service made available by electronic or other remote means - e.g. API-based or web access. 
"DeepSeek" (or "we") means Beijing DeepSeek Artificial Intelligence Fundamental Technology Research Co., Ltd., Hangzhou DeepSeek Artificial Intelligence Fundamental Technology Research Co., Ltd. and/or any of their affiliates.
"You" (or "Your") means an individual or Legal Entity exercising permissions granted by this License and/or making use of the Model for whichever purpose and in any field of use, including usage of the Model in an end-use application - e.g. chatbot, translator, etc. 
"Third Parties" means individuals or legal entities that are not under common control with DeepSeek or You. 

Section II: INTELLECTUAL PROPERTY RIGHTS 

Both copyright and patent grants apply to the Model, Derivatives of the Model and Complementary Material. The Model and Derivatives of the Model are subject to additional terms as described in Section III. 

2. Grant of Copyright License. Subject to the terms and conditions of this License, DeepSeek hereby grants to You a perpetual, worldwide, non-exclusive, no-charge, royalty-free, irrevocable copyright license to reproduce, prepare, publicly display, publicly perform, sublicense, and distribute the Complementary Material, the Model, and Derivatives of the Model. 

3. Grant of Patent License. Subject to the terms and conditions of this License and where and as applicable, DeepSeek hereby grants to You a perpetual, worldwide, non-exclusive, no-charge, royalty-free, irrevocable (except as stated in this paragraph) patent license to make, have made, use, offer to sell, sell, import, and otherwise transfer the Model and the Complementary Material, where such license applies only to those patent claims licensable by DeepSeek that are necessarily infringed by its contribution(s). If You institute patent litigation against any entity (including a cross-claim or counterclaim in a lawsuit) alleging that the Model and/or Complementary Material constitutes direct or contributory patent infringement, then any patent licenses granted to You under this License for the Model and/or works shall terminate as of the date such litigation is asserted or filed. 


Section III: CONDITIONS OF USAGE, DISTRIBUTION AND REDISTRIBUTION

4. Distribution and Redistribution. You may host for Third Party remote access purposes (e.g. software-as-a-service), reproduce and distribute copies of the Model or Derivatives of the Model thereof in any medium, with or without modifications, provided that You meet the following conditions: 
a. Use-based restrictions as referenced in paragraph 5 MUST be included as an enforceable provision by You in any type of legal agreement (e.g. a license) governing the use and/or distribution of the Model or Derivatives of the Model, and You shall give notice to subsequent users You Distribute to, that the Model or Derivatives of the Model are subject to paragraph 5. This provision does not apply to the use of Complementary Material. 
b. You must give any Third Party recipients of the Model or Derivatives of the Model a copy of this License; 
c. You must cause any modified files to carry prominent notices stating that You changed the files; 
d. You must retain all copyright, patent, trademark, and attribution notices excluding those notices that do not pertain to any part of the Model, Derivatives of the Model. 
e. You may add Your own copyright statement to Your modifications and may provide additional or different license terms and conditions - respecting paragraph 4.a. – for use, reproduction, or Distribution of Your modifications, or for any such Derivatives of the Model as a whole, provided Your use, reproduction, and Distribution of the Model otherwise complies with the conditions stated in this License. 

5. Use-based restrictions. The restrictions set forth in Attachment A are considered Use-based restrictions. Therefore You cannot use the Model and the Derivatives of the Model for the specified restricted uses. You may use the Model subject to this License, including only for lawful purposes and in accordance with the License. Use may include creating any content with, finetuning, updating, running, training, evaluating and/or reparametrizing the Model. You shall require all of Your users who use the Model or a Derivative of the Model to comply with the terms of this paragraph (paragraph 5). 

6. The Output You Generate. Except as set forth herein, DeepSeek claims no rights in the Output You generate using the Model. You are accountable for the Output you generate and its subsequent uses. No use of the output can contravene any provision as stated in the License.

Section IV: OTHER PROVISIONS 

7. Updates and Runtime Restrictions. To the maximum extent permitted by law, DeepSeek reserves the right to restrict (remotely or otherwise) usage of the Model in violation of this License. 

8. Trademarks and related. Nothing in this License permits You to make use of DeepSeek’ trademarks, trade names, logos or to otherwise suggest endorsement or misrepresent the relationship between the parties; and any rights not expressly granted herein are reserved by DeepSeek. 

9. Personal information, IP rights and related. This Model may contain personal information and works with IP rights. You commit to complying with applicable laws and regulations in the handling of personal information and the use of such works. Please note that DeepSeek's license granted to you to use the Model does not imply that you have obtained a legitimate basis for processing the related information or works. As an independent personal information processor and IP rights user, you need to ensure full compliance with relevant legal and regulatory requirements when handling personal information and works with IP rights that may be contained in the Model, and are willing to assume solely any risks and consequences that may arise from that.
10. Disclaimer of Warranty. Unless required by applicable law or agreed to in writing, DeepSeek provides the Model and the Complementary Material on an "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied, including, without limitation, any warranties or conditions of TITLE, NON-INFRINGEMENT, MERCHANTABILITY, or FITNESS FOR A PARTICULAR PURPOSE. You are solely responsible for determining the appropriateness of using or redistributing the Model, Derivatives of the Model, and the Complementary Material and assume any risks associated with Your exercise of permissions under this License. 
11. Limitation of Liability. In no event and under no legal theory, whether in tort (including negligence), contract, or otherwise, unless required by applicable law (such as deliberate and grossly negligent acts) or agreed to in writing, shall DeepSeek be liable to You for damages, including any direct, indirect, special, incidental, or consequential damages of any character arising as a result of this License or out of the use or inability to use the Model and the Complementary Material (including but not limited to damages for loss of goodwill, work stoppage, computer failure or malfunction, or any and all other commercial damages or losses), even if DeepSeek has been advised of the possibility of such damages. 
12. Accepting Warranty or Additional Liability. While redistributing the Model, Derivatives of the Model and the Complementary Material thereof, You may choose to offer, and charge a fee for, acceptance of support, warranty, indemnity, or other liability obligations and/or rights consistent with this License. However, in accepting such obligations, You may act only on Your own behalf and on Your sole responsibility, not on behalf of DeepSeek, and only if You agree to indemnify, defend, and hold DeepSeek harmless for any liability incurred by, or claims asserted against, DeepSeek by reason of your accepting any such warranty or additional liability. 
13. If any provision of this License is held to be invalid, illegal or unenforceable, the remaining provisions shall be unaffected thereby and remain valid as if such provision had not been set forth herein.
14. Governing Law and Jurisdiction. This agreement will be governed and construed under PRC laws without regard to choice of law principles, and the UN Convention on Contracts for the International Sale of Goods does not apply to this agreement. The courts located in the domicile of Hangzhou DeepSeek Artificial Intelligence Fundamental Technology Research Co., Ltd. shall have exclusive jurisdiction of any dispute arising out of this agreement.
END OF TERMS AND CONDITIONS
Attachment A 
Use Restrictions
You agree not to use the Model or Derivatives of the Model:
-	In any way that violates any applicable national or international law or regulation or infringes upon the lawful rights and interests of any third party; 
-	For military use in any way;
-	For the purpose of exploiting, harming or attempting to exploit or harm minors in any way; 
-	To generate or disseminate verifiably false information and/or content with the purpose of harming others; 
-	To generate or disseminate inappropriate content subject to applicable regulatory requirements;
-	To generate or disseminate personal identifiable information without due authorization or for unreasonable use; 
-	To defame, disparage or otherwise harass others; 
-	For fully automated decision making that adversely impacts an individual’s legal rights or otherwise creates or modifies a binding, enforceable obligation; 
-	For any use intended to or which has the effect of discriminating against or harming individuals or groups based on online or offline social behavior or known or predicted personal or personality characteristics; 
-	To exploit any of the vulnerabilities of a specific group of persons based on their age, social, physical or mental characteristics, in order to materially distort the behavior of a person pertaining to that group in a manner that causes or is likely to cause that person or another person physical or psychological harm; 
-	For any use intended to or which has the effect of discriminating against individuals or groups based on legally protected characteristics or categories.

```

## Family `nvidia/omni-embed-nemotron`

- Representative repo: https://huggingface.co/nvidia/omni-embed-nemotron-3b (1,223 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: LICENSE
- Gated: no

### `LICENSE` (verbatim)
Source: https://huggingface.co/nvidia/omni-embed-nemotron-3b/blob/main/LICENSE

```text
# NVIDIA License

## 1. Definitions

- “Licensor” means any person or entity that distributes its Work.
- “Work” means (a) the original work of authorship made available under this license, which may include software, documentation, or other files, and (b) any additions to or derivative works thereof that are made available under this license.
- The terms “reproduce,” “reproduction,” “derivative works,” and “distribution” have the meaning as provided under U.S. copyright law; provided, however, that for the purposes of this license, derivative works shall not include works that remain separable from, or merely link (or bind by name) to the interfaces of, the Work.
- Works are “made available” under this license by including in or with the Work either (a) a copyright notice referencing the applicability of this license to the Work, or (b) a copy of this license.

## 2. License Grant

### 2.1 Copyright Grant.
Subject to the terms and conditions of this license, each Licensor grants to you a perpetual, worldwide, non-exclusive, royalty-free, copyright license to use, reproduce, prepare derivative works of, publicly display, publicly perform, sublicense and distribute its Work and any resulting derivative works in any form.

## 3. Limitations

### 3.1 Redistribution.
You may reproduce or distribute the Work only if (a) you do so under this license, (b) you include a complete copy of this license with your distribution, and (c) you retain without modification any copyright, patent, trademark, or attribution notices that are present in the Work.

### 3.2 Derivative Works.
You may specify that additional or different terms apply to the use, reproduction, and distribution of your derivative works of the Work (“Your Terms”) only if (a) Your Terms provide that the use limitation in Section 3.3 applies to your derivative works, and (b) you identify the specific derivative works that are subject to Your Terms. Notwithstanding Your Terms, this license (including the redistribution requirements in Section 3.1) will continue to apply to the Work itself.

### 3.3 Use Limitation.
The Work and any derivative works thereof only may be used or intended for use non-commercially. Notwithstanding the foregoing, NVIDIA Corporation and its affiliates may use the Work and any derivative works commercially. As used herein, “non-commercially” means for research or evaluation purposes only.

### 3.4 Patent Claims.
If you bring or threaten to bring a patent claim against any Licensor (including any claim, cross-claim or counterclaim in a lawsuit) to enforce any patents that you allege are infringed by any Work, then your rights under this license from such Licensor (including the grant in Section 2.1) will terminate immediately.

### 3.5 Trademarks.
This license does not grant any rights to use any Licensor’s or its affiliates’ names, logos, or trademarks, except as necessary to reproduce the notices described in this license.

### 3.6 Termination.
If you violate any term of this license, then your rights under this license (including the grant in Section 2.1) will terminate immediately.

## 4. Disclaimer of Warranty.

THE WORK IS PROVIDED “AS IS” WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, EITHER EXPRESS OR IMPLIED, INCLUDING WARRANTIES OR CONDITIONS OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE, TITLE OR NON-INFRINGEMENT. YOU BEAR THE RISK OF UNDERTAKING ANY ACTIVITIES UNDER THIS LICENSE.

## 5. Limitation of Liability.

EXCEPT AS PROHIBITED BY APPLICABLE LAW, IN NO EVENT AND UNDER NO LEGAL THEORY, WHETHER IN TORT (INCLUDING NEGLIGENCE), CONTRACT, OR OTHERWISE SHALL ANY LICENSOR BE LIABLE TO YOU FOR DAMAGES, INCLUDING ANY DIRECT, INDIRECT, SPECIAL, INCIDENTAL, OR CONSEQUENTIAL DAMAGES ARISING OUT OF OR RELATED TO THIS LICENSE, THE USE OR INABILITY TO USE THE WORK (INCLUDING BUT NOT LIMITED TO LOSS OF GOODWILL, BUSINESS INTERRUPTION, LOST PROFITS OR DATA, COMPUTER FAILURE OR MALFUNCTION, OR ANY OTHER DAMAGES OR LOSSES), EVEN IF THE LICENSOR HAS BEEN ADVISED OF THE POSSIBILITY OF SUCH DAMAGES.
```

### Model card: License section (verbatim)

```text
Governing Terms for nvidia/omni-embed-nemotron-3b model: [NVIDIA OneWay Noncommercial License.](https://huggingface.co/nvidia/omni-embed-nemotron-3b/blob/main/LICENSE)

ADDITIONAL INFORMATION: [Qwen RESEARCH LICENSE AGREEMENT](https://huggingface.co/Qwen/Qwen2.5-Omni-3B/blob/main/LICENSE)


This project will download and install additional third-party open source software projects. Review the license terms of these open source projects before use.
```

## Family `bigcode/starcoderbase`

- Representative repo: https://huggingface.co/bigcode/starcoderbase-1b (1,219 downloads)
- Other repos: none
- HF license tags in family: bigcode-openrail-m
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: yes

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

### Model card: License section (verbatim)

```text
The model is licensed under the BigCode OpenRAIL-M v1 license agreement. You can find the full agreement [here](https://huggingface.co/spaces/bigcode/bigcode-model-license-agreement).
```

## Family `bodhan-ai/indic-ocr`

- Representative repo: https://huggingface.co/bodhan-ai/indic-ocr (1,210 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: yes

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

