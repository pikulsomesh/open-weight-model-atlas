# License batch 71 (2026-12-18)

> For each model family below, classify into tiers A-E per 03_license_tiers.md (strict policy: debatable cases take the more conservative tier with a treatment_note). For each, output YAML: family, license_name, tier, conditions (list: mau_cap, attribution, naming_restriction, aup, maas_restriction, region_exclusion, output_use_restriction, copyleft_scope, non_commercial), the verbatim clause (<= 2 sentences) driving each condition, effective use-case verdicts (internal_tool, saas, on_device, finetune_redistribute, api_resale: allowed / conditional / prohibited / unclear), treatment_note, and confidence. Mark anything ambiguous E.

## Family `tencent/hunyuanimage-3.0`

- Representative repo: https://huggingface.co/tencent/HunyuanImage-3.0 (4,357 downloads)
- Other repos: tencent/HunyuanImage-3.0-Instruct
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: LICENSE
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

## Family `qwen/qwen-image-2.1-pe-t2i`

- Representative repo: https://huggingface.co/Qwen/Qwen-Image-2.1-PE-T2I (6,519 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: LICENSE
- Gated: no

### `LICENSE` (verbatim)
Source: https://huggingface.co/Qwen/Qwen-Image-2.1-PE-T2I/blob/main/LICENSE

```text
Qwen RESEARCH LICENSE AGREEMENT

Qwen RESEARCH LICENSE AGREEMENT Release Date: September 20, 2026

By clicking to agree or by using or distributing any portion or element of the Qwen Materials, you will be deemed to have recognized and accepted the content of this Agreement, which is effective immediately.

1. Definitions
    a. This Qwen RESEARCH LICENSE AGREEMENT (this "Agreement") shall mean the terms and conditions for use, reproduction, distribution and modification of the Materials as defined by this Agreement.
    b. "We" (or "Us") shall mean Hangzhou Tongyi Laboratory Technology Co., Ltd.
    c. "You" (or "Your") shall mean a natural person or legal entity exercising the rights granted by this Agreement and/or using the Materials for any purpose and in any field of use.
    d. "Third Parties" shall mean individuals or legal entities that are not under common control with us or you.
    e. "Qwen" shall mean the large language models, diffusion models, and software and algorithms, consisting of trained model weights, parameters (including optimizer states), machine-learning model code, inference-enabling code, training-enabling code, fine-tuning enabling code and other elements of the foregoing distributed by us.
    f. "Materials" shall mean, collectively, our proprietary Qwen and Documentation (and any portion thereof) made available under this Agreement.
    g. "Source" form shall mean the preferred form for making modifications, including but not limited to model source code, documentation source, and configuration files.
    h. "Object" form shall mean any form resulting from mechanical transformation or translation of a Source form, including but not limited to compiled object code, generated documentation, and conversions to other media types.
    i. "Non-Commercial" shall mean for research or evaluation purposes only.

2. Grant of Rights
    a. You are granted a non-exclusive, worldwide, non-transferable and royalty-free limited license under our intellectual property or other rights owned by us embodied in the Materials to use, reproduce, distribute, copy, create derivative works of, and make modifications to the Materials FOR NON-COMMERCIAL PURPOSES ONLY. 
    b. You shall not use the Materials for any commercial purpose without obtaining a separate commercial license from us. If you wish to use the Materials commercially, you shall request a license from us at model-business@notice.qwencloud.com.

3. Redistribution
Subject to Section 2 (Grant of Rights), you may distribute copies or make the Materials, or derivative works thereof, available as part of a product or service that contains any of them, with or without modifications, and in Source or Object form, provided that you meet the following conditions:
    a. You shall give any other recipients of the Materials or derivative works a copy of this Agreement;
    b. You shall cause any modified files to carry prominent notices stating that you changed the files;
    c. You shall retain in all copies of the Materials that you distribute the following attribution notices within a "Notice" text file distributed as a part of such copies: "Qwen is licensed under the Qwen RESEARCH LICENSE AGREEMENT, Copyright (c) 2026 Hangzhou Tongyi Laboratory Technology Co., Ltd. All Rights Reserved."; and
    d. You may add your own copyright statement to your modifications and may provide additional or different license terms and conditions for use, reproduction, or distribution of your modifications, or for any such derivative works as a whole, provided your use, reproduction, and distribution of the work otherwise complies with the terms and conditions of this Agreement.

4. Rules of use
    a. The Materials may be subject to export controls or restrictions in China, the United States or other countries or regions. You shall comply with applicable laws and regulations in your use of the Materials.
    b. If you use the Materials or any outputs or results therefrom to create, train, fine-tune, or improve an AI model that is distributed or made available, you shall prominently display “Built with Qwen” or “Improved using Qwen” in the related product documentation.
    c. You shall not use "Qwen" as the primary name or identifier of any derivative works or products; reasonable descriptive use (e.g., "fine-tuned from Qwen Image") is permitted.

5. Intellectual Property
    a. We retain ownership of all intellectual property rights in and to the Materials and derivatives made by or for us. Conditioned upon compliance with the terms and conditions of this Agreement, with respect to any derivative works and modifications of the Materials that are made by you, you are and will be the owner of such derivative works and modifications.
    b. No trademark license is granted to use the trade names, trademarks, service marks, or product names of us, except as required to fulfill notice requirements under this Agreement or as required for reasonable and customary use in describing and redistributing the Materials.
    c. If you commence a lawsuit or other proceedings (including a cross-claim or counterclaim in a lawsuit) against us or any entity alleging that the Materials or any output therefrom, or any part of the foregoing, infringe any intellectual property or other right owned or licensable by you, then all licenses granted to you under this Agreement shall terminate as of the date such lawsuit or other proceeding is commenced or brought.

6. Disclaimer of Warranty and Limitation of Liability
    a. We are not obligated to support, update, provide training for, or develop any further version of the Qwen Materials or to grant any license thereto.
    b. THE MATERIALS ARE PROVIDED "AS IS" WITHOUT ANY EXPRESS OR IMPLIED WARRANTY OF ANY KIND INCLUDING WARRANTIES OF MERCHANTABILITY, NONINFRINGEMENT, OR FITNESS FOR A PARTICULAR PURPOSE. WE MAKE NO WARRANTY AND ASSUME NO RESPONSIBILITY FOR THE SAFETY OR STABILITY OF THE MATERIALS AND ANY OUTPUT THEREFROM.
    c. IN NO EVENT SHALL WE BE LIABLE TO YOU FOR ANY DAMAGES, INCLUDING, BUT NOT LIMITED TO ANY DIRECT, OR INDIRECT, SPECIAL OR CONSEQUENTIAL DAMAGES ARISING FROM YOUR USE OR INABILITY TO USE THE MATERIALS OR ANY OUTPUT OF IT, NO MATTER HOW IT’S CAUSED.
    d. You will defend, indemnify and hold harmless us from and against any claim by any third party arising out of or related to your use or distribution of the Materials.

7. Survival and Termination.
    a. The term of this Agreement shall commence upon your acceptance of this Agreement or access to the Materials and will continue in full force and effect until terminated in accordance with the terms and conditions herein.
    b. We may terminate this Agreement if you breach any of the terms or conditions of this Agreement. Upon termination of this Agreement, you must delete and cease use of the Materials. Sections 6 and 8 shall survive the termination of this Agreement.

8. Governing Law and Jurisdiction.
    a. This Agreement and any dispute arising out of or relating to it will be governed by the laws of China, without regard to conflict of law principles, and the UN Convention on Contracts for the International Sale of Goods does not apply to this Agreement.
    b. The People's Courts in Hangzhou City shall have exclusive jurisdiction over any dispute arising out of this Agreement.

9. Other Terms and Conditions.
    a. Any arrangements, understandings, or agreements regarding the Material not stated herein are separate from and independent of the terms and conditions of this Agreement. You shall request a separate license from us, if you use the Materials in ways not expressly agreed to in this Agreement. 
    b. We shall not be bound by any additional or different terms or conditions communicated by you unless expressly agreed.

```

### Model card: License section (verbatim)

```text
This model is licensed under the [Qwen Research License Agreement](./LICENSE).
```

## Family `yichengup/minimax-h3-tyc-zs05-ltxqnorm-int8-convrot`

- Representative repo: https://huggingface.co/yichengup/minimax_h3-tyc-zs05-ltxqnorm-int8-convrot (6,493 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Gated: no

### `LICENSE` (verbatim)
Source: https://huggingface.co/yichengup/minimax_h3-tyc-zs05-ltxqnorm-int8-convrot/blob/main/LICENSE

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
Source: https://huggingface.co/yichengup/minimax_h3-tyc-zs05-ltxqnorm-int8-convrot/blob/main/NOTICE

```text
MiniMax H3 is licensed under the MiniMax H3 Community License Agreement,
Copyright © 2026 MiniMax. All Rights Reserved.

This repository contains a DERIVED and MODIFIED version of MiniMax H3.

The weight files were modified relative to the official release
(modifications applied offline, no further training of the base model).

Derived by yicheng (https://huggingface.co/yichengup).

Distributed under the MiniMax H3 Community License Agreement, not under any
other licence. See LICENSE.

```

## Family `alimama-creative/flux.1-dev-controlnet-inpainting-beta`

- Representative repo: https://huggingface.co/alimama-creative/FLUX.1-dev-Controlnet-Inpainting-Beta (6,442 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: https://huggingface.co/black-forest-labs/FLUX.1-dev/blob/main/LICENSE.md
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

### Model card: License section (verbatim)

```text
Our model weights are released under the [FLUX.1 [dev]](https://huggingface.co/black-forest-labs/FLUX.1-dev/blob/main/LICENSE.md) Non-Commercial License.
```

## Family `amd/amd-llama`

- Representative repo: https://huggingface.co/amd/AMD-Llama-135m (6,418 downloads)
- Other repos: none
- HF license tags in family: apache-2.0
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

### Model card: License section (verbatim)

```text
Copyright (c) 2018-2024 Advanced Micro Devices, Inc. All Rights Reserved.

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

## Family `bodhan-ai/indic-transcribe-flex`

- Representative repo: https://huggingface.co/bodhan-ai/indic-transcribe-flex (6,410 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: yes

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `audarai/audar-tts-v1-flash`

- Representative repo: https://huggingface.co/audarai/Audar-TTS-V1-Flash (6,351 downloads)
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

## Family `uminosachi/realisticvisionv51-v51vae-inpainting`

- Representative repo: https://huggingface.co/Uminosachi/realisticVisionV51_v51VAE-inpainting (6,306 downloads)
- Other repos: none
- HF license tags in family: creativeml-openrail-m
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `prompthero/openjourney`

- Representative repo: https://huggingface.co/prompthero/openjourney (6,304 downloads)
- Other repos: none
- HF license tags in family: creativeml-openrail-m
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `bakanayatsu/pony-diffusion-v6-xl-for-anime`

- Representative repo: https://huggingface.co/Bakanayatsu/Pony-Diffusion-V6-XL-for-Anime (6,286 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

