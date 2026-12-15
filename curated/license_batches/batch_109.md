# License batch 109 (2026-12-15)

> For each model family below, classify into tiers A-E per 03_license_tiers.md (strict policy: debatable cases take the more conservative tier with a treatment_note). For each, output YAML: family, license_name, tier, conditions (list: mau_cap, attribution, naming_restriction, aup, maas_restriction, region_exclusion, output_use_restriction, copyleft_scope, non_commercial), the verbatim clause (<= 2 sentences) driving each condition, effective use-case verdicts (internal_tool, saas, on_device, finetune_redistribute, api_resale: allowed / conditional / prohibited / unclear), treatment_note, and confidence. Mark anything ambiguous E.

## Family `drbaph/ltx-2.3`

- Representative repo: https://huggingface.co/drbaph/LTX-2.3-FP8 (1,158 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: https://github.com/Lightricks/LTX-2/blob/main/LICENSE
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `tencent/hunyuanworld-voyager`

- Representative repo: https://huggingface.co/tencent/HunyuanWorld-Voyager (1,152 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: https://github.com/Tencent-Hunyuan/HunyuanWorld-Voyager/blob/main/LICENSE
- Gated: no

### `LICENSE` (verbatim)
Source: https://huggingface.co/tencent/HunyuanWorld-Voyager/blob/main/LICENSE

```text
TENCENT HUNYUANWORLD-VOYAGER COMMUNITY LICENSE AGREEMENT
Tencent HunyuanWorld-Voyager Release Date: September 2, 2025
THIS LICENSE AGREEMENT DOES NOT APPLY IN THE EUROPEAN UNION, UNITED KINGDOM AND SOUTH KOREA AND IS EXPRESSLY LIMITED TO THE TERRITORY, AS DEFINED BELOW.
By clicking to agree or by using, reproducing, modifying, distributing, performing or displaying any portion or element of the Tencent HunyuanWorld-Voyager Works, including via any Hosted Service, You will be deemed to have recognized and accepted the content of this Agreement, which is effective immediately.
1.	DEFINITIONS.
a.	“Acceptable Use Policy” shall mean the policy made available by Tencent as set forth in the Exhibit A.
b.	“Agreement” shall mean the terms and conditions for use, reproduction, distribution, modification, performance and displaying of Tencent HunyuanWorld-Voyager Works or any portion or element thereof set forth herein.
c.	“Documentation” shall mean the specifications, manuals and documentation for Tencent HunyuanWorld-Voyager made publicly available by Tencent.
d.	“Hosted Service” shall mean a hosted service offered via an application programming interface (API), web access, or any other electronic or remote means.
e.	“Licensee,” “You” or “Your” shall mean a natural person or legal entity exercising the rights granted by this Agreement and/or using the Tencent HunyuanWorld-Voyager Works for any purpose and in any field of use.
f.	“Materials” shall mean, collectively, Tencent’s proprietary Tencent HunyuanWorld-Voyager and Documentation (and any portion thereof) as made available by Tencent under this Agreement.
g.	“Model Derivatives” shall mean all: (i) modifications to Tencent HunyuanWorld-Voyager or any Model Derivative of Tencent HunyuanWorld-Voyager; (ii) works based on Tencent HunyuanWorld-Voyager or any Model Derivative of Tencent HunyuanWorld-Voyager; or (iii) any other machine learning model which is created by transfer of patterns of the weights, parameters, operations, or Output of Tencent HunyuanWorld-Voyager or any Model Derivative of Tencent HunyuanWorld-Voyager, to that model in order to cause that model to perform similarly to Tencent HunyuanWorld-Voyager or a Model Derivative of Tencent HunyuanWorld-Voyager, including distillation methods, methods that use intermediate data representations, or methods based on the generation of synthetic data Outputs by Tencent HunyuanWorld-Voyager or a Model Derivative of Tencent HunyuanWorld-Voyager for training that model. For clarity, Outputs by themselves are not deemed Model Derivatives.
h.	“Output” shall mean the information and/or content output of Tencent HunyuanWorld-Voyager or a Model Derivative that results from operating or otherwise using Tencent HunyuanWorld-Voyager or a Model Derivative, including via a Hosted Service.
i.	“Tencent,” “We” or “Us” shall mean the applicable entity or entities in the Tencent corporate family that own(s) intellectual property or other rights embodied in or utilized by the Materials..
j.	“Tencent HunyuanWorld-Voyager” shall mean the 3D generation models and their software and algorithms, including trained model weights, parameters (including optimizer states), machine-learning model code, inference-enabling code, training-enabling code, fine-tuning enabling code and other elements of the foregoing made publicly available by Us at [https://github.com/Tencent-Hunyuan/HunyuanWorld-Voyager].
k.	“Tencent HunyuanWorld-Voyager Works” shall mean: (i) the Materials; (ii) Model Derivatives; and (iii) all derivative works thereof.
l.	“Territory” shall mean the worldwide territory, excluding the territory of the European Union, United Kingdom and South Korea. 
m.	“Third Party” or “Third Parties” shall mean individuals or legal entities that are not under common control with Us or You.
n.	“including” shall mean including but not limited to.
2.	GRANT OF RIGHTS.
We grant You, for the Territory only, a non-exclusive, non-transferable and royalty-free limited license under Tencent’s intellectual property or other rights owned by Us embodied in or utilized by the Materials to use, reproduce, distribute, create derivative works of (including Model Derivatives), and make modifications to the Materials, only in accordance with the terms of this Agreement and the Acceptable Use Policy, and You must not violate (or encourage or permit anyone else to violate) any term of this Agreement or the Acceptable Use Policy.
3.	DISTRIBUTION.
You may, subject to Your compliance with this Agreement, distribute or make available to Third Parties the Tencent HunyuanWorld-Voyager Works, exclusively in the Territory, provided that You meet all of the following conditions:
a.	You must provide all such Third Party recipients of the Tencent HunyuanWorld-Voyager Works or products or services using them a copy of this Agreement;
b.	You must cause any modified files to carry prominent notices stating that You changed the files;
c.	You are encouraged to: (i) publish at least one technology introduction blogpost or one public statement expressing Your experience of using the Tencent HunyuanWorld-Voyager Works; and (ii) mark the products or services developed by using the Tencent HunyuanWorld-Voyager Works to indicate that the product/service is “Powered by Tencent Hunyuan”; and
d.	All distributions to Third Parties (other than through a Hosted Service) must be accompanied by a “Notice” text file that contains the following notice: “Tencent HunyuanWorld-Voyager is licensed under the Tencent HunyuanWorld-Voyager Community License Agreement, Copyright © 2025 Tencent. All Rights Reserved. The trademark rights of “Tencent Hunyuan” are owned by Tencent or its affiliate.”
You may add Your own copyright statement to Your modifications and, except as set forth in this Section and in Section 5, may provide additional or different license terms and conditions for use, reproduction, or distribution of Your modifications, or for any such Model Derivatives as a whole, provided Your use, reproduction, modification, distribution, performance and display of the work otherwise complies with the terms and conditions of this Agreement (including as regards the Territory). If You receive Tencent HunyuanWorld-Voyager Works from a Licensee as part of an integrated end user product, then this Section 3 of this Agreement will not apply to You.
e.  In the event that You use, integrate, implement, or otherwise deploy the Tencent Hunyuan Works, in whole or in part, to provide, enable, or support any service, product, or functionality to third parties, You shall clearly, accurately, and prominently disclose to all end users the full legal name and entity of the actual provider of such service, product, or functionality. You shall expressly and conspicuously state that Tencent is not affiliated with, associated with, sponsoring, or endorsing any such service, product, or functionality. You shall not use or display any name, logo, trademark, trade name, or other indicia of Tencent in any manner that could be construed as, or be likely to create, confusion, deception, or a false impression regarding any relationship, affiliation, sponsorship, or endorsement by Tencent. 
4.	ADDITIONAL COMMERCIAL TERMS.
If, on the Tencent HunyuanWorld-Voyager version release date, the monthly active users of all products or services made available by or for Licensee is greater than 1 million monthly active users in the preceding calendar month, You must request a license from Tencent, which Tencent may grant to You in its sole discretion, and You are not authorized to exercise any of the rights under this Agreement unless or until Tencent otherwise expressly grants You such rights. 
Subject to Tencent's written approval, you may request a license for the use of Tencent HunyuanWorld-Voyager by submitting the following information to hunyuan3d@tencent.com:
a.	Your company’s name and associated business sector that plans to use Tencent HunyuanWorld-Voyager.
b.	Your intended use case and the purpose of using Tencent HunyuanWorld-Voyager.
c.	Your plans to modify Tencent HunyuanWorld-Voyager or create Model Derivatives.
5.	RULES OF USE.
a.	Your use of the Tencent HunyuanWorld-Voyager Works must comply with applicable laws and regulations (including trade compliance laws and regulations) and adhere to the Acceptable Use Policy for the Tencent HunyuanWorld-Voyager Works, which is hereby incorporated by reference into this Agreement. You must include the use restrictions referenced in these Sections 5(a) and 5(b) as an enforceable provision in any agreement (e.g., license agreement, terms of use, etc.) governing the use and/or distribution of Tencent HunyuanWorld-Voyager Works and You must provide notice to subsequent users to whom You distribute that Tencent HunyuanWorld-Voyager Works are subject to the use restrictions in these Sections 5(a) and 5(b).
b.	You must not use the Tencent HunyuanWorld-Voyager Works or any Output or results of the Tencent HunyuanWorld-Voyager Works to improve any other AI model (other than Tencent HunyuanWorld-Voyager or Model Derivatives thereof).
c.	You must not use, reproduce, modify, distribute, or display the Tencent HunyuanWorld-Voyager Works, Output or results of the Tencent HunyuanWorld-Voyager Works outside the Territory. Any such use outside the Territory is unlicensed and unauthorized under this Agreement.
6.	INTELLECTUAL PROPERTY.
a.	Subject to Tencent’s ownership of Tencent HunyuanWorld-Voyager Works made by or for Tencent and intellectual property rights therein, conditioned upon Your compliance with the terms and conditions of this Agreement, as between You and Tencent, You will be the owner of any derivative works and modifications of the Materials and any Model Derivatives that are made by or for You.
b.	No trademark licenses are granted under this Agreement, and in connection with the Tencent HunyuanWorld-Voyager Works, Licensee may not use any name or mark owned by or associated with Tencent or any of its affiliates, except as required for reasonable and customary use in describing and distributing the Tencent HunyuanWorld-Voyager Works. Tencent hereby grants You a license to use “Tencent Hunyuan” (the “Mark”) in the Territory solely as required to comply with the provisions of Section 3(c), provided that You comply with any applicable laws related to trademark protection. All goodwill arising out of Your use of the Mark will inure to the benefit of Tencent.
c.	If You commence a lawsuit or other proceedings (including a cross-claim or counterclaim in a lawsuit) against Us or any person or entity alleging that the Materials or any Output, or any portion of any of the foregoing, infringe any intellectual property or other right owned or licensable by You, then all licenses granted to You under this Agreement shall terminate as of the date such lawsuit or other proceeding is filed. You will defend, indemnify and hold harmless Us from and against any claim by any Third Party arising out of or related to Your or the Third Party’s use or distribution of the Tencent HunyuanWorld-Voyager Works.
d.	Tencent claims no rights in Outputs You generate. You and Your users are solely responsible for Outputs and their subsequent uses.
7.	DISCLAIMERS OF WARRANTY AND LIMITATIONS OF LIABILITY.
a.	We are not obligated to support, update, provide training for, or develop any further version of the Tencent HunyuanWorld-Voyager Works or to grant any license thereto.
b.	UNLESS AND ONLY TO THE EXTENT REQUIRED BY APPLICABLE LAW, THE TENCENT HUNYUANWORLD-VOYAGER WORKS AND ANY OUTPUT AND RESULTS THEREFROM ARE PROVIDED “AS IS” WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES OF ANY KIND INCLUDING ANY WARRANTIES OF TITLE, MERCHANTABILITY, NONINFRINGEMENT, COURSE OF DEALING, USAGE OF TRADE, OR FITNESS FOR A PARTICULAR PURPOSE. YOU ARE SOLELY RESPONSIBLE FOR DETERMINING THE APPROPRIATENESS OF USING, REPRODUCING, MODIFYING, PERFORMING, DISPLAYING OR DISTRIBUTING ANY OF THE TENCENT HUNYUANWORLD-VOYAGER WORKS OR OUTPUTS AND ASSUME ANY AND ALL RISKS ASSOCIATED WITH YOUR OR A THIRD PARTY’S USE OR DISTRIBUTION OF ANY OF THE TENCENT HUNYUANWORLD-VOYAGER WORKS OR OUTPUTS AND YOUR EXERCISE OF RIGHTS AND PERMISSIONS UNDER THIS AGREEMENT.
c.	TO THE FULLEST EXTENT PERMITTED BY APPLICABLE LAW, IN NO EVENT SHALL TENCENT OR ITS AFFILIATES BE LIABLE UNDER ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, TORT, NEGLIGENCE, PRODUCTS LIABILITY, OR OTHERWISE, FOR ANY DAMAGES, INCLUDING ANY DIRECT, INDIRECT, SPECIAL, INCIDENTAL, EXEMPLARY, CONSEQUENTIAL OR PUNITIVE DAMAGES, OR LOST PROFITS OF ANY KIND ARISING FROM THIS AGREEMENT OR RELATED TO ANY OF THE TENCENT HUNYUANWORLD-VOYAGER WORKS OR OUTPUTS, EVEN IF TENCENT OR ITS AFFILIATES HAVE BEEN ADVISED OF THE POSSIBILITY OF ANY OF THE FOREGOING.
8.	SURVIVAL AND TERMINATION.
a.	The term of this Agreement shall commence upon Your acceptance of this Agreement or access to the Materials and will continue in full force and effect until terminated in accordance with the terms and conditions herein.
b.	We may terminate this Agreement if You breach any of the terms or conditions of this Agreement. Upon termination of this Agreement, You must promptly delete and cease use of the Tencent HunyuanWorld-Voyager Works. Sections 6(a), 6(c), 7 and 9 shall survive the termination of this Agreement.
9.	GOVERNING LAW AND JURISDICTION.
a.	This Agreement and any dispute arising out of or relating to it will be governed by the laws of the Hong Kong Special Administrative Region of the People’s Republic of China, without regard to conflict of law principles, and the UN Convention on Contracts for the International Sale of Goods does not apply to this Agreement.
b.	Exclusive jurisdiction and venue for any dispute arising out of or relating to this Agreement will be a court of competent jurisdiction in the Hong Kong Special Administrative Region of the People’s Republic of China, and Tencent and Licensee consent to the exclusive jurisdiction of such court with respect to any such dispute.
 
EXHIBIT A
ACCEPTABLE USE POLICY

Tencent reserves the right to update this Acceptable Use Policy from time to time.
Last modified: November 5, 2024

Tencent endeavors to promote safe and fair use of its tools and features, including Tencent HunyuanWorld-Voyager. You agree not to use Tencent HunyuanWorld-Voyager or Model Derivatives:
1.	Outside the Territory;
2.	In any way that violates any applicable national, federal, state, local, international or any other law or regulation;
3.	To harm Yourself or others;
4.	To repurpose or distribute output from Tencent HunyuanWorld-Voyager or any Model Derivatives to harm Yourself or others; 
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
Source: https://huggingface.co/tencent/HunyuanWorld-Voyager/blob/main/NOTICE

```text
Usage and Legal Notices:

Tencent is pleased to support the open source community by making Tencent HunyuanWorld-Voyager available.

Copyright (C) 2025 Tencent. All rights reserved. The below model in this distribution may have been modified by Tencent ("Tencent Modifications"). All Tencent Modifications are Copyright (C) Tencent.

Tencent HunyuanWorld-Voyager is licensed under TENCENT HUNYUANWORLD-VOYAGER COMMUNITY LICENSE AGREEMENT, which can be found in this repository called "LICENSE", except for the third-party components listed below. Tencent HunyuanWorld-Voyager does not impose any additional limitations beyond what is outlined in the respective licenses of these third-party components. Users must comply with all terms and conditions of original licenses of these third-party components and must ensure that the usage of the third party components adheres to all relevant laws and regulations. 

For avoidance of doubts, Tencent HunyuanWorld-Voyager means the large language models and their software and algorithms, including trained model weights, parameters (including optimizer states), machine-learning model code, inference-enabling code, training-enabling code, fine-tuning enabling code and other elements of the foregoing made publicly available by Tencent in accordance with the TENCENT HUNYUANWORLD-VOYAGER COMMUNITY LICENSE AGREEMENT.


Other dependencies and licenses:


Open Source Software Licensed under the TENCENT HUNYUAN COMMUNITY LICENSE AGREEMENT and Other Licenses of the Third-Party Components therein:
The below software in this distribution may have been modified by Tencent ("Tencent Modifications"). All Tencent Modifications are Copyright (C) 2025 Tencent. 
--------------------------------------------------------------------
1. HunyuanVideo-I2V
Copyright (C) 2025 THL A29 Limited, a Tencent company.  All rights reserved.


Terms of the TENCENT HUNYUAN COMMUNITY LICENSE AGREEMENT:
--------------------------------------------------------------------
TENCENT HUNYUAN COMMUNITY LICENSE AGREEMENT
Tencent HunyuanVideo-I2V Release Date: March 5, 2025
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
i.	“Tencent,” “We” or “Us” shall mean THL A29 Limited.
j.	“Tencent Hunyuan” shall mean the large language models, text/image/video/audio/3D generation models, and multimodal large language models and their software and algorithms, including trained model weights, parameters (including optimizer states), machine-learning model code, inference-enabling code, training-enabling code, fine-tuning enabling code and other elements of the foregoing made publicly available by Us, including, without limitation to, Tencent HunyuanVideo-I2V released at [ https://github.com/Tencent/HunyuanVideo-I2V ].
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


For the license of other third party components, please refer to the following URL:
https://github.com/Tencent-Hunyuan/HunyuanVideo-I2V/blob/main/Notice
```

## Family `akhooli/gpt2-small-arabic`

- Representative repo: https://huggingface.co/akhooli/gpt2-small-arabic (1,150 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `nbailab/borealis-embed`

- Representative repo: https://huggingface.co/NbAiLab/borealis-embed-212m (1,149 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: https://huggingface.co/NbAiLab/borealis-embed-212m/blob/main/LICENSE
- Gated: no

### `LICENSE` (verbatim)
Source: https://huggingface.co/NbAiLab/borealis-embed-212m/blob/main/LICENSE

```text
                               NB-License
                         Version 1.0, June 2026
                        https://ai.nb.no/license/

This license (henceforth: NB-license) establishes terms and conditions for use
of Borealis models with the following copyright notice: Borealis Copyright 2026
Nasjonalbiblioteket.

This model is a fine-tuned derivative of Gemma 3, licensed under the Gemma Terms
of Use. The original model is available from Google at
https://deepmind.google/models/gemma/gemma-3/. Modifications, fine-tuning, and
subsequent derivative works are distributed under the NB-license. The original
Gemma Terms of Use notices, disclaimers, attribution, and use restrictions
remain fully intact and are provided at https://ai.google.dev/gemma/terms. The
additional usage restrictions apply only to our derivative work.

1. Definitions.

- "License" means the terms and conditions for use, reproduction, and
Distribution as defined in this document.

- "Licensor" means the copyright owner or entity authorized by the copyright
owner that is granting the License, including the persons or entities that may
have rights in the Model and/or distributing the Model.

- "You" (or "Your") means an individual or Legal Entity exercising permissions
granted by this License and/or making use of the Model for whichever purpose and
in any field of use, including usage of the Model in an end-use application -
e.g. chatbot, translator, image generator.

- "Third Parties" means individuals or legal entities that are not under common
control with Licensor or You.

- "Data" means a collection of information and/or content extracted from the
dataset used with the Model, including to train, pretrain, or otherwise evaluate
the Model. The Data is not licensed under this License.

- "Output" means the results of operating a Model as embodied in informational
content resulting therefrom.

- "Model" means any accompanying machine-learning based assemblies (including
checkpoints), consisting of learnt weights, parameters (including optimizer
states), corresponding to the model architecture as embodied in the
Complementary Material, that have been trained or tuned, in whole or in part on
the Data, using the Complementary Material.

- "Derivatives of the Model" means all modifications to the Model, works based
on the Model, or any other model which is created or initialized by transfer of
patterns of the weights, parameters, activations or output of the Model, to the
other model, in order to cause the other model to perform similarly to the
Model, including - but not limited to - distillation methods entailing the use
of intermediate data representations or methods based on the generation of
synthetic data by the Model for training the other model.

- "Complementary Material" means the accompanying source code and scripts used
to define, run, load, benchmark or evaluate the Model, and used to prepare data
for training or evaluation, if any. This includes any accompanying
documentation, tutorials, examples, etc, if any.

- "Distribution" means any transmission, reproduction, publication or other
sharing of the Model or Derivatives of the Model to a third party, including
providing the Model as a hosted service made available by electronic or other
remote means - e.g. API-based or web access.

- “Use” includes accessing and utilizing a Model or Derivates of a Model,  which
may also include creating content, fine-tuning, updating, running, training,
evaluating and/or re-parametrizing such Model or Derivates of a Model.

- "Contribution" means any work of authorship, including the original version of
the Model and any modifications or additions to that Model or Derivatives of the
Model thereof, that is intentionally submitted to Licensor for inclusion in the
Model.

- "Contributor" means Licensor and any individual or Legal Entity on behalf of
whom a Contribution has been received by Licensor and subsequently incorporated
within the Model.

2. Grant of License.

Subject to the terms and conditions of this License, each Contributor hereby
grants to You a time-unlimited, worldwide, non-exclusive, no-charge, royalty-
free license to use, make, have made, reproduce, prepare derivatives of the
model, publicly display, publicly perform, sublicense, offer to sell, sell,
import and otherwise transfer or distribute the model and derivatives of the
model.

3. Redistribution

You may reproduce and distribute copies of the model or derivatives of the model
in any medium, with or without modifications, provided that You meet the
following conditions: (a) You must give any other recipients of the model or
derivatives of the model a copy of this License; and (b) You must retain all
copyright notices in any redistribution of the model or derivatives of the
model, excluding those notices that do not pertain to any part of a derivative
of the model; and (c) You must include the use-based restrictions in section 4
as a condition precedent to effect any type of legal agreement (e.g. a license)
governing the use and/or distribution of the model or its Derivatives, and give
such notice to any subsequent Third Party recipients;

4. Use-based Restrictions.

You can only use the Model in compliance with the following conditions:

(a) You must comply with applicable laws and regulations.

(b) You must not use the model to intentionally recreate material from the
training data, whether protected by intellectual property rights or as personal
data

(c) Neither the name of the National library nor the names of creators or
publishers of training data may be used to endorse or promote products derived
from this model without specific prior written permission.

(d) You must not use the Model or its outputs, to provide end-user services
whose primary purpose is to summarize, restate, copy, or otherwise replace
services for access to the press publications licensed as training data, unless you have a separate agreement with the
copyright holders. This includes, but is not limited to, services that provide
users with functional substitutes for access to the original press content.

5. Outputs.

Except as set forth herein, Licensor claims no rights in the Output You generate
with a model. You are accountable for the Output You generate and its subsequent
uses. No use of the Output may contravene any provision as stated in this
License, hereunder section 4 on use-based restrictions.

6. Disclaimer of Warranty.

Unless required by applicable law or agreed to in writing, Licensor provides the
Work (and each Contributor provides its Contributions) on an "AS IS" BASIS,
WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied,
including, without limitation, any warranties or conditions of TITLE, NON-
INFRINGEMENT, MERCHANTABILITY, or FITNESS FOR A PARTICULAR PURPOSE. You are
solely responsible for determining the appropriateness of using or
redistributing the Work and assume any risks associated with Your exercise of
permissions under this License. The Licensor makes no representations or
warranties that the Model or its Output will be free from factual inaccuracies,
biases, or potential misinterpretation of the underlying training data. You are
solely responsible for ensuring that any use of the Model adheres to applicable
legal and ethical standards.

7. Limitation of Liability.

In no event and under no legal theory, whether in tort (including negligence),
contract, or otherwise, unless required by applicable law (such as deliberate
and grossly negligent acts) or agreed to in writing, shall any Contributor be
liable to You for damages, including any direct, indirect, special, incidental,
or consequential damages of any character arising as a result of this License or
out of the use or inability to use the Work (including but not limited to
damages for loss of goodwill, work stoppage, computer failure or malfunction, or
any and all other commercial damages or losses), even if such Contributor has
been advised of the possibility of such damages.

8. Accepting Warranty or Additional Liability.

While redistributing the Work or Derivative Works thereof, You may choose to
offer, and charge a fee for, acceptance of support, warranty, indemnity, or
other liability obligations and/or rights consistent with this License. However,
in accepting such obligations, You may act only on Your own behalf and on Your
sole responsibility, not on behalf of any other Contributor, and only if You
agree to indemnify, defend, and hold each Contributor harmless for any liability
incurred by, or claims asserted against, such Contributor by reason of your
accepting any such warranty or additional liability.

9. Term and Termination.

The term of this Agreement will commence upon your acceptance of this Agreement
and will continue in full force and effect until terminated in accordance with
the terms and conditions herein. Licensor may terminate this Agreement if you
are in breach of any term or condition of this Agreement. Upon termination of
this Agreement, you shall cease use of the licensed model. Section 7 shall
survive the termination of this Agreement. Termination of the agreement does not
affect your continued rights to use parts of the model the licensed model was
based on (if warm trained) under its original license.

10. Governing Law and Jurisdiction.

This Agreement will be governed and construed under the laws of Norway. The Oslo
District Court shall have exclusive jurisdiction of any dispute arising out of
this Agreement.

```

### `LICENSE_FAQ.pdf` (verbatim, truncated)
Source: https://huggingface.co/NbAiLab/borealis-embed-212m/blob/main/LICENSE_FAQ.pdf

```text
%PDF-1.7
%����
1 0 obj
<</Type/Catalog/Pages 2 0 R/Lang(en) /StructTreeRoot 28 0 R/Outlines 22 0 R/MarkInfo<</Marked true>>/Metadata 86 0 R/ViewerPreferences 87 0 R>>
endobj
2 0 obj
<</Type/Pages/Count 2/Kids[ 3 0 R 17 0 R] >>
endobj
3 0 obj
<</Type/Page/Parent 2 0 R/Resources<</Font<</F1 5 0 R/F2 12 0 R/F3 14 0 R>>/ExtGState<</GS10 10 0 R/GS11 11 0 R>>/ProcSet[/PDF/Text/ImageB/ImageC/ImageI] >>/Annots[ 16 0 R] /MediaBox[ 0 0 595.25 842] /Contents 4 0 R/Group<</Type/Group/S/Transparency/CS/DeviceRGB>>/Tabs/S/StructParents 0>>
endobj
4 0 obj
<</Filter/FlateDecode/Length 3105>>
stream
x��\[o�8~���Gk0�E�F-
/�6-f�ә�(�<8�$��V6v:���ěH[��h,ɔxxn��E�f����͛ٯ�~y%�.vw�d��~��������迗	J�?J�(��*G$�hF����ŗ������������n6���K"�	*�<*�Uet�e�>~�It�g���)nN?^^|}�$��<��g��i�>i1�ś$}_�1��ӷsB�'��\�^�sL�'N�z�!�,�')������9��8L��xלc\�yrM�$��7���ݜ����?./�/�uy�|#6�ҬD��pK�h��D����Ȕ$>S�i���$!�$C("cQ�P�%��>��l�f1�.�<��l���,c�6_���^]�#aО-b9F��������Y�o��o�a���b\Njm�(&���a����pE��6�l��_Z����P�/MrD��}Q�y�kCl�I�I�3��H�G�7�����/9R���n+!{C�^��jD�aTz�39M�2�n�����qE���g���si����\�e�{����y�����87���d�@��݂�h=B-e}�#�)�T7�d��/�U�z,1�R��M'�pC½IwfRx��uh�j��G�-��ٴ�ՈOd�0�`p��UyG� �&��N:�5�ny��2��I4[��׾R<�?lu, ;HZ��Ǎ�y:�f^�(�Τ�D�pR����BI�6����Mi�|��o ��}\05��^p |A�
L.�i@��?��E�mOq
��W�@�Xb�����/ƃ��z#�iJ͑[Эz�揄��}�ju���������t�}i�-Ƣ(IP����R�H�>
����ڄ�V����t�a�Dm'����dW=��|��JH� �ey?��"���5�1�뛅&	�n�ٶ|��V�)�듄�i�rs�0d%!ƢQ�p���;oPJ���8.%~W¶@��w#4��i�rVFԡS�V���- ��à��$�����}�19f@�mҔb�H�x�{@�n�j�n��|5@��>;>�6����^��+��j�Z���є��.�����j�ɂN�k���
�>jjK���py*<ox��dT�o���=?о
���"�vʑ�N���~P���E� �A�H5R0�s�*�S#<Y�8C��>Ȉ�?�3>�[�C�HA@u2a8tpPR��PJt�V.���Iʡ��)5�[5��_V���U��ʊssIc�?�"sq�$6�=��^s%�6zl�
���
:�0�I�Y��vo
��񒧸,3/Sm�83Z-�K���)c<u1�Ѕs�U�"$9u!h5';2�����:�Sy�]@��#ɼD)�
0�g"S�Nò��Ӷ�@�#A��텆�Y� �v���Y	h�+A���S�T�ߨ����K�f'!���=� �W��E���Ы�o] ~�US�إ�8��F���jL�����q#k��w�V.Rj�=+ޏ��iΑ�;r;n��\�������'�Q�G7K���5۵����mog�L١,���!t��uKJ�����JG�a�/�O�b����~{˺Qp= v�LHV������h��٫�L���헏2S���Q�uf�#V>����dZhO�X��iUL�.z<�]�m��'���c� �L�md0 ��ɀi�uǙ.sld�ɣ��j5�i�܂�&���"�%����)Vp'�j�	�G���9<w��6�*�e��[C\���6�43K���}d�H9��	�b;��.y���#��K�[.I~���1�s=<��`���K]� |��qZ�.��C�X�� ���q���F�Dm�R%U���QP1�c	���;�y����K�0#h�8g����Y"���즳ִ<Mg�B��q+eq�[.@i��*������9��(��M�>)P�G���qFy��`=ܖ�M-���*e��q��kl�F�z�J�.��-p�Jo�k��X��fGhwcT�Z:��Og�]�C����%�33>��s�d)ܥa��wقe���jWJ�Bg����ʈ.uk��?�J�q�ot�["��#�>��Y��r������Τ���-*�ѵi��%��.6�b���<�-b[���)�Y����B`��[TB=k
����?�BU?���BǴZK|R6��ݴ#3p>{����m�zx���D Φ�����>j��Fj�|����2����M�
�,�NP@�� ��Su'D���)�(:����`@x���0���ka�Ӫ� �{�d��G"[dW��fH&�g~���p����\�Gy��)`��8CT� ���� ��f���<18��>vyn��S��2�_ cug���ۯ����x���ii��7��̿�:�ߟ*�~s-fzQ�L�`Hi@	Bn�.�/�����0!�4�NZP&p����*���*��0�0ڗ��ř{��.��zؠ��'�'�e��;}�?24"#�m'�ΣQ�l�yA�o���y�򎣞2���S���柎L�ڕ����w[ڣ�y��jw�,V���B�O��"��)#��xp���vT��Nƣ��ٹKU±�:Z_�-
�s����f_h4V�(�kc5���ѹo��"M�%-��4��1X8�ˊ��4t�0LsˆR��g�\�o��u����!X���U����[���^Ey��P~������Uધ���>6����pX,�׫���>����ק������nqx�w��/�~�C]��(&8�/����d�1|լ���xb8A9̵���m�,췔l�/��!Hw�n{s�����${����5G�⚃�����<q�3�ٌ'�^
���?؟����3�L��:����L������[n�5{\zo�`
����O�<Q������U����c�g�}k
h���|t����,(j�V�_DuE��8u̱��x}����͛&?`Ե�I���tv��3���l$C��"%���߮)����+�?\���ơf���W�;�=�ܶQjw;��۰=�"�B�I���:e�
endstream
endobj
5 0 obj
<</Type/Font/Subtype/Type0/BaseFont/BCDEEE+AptosDisplay/Encoding/Identity-H/DescendantFonts 6 0 R/ToUnicode 78 0 R>>
endobj
6 0 obj
[ 7 0 R] 
endobj
7 0 obj
<</BaseFont/BCDEEE+AptosDisplay/Subtype/CIDFontType2/Type/Font/CIDToGIDMap/Identity/DW 1000/CIDSystemInfo 8 0 R/FontDescriptor 9 0 R/W 80 0 R>>
endobj
8 0 obj
<</Ordering(Identity) /Registry(Adobe) /Supplement 0>>
endobj
9 0 obj
<</Type/FontDescriptor/FontName/BCDEEE+AptosDisplay/Flags 32/ItalicAngle 0/Ascent 939/Descent -282/CapHeight 939/AvgWidth 540/MaxWidth 1672/FontWeight 400/XHeight 250/StemV 54/FontBBox[ -503 -282 1169 939] /FontFile2 79 0 R>>
endobj
10 0 obj
<</Type/ExtGState/BM/Normal/ca 1>>
endobj
11 0 obj
<</Type/ExtGState/BM/Normal/CA 1>>
endobj
12 0 obj
<</Type/Font/Subtype/TrueType/Name/F2/BaseFont/BCDFEE+AptosDisplay/Encoding/WinAnsiEncoding/FontDescriptor 13 0 R/FirstChar 32/LastChar 121/Widths 81 0 R>>
endobj
13 0 obj
<</Type/FontDescriptor/FontName/BCDFEE+AptosDisplay/Flags 32/ItalicAngle 0/Ascent 939/Descent -282/CapHeight 939/AvgWidth 540/MaxWidth 1672/FontWeight 400/XHeight 250/StemV 54/FontBBox[ -503 -282 1169 939] /FontFile2 79 0 R>>
endobj
14 0 obj
<</Type/Font/Subtype/TrueType/Name/F3/BaseFont/BCDGEE+ArialMT/Encoding/WinAnsiEncoding/FontDescriptor 15 0 R/FirstChar 32/LastChar 121/Widths 82 0 R>>
endobj
15 0 obj
<</Type/FontDescriptor/FontName/BCDGEE+ArialMT/Flags 32/ItalicAngle 0/Ascent 905/Descent -210/CapHeight 728/AvgWidth 441/MaxWidth 2665/FontWeight 400/XHeight 250/Leading 33/StemV 44/FontBBox[ -665 -210 2000 728] /FontFile2 83 0 R>>
endobj
16 0 obj
<</Subtype/Link/Rect[ 295.42 460.4 303.81 474.95] /BS<</W 0>>/F 4/Dest[ 3 0 R/XYZ 68 82 0] /StructParent 1>>
endobj
17 0 obj
<</Type/Page/Parent 2 0 R/Resources<</Font<</F3 14 0 R/F4 19 0 R/F2 12 0 R>>/ExtGState<</GS10 10 0 R/GS11 11 0 R>>/ProcSet[/PDF/Text/ImageB/ImageC/ImageI] >>/MediaBox[ 0 0 595.25 842] /Contents 18 0 R/Group<</Type/Group/S/Transparency/CS/DeviceRGB>>/Tabs/S/StructParents 2>>
endobj
18 0 obj
<</Filter/FlateDecode/Length 4105>>
stream
x��]�o7�n���~��f�o�.i/Hq�.�"�Y�����fm���o�%9Crf�V���+i�����ۻ�m��7�|���${����M2��^�z1�����w/�?�ϲ4���m�dI��ҼJ�2O>m��~�Kr{~������?�D�����L��e�H�,m�*i�,]4�嶿��[�%7]���f�*��W�g�f�����m��b�̫���E9� ���y�/ܪ�� ��4���Ǽ��>�GѥN��������ߝ������{�qx����A�����>�kr�����=�}~�%˫*�1��4o�ǩE�V�@{9ť�|7W�GoA��W���,��2\�V�(ƛ+�m�����^q�<00�\�8<.B;��`�X����"M_��J#�e��y���$}@�b��5��j`Oϼ�o�85?;}Ų�x�����gHfo�7��˂��'fE�
�51զ��qvh�{[�����G�"KEAӔ\�����r�n��dâf��M�<ϴ"R�td"����UTy��
2P���g��92vߘc�(�2��5��a�\���_����$*u�����m�mS!�&d
2ʦ\���S=ٟ�Ɛ��܂��^ZO��+�	@��q�w�b�sQ���@d�iV7��&1���G�$xj�9����`�eD �1�y���vnp����C4�� n�7�݀} �՝����|�Ѻ(5�H���'�vp��a�ȝGhhڱcD�n�/�^(L��"����fB�[)��[��[���B0j�j���ѓՠ� u�B�(��]�{ޅ��ڈ� 1[�����lK9�����e�e���:�1��¬��%Flcb�<�Q9����"�o�r!a9nD��W%;���Y��l���\����޹�ػ��
�0%I��:��<c��sp�66�����J�q�l��o�)��ǗI�&ĉRuۦa)EP~*��"-�����E�КC�܁ݘ�9� Aa㵔�}�_�L���Ll1��y[6�U=�<j�`�� ����S��X��e��G M��#!�=Y]��"ht^|�qMνY¥u��t��G�ʸ���q��j����aM���{w:�p���hȂ*o����[m|�B����Q���.s�hXs*�r2b��3H1�,�]$f�+���%eX��(b�!�qo=
|�e���ח;� ����~�FSJ@P�H� 2�͋DBE��*"�.Ң��72�`Z�@�1h����{#Î���" ���_�%}�{gr��r�~Di|��9U��邉����1�A�@�A��q ˺�������|�H޶�U>o������B��J^ؽ�a@�&�����̸�I&�^��dDTi��?��?�"ו�,��G����ƕ]AN�3�p�w��]���ךX?��%��*�EZr+��	4	V�H��Û���8�2S#�3>�=9���2���j܎�x��e9O�����i�
eH%�>��i���b'/1CѪ�#�D�DL��Q�.SQ
��q'�&x#LƬY+o��ݙx�I�ĖȪ�SA%|Ff��i4zD�+��(!�$��\��y/�*&V�oB��0z������]�G4�^��rڈ����r�z@Kcd� `y �N��`����L7�	ɺ�Dɺ�j(e�@Qy*��<��x�ڪ���U�CAR\as��#Ⱥ�hza\嵎�jo�>t�(XÆ��֡8����o�s�AL4�{��@~��Q]�f#oSA�К�����AT6݃�4 l��s�T�J�3ߒ���?�`z�ےD��oA����P�p�օTt���0�I(P���	u ND�K�(���n�q� �E���l�F�>w(v�0����y��w�O��e��C�b�Շ��E8GO�fROĴ� ���3-r�������!��GyĖ�R&,���Z�gOW6j��ð�����l!<���N.�F�+��r��Y��|U�*�Db#��t�?����Q�>�|�%!�o |q��Ɲ��2'"o�v�:&��/G<�z�^E �,�f��o���O#\�'�l|A
��ȍ	1n܌- !=B�e�
��Wzy��s�!���9����2����RmM���Z�#�ʒ�
�_t����"�d͐��h�(�"�^�@@1o=H������0(��U�d\��Gr�r��.�
Ի��!$���(S�Y{���{��N$G@O�L�#5m���F�H��o�fo�-Nmâ��H��b48�.e��� �������Q�暤�� �Pt��0�"S;s@���Y�϶�ʮ,�%�ȉaL���	�@Ė�"�;�ژ�/�d�a�@T����dY�IUO�q�'Jߕ���黨����	�����l�HEզU�5�[����`��� JC��pq;D)��Ls�/���@�A�g���F0�$�Pj��e�����s����T����A�޴�ކ�����@1lt� �'q�2R(��[g�H���`w(����=U�5�8��v�;. ����qįBd_���l�c�SG�R�{�ڪ�V<�V�P��'� ����&!��9�~1�&+�ON����R(�������,$Vo��6�CP�ܣ�dQg3WF��/uݤ"��5z&���9ם�꫞���u����Y��A^�؋�>��r[���i�vK�_���M<����&eKIw���eL��x�ojCM���]�*�snJ�����.>X�_g�h����G��1x��0�c�SaGź�I5��W�h�����{�7��'����OGU�U[���n��	��%����3G%����;C�
x�Eg�Ľ}e7V�u!a�j7M��/}^H��c�C�B�͐��#d�>�
�C# L�T�5�&�|�Q�����J����H��Td~d����b#eY+`b:�=���*KZ1.�/TU�m�
���Cu���]�+�o�9�w �|w������Hf	bn�jٌ�D[o��g��S\7�@m�F_�e�0W�c>��F����+;�n�8�Xݛ��N�H�U�����P��(��"n�S���	I�M+�T�ܸ1��D.�r���� s��~�ѴA0��ţvѤ�j$��R��9�j6��(���+��ш�!�80���}O) NoDD��A|
�"�	�Hϳ2�=��5�����1l�y&IY��טq���8�Sq�m$C� �}򺒝[#Uv��}�+�'>@c����ťH5�5�rq�������"���/���I�*�O�p�,$ �.��N�ᆿj�����OLd�o�sb2�lޜ�l�W��(j���<5I����Ly�gۻ��6�tC��E���\�G�_�^�?������խԅ��<���M����:\���[:��yl�<������b�[ot�}�M��P�������|�#��A/+t����Û?�w���f*�\�a�+�Z��'�壹��oGo�0UV�e{��L�ũ�;S��c�Nu��h��OI?[_�1}��2s+�yG�?F�`3=nи¾�H\T���]�^�:B|�r&����~�	��l�jz�"w��jr'���B������A49%�ǜK,18>X��%�'�+A�/��9~�$P����g9yo�8���]�l�c��p�j�%Rޠ9�=�i�h/��]���2s{-�㐘���r���D�Q�2]!�%�a���Vd�`�����8�[l/�v��[���hu,<,�D�ʼ���6?y+�k�����SY��¯�lǝd)|6!�1Z�F>Ag	M#��S��A��\��PPm��F��!΁�0��W@���F�ѥ!_P�L�Q�70|�-,�~'w�3�AO�>�w�0[�F�Զ��D�E�٨�/F���[�ޣY��gK�/3��~��M^�[t�e���l��B����{ƒ�؈���:VTȈ��-X�؇��C1<�L����B���Nus�?A�t)ק<��O��`����.,�fl��K���{S��@�~���e�Bz�����Fz��c�����&,f�@��I%��5Z�
endstream
endobj
19 0 obj
<</Type/Font/Subtype/TrueType/Name/F4/BaseFont/BCDHEE+Calibri/Encoding/WinAnsiEncoding/FontDescriptor 20 0 R/FirstChar 32/LastChar 32/Widths 84 0 R>>
endobj
20 0 obj
<</Type/FontDescriptor/FontName/BCDHEE+Calibri/Flags 32/ItalicAngle 0/Ascent 952/Descent -250/CapHeight 750/AvgWidth 521/MaxWidth 1743/FontWeight 400/XHeight 250/StemV 52/FontBBox[ -503 -250 1240 750] /FontFile2 85 0 R>>
endobj
21 0 obj
<</Author(�� O l a u s   I n g s k o g   B e r g s t r � m) /Creator(Microsoft Word) /CreationDate(D:20260521053528-07'00') /ModDate(D:20260521053528-07'00') >>
endobj
22 0 obj
<</Type/Outlines/First 23 0 R/Last 27 0 R>>
endobj
23 0 obj
<</Title(What licenses apply to the use of the model?) /Parent 22 0 R/Dest[ 3 0 R/XYZ 68 660 0] /Next 24 0 R>>
endobj
24 0 obj
<</Title(What kind of license is the NB-license?) /Parent 22 0 R/Dest[ 3 0 R/XYZ 68 538 0] /Prev 23 0 R/Next 25 0 R>>
endobj
25 0 obj
<</Title(What are the demands for use of the NB-license?) /Parent 22 0 R/Dest[ 3 0 R/XYZ 68 300 0] /Prev 24 0 R/Next 26 0 R>>
endobj
26 0 obj
<</Title(What are the use-based restrictions of the license?) /Parent 22 0 R/Dest[ 3 0 R/XYZ 68 164 0] /Prev 25 0 R/Next 27 0 R>>
endobj
27 0 obj
<</Title(Can I lose the license to use the model in original or derivative form?) /Parent 22 0 R/Dest[ 17 0 R/XYZ 68 246 0] /Prev 26 0 R>>
endobj
35 0 obj
<</Type/ObjStm/N 49/First 370/Filter/FlateDecode/Length 876>>
stream
x��VMo�H���=�8�P�6-��M;��=(ά�ƖE��7��z��l�8�f��'��1T����@\x2%�d*�EI� ��L�����&k���%��s��㑜�"�ry�CV��Ԩ4��T�l�����[.*#Ĝ��W����UĦ06l������Ŧ7�͚���y����aǃ�8����@vJm)�N<a�+]xr�,`�ߥ@8��f'�
�Ф5B �v��F�<>� b�6�$x�T�"�\V�ꕺL��fj��V�:��oQ���iѿ[Ǎ:���/R�KJ�3{�����.� |<D1!�z
c�w㎇��!�xH���U�a�$�Dj���0S�o��&���"o����n~2�UW�z;�Ӈ0�f���yIC�M.���t�z@a
����m����:;yqI�S�i*��>����䭒B�h��_����#iT�t�u�����/�tv��+1�(�J�+�s���8}�.N;�Ȅ1�oGat�d`l�e`|&�L'B���9ԬL�I�����'��i�~2%��N� �)�F
���jY�!8�W�p"ĊT�48B���qO<8��Ń^<x��Ŋ���xxxxxxA�� =b�KX��ghYj֮��!M�CC�;0���qh��� �g'���ҽ�_�����=y�S'T��/WP�i��y\��4ַ����>�5�U�wu��4�P���߻~�w����϶��i��	�V�b��^}�]�������OV��]�-�׫����+�P[v�F�_-��8�̧�޶���M��k;�Bҷ>�1$O�G�4��wۄu������������i���q��'�L;��)}�����Ͼ:A�?
endstream
endobj
78 0 obj
<</Filter/FlateDecode/Length 317>>
stream
x�]�Mn� ����e��l��&�e)uɋ��N��8E�1�d���$����O�<f��ͮ����Î�G{���i�X�g�	˨T�]	�b�I|q;O�F�#)K�|zqrv���O�D�w+�*}������^�����)�**���v��&X�l�ו�����q����0b�0�N���H��U���WE@�}�N���,��w�iΪ@|�@ZH����H��E�t�#�1�#�#�S�R���t�����1�Yt����`|m�bU#=cP�3!aP�� e���C��4�3k}�q����q���W�ф�����
endstream
endobj
79 0 obj
<</Filter/FlateDecode/Length 10060/Length1 23940>>
stream
x��|y|׹�93�l˶�`�m��b�����&��m�`K�-[#��,�0���(������L�B�fk�כn��]�MooB������i����wΌd�q�$�����ќ9�w����!�0B(*2ml-*n��~��	�ݭm��Z�?�@�s��X��'�r��ЌC���2��t�g����t�?���sn�#Y�P�( ����}qC.�@(��~oͽ���u���a@��D/�[��~�o�'�L����n����-��P������ܚ�� x�i��e��ي��Ō�wڞ;�/w T�SX�����Ϡb�������2�b���a�z矺OoO^�w��B����������kݸ�EE�S ��S��Bq��ч��<�|�~N`�J���+5�&�%�F2Y3�ɑJ^"�KN�O�2�e�L�1�q�9�l��V�Cϣ��ET�L	��2�^�WI˾\<�}���t�<�P�WI�^�4���r᫟��\
-:.�Z��������>�Rf������Ѽ�
��_��eҞ��~J�/�ӂ�i�ٿ}u�15(�ݏt�4/S�<�y��?��Vz��'��E{��S�������-뫷Y��a�f�d��'����q�.0�zzٿ��}z����O�d�_��?	��J"O��$�R��F��Q��U�q�yݼn^7�������Y/|����%O�w�峮a^A�_d�˾����S�n^7�|�׾b�o~����ȷ��[�t�1}����9q�R��� �Bըգ�mFvx�B#�Q�z/f�טp����j
��B�-�I��@�?a�#��R+8Qz5�G�«��AEx�O����:��S`����,�P�����z�' �4���a#^��q%n���� �kj����ۿ�[Go���=�w���������t���zmVK߽}�֮-��͛��Z��6nX����~횺�ZM|\>O���W����x|4
�A�ꠒ7����C���Q[��ә����)(˫%7oX"f@�`-�hl�76wvp��n:	#m�z�����
2�m�:#�b�kh?�];e�>2�炨)��#6�M��6��w�A�>�c���6�W!����Z�Hsk #wQ�z�l�_�R��#�u���4b���z��w��� gḠ"O����q�>[�t��0���u��|1�B��� �����P�	j�츤O<��q��Luw�y<�:.q��(CF� �p��1X����ٗL��Y�}HA�T�1�,qL#2PB&�(�E�8c�@�`L%�����%h�h��3������Z˘��&�)Τf�� #� lFO�q"��-t�"�3e_��Z$�Q�$c��1���� z����wv<�F��� QE����qf�Q?���`��q����M�l^-n4�v��l�y�|�]\�ޖ�7���<��Muc�|�:�8�0t��G�k*�Mټz���@�6�!�&�;��m�&�����	4�gؼq,��+�JЛB��۪�	����*�J�Q���*�3D���k����E�hj����5�;h��A��*{\�� ^fb�vm0�l����M[ H�2�@��7���'��}@���ԘcV�r����tD��C$�`��笠e4ת�fg'Y���P[�V=h�d
� v6g1g��qX���|�Dv��Cb>���E�t�{��S����T옾���OL��}� ��[�,x����E�AM4o|"����y@�,��R:�	�&w���:rw��
E_	���:t����l�����.�i��zR��k���Cc�� �0�u�/º�@��`���t'����ۀ4�G�	�6q�f��F!zt�\PO��'�E�n�(O�~x��VX�H e����6��u���}£�C�A��A,��0�7�z�Ǩ�m`DB��mtm�K�C�e��uf a�.Aq�-zHe	�7�B���R��" Yk��|Gm������8jj<�(���̀H��#���~A�q|�2ob�~�FXE�g-����~���d2��$�@��QC����A�&�l��2m�y��z�4;b0q�дK�E]���_���~���T偡�2�A�Vq&� �������@Hq��[���lT&q;�H����'w����M�#���6�	y%DVP�1Q��LN�
���I �z*B�p<�()�dNI>Y��.��G��t�E|�HyP�J)�l��~��*�RH���
���LO[ �:%�1���a���� f╸N������@A�_�I� ��k�t�-�a�~)y�闎3X	ٞ$#M�}��m7j�2Z������qԶC$5�uȳef�2��Q�b�2F�IL*#�T��@tRN���a��!�j�U�g#�����s$T�N�� ���17�yF�@����I$BՆO�*��
�K��`���V�څpSvD��%��`_];&5���"|.����1-*����\��V��9l4C���� RGn)��(UO��zѦq�'�Qdd��G1��8V�X�-�Nꪤ�4 ��T�c�A� &�2H����/���%2���=�։�Ϩ��&�a�ʉ�'��!�:�PM�/do�#P�����s�q"F1t��b��L�{e$%������Ґ��Nm���DS/��$��)7�ȝMTG�w���^b��(�یg�sV5��l�v�UqZe�I. ;��<D_cf�Y�����@���r�\|�K����:�gW���b��������np�&�\*�hǨz�9=�]\a���c�"�^�[A	�,~iv<yˋ�`�0~�4G�C�
n���U7�G�P�r\�D\�c`;�ɛԦ�&S8?���)F��΁w���:��1�Dy]�R��& 5�D�-�R#^������xҋ�e�h�+�	�lBX��I9f�89A8A���Ea���a��"A�UtT��(��,kͅ���a�悰vS�em�1�m[Рm]ֶ,k�>�mZ�i7ί�n���v���vݼ����6����>�����5�am]^X[����F�V�k�t���ua�I��vwY��kWpG�˹"��9��rNX[�k�jG��m�찶t�e풜�ڒ���8�1��E��0�� _�.\�M��r��gu�皴s٬Y]��Zn94�s��s��蚝��d��٥�*��,˨ܒej"�LҞ1kYFgZEj{J��=լ1'V���L�n�9�,�=�"�]Y�hO2Ǜfd��P��0�23fbM&9���Fm�Ƌ�pKcPմ%��ZI�Aš j���1���؝w��U���[;.��p�d��;�e�s2"�ш�B�R�h�1�M>�(6�y	\jG;��4>if&�W��Rÿ��'��P���:�Oy&J�h�9�#+��E��jE6�G��P{� �5�Q'P@��� } �Ê!�w �{�n�L��zX�A1� ��!���b"�-г��>��8�0*�ﹶ�8:�o�^�7 %�4T��LY3��y�\Y|�=^����MKÌ�T_�y�8�*cJjfŢ�;Rt)ys�K�J�3f�+�6�����.1��*f�#3J�Bɾ���hQnnqqh5�����&�XQYֲ�m��쭷�j�^���>z�����"r�'{���-���5e�6v4�=�g�ɺ��X�C~�';P�x�mJ���
��(��cEQI
pi�%X���4������[n�l�i���򪏞�#�������"Fŏ��"V��y6���f0�;7!����q��T��,�G�MI���Y���p1��
��):Q�R+�y�bQ5�Ғb�0���q����z�s��P�_�~�ݛ�z��n�}���k�87+s��]��:ftv��{�m5[
�î�?���2M	�9(E�
�P��BjЯ��˔.I�dd�0�bFzF//Ib�z%��#G��W��t�S	��̧�7��?u�������v���^�K��/��3}����޿��������߂�u�J�dnB������8[w�Ŵ�����X���o��q#�g����J��$����0"��յ֤a�Y�Z� ��j:��(�jl�KR����O����/\X*
-Z%���쬏��}��5V~���e���2�U��FP�`��Gz�r���ۏ^�1G^u��"����?�
�^^
VHD�!� �!�s栄$b�׊��ŋ��[��+�Ö���Q��Rg�3�y�W"��q�Cu���5o/�q�J�O���+��ÇC�y��sf�s���B�/hj�4fޏ�"�
�~��k�W�G�����������E���I���>lz��A��Q�K���!fď�,4�C�W�W��'�z*�(��BnP�p��b��jS%J@3L�	XE�QI�z�$�$���O���7�����	y�	�{�]�ž���HgJɊTz}2R�+mJ�ХTT����H�-�H;�w�03R��
Poy)�,�m�m�)��i��Y�������T���~l��jI]��k��E̚�[-Ρ��9c��#�F�k_e�;׶��o?#�i!�5�T	JA�y���FX3RY��yJp���K�Q����t_�:�p����-�
^����ԍ�����v�y��U�����6�n��m�{��w��Ĭ�,�Q)�L�8�����V�����	�/{\/�s}�.{H9�3vh�N��6�Af����ν%4|C���q���&נ��]�NȞ/$"!+��i�f)6'Q�$$"%�~Ux�k��C�|�dBщ����[����O���>�s=�ѳG��޿�j���d���gd!ɾ�(�a ">d�Ԋ�I����H�ce�I?�2����_x37,x�n��0��?�G�׿/u��w}���?_M^��L�����f�|���I��J���A��Φ(��x�`�i
-���/-)]����'rπGJ���Y���]EW��k.m��,��o)=x�R ]� �5�F�����r�5�
�������ե�y+V���ȏ+(@�
!%G��+�j
d�
Z�y�j��\TüȾC"��!s�b��,��I�J�5���|�\~������к����޸,��8X��7�w�t��/��X��}����o��Ʀ�C�A�ٳ�T��n�r���Y׾?�������t�Y�bnJK��-�VVV�-��)Wg�iS�[Otv���y|��r�pz�.'~vն��٠���|������ְ
����@�_,F�7x�R���L�.���o8�U[�{x!�����K��8�l�u���ޠ^��a�|=i�/�
ɬW$�l̡g���EK�.*��d�\/���/\XNn�Gld��{\��a�yGh)8ZJ��C߆cY����ʢŒ����䜓�*X$WqUqS�=0��lج��Ƿ?�O�j����j���5�QH䗴��tHzZ� ��H 5����I��Z������;-2�u����}�#���������9Y:��{��� iR2���K2?f]�5O��V����������e��kk�f���>�^9Vi����F��ݫ�p�(WQ_P|�>��5>����T��XH	=��_h��}�}��A�fB��D��+̤��Q��b_ߋ�����OۆKK�m�}%%>�Ϋ�����]o��՝���>��;�u�&t���8)˦�$%�$�Pq��n��K<`�~��cw���p��~᜹�a��x	N����1��@踼�LS7�^����J�o>��܎��C��Sf�}��SB\�x�D<�Q�ֈ.O+��KϬw5��+5�~�P����և��Z�ߠEh�)5_�H�?'-W�t3�B\t�ʤ�UHG%���x�M�8�>��d��L�C
���gշ�l���S8���2�a���egwwvz��,�����;���=�k�����8[M�j]n�p��}eռ2�̬�Bg��VG�Ԁ���A>W$%%�(B��E�����!9���r1T~鿥�����KQ� ��>��o\'!C�-�>{����B���GwKq��n��n������j�����x:�G����5��:+�׋�U�!�L���
r�"�ب��v�$ǇNq
N{4t2ϯ؅׋�j�4�:�H�HHP*E<�$)v(�V�R^.bR&1�����Bw�l�|4t6_��i�Z���fg_/�:
��y�} �O|9ϔ�/�Bf=3d�EO�4h5��P>���	��[��O�3��[|r���yc=~�7S����Wwlj8z���m���k����?"��ƀ���\T�����0o���
vCx�� {�&z�*�0$���[����(��/�ec�c℠��h����O�y2w=��=�/�6������o�zv��V��ݴ��n�a�6�o�~�u��o\��9�q�X���3�~���C�ICv��Jf�	�3(qӊ�8Ύ��D�3��ȸ,;�H�A�V���o*9� Y%��=[�JV�d��:���8N��"�ʢ�i��b���v��{�춵�z�����|W���%w5}M���Ꙃ%}��3e�k�l�.��o|�\Q�c�;����*�'v5�\%=�Q!{�
x�9�L9�D|�'���無G�n}th�-���o�2��{G��柺e���#-��y�P�~�o{3P�)i4�2{|*	٭�� ����_K��L-\Z_��t�Z|ڇ�o��^�����euue��D�=�&x�'����>�����	�tV� p@�Kȑ+�+���Z��������F��������{Ѷ��T�,�m(��/+���g��J��5+]M�}û������!~q������	�0Ŀ`�1�pQ�C������f��_|���)����`J�%2`70ny.�0�/CI����X��9;��﨓���ڠ֜MN`7lvu9��y"�_��1��I6�'�b �"1�*`J�`Uw��
ֽ)��(~��:Y�	��_��O���_�ϭ��C���,o�7�/����4}�r>�%�������e�����.���;+�tƔ�?WyU�mR9LKP�b��b�rM,�Y1�*�wJy�E-%R9��D���Y�O)şR�?G�����?*?P~�Z��Yn���f�J�9(�OW┓��/TV�,_J��9ˎ��B~���@�� ��ϥIm�����a�dk�6���:�-�����Cj+b`����K�D����NBFy��� y&h��X��{�6��ˏK��	~�.~R����a���D��!��q��Q�z��fP�z��f�Lu�Ԗ����\�6����Q"A=*�U(U�C��r��I�Ԗ�$��hQb��Nd%�+��Ц�,��A�Q�)��B�zP�x��ŧ��q��&����)��rX{�#\��%�z�Ep{ݽ>��-x�ﳻ]��j��k�����\��k�l�B������	�����q�8w/��{�^����^�j�9�����8/�8�����x���[G��n��*����~/�v�z'��!�e�	~����/7����x�ݦ�����Z��"0�
z	�"	��B�8�=EN��	E��k7��:�
A6ψ@��W��P�5�����9��&؀�>�w�l�|�W�Q�,���g��|n�w�p����ow�Z�FT#D�ü``+�{�n��|��m�;m.U3�kw�@F����Ҋ�(��w%���7Jp�}�0�O�[�| �8�V�Cd�aw�%
T����>�9��j�%O���qؽ����NP��}0�%����9��絁c ;�Me����*�P��"Jw���,	q?���o�k�nP�8`����u;�a"����ډD�J�|�{�FE��r��S��τQ�)o?���$}�.��H#�^����P��JY���s{�����GZl}~/�1ih�M�.Z�lcIY�� x�9��[mN^�`���>���PGs;=�8*����=�X&�Vș�~�ɏs����"�xb8�Ȋh�`�YP��|Q��Fptdd��I!5zE����m�[|`.H�6��� ���-�S2CD�ܻ]�n�}gs�ج1���Ӹ����c��;ɬQ\˨�ہ���$�M�U�{��p�����EU�"�HA��y � ��~��3Y��+!��� ��w���<F�Ľ��� Mc��Ҍ������l#���n��o�˂��w��}<�=�8T���Z�Y����w/��X5��5#vh�P!̬F(j��>�s^ڳ���CP[)d���9��8��Q` 3��\K/�B�������j@��d��<�^���{h�f� ���`����K�O�(B��qK��#Tm;��|0�E��J��~�^x��	��ă �ESp��.�zrC]x*�-B�P=X�m@�P¬-�:��z��uDK/F�����bvR;x%ks�U��M�e��Ŋ���섶Vb�>˧�uS˸�z��(�|Tb�$Z$9>�#�4lf+}z� y�?�Ad���(��L8�S��v�E��u
����	I�O�4��g�*�Ţ'���O�0bE�F\��|	�p��/E=L]퀾����0ά�(r�1��O�vB�P��m1��P�uPm��+m�\�P^DHo�Bu�%ڣ�����C��.�{®��.?Ʈ�,�����xф��T[�O�I$�����R�	:VZ�2 ���a"�I�r��Z�By�R>��1ِd?7�iV��V��$��� ��z���ɫ�4E��HRO�Wl�?�6BTv/�7�.z��+LH��lYy�C5G`k(��ă�d�裿�%�p��6I֎H[8IN[�6�T�J'Q��S�H�";)����:���G�~�8�шWy�D��>io"Xx��$����~0LK!��dZ���$z��0��hd?�J;@,��� ؽQ��I�Ryh̊^�@� 3����F��c��Y��/��IV��a�qq�E�b�����Es���Dl59�p�n����#��2�?�����t_�I�/�hD��Q:S%ciX�A�'�,r����鞬q��|�_ O��=�L�q�"_T��'���w��$��	'�,��$�,>J/r��.<"��a*������?ɫl�.n��IgN�;=�*�&#YR��O�'ϧ��x�uI�����Hf&��OwI��������q� �l�=���+�j#͂���[�� �i�G�{��������ғ��c���Jm�����	�K�b����R����v;�uzIᒊ�E�8����Wɕ.&�>ǈ�߻��SɕBY�9�d���,*�(\�������>;�Nb�N^|+�R�e�"K�e�s�s�#�#�[#�l��ܐ�@��+'������ZD5����o�tZ/A���݅�!4�UX��0�Ya9b��F����G9�'-�3֡\�㬓���a�w���CƐ��Y�F�x�h �����`��O����W�D�{I�����A=�ȷ�G�cP?�.A��.�F�A�7�c%��8��N��6�P7c�6��[p ���q���/ oO㧡}?�����~�B~M��@�3����o�o����B�6�����:�~�qa�e�P�1	P'��wͤ2���2��g
�.e*�^ά���Yu3�u+��&f3�f��nt�X����j�z��� s �#̽P�y ��wp�,	Faǯ�9/M�8��C��'�B�~5�@�%��P����J!5DE�S�]~<�{������/u�]u���E.5ȥ��Iϸ�WZ��p-2�]_��_�I��?n�M� *{��c!
X�"����(c%*xU�EO��H9�Ϳv�Ml��m�����_��^2������8܁':�8��7�;{�)�
����S�k�;�;?� V�?�
endstream
endobj
80 0 obj
[ 0[ 471]  1[ 580]  26[ 583]  28[ 656]  62[ 509]  73[ 235]  98[ 681]  134[ 695]  174[ 886]  205[ 489]  230[ 519]  232[ 493]  238[ 519]  244[ 494]  267[ 283 439]  275[ 506]  278[ 210]  295[ 447]  299[ 244]  305[ 800 506]  314[ 513]  341[ 519]  344[ 310]  348[ 463]  357[ 304]  362[ 506]  381[ 433]  389[ 433]  985[ 193]  998[ 486]  1009[ 349] ] 
endobj
81 0 obj
[ 193 0 0 0 0 0 0 0 0 0 0 0 0 349 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 486 0 0 583 656 0 0 0 0 0 235 0 0 0 0 681 0 0 0 0 0 0 0 0 886 0 0 0 0 0 0 0 0 0 489 519 493 519 494 283 439 506 210 0 447 244 800 506 513 519 0 310 463 304 506 433 0 0 433] 
endobj
82 0 obj
[ 278 0 0 0 0 0 0 0 333 333 0 0 278 333 278 278 556 556 556 0 556 0 0 0 0 0 278 0 0 0 0 0 0 667 667 0 0 0 611 0 0 278 0 0 0 0 722 0 667 0 0 667 611 0 0 944 0 667 0 278 0 278 0 0 0 556 556 500 556 556 278 556 556 222 222 500 222 833 556 556 556 556 333 500 278 556 500 722 500 500] 
endobj
83 0 obj
<</Filter/FlateDecode/Length 38832/Length1 93532>>
stream
x��}|T�����{ﾓ�y'�wY� �Dr��� !f1��/	�T�Z��Z��
�K�y����WE#�X[�
*>?y�Z|&�?sw7@������k���=wϜ33gfΜ{���  �� ��srr���R@Z���yyS��7w���@?m�f����ѻ �5 ��EmW,��H���e �vŲ�=���W,Q vnlmiZxfޭb_� �oł��lO�`~H��U�w�%�09iي��Kn$�w߱�麶�u6�LAyey˪&�Ml��a�ߕM�[�.|Ha��ʶ��B�a��˷]���@�\��� ���|�o�~|�_�#px�ݡ�9}��گv�]!�qfM�<��I�3�L��v}u�5�?�K0��N��Ƞ­ b*�K����d#�`��y؁#L�o`M0��"	��pF��u�� �L/S�/%�E�H�,�g�D:U �P_�G��g
�RD%Z0��=\ �Vs��̗ ���
�0�(b�G�q�~
��B���P�X���`��z?��v� �c�al{@ ��2��&il�������GZ�����v��}��p'�s�(Et�=B��;>�9�V�i%b�$"-E\G����ЃX�n����r����6Y����n�oA>u���#��m�1��R�_����S�������"�����Ab�� ���l��w������ߣkb��;�@h�Q�X܌Ab�� 1�Ab�� 1�Ab�� 1��?�_¢�����%1��d˿[�� 1�O��޿�?�����Ah�z� �B5L���|��\�������ɉ���4�_���i�(���B��
�Q�
*�sp��Q3܆�̠�'\k�}py^�����Ǻ6OA����F�,�`�4l&�f�øۯ����'H�`���#�-�i��ro���V0J>�¾��20�w��"�����u����|���B�����5��g�߳b�� 1�Ab���Ah�	�`f���s�Q3�!�����\�j��A\�`'tBC��k�����\iSVN�~���l}��ە@%����^�л|�C�0	Ƈ6���|���K���ص'Μ��֣�]�׿q�"��uE�R��_��Qg-V�xٞ����V
����aý#F��=&7o���P0��5V����r�Ӫ.�>cf���sj��^Z�wY���������]�w<y=��Ǽm����گZٶ���˖.Y�zŢ�u��έ�9�D-�tqQ�Ă	������3j���a�dqv)άA�����Ԕ���g�Z�&�AF	��pW6*��Q<�)SF�	��)h�,�<_FSu1�|I%����T$��A��J�[�z��J�̛U����n������:�Q�mȻ\�@�Hk-W4ҨTh�״*˱����]�b9:�d-�i���:��M���A�hC��wy���.�h,��i�V=�����r�F��HY�{��R-ޫ�@�>�&�i}e1�ܮt�8�#(ÂF�u�{aS}�ƚ||��-�Ro8�v6��'�խ;���i���)ڶYu�ֺx��aؖfW6*q�;ЈUs����id-���Y�����%�K��.u��4��h0�zWgF��:J����Ҋn_SyfGf_ߕ�*��׌�!�Æ툋�0V۹L�@���✫�=`Y�5rOE�Дf5�s�&�e�'���`+m!��Ś��1 O�弽&f�n%�@p������H��-�8��d�հ>�k^�6|8wC�S�q��7r�5A�v��
4T�m�|s��.��UX��?�.�W`����O����`�&y.��Gk�7�ѓ�����=�x9%��u�FR�/�-���9�Y�ꔊ@cĶU5�����"��XV�4�Q�k�)��y�Ϊ	���t�^4�+��Tjr�p�3�\�`�`�4o����"jj����˟��5�Pa�C�j�������N��x��s)e�ŕ���`���>����ʸ �_�(�=O��}�;G���@T���@c�)�/p+�;�CEh�h�:N0��v�Vy�m�J&���5���`�8��� :�_v�O�����^��]ׂs�VWMcrJ;�d�����3��G�}k}M]'%�����1��z�*�R�Ky!�(<UM�I����G�뵂^�盃�2c��@s�����@} ��A!\�F�,3���a�"�F��y�^����+�Ё��:՜�NT
```

### Model card: License section (verbatim)

```text
The license of this model is an adaptation of the Apache 2.0 license with
additional use-based restrictions. In particular, users of the model are
required to refrain from intentionally using the model to recreate data the
model has been trained on. The license also requires users not to use the model
or its output to provide end-user services whose primary purpose is to give
access to licensed press publications in the training data.

For more information, see the [LICENSE](./LICENSE) and the [License FAQ](./LICENSE_FAQ.pdf).
```

## Family `soyaakinohara/qwen4`

- Representative repo: https://huggingface.co/soyaakinohara/Qwen4-35B-A3B-Uncensored-ja-fixed (1,149 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: LICENSE
- Gated: no

### `LICENSE` (verbatim)
Source: https://huggingface.co/soyaakinohara/Qwen4-35B-A3B-Uncensored-ja-fixed/blob/main/LICENSE

```text
Licensing and commercial-use notice

The training data include materials made available under different licenses, including:

- LLM-jp Dolly JA, marked CC-BY-SA-3.0: https://huggingface.co/datasets/llm-jp/databricks-dolly-15k-ja
- Tonari Japanese Function Calling Dataset, marked CC-BY-NC-4.0: https://huggingface.co/datasets/Tonari-no-usagi/Japanese_Function_Calling_Dataset
- LLM-jp 4.1 thinking SFT data, whose source components have varying license and redistribution terms: https://huggingface.co/datasets/llm-jp/llm-jp-4.1-thinking-sft-data

Non-commercial use of this model is permitted. Commercial use is prohibited.

This permission remains subject to applicable rights and license terms for the upstream base model, training data, and other third-party materials. It does not grant rights to any underlying dataset or override more restrictive third-party terms. The upstream Apache-2.0 text in `LICENSE-APACHE-2.0-BASE` does not create one uniform license for the fine-tuned model.

```

### `LICENSE-APACHE-2.0-BASE` (verbatim)
Source: https://huggingface.co/soyaakinohara/Qwen4-35B-A3B-Uncensored-ja-fixed/blob/main/LICENSE-APACHE-2.0-BASE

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

   Copyright 2026 Alibaba Cloud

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

## Family `nvidia/nemotron-table-structure-v1`

- Representative repo: https://huggingface.co/nvidia/nemotron-table-structure-v1 (1,142 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
- Gated: no

### `LICENSE` (verbatim)
Source: https://huggingface.co/nvidia/nemotron-table-structure-v1/blob/main/LICENSE

```text
All binary model files are licensed under NVIDIA Open Model License Agreement.
All source code files are licensed under the Apache 2.0 License. 

------------
NVIDIA Open Model License Agreement
Last Modified: October 24, 2025
https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/

This NVIDIA Open Model License Agreement (the “Agreement”) is a legal agreement between the Legal Entity You represent, or if no entity is identified, You and NVIDIA Corporation and its Affiliates (“NVIDIA”) and governs Your use of the Models that NVIDIA provides to You under this Agreement. NVIDIA and You are each a “party” and collectively the “parties.”

NVIDIA models released under this Agreement are intended to be used permissively and enable the further development of AI technologies. Subject to the terms of this Agreement, NVIDIA confirms that:

- Models are commercially usable.
- You are free to create and distribute Derivative Models.
- NVIDIA does not claim ownership to any outputs generated using the Models or Derivative Models.
By using, reproducing, modifying, distributing, performing or displaying any portion or element of the Model or Derivative Model, or otherwise accepting the terms of this Agreement, you agree to be bound by this Agreement.

1. Definitions. The following definitions apply to this Agreement:

1.1 "Derivative Model" means all (a) modifications to the Model, (b) works based on the Model, and (c) any other derivative works of the Model. An output is not a Derivative Model.

1.2 "Legal Entity" means the union of the acting entity and all other entities that control, are controlled by, or are under common control with that entity. For the purposes of this definition, "control" means (a) the power, direct or indirect, to cause the direction or management of such entity, whether by contract or otherwise, or (b) ownership of fifty percent (50%) or more of the outstanding shares, or (c) beneficial ownership of such entity.

1.3 “Model” means the machine learning model, software, checkpoints, learnt weights, algorithms, parameters, configuration files and documentation shared under this Agreement.

1.4 "NVIDIA Cosmos Model" means a multimodal Model shared under this Agreement

1.5 "Special-Purpose Model" means a Model that is only competent in a narrow set of purpose-specific tasks and should not be used for unintended or general-purpose applications

1.6 “You” or “Your” means an individual or Legal Entity exercising permissions granted by this Agreement.

2. Conditions for Use, License Grant, AI Ethics and IP Ownership.

2.1 Conditions for Use. The Model and any Derivative Model are subject to additional terms as described in Section 2 and Section 3 of this Agreement and govern Your use. If You institute copyright or patent litigation against any entity (including a cross-claim or counterclaim in a lawsuit) alleging that the Model or a Derivative Model constitutes direct or contributory copyright or patent infringement, then any licenses granted to You under this Agreement for that Model or Derivative Model will terminate as of the date such litigation is filed. If You bypass, disable, reduce the efficacy of, or circumvent any technical limitation, safety guardrail or associated safety guardrail hyperparameter, encryption, security, digital rights management, or authentication mechanism (collectively “Guardrail”) contained in the Model without a substantially similar Guardrail appropriate for your use case, your rights under this Agreement will automatically terminate. NVIDIA may indicate in relevant documentation that a Model is a Special-Purpose Model. NVIDIA may update this Agreement to comply with legal and regulatory requirements at any time and You agree to either comply with any updated license or cease Your copying, use, and distribution of the Model and any Derivative Model.

2.2 License Grant. The rights granted herein are explicitly conditioned on Your full compliance with the terms of this Agreement. Subject to the terms and conditions of this Agreement, NVIDIA hereby grants to You a perpetual, worldwide, non-exclusive, no-charge, royalty-free, revocable (as stated in Section 2.1) license to publicly perform, publicly display, reproduce, use, create derivative works of, make, have made, sell, offer for sale, distribute (through multiple tiers of distribution) and import the Model.

2.3 AI Ethics. Use of the Models under the Agreement must be consistent with NVIDIA’s Trustworthy AI terms found at https://www.nvidia.com/en-us/agreements/trustworthy-ai/terms/.

2.4 NVIDIA owns the Model and any Derivative Models created by NVIDIA. Subject to NVIDIA’s underlying ownership rights in the Model or its Derivative Models, You are and will be the owner of Your Derivative Models. NVIDIA claims no ownership rights in outputs. You are responsible for outputs and their subsequent uses. Except as expressly granted in this Agreement, (a) NVIDIA reserves all rights, interests and remedies in connection with the Model and (b) no other license or right is granted to you by implication, estoppel or otherwise.

3. Redistribution. You may reproduce and distribute copies of the Model or Derivative Models thereof in any medium, with or without modifications, provided that You meet the following conditions:

3.1 If you distribute the Model, You must give any other recipients of the Model a copy of this Agreement and include the following attribution notice within a “Notice” text file with such copies: “Licensed by NVIDIA Corporation under the NVIDIA Open Model License”;

3.2 If you distribute or make available a NVIDIA Cosmos Model, or a product or service (including an AI model) that contains or uses a NVIDIA Cosmos Model, use a NVIDIA Cosmos Model to create a Derivative Model, or use a NVIDIA Cosmos Model or its outputs to create, train, fine tune, or otherwise improve an AI model, you will include “Built on NVIDIA Cosmos” on a related website, user interface, blogpost, about page, or product documentation; and

3.3 You may add Your own copyright statement to Your modifications and may provide additional or different license terms and conditions for use, reproduction, or distribution of Your modifications, or for any such Derivative Models as a whole, provided Your use, reproduction, and distribution of the Model otherwise complies with the conditions stated in this Agreement.

4. Separate Components. The Models may include or be distributed with components provided with separate legal notices or terms that accompany the components, such as an Open Source Software License or other third-party license. The components are subject to the applicable other licenses, including any proprietary notices, disclaimers, requirements and extended use rights; except that this Agreement will prevail regarding the use of third-party Open Source Software License, unless a third-party Open Source Software License requires its license terms to prevail. “Open Source Software License” means any software, data or documentation subject to any license identified as an open source license by the Open Source Initiative (https://opensource.org), Free Software Foundation (https://www.fsf.org) or other similar open source organization or listed by the Software Package Data Exchange (SPDX) Workgroup under the Linux Foundation (https://www.spdx.org).

5. Trademarks. This Agreement does not grant permission to use the trade names, trademarks, service marks, or product names of NVIDIA, except as required for reasonable and customary use in describing the origin of the Model and reproducing the content of the “Notice” text file.

6. Disclaimer of Warranty. Unless required by applicable law or agreed to in writing, NVIDIA provides the Model on an “AS IS” BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied, including, without limitation, any warranties or conditions of TITLE, NON-INFRINGEMENT, MERCHANTABILITY, or FITNESS FOR A PARTICULAR PURPOSE. You are solely responsible for reviewing Model documentation, including any Special-Purpose Model limitations, and determining the appropriateness of using or redistributing the Model, Derivative Models and outputs. You assume any risks associated with Your exercise of permissions under this Agreement.

7. Limitation of Liability. In no event and under no legal theory, whether in tort (including negligence), contract, or otherwise, unless required by applicable law (such as deliberate and grossly negligent acts) or agreed to in writing, will NVIDIA be liable to You for damages, including any direct, indirect, special, incidental, or consequential damages of any character arising as a result of this Agreement or out of the use or inability to use the Model, Derivative Models or outputs (including but not limited to damages for loss of goodwill, work stoppage, computer failure or malfunction, or any and all other commercial damages or losses), even if NVIDIA has been advised of the possibility of such damages.

8. Indemnity. You will indemnify and hold harmless NVIDIA from and against any claim by any third party arising out of or related to your use or distribution of the Model, Derivative Models or outputs.

9. Feedback. NVIDIA appreciates your feedback, and You agree that NVIDIA may use it without restriction or compensation to You.

10. Governing Law. This Agreement will be governed in all respects by the laws of the United States and the laws of the State of Delaware, without regard to conflict of laws principles or the United Nations Convention on Contracts for the International Sale of Goods. The state and federal courts residing in Santa Clara County, California will have exclusive jurisdiction over any dispute or claim arising out of or related to this Agreement, and the parties irrevocably consent to personal jurisdiction and venue in those courts; except that, either party may apply for injunctive remedies or an equivalent type of urgent legal relief in any jurisdiction.

11. Trade and Compliance. You agree to comply with all applicable export, import, trade and economic sanctions laws and regulations, as amended, including without limitation U.S. Export Administration Regulations and Office of Foreign Assets Control regulations. These laws include restrictions on destinations, end-users and end-use.

Version Release Date: October 24, 2025

-----------------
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

### Model card: License section (verbatim)

```text
The use of this model is governed by the [NVIDIA Open Model License Agreement](https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/) and the use of the post-processing scripts are licensed under [Apache 2.0](https://www.apache.org/licenses/LICENSE-2.0.txt).
```

## Family `abinayam/gpt-2-tamil`

- Representative repo: https://huggingface.co/abinayam/gpt-2-tamil (1,129 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

### `LICENSE` (verbatim)
Source: https://huggingface.co/abinayam/gpt-2-tamil/blob/main/LICENSE

```text
MIT License

Copyright (c) 2021 Abinaya Mahendiran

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

## Family `coral-project/roest-v3-whisper`

- Representative repo: https://huggingface.co/CoRal-project/roest-v3-whisper-1.5b (1,120 downloads)
- Other repos: none
- HF license tags in family: openrail
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `human-centered-summarization/financial-summarization-pegasus`

- Representative repo: https://huggingface.co/human-centered-summarization/financial-summarization-pegasus (1,117 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `ilyagusev/gemma-2`

- Representative repo: https://huggingface.co/IlyaGusev/gemma-2-9b-it-abliterated (1,114 downloads)
- Other repos: none
- HF license tags in family: gemma
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

