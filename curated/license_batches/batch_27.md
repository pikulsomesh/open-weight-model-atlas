# License batch 27 (2026-12-18)

> For each model family below, classify into tiers A-E per 03_license_tiers.md (strict policy: debatable cases take the more conservative tier with a treatment_note). For each, output YAML: family, license_name, tier, conditions (list: mau_cap, attribution, naming_restriction, aup, maas_restriction, region_exclusion, output_use_restriction, copyleft_scope, non_commercial), the verbatim clause (<= 2 sentences) driving each condition, effective use-case verdicts (internal_tool, saas, on_device, finetune_redistribute, api_resale: allowed / conditional / prohibited / unclear), treatment_note, and confidence. Mark anything ambiguous E.

## Family `omlab/vlx-seek-1.5`

- Representative repo: https://huggingface.co/omlab/VLX-Seek-1.5-10B (112,202 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: LICENSE
- Gated: no

### `LICENSE` (verbatim)
Source: https://huggingface.co/omlab/VLX-Seek-1.5-10B/blob/main/LICENSE

```text
OmAI Model License v1.0

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

      "License" shall mean the terms and conditions for use, reproduction,
      and distribution as defined by Sections 1 through 11 of this document.

      "Licensor" means Hangzhou OmAI Technology Co., Ltd. ("OmAI").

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

      "Work" means the model weights, checkpoint files, and associated
      configuration files that OmAI identifies as covered by this License in
      the model card or accompanying release documentation. Third-party
      material licensed separately remains subject to its own terms.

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

      For purposes of this License, fine-tunes, quantizations, conversions,
      and merges that modify or incorporate the Work's weights are
      Derivative Works. Using an adapter with the Work is use of the Work.

      "Commercial Use" means exercising rights in the Work or a Derivative
      Work for direct or indirect commercial advantage or monetary
      compensation. It includes use in internal business operations, paid
      products or deployments, and paid hosted services.

      "Annual Revenue" means total worldwide revenue from all activities of
      You or, if You are a Legal Entity, of all entities comprising that
      Legal Entity, for the most recently completed fiscal year. Calculate
      it on a consolidated basis or aggregate revenue and exclude
      transactions between those entities. Before the first completed fiscal
      year, use actual revenue earned to date. Convert amounts to U.S.
      dollars using a recognized exchange rate for the relevant period,
      applied consistently.

   2. Grant of Copyright License. Subject to the terms and conditions of
      this License, including Section 5, each Contributor hereby grants to
      You a perpetual, worldwide, non-exclusive, no-charge, royalty-free,
      irrevocable copyright license, subject to Section 11, to use,
      reproduce, prepare Derivative Works of, publicly display, publicly
      perform, sublicense, and distribute the Work and such Derivative
      Works in Source or Object form.

   3. Grant of Patent License. Subject to the terms and conditions of
      this License, including Section 5, each Contributor hereby grants to
      You a perpetual, worldwide, non-exclusive, no-charge, royalty-free,
      irrevocable patent license, subject to this section and Section 11,
      to make, have made,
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
      comply with Section 5 and meet the following conditions:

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

      Any sublicense or additional terms for a Derivative Work leave Section
      5 applicable to the Work and Derivative Works. Each recipient must
      independently qualify under Section 5 or be covered by a separate
      written agreement with OmAI.

   5. Commercial Use Limitation.

      (a) You may make Commercial Use of the Work or a Derivative Work under
      this License only while Your Annual Revenue is below US$10,000,000. At
      or above US$10,000,000, You must obtain a separate written commercial
      license from OmAI before making or continuing Commercial Use.

      (b) Non-commercial use, including non-commercial research and
      evaluation, is permitted regardless of Annual Revenue. This includes
      non-commercial activities in furtherance of a non-profit organization's
      mission, including research and education. For purposes of this License,
      conducting those activities as part of the organization's internal
      operations does not, by itself, constitute Commercial Use.

      Hosting the Work or a Derivative Work solely to provide free downloads
      under Section 4 is permitted regardless of Annual Revenue. Recipients
      remain subject to this License.

   6. Submission of Contributions. Unless You explicitly state otherwise,
      any Contribution intentionally submitted for inclusion in the Work
      by You to the Licensor shall be under the terms and conditions of
      this License, without any additional terms or conditions.
      Notwithstanding the above, nothing herein shall supersede or modify
      the terms of any separate license agreement you may have executed
      with Licensor regarding such Contributions.

   7. Trademarks. This License does not grant permission to use the trade
      names, trademarks, service marks, or product names of the Licensor,
      except as required for reasonable and customary use in describing the
      origin of the Work and reproducing the content of the NOTICE file.

   8. Disclaimer of Warranty. Unless required by applicable law or
      agreed to in writing, Licensor provides the Work (and each
      Contributor provides its Contributions) on an "AS IS" BASIS,
      WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or
      implied, including, without limitation, any warranties or conditions
      of TITLE, NON-INFRINGEMENT, MERCHANTABILITY, or FITNESS FOR A
      PARTICULAR PURPOSE. You are solely responsible for determining the
      appropriateness of using or redistributing the Work and assume any
      risks associated with Your exercise of permissions under this License.

   9. Limitation of Liability. In no event and under no legal theory,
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

   10. Accepting Warranty or Additional Liability. While redistributing
      the Work or Derivative Works thereof, You may choose to offer,
      and charge a fee for, acceptance of support, warranty, indemnity,
      or other liability obligations and/or rights consistent with this
      License. However, in accepting such obligations, You may act only
      on Your own behalf and on Your sole responsibility, not on behalf
      of any other Contributor, and only if You agree to indemnify,
      defend, and hold each Contributor harmless for any liability
      incurred by, or claims asserted against, such Contributor by reason
      of your accepting any such warranty or additional liability.

   11. Termination.

      Your rights under this License terminate automatically if You fail to
      comply with its terms. Upon termination, You must cease exercising
      those rights and delete all copies of the Work and Derivative Works
      held under this License, except to the extent applicable law requires
      retention. Termination does not affect the rights of recipients who
      received copies in compliance with this License and continue to comply
      with it. Sections 8 through 11 survive termination.

   END OF TERMS AND CONDITIONS
```

## Family `tencent/hunyuan`

- Representative repo: https://huggingface.co/tencent/Hunyuan-A13B-Instruct (92,880 downloads)
- Other repos: tencent/Hunyuan-7B-Instruct, tencent/Hunyuan-1.8B-Instruct, tencent/Hunyuan-0.5B-Instruct, tencent/Hunyuan-4B-Pretrain, tencent/Hunyuan-4B-Instruct, tencent/Hunyuan-0.5B-Pretrain
- HF license tags in family: (none), other
- Current atlas tier (pre-audit): E
- Card license_link: https://github.com/Tencent-Hunyuan/Hunyuan-A13B/blob/main/LICENSE
- Gated: no

### `LICENSE` (verbatim)
Source: https://huggingface.co/tencent/Hunyuan-A13B-Instruct/blob/main/LICENSE

```text
TENCENT HUNYUAN COMMUNITY LICENSE AGREEMENT
Tencent Hunyuan A13B Release Date: June 27, 2025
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
j.	“Tencent Hunyuan” shall mean the large language models, text/image/video/audio/3D generation models, and multimodal large language models and their software and algorithms, including trained model weights, parameters (including optimizer states), machine-learning model code, inference-enabling code, training-enabling code, fine-tuning enabling code and other elements of the foregoing made publicly available by Us, including, without limitation to, Tencent Hunyuan A13B released at [https://github.com/Tencent-Hunyuan/Hunyuan-A13B].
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

### `Notice.txt` (verbatim)
Source: https://huggingface.co/tencent/Hunyuan-A13B-Instruct/blob/main/Notice.txt

```text
Usage and Legal Notices:

Tencent is pleased to support the open source community by making Tencent Hunyuan A13B available.

Copyright (C) Tencent.  All rights reserved. The below software and/or models in this distribution may have been modified by Tencent ("Tencent Modifications"). All Tencent Modifications are Copyright (C) Tencent.

Tencent Hunyuan A13B is licensed under TENCENT HUNYUAN COMMUNITY LICENSE AGREEMENT, which can be found in this repository called "LICENSE", except for the third-party components listed below. Tencent Hunyuan A13B does not impose any additional limitations beyond what is outlined in the respective licenses of these third-party components. Users must comply with all terms and conditions of original licenses of these third-party components and must ensure that the usage of the third party components adheres to all relevant laws and regulations. 

For avoidance of doubts, Tencent Hunyuan A13B refers to the inference code, training code, parameters and the weights of Tencent Hunyuan A13B only, which are made publicly available by Tencent in accordance with the TENCENT HUNYUAN COMMUNITY LICENSE AGREEMENT.


Other dependencies and licenses:


Open Source Software Licensed under the Apache License Version 2.0:
The below software in this distribution may have been modified by Tencent ("Tencent Modifications"). All Tencent Modifications are Copyright (C) 2025 Tencent.
--------------------------------------------------------------------
1. pytorch
Copyright 2016-2017 TorchAPI
Copyright 2016-2017 Contributors

2. VLLM
Copyright (c) vllm original author and authors
Please note this software has been modified by Tencent in this distribution.

3. transformers
Copyright 2018- The Hugging Face team. All rights reserved.

4. accelerate
Copyright (c) accelerate original author and authors


Terms of the Apache License Version 2.0:
--------------------------------------------------------------------
Apache License 

Version 2.0, January 2004

http://www.apache.org/licenses/ 

TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION
1. Definitions.

"License" shall mean the terms and conditions for use, reproduction, and distribution as defined by Sections 1 through 9 of this document.

"Licensor" shall mean the copyright owner or entity authorized by the copyright owner that is granting the License.

"Legal Entity" shall mean the union of the acting entity and all other entities that control, are controlled by, or are under common control with that entity. For the purposes of this definition, "control" means (i) the power, direct or indirect, to cause the direction or management of such entity, whether by contract or otherwise, or (ii) ownership of fifty percent (50%) or more of the outstanding shares, or (iii) beneficial ownership of such entity.

"You" (or "Your") shall mean an individual or Legal Entity exercising permissions granted by this License.

"Source" form shall mean the preferred form for making modifications, including but not limited to software source code, documentation source, and configuration files.

"Object" form shall mean any form resulting from mechanical transformation or translation of a Source form, including but not limited to compiled object code, generated documentation, and conversions to other media types.

"Work" shall mean the work of authorship, whether in Source or Object form, made available under the License, as indicated by a copyright notice that is included in or attached to the work (an example is provided in the Appendix below).

"Derivative Works" shall mean any work, whether in Source or Object form, that is based on (or derived from) the Work and for which the editorial revisions, annotations, elaborations, or other modifications represent, as a whole, an original work of authorship. For the purposes of this License, Derivative Works shall not include works that remain separable from, or merely link (or bind by name) to the interfaces of, the Work and Derivative Works thereof.

"Contribution" shall mean any work of authorship, including the original version of the Work and any modifications or additions to that Work or Derivative Works thereof, that is intentionally submitted to Licensor for inclusion in the Work by the copyright owner or by an individual or Legal Entity authorized to submit on behalf of the copyright owner. For the purposes of this definition, "submitted" means any form of electronic, verbal, or written communication sent to the Licensor or its representatives, including but not limited to communication on electronic mailing lists, source code control systems, and issue tracking systems that are managed by, or on behalf of, the Licensor for the purpose of discussing and improving the Work, but excluding communication that is conspicuously marked or otherwise designated in writing by the copyright owner as "Not a Contribution."

"Contributor" shall mean Licensor and any individual or Legal Entity on behalf of whom a Contribution has been received by Licensor and subsequently incorporated within the Work.

2. Grant of Copyright License. Subject to the terms and conditions of this License, each Contributor hereby grants to You a perpetual, worldwide, non-exclusive, no-charge, royalty-free, irrevocable copyright license to reproduce, prepare Derivative Works of, publicly display, publicly perform, sublicense, and distribute the Work and such Derivative Works in Source or Object form.

3. Grant of Patent License. Subject to the terms and conditions of this License, each Contributor hereby grants to You a perpetual, worldwide, non-exclusive, no-charge, royalty-free, irrevocable (except as stated in this section) patent license to make, have made, use, offer to sell, sell, import, and otherwise transfer the Work, where such license applies only to those patent claims licensable by such Contributor that are necessarily infringed by their Contribution(s) alone or by combination of their Contribution(s) with the Work to which such Contribution(s) was submitted. If You institute patent litigation against any entity (including a cross-claim or counterclaim in a lawsuit) alleging that the Work or a Contribution incorporated within the Work constitutes direct or contributory patent infringement, then any patent licenses granted to You under this License for that Work shall terminate as of the date such litigation is filed.

4. Redistribution. You may reproduce and distribute copies of the Work or Derivative Works thereof in any medium, with or without modifications, and in Source or Object form, provided that You meet the following conditions:

You must give any other recipients of the Work or Derivative Works a copy of this License; and 

You must cause any modified files to carry prominent notices stating that You changed the files; and 

You must retain, in the Source form of any Derivative Works that You distribute, all copyright, patent, trademark, and attribution notices from the Source form of the Work, excluding those notices that do not pertain to any part of the Derivative Works; and 

If the Work includes a "NOTICE" text file as part of its distribution, then any Derivative Works that You distribute must include a readable copy of the attribution notices contained within such NOTICE file, excluding those notices that do not pertain to any part of the Derivative Works, in at least one of the following places: within a NOTICE text file distributed as part of the Derivative Works; within the Source form or documentation, if provided along with the Derivative Works; or, within a display generated by the Derivative Works, if and wherever such third-party notices normally appear. The contents of the NOTICE file are for informational purposes only and do not modify the License. You may add Your own attribution notices within Derivative Works that You distribute, alongside or as an addendum to the NOTICE text from the Work, provided that such additional attribution notices cannot be construed as modifying the License. 

You may add Your own copyright statement to Your modifications and may provide additional or different license terms and conditions for use, reproduction, or distribution of Your modifications, or for any such Derivative Works as a whole, provided Your use, reproduction, and distribution of the Work otherwise complies with the conditions stated in this License. 

5. Submission of Contributions. Unless You explicitly state otherwise, any Contribution intentionally submitted for inclusion in the Work by You to the Licensor shall be under the terms and conditions of this License, without any additional terms or conditions. Notwithstanding the above, nothing herein shall supersede or modify the terms of any separate license agreement you may have executed with Licensor regarding such Contributions.

6. Trademarks. This License does not grant permission to use the trade names, trademarks, service marks, or product names of the Licensor, except as required for reasonable and customary use in describing the origin of the Work and reproducing the content of the NOTICE file.

7. Disclaimer of Warranty. Unless required by applicable law or agreed to in writing, Licensor provides the Work (and each Contributor provides its Contributions) on an "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied, including, without limitation, any warranties or conditions of TITLE, NON-INFRINGEMENT, MERCHANTABILITY, or FITNESS FOR A PARTICULAR PURPOSE. You are solely responsible for determining the appropriateness of using or redistributing the Work and assume any risks associated with Your exercise of permissions under this License.

8. Limitation of Liability. In no event and under no legal theory, whether in tort (including negligence), contract, or otherwise, unless required by applicable law (such as deliberate and grossly negligent acts) or agreed to in writing, shall any Contributor be liable to You for damages, including any direct, indirect, special, incidental, or consequential damages of any character arising as a result of this License or out of the use or inability to use the Work (including but not limited to damages for loss of goodwill, work stoppage, computer failure or malfunction, or any and all other commercial damages or losses), even if such Contributor has been advised of the possibility of such damages.

9. Accepting Warranty or Additional Liability. While redistributing the Work or Derivative Works thereof, You may choose to offer, and charge a fee for, acceptance of support, warranty, indemnity, or other liability obligations and/or rights consistent with this License. However, in accepting such obligations, You may act only on Your own behalf and on Your sole responsibility, not on behalf of any other Contributor, and only if You agree to indemnify, defend, and hold each Contributor harmless for any liability incurred by, or claims asserted against, such Contributor by reason of your accepting any such warranty or additional liability.

END OF TERMS AND CONDITIONS



Open Source Software Licensed under the BSD 3-Clause License and Other Licenses of the Third-Party Components therein:
--------------------------------------------------------------------
1. pytorch
Copyright (c) 2016-     Facebook, Inc            (Adam Paszke)
Copyright (c) 2014-     Facebook, Inc            (Soumith Chintala)
Copyright (c) 2011-2014 Idiap Research Institute (Ronan Collobert)
Copyright (c) 2012-2014 Deepmind Technologies    (Koray Kavukcuoglu)
Copyright (c) 2011-2012 NEC Laboratories America (Koray Kavukcuoglu)
Copyright (c) 2011-2013 NYU                      (Clement Farabet)
Copyright (c) 2006-2010 NEC Laboratories America (Ronan Collobert, Leon Bottou, Iain Melvin, Jason Weston)
Copyright (c) 2006      Idiap Research Institute (Samy Bengio)
Copyright (c) 2001-2004 Idiap Research Institute (Ronan Collobert, Samy Bengio, Johnny Mariethoz)


Terms of the BSD 3-Clause:
--------------------------------------------------------------------
Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met:

1. Redistributions of source code must retain the above copyright notice, this list of conditions and the following disclaimer.

2. Redistributions in binary form must reproduce the above copyright notice, this list of conditions and the following disclaimer in the documentation and/or other materials provided with the distribution.

3. Neither the name of the copyright holder nor the names of its contributors may be used to endorse or promote products derived from this software without specific prior written permission.

THIS SOFTWARE IS PROVIDED BY THE COPYRIGHT HOLDERS AND CONTRIBUTORS "AS IS" AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL THE COPYRIGHT HOLDER OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.

For the license of other third party components, please refer to the following URL:
https://github.com/pytorch/pytorch/blob/v2.1.1/NOTICE
https://github.com/pytorch/pytorch/tree/v2.1.1/third_party


Open Source Software Licensed under the BSD 3-Clause License:
--------------------------------------------------------------------
1. flash_attn
Copyright (c) 2022, the respective contributors, as shown by the AUTHORS file.
All rights reserved.


A copy of the BSD 3-Clause is included in this file.



Open Source Software Licensed under the Apache License Version 2.0 and Other Licenses of the Third-Party Components therein:
The below software in this distribution is modified by Tencent ("Tencent Modifications"). All Tencent Modifications are Copyright (C) 2025 Tencent.
--------------------------------------------------------------------
1. sglang
Copyright 2023-2024 SGLang Team


A copy of the Apache 2.0 is included in this file.

For the license of other third party components, please refer to the following URL:
https://github.com/sgl-project/sglang/tree/v0.4.7/3rdparty/amd



Open Source Software Licensed under the Apache License Version 2.0 and Other Licenses of the Third-Party Components therein:
The below software in this distribution is modified by Tencent ("Tencent Modifications"). All Tencent Modifications are Copyright (C) 2025 Tencent.
--------------------------------------------------------------------
1. TensorRT-LLM
Copyright (c) TensorRT-LLM original author and authors


A copy of the Apache 2.0 is included in this file.

For the license of other third party components, please refer to the following URL:
https://github.com/NVIDIA/TensorRT-LLM/tree/v0.20.0/3rdparty
```

## Family `john6666/janku-v5-nsfw-trained-noobai-rou-wei-illustrious-xl-v50-sdxl`

- Representative repo: https://huggingface.co/John6666/janku-v5-nsfw-trained-noobai-rou-wei-illustrious-xl-v50-sdxl (107,357 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: https://freedevproject.org/faipl-1.0-sd/
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `noctaluna/krea2-noct-uncensored`

- Representative repo: https://huggingface.co/Noctaluna/Krea2-Noct-Uncensored (104,144 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: https://huggingface.co/Noctaluna/Krea2-Noct-Uncensored/blob/main/LICENSE.pdf
- Gated: no

### `LICENSE.pdf` (verbatim, truncated)
Source: https://huggingface.co/Noctaluna/Krea2-Noct-Uncensored/blob/main/LICENSE.pdf

```text
%PDF-1.4
%����
1 0 obj
<</Title (KREA COMMUNITY LICENSE AGREEMENT)
/Producer (Skia/PDF m151 Google Docs Renderer)>>
endobj
3 0 obj
<</ca 1
/BM /Normal>>
endobj
6 0 obj
<</Filter /FlateDecode
/Length 11061>> stream
x��}ێ$In�{}E<h��FҌ�`���ia�����$@��,���n�p�`FV���a�J������9x)�r�	/�ҙ.���_��4������~��������������������_�����H������_���o�*& ���,���/�p��w�ot�\J)�_�/��^���?���/��/Ƞ��v��߿���A��˯����BQS%����/,��?]~�?_���ކ����JJ�rA6+h��~��P+��?WC��_@T��߆��;J��hz�D)�5�l�7lͱ,.�vj�*oc[c��1�����?/��������\������2,������
k#��%�ž�Ϡ`a�><��6<T�n�(_��O����O3�i��'�_~�@$j��~��'�2<EP*��8�7+.}X������(�|�5PT�=�N`��`�4Z�J�Z��'T k��O����}�m�I�ZJQƷ_iц���Q�l=��D��������?����u��Ij{�F��C�j|8��S�D`XzͶe��4:#���h+����jH�kIH-���v������'>�+�u��S�fvb�PZ�7���ءsmx���?}�?#�Fpþ��3��v|](��D�{�v���P���䨪A7m�o:�3_�
���6������@�ݔ��("��h֯������@4�ԑ�//���R��v�'=����_nG��К�>Ԣ|[1�t��i�����Cc���p���<
R�ޖ�{��Ȧ��%�V�R����4�V�b�.���ݘ>2G7�L���1�^���7����"�����U̱5�Iۼ��_{�Tm��o�L��1���x�嗥�i�9I�mLj���j��%o4�nme��_�A��Ͱs���K/U!P��ӬP�BeY�ϻ�k]���.�Z+�߇is�
��h�*����.�"@Ez˛�t�jVg�T��v�+}?��;��;rGY�v��3�(%���.��5�:���EE�J��A�
c�r���%�[:�����*BӞ�{���K�M�ܧ�����f����t��
����ߒ�m�fy� �@�\�ߚ��Sz����Swi��z8�m�z_˅N癧J?�TYŚ�R1Pk84����N��.z����ND	6�޻p�K����	kλ,]��)Pš��聶-}6�^�v��@j���Y�Qȋ�D�Υ�%@�T��}�*�/����0�}���O�23�*���j�v���]� :��Y�z�PO��) 6���9KR
Tf�9C�������O�~�2��|`�L�	A�:4۫#|\�ȝ�i��5o���S%`e�<\�+g0�DB?-�'濴�q*Փ�'�z��kc|������Q*C+�Ȝ�k��܉#��(|l�a�M�B�����CjЬ���s̏��E"��]K[��_U)m� 7���;-��QP��̴8xe���X���g%T�a)�e*�1���a��1@T�{a�m��
y@�dV@Q�'>�Ȓ��,<آ���B&�m�^�c�f�f�H2�(���o��^���8�+i�ձ\B���yݞHC������U�����5���Ů6;�����G�߂������d�h�?^!���b�A4�Ah�5#04eܥ�T`�^Y���X��)\!)�5-S;2�7w�
!?O���g��	��N�gW�2�k�v��Z��L�	j�>t�{�.�7�JX��J�Dz-Y"L,o���O�Uh[�˞�ԭ�?��z���BW-^�?Xf-��@j)M�s�Ѧ����ă2�L�y)Bo�Pq�W����w��C5�1-�Y����ʤɊ?v��=[J��=�J�RS��G�$Z%��?�;TnBi#7�����a����,�����)V�^F���1J�((�%m��c�����k%�
�;���BC�<�ba�;<6Q�7,S��O�5(��n�Z
h�6�9���,(#�Q_?�Q��E#p���d$����W���.�ċ�777�K�Q���ޞ��š�y��;�5o8,RpD�l��\�7eT`n��(�����ؘY@d��a)cq�[�W����G��|����_���T����t���U��+��'Ѧ���{��ę�3�͆�ځۆ��Y�r��!�p�}�:s��b�*�Q�Z��`��=��Ͳ�扵4�p���50��{��#gDoK�1����̰�qc)�ek�I"�
�խ|�Ű:��!&��Ҋ`m���;�I�����4�����\+[9x��n���9��R�Ro���FДƃ�XE	8�9��"��b�Q��j��-`\�LO'��<ʑ3���άw)���&M�mh��h�IS���ޝW�ދ�"5o{;��b���W�fE6!j�L"e�-����w�*+���|�(���WVo����޷���J�K�Ӎ���[rL��;|���I��~Na,�X�:�Gs�s}�f�Ҡ�y<ɚ���A&�j�a'�D�p����������b-��VM��'osck*�qh�4:�T�wB�0��qH;��D{m�;�*�7�����
�[���ZNf�bkFFK牙�f�Ïo�G��R��\�BI[bt6��?����e��ò���׌^u|xJk�qr̄fM��8۩Ì�O)J��?�=��҄��v^ӹ�����3�$-@g`�sy��N@�ѹ<��CQr<̲�<�6w
��\��T�ӽ%�9���*HS�HK�lk@��y���͙��� ���|N���Ӂ֖fc��m𫃕%��g����/�4rqZ�R|����Uqm��a�݋S�y�(i���A��i�qg6ճF+����y��F�p��t�'F"���"(̭��/�Ä*����{�,w!�F[=���6it���r ��p{�	:���h_߂#{�b����YK[g��������iEU 3����f��ƍ����'�6,T�,�T:�.���/��;;E��L)��S�b���B7Ʌ�х���pa�y���wT�5��=��\8�	��u�a���P�z��P�^��S��ײE�^�C�����	�?���>�# ��~�B������X�ϸ9�e�b0�Ȍ)��at@A,�����D��P^`�$m�}eH���A�;���߿-�'�������jS>i���.���M��2܃�_m���NhoҰ��]]�v��Zwu��[�h �F�
�[HRq��kY��}g(��k_��>�-����J��Ki��"t,�R�׻����_��q��N�T*�8*�J���X�T�qN*6w�L�ƇM[��T��qJ�M�@�<���E�Bu�R�ž\��nХm&��nm2Oޮ+8un8��K� E.�"�B���C��Ohq��n�����|-(3���Wnr&��������<��H�O#V��j�Y�z׏ƹ�
ʥ�!T�x�1��OCE���6�#�6�1�B����Bq<���֜?�{���.Z�����'6C{1�	�V\�%}4�󎓊����� /Y�jU�N���]�ӤO9��g��A-��0g	j��x�����j�_o����T�'~����]�˚*���E0���HO����w.��:�p�G�}}�f��:X՞7��ѵ��[E��~�4Z�+Oi�~��1�U�s�]�FW�7�zZ4�8!�v���y�]���Sᰩ���z'�^{�W0��!y?�U<@$�ƅ�l�-���*�W��z��US�M{��O,��\N�=~on۴-P��Ws�.�[�7��q5T�r`W�����͞d	��V�;�7K�!
&�������{E{S��>wC��U���p�
Q#�Z���p6C�8��v��ڕ�&������&u*#���]�E�W���YA�]����`�O�����G%�W`3Oy��jL��u�Oz��������r� Kg�K;��1�j^_;o�5Plwv��
�IC��uo�`�t9g�i�'�<k�_�H���H��S���0����}�>�aB�i��������M����P���*��ݕ��Z@�8]aN(���X�ڮBb��{^w0Re2w`��gh��-�o��I��´i���8b�+��Z^aF����3�ހ���篂"�΅�JXo�0���ٕ�s��ɳ�nD��I���ػ'N�ퟵ�B�`�.�t��6��x8-��~�J�k�[�*z�m"ڇ�����4@մ�ˣ�^���������
��35&M�eĈG�!���%5��*�╖$��4��Xܒ#XVW�H��(*N�|����Q+�W/�.�Ul�_�;\ȵ{�3���q�x�{�z����"����w�HR��[<r�U��|ǉQm����rځZ٘֓�I�9��7�x���+�ý'i��+���h�o��C��Z�V�ҽO6kZ��z(s��B(�ة& ���MK�ę�o�i&��&�h����Hк�6�g���'� ����Ug˲nu�����er��2@}7@oQ!�=��^����)�^���^�`~7�ɿ�F#��\��69�������/ynd|,� s�vH� B5�^EH����J��|����A�v���?&Z�.�k{��
):S��%�S�b��L�SIj��u�hH���t�ϓ�M���1M��<�&����������;�TW��w�Bŷ@vW}ioNj���X��e6�<a�Z*U��H^���h�ƭ'Ѡ�PX��9��4���qu�$�ff���Y=��y��+�'�*�����9a�ƎRu�~8��I�j�oU�������4�͓Le��]Vs�7w곦�*�hS\{���q�9��\E�Ͷ(��z<�ծ������UӘ�f)�b���?2�{���K}����M�{�
zG^xPd/��Y=��@���qi$|�B-�H}y�C���Um2t���B�2i�o���C:�Pa�p8�ˋ.f]�`�Jp;YW��jCƍ�&j������EL��;t}�H�Ml����\��JnG�UO�\�v�Ff7���#~��8aZh��Q2/�ת��=�#?��1~��Y�Y~�5�tcs�c��2X'����ЫI�ȱ؋����d�'Y:l�oHZ�����'�eNKi$�e:[���35��u��b�w�Ns��jSE[4�%��
�#��l�7|��/�"�� ##eͨ��A����E�:�J�`ڄ\Ҽ���(�s�vc��=��$��̰f�N\�"^���ԋ2E�gh5%��6ry�$$���EBiSb�@�Ot�R$Y6-�n�U��-��,E�\u�Tg�y���&D�ǉ��%09�Z�1�~_���W�����QQ��M;�c�~�]�捜�0$N�#���r_D�K1�����p�Eų�MR��5�-���od��A$��[+i�[���&�}{�����rS�lϋ�-e�U��f�dY�1��,O�]�	M<��3�.�{�0v��OM�2���t�n�ң:!���I'�=�����M�B����B�z�5���I2���Yl�l���?�����,�Ϟ�y9��1hżS+����)��O'��tr^֤���t�,�d����/jn�T����P��"y�t
o�n�,Eѯ��_ci�(�;�jZ�;����BY�GJ���6u��J��'_rl��[�|��W�i)u�ڤ�S����9ʷ�f�v�h�(qf�\Ma_�h�jqW0k.�� ��h�U��`�����O�r?GrO�9U@�B=e�)q�t���IXE�7[2�����c^J�2D1�V�+x��]�����$��{b �Ɔ)����b䮄��|t�\�����.�h���=:����	�zu"��I���/�4$vc�Цo�a�z�:�������[��z�|�ba��(�)(�`��E�B�v<)�u�~�C�����k��M@�[���y}�m5�H}�~��dN����SV��#��CW����y���3������,J�!>y����Y��%7׽�M�:�j�@Y�m��Dd]0=�;>n��Q��9�}�>I�^D��`��J0�E���]��c��Or�P��)Y<�c�$,�^^������<Ӯ��m�hn��{�Vq��z�����T�Օyi����
�:r�	�)���?:B�Ԑ~^�q�Sp��Aʦ��9]�T�Q��V��^5��.�ĉ����p�6�Ⱦs��8W�ǧ���c��'D����M{�� ����M(	�[tcR�|ʯ�A�r�!xz��eiG����.��ׇ��*B�>�Fu��V���\�T`D�\H�g�Q�X�Ϟԏ� ���}��k4�Y�ۗ�ʑ���v���l�9��K
A�2l�
s�������\un�bU��\fz�����ɋgq�� ���²i����|J�����hJ��1YC�]�)��i�řG+>���]$���Q �#�����Gؙ~�0R�뽔�����d�b� ��«4�����~!�cD:lnf����6N��;�^hz@�'en]}�� ����Ĭ���\N$è���tp�@�y� ����V_�+��LșL��)1Њ��:�(�+_�4h.{�M�	�d�	N�	ۇ�	C
��'i��"�;S�}�1�U��lH��Wր;������J⪖iw��w����!���=�["���^- �s�����i)��Ay@La�R�a[���)�R�O�~M55�R�Ʈ��	����Ay0�&��c���gB�����Z}�¾�P��jq{'_Wfz�7�/ $�̈ ��R�eO��ɦ)t4�G#�R웯��s(\ݻ��<.rg���=)ͣή��-�H��>�q��s	z�y�X"�-�M}Hﲨ_Q�� ��U_���Is ݔ&��;{������K3�� m���Bn6Þ����������g�P6k��@��Mh���8�ᓨ}�l�Չ��y�����l�!L����hS��do�6*i�Fm���7�u�)@�|&E�?x��;0�DXJ��\��E.>�o�2Tl�K��k��Ӽ�� I���\@1:#��sKdQ���Hg3��}��������X{E$U�^6����`;��,��B�m�K��(�Ȉ������[��D^�r�e-����0�#+P�ت���g�3T�!b��Rs�щ�ƫ+LV1���iw� q?,�u-e�F�2�(���~~4[M��B~�0؀{�����{�e��iZ���bf���Ż�?��bi�Ẓ2g-�Yĩ1"�Y{�5��I�i�襌>x��#��k�c-�eM�f#�|�1��uQ�������,E(�`�,X�24��	�O"�����:��Z�.*�u1�=*�9(}N�厇�ݻA�p���f20��
���F��x�}��@u޴�+7=��%2��`1�!S߳$�����"	c��X��(N�p?�M�ы�r!6��c�xZ���H���t�Z��"�1�_C,��w���vN�C��8��$�Q�]W�,c�p,�˲u0!�jnɣ@��4��tN~ͩP�p����P��x�*O�K�I�Y>kH4$&�����@�Z������]�"��NC-*����h6���D�$wS��1Y�|�Ypuċ���t���'ZԥK�A�/�y��5���\Co� �L�g�dH�4-J��B;�����TFU�����⾚���!]�4O{d�P�I�tE�<��-40��~�Qg����Q�.N��1�t�ٕ����̦�[���
�ww8%����0�J�]0u{��X-��9y,�'��`cNk�Q�P�~�f���D���@!'49��sJ�S�h�$ph��.̳�-����eͩw��v��������4 ->M�
��i�;2]m���]���,���:�.�MZ�2����)|C�V�7&���=&�7at9�̧>�NQ�z�#'RTr��sx½�"��8��W��n��7Ŕ�
ӁqM��5gPȃ�l������g��O��>�6����(W�P(ݕ�����B�I�����}1���E��q=��npMJ�y�]�<�A��C�̙�9<]�b֔�$QЯɅUC�ۘ�QM�ڊ�&jb��5��{��⊷��Z�S�L8,d��E��<?�׷k�{j�=v��XKd'�.j���ӳT��eW�����H(�u4��B7`�"��bO��5���.M�����Q�s� <�c���N�c��D��J����TG�R�P�p�c6@c��<?�O�$vpOM%|r�kt���I�N	�f~���M}�e� ����	^Z���3��y+�ZǏ�*pҏZ,��D�3wCUƐ�z��
(٘whQ��u��P�n��Y���� �	�C<��7yq7p�V��
�ߧhӽ��#���58��G m���jΟ�*��3s�~���YUĻ��^�s�><�`*�{ �t�w�:߂ԅkK?l���#��J`�|��:����-d:�ȣ�bVG}��d�!=�l��"dz:CP�mU�$k:9��g)�Ԥ�w�y]�hBe��t'�6��P�R-���$�� |��qd�8V����y�>����D
nԝY�$��4�1*f{x��c<����L�;]Y�o���B/C���iu���9����I3�j��~NpX]�����$���
ڌ�T��>S��?��>8���N�0Tγ1c��}��{o����-��4�Z���#�1X�Y��0!��E��V�*y
$�4�Alc����g�:S��C)?�Bp��<"�3i��n��|xF�<-�4r&0�n����:�-q)�'?��"����hr��Y�nO���I�	���3=M���s��%�10)��+�/6�:8V��"�7Jl��Y2�5� �C��Q+f� xy���O��A�6O�gͩW-�5��(}\Q�;Y�T��SSe�;��
6k�
i^t�m�u�褑��u�/[�|]Z���sھwa�N� ��O�U��V�/�[���ʵ4��Q
M�T��ϱ����#$�������y�L��ކ'��q������.F�Ā�X���Ԡ)�虝祈�<����}�^��z�B�u�5{�::���MǛx{��͹�G����)ڍ��	Z��~���L�o��۵� � ek���Rrl����`�����l���ī���/��[W[*�)+�!���n����֑��O6[o^)�!�y��`Kީ�����+�M5]�g0%�(,�[�EU�mɬ�\�W�����ض���kxo�/D��is���8�w�g�$_\5���I���!�ϓ�1�
�$N��$Ԝ�a�#��I��S��{/:*_Di����:;�:�X�6����5���-������~�s�Z`�}FGKi���%������!qU�mN�_��g�2K���΁R4�W�;'����J�a�h���R��1Q��S��ƈ��~VO�&��A�{\������������)�1��`�Ġ��Ѱl:K���Ӗ[T{�D��$�=DO�tVAOZ�q��fΟq�#��Ɵ�u(�|,�Y^�9��#�!t0����J������#�s荁�'+8�:��d��;k�᪟��T��;F��:b��s��+x�X�E�T"^�Ŷl]VGB�2R3Ε�	�V�j�(P<��8�^xLB*�Py� RP3g���iuŠ����~�]0�F�c���XN#�M/��U��y�I3m
M���[aA.dF����)\ե��<L�j�hM=J����.��H�@�b�H�7D¬a�K���tmN@^Ƞ��TI7��%jɇp �#��n�FYb������>ZL��Jky#����������l�k�=Xnu�Ӓw{�9��?f���&�y)�b�%;�M�O���4/H��$�P�����}�|q��C���5�L��q#�R�O.�޷���m@.^;����
"{/j�R�3��xe�qX�r�Yx�
5O�%I�v��m�@�H�}g{g��ԠZ�D����O���
��1��ƨ���*/�;�j��`D�Q�^��>���3C�B��p��"{i�]�1��ũ��:��)�P��V�@�T���A����%���H�$]42��mY����-�q�,|�+[�a�3�Ih��1���������S����ip�w`���6��\�39wX>g��[^Cp���ӣ��urU��gq���t�I}���<r�s�;;i��y�赃��^:���(�XT,q�Zي��݀�􈳉�fg��y-_��sp��	��C�DN��d�^&��a@ȣ�tVvqF��.[�6#oJq�׏�����䌼\~j$ܨ�-��9�hu�䎦���;U�yߏyT�Lx�r#�i^�K���OM��Q�YF��RnI����9�ANf6�
&�<�c��l##�au���.��R��=�9��w��i L�&�>0�jZ���s �o�pa��vTT�='gJ3)Iՙ-������K�IS�(��g���G�#ע��et��2�"X��������Ss����	�"��a�}j�ἥ��}�I�}��zXGk�sI>I��.y3���X��y�*#W����ֺڤ�y,�J f�ޭ�ߦ�4�!g��� �"jZ˸��WOO�ؘ� [���ك���THk^�Hyu!T��w��}��kQ�G��<��ձ/8�>;��]��a�\���J���� j�m�.ސc��qtfk�0�Fb�4pw԰����i�jNݿ���JGCo�I2N �I�>ۋ��_��y��d��N��c��6ٔ��mU�Zs������i�K�F�dI\q2^�iSC��Tl��	��Mrq���?�F�]��Zi����W�hh�Ҵ��V�ؗ&�D]�����/�p���~��{�gNQe�Ky+B�(��`�>Z��}�I,xA)�c��h��7n���H��Cu2�ɱ:�\�`��[�[s,��]۳&��uv��?q���
endstream
endobj
8 0 obj
<</CA 1
/ca 1
/LC 0
/LJ 0
/LW 1.33333337
/ML 10
/SA true
/BM /Normal>>
endobj
9 0 obj
<</Type /Annot
/Subtype /Link
/F 4
/Border [0 0 0]
/Rect [339.97751 482.61328 429.75061 495.26221]
/A <</Type /Action
/S /URI
/URI (mailto:opensource@krea.ai)>>
/StructParent 2>>
endobj
10 0 obj
<</Filter /FlateDecode
/Length 12555>> stream
x��}M�l7r����ZP4�$`P�%c�q^��`l�{�?0V=Uf^F�%3^ճ��E[U*^2H��|)/��|)/M��_���}���_��_������Ͽ��/��/��[~�����_�� ���_��ۗ��_�����()�/��^��f�J/���wc������^������_~������?�����'F\D;�����u3?����.��߼�����_�aL�ҋt�bD��� ��^�%�j���3Se����Th/�fR�SEh��L�hy��&L���dy]��#Yܘ��A5yz�ey�7sx��9���_����w?��?����������i����c�Ӫ�z-���y���u̫SC�9����w���;a�:�Ի��l`j4�~"�k�_'O?�_T +d��a�� �|��ӂ��?��
pՊ�0��JK�֤�	�(SǙ�~|���"
���0�$�0b1խ�W+�y�j��Me��.�Zak���ED��u���3��_^S�J3�~qyݮ�\h��d(�M�����U�����_v�� 	MҶ���6�n�h��z�`R�p�P�[oY��P�f���
�ix$�ϗ𭀾N��#|5�Z���w�0y���pkr�1���~�|���A~ }{�k� 3��a���[��46`*�|צ^�z�vįoMmB�bo�u���m#��2Т(����Һ3kU`�&�P��d<��̥�|�"�W��3�*�:
�dķkۡV�"��!��Z�T�U��/~V����wH_��B-l�B���G����N>R�O�|S^PK}?���
@�	�7E,�B[WM@�h�y�3�eXC�����T��$S��9�ƀ������^��ӿ��� �(��ҠPә��j��{�b����f6 H)Xʉ���	y݄�"x��/[���ё�����ē=��rZ���Q��0������qiХLO��z�	�a�ߎ�~�.
�ۇa�B�4����Jn�����)XR`��=E�3�.�R%oM�B��8l�ޑl��ys��B/�gWP~�81Vd��/�ҕ�B����HW����]��=��i��u�{W���T��W3:�����ks��W�")��p`�]ٴ�D<��L�r	a���U"0�-�"�ܧ&ޏ��p���w/8���-��JނN�.~��*/?0��X���Y�����G~�?�`\�O*��~Y���NI�`]�qo7����ڥ�g��h+���P�?E����u�!<���!"$h2����O���q8C�_��a�p'O�_
�xM�a�C��\<D�$�V�vQ[�x�'�J��t�h�>q�'��\�_>�W����`��~���u�V<���a�F��q�Ȥ�����㆝Rd����.�hy2�z+8;��IۊJ���x�A���-:��b�S��u׳3 QN[*w�{|b�)�:����oD��U�/W�Z���įE����i��A�2�AS!<q����P{�Px/�<�jMɓ�Ic̓\��	x�BG��U���V/2�i��Փ49"(/?(B�^?LU�'
B?2��l��+�v����"Wr|;�[��,���ц��(��.��O��؊�c1��R4ko�thZ��q�Y����B$�ʅ�-�:p�G簨8�:S?�����025�.$-�j�a��_�!� �zd"�F.Fp6��� ���$�Z�m䃢����鹛 R���IV�6�\�ռ���\�x�Vg
nsA�.}v�ʠ����]X���]ˀ<�v�Y�s�49�_�x'�U�9�&��K�w�.�E�	zc/�9�H��ʖoLR9�>j�\q���hG)έ#/bP�fo�护C-�~����J������6�&Z'��2a(���[&Q$�����+�Tb��C�9�Q� �|<vQ��e#'o뫙W�ʉ߄�R�°a�C�n̆��y�f�����X��m/ä�;́m�"����8�]3D+�v0�:۽y�V'�U��Ի�d��Ŧ[�a��d-�Z��O���:�\�����j�����b�j�A��qq�OWJ^Ys�����,����. r�n�<�u;br4J�*<"&I�W*���������{	��b�����>�
Z�[0I���cSIG�}�xyg�����i
��Y�N�=�_zpr�.f&� �g6k���Yo�HX�w��������4���z��Y0�L����r���ff:WogKZjE��3,���^��Ѵ�{�:6��2R�/ŀ
y]X����3�;�(�o��FX:~�>���(�<�)z�bꭄ��ܸ�y9oI��_[�K:e�_�ZY,����{.J�O5=DU�Ъ`���ʠ������P������^��;p��V��ڼL�rutCu���U��K0R�����	���F	::K�R+U)3�ō���z)�� �a�Zz�Xm��;�ɂ��SQ��d�F�m�[��v����F0%wI{PP�:Q</-���kΚ�����v���リ��аA%tc+i�\���~0���g"�@Z0o�V�����r�����&^=������<�|X�oǿ`BЊ:9���&9<��=���D?ET�zF���x����{�;h\	�y?�JZ�j��zN���;��Ξ��Fٖ,E�x3O�-
'���͞��T��IS7��ٮ���*�]���3�T懩�嶏a&�qv�?I�^�����%��sm`g"֗2�Ԝ�.�=�䶃�X���j�N
������s�}����퀟�#�F�zE@�rM�:5�	�68��p]b�R�6I�$)tG�6q}p�B2,Z��Ĕ�,"�bq3�8��F�0L����6��0o�nDpw<��r�4uN���r������A�K��z' �T��
*}�~��1��h��)���h�J�ܺK�y�1ko��)���ȬC�Z�bԤ�T��Ѯ�24�2��9��nɖCl�C�?�L�
�����w*i�8���1_�`� �,�
ԼP>M�K�.�M!��$&wo��L�[��e#�@�ރ�pN�g��i��k&�ы,�t.���G%�+�B��u�.���ڼ�c
�W�E;��	��f�zr�㘪%ØR�lD2l�)����[���{Å��%"�R��u�I�������,���҆�4y-��� ��rmW��܍V��My v��X�d�枃�� g���t�A�@�DHU��=�u� 9ծ��U.e:�AJ�RT�2��JwD�rCd���Y���@����7�]��^E���s����­���,�	�S�YЏ'0¤�i�x����p����yG�	qe�C�%����>X���%h��^�#7�^%%\���eG����y��,t1w�`;�+yY����r"��ŕ����~O���m�t+��u�7w3r6�W`&̸�&��2.^�0z
R���@ePx��w��=�v��˯#}�%��24i^<����b�3B����?M
�%��7�Z~�#�7ʸ�ݢz��jЉ$�Ql��*��$8&F��O�������4OC��)�e|�ɰ�&�Mi��êO�+P������KSD�=�:@ly,y����L��v_�!���$�w�e-�z�Ӽ����껁+���/��;� Nc��=�&0M]�+���r�B�-ъ�Rv5r��c �[ b�r�7Ag⼇��ҵ��3n���S!1�*�JNJ�F�� l4-\�sŐn�"S��]��T��JnsvBt�5/;�hP֩^�� e���
�\�=��Nsz��mU� �o���8<��� t�.%�#^��e[���ܱ��&�fT�iБ块'#Q�zZ������䔒93�p�oo"��X�_9�T3���Z3.� '��{�F䁽��w�H)���9��:@%�ߔ�NP���	�V�4FM�q��?r�:�^�{��i�1�޹R��5�[�l�ǰ��@��~�z��5������Y�s�J��ٞ 93��)�I����|G�ֽ���G�>ތ_���y���Y���K��z�|�QrC5�$r?��r�B�y��~�r�8��(v͑��W�G�[�q>�pzb9����y9Ѽ�'�bz��hS�U��e�P��������K"r�ۣ�ʴweω�	����Y)�Hw���A��Dfq-�)b�s�j�5������6�4�'#"G�=-g�M�{{oδʶk��<E�*�X�鬂4�A��M2�7�'q�qSn�O=�s'�~�h9�>
]$���)����/۩��d������=Î��Nyϖo�z=�r	�
�'�X��pmP{��$��F *-�{o��*9�� q�n@&q��6Չ�� �>�>#���5��WӞ'��z��T�~�p�Kc:
��.B��u.'�J��vK�\�nEor��X�J�&��y6�MɆ���L�\�˱�MyO6�%OZQ�d�8.�}._<�>������t��a���^* �<p���������?���ߋ;�:�=y�U�t���~M��5^�c��k���ӮPd��%s �)pߨ[/�!�Q��gZ���v���[�:\��xQ*�D=���[���8�?���ru� 7o�����:�G��Cʈ��-�0��=U:^2I>-	���T��z�s>��������R�ؠ��b�9`:��퀹6�@C�mv� CE����UNGRA���==AE@���>x�;/�_��e0�&v�!T��&I���z�]Y^�q|�1��p����!KP�Q<�>��/G
<���.'7����tq;u�u"��.����~��{��B�l���c)m�Ľ��1Ӡ쎀䕕�%��q��er<^�g�XN�hK�IW`���&K�P�W�C�X���a�z��_� ꠼O��_��}��[5�����OK�*pmN�r8=zZB�T`y��5L[�,�?�^��)I�[g�u1n��jƅ��eZ���$�S� �R�m�.t/�3z(��۽F��:Hsf��Ux�
��A���V,
΃�Y�~����e�����r}C��Hs�-i�R��vL<�7r���Tq���Z��ił�rJ�j%9�d��66�	�{���d��=&�q�4>%"��Cj<��o�]"屵��R���z��[u�J�}�C� W��Gm�x�۩d����u������V� ��N����Q	�2��#b5���]9���u�1�$�4���	{~9�E�F�ˢ4(d�sy��3�#9S�B�]9������m�y����^�uרx�#��ݕ�{��
ff�n��BA��Z:��2Q�gzun��߂�/Ahҡ1�Ѥ��t�\��7<j���6j��a�~he���*P�����r�ATs;��J�7�'|R
z�w)��U�ԧ��T�5�rp�l|9��MLM�U΢�`#oɚ\D{
p���~=ֲ1�郚���I�6�ԋ��ÈϢ�ݧA<y0�R/)�\/aA����)Q��pY�'��sM��'il��Pἵ� �����fZ�3���Lg��E@�\��K���9(�\0���������l�������1̚�6@�N�h���]e�ڬ)�i�Ԥ4�Z��]�30&݂x�Ike���Z�Z1E��'���˰�^�N��Ɩ�IG ��y���=Q���
�Vd���L~T<��h�g��-�A���8 X֚حU�d�>q��V�˭e�2�����-e@q��>Qq^��^�u_�P��'�u]�߅l�LG1�af��W����{X�&I��"�b�Pm΢��z�-�E����%6���K�56V�R���7�V�e*hi�L5iQ�?\i:���D;�T�9�Eb`�Q�s��@|WgmZm�k�a
$�ƋzZ�<6�<� ��%QQ!��
L���ήpa-^$��Z��(t���4/�z�*w�����b��M��ʉ[�;�K%ςYN!(�8Q���#���P��sƂ��07�\��(<r`I�U��`A�O�+���b,��&s!}�q��z�9ig�=�7�<�J@��Q�>�FA���J�����#3�Ĥ���$���,G�[
�``~��Zm�[���U	���r-��6�C�S����+��`�T��/�`J	�a�S���¬ޱ�ȣ"
�vs���1)�gVr�6@l]��j�Qdq�C�3���:�k^�Pnd
�� ɤ�T���|y�É��ˤ�ɒk��u/�\w�Q p�[x���b�=���	}Ԛ�����:�һ8�u�eJ�:���G-@X�9�uC��M�!��a�%ͽ��O�Wכ�W��!$�j���E6J7�1���^+N���jz\��?0e��0������7?�ӿOG=c8�0Ba��dh'.s��0��pM��C/J��������|`��bK�Wez�0�'�Μ�ܹ��'�����{wa�Y9�|s��������z�v}Ao��nn�F� e~[��g�����[�kY��2�N��ܻ�ԍ2;;d�W�����A�J�.���0Y!�t�j��j�z��DX��.�4�Ec�����F��e`(t�ώS'��W綠3%��xG�-���+��o��o�a+�.<髿�r��|ۊ��p�'Λ툚]W1�HU�y�#�7j��}ZRP�M��3���t%�
'�X4z�x�C�!�i]v��Cb�L�X8�{���C���΃9�E�y�4ߎ���A����>v�鍖�eJ�\�l�5�%��Y�sQ�{ȀF]bV����MC�������T�Y:�<q���fˋ�o�'��������Lځ���{���W����*P?-�-b��IC$��Sی��Y$�hX�_�!��w%J��f?�w�Gx���~жY]Z�ƭ��uQ-w#aG@�,��ҝ^��N� ~��0�w�?�{yuxd��ŕl�NsP�f8*�F�U�)��Ng*,����ƀdN��%�f��k�p#n�\���3%ф�RA���Z�b�n�M�Zt�<%-�T�����������~♈���~R���s�:eK��#��f_�
�A���1&l�4�}"�N$�Z�+A��(�\'���`R)�vhWG�;�u�tՠ4�㒯�;n�r����,r˞����bK�Rlҽ��EGf��#2�3sJ�Z'_���A��wkm6�3���2Gh�9��_���"�g�n&AT��G��)��H1�Y�'u��9��\{.D����x�ݷ��P���a�m<-P�������▫_B*�U93����I{��b��d���y�'C�n���l�/h��gb��'�7�7b'�8�me�l�;*n�{T-�E(t*�u�]ej�;(�����`�.�@}Os~;WL�U�00gA֠`w���V�^�EX��ͻ1�Nn�sO��鹡�!`�z��A�Q~L�ɛ��I�z� �L^�e��LG7x�{;�E��Bˑ@����M|U�t�}�v��Բޝ2a���������C �:8xxaa�	i�VHC:�D�um��P��p��r;Wt�έ�K�jg�R{/(����D����67�r���1Q{����l��
��@�OZ-����N}8x÷-�Y�I1���a�5�$��5PP痴I_L.M�&�%�B1GN9ܔ���G�����h_�м�ɑ�&��p��B��ɠO�Z/�>{'$\왦���%�	=�T��J����$)�7���fw8��f���W? :SI�mz�Ժ�f�������r�S.1	��y��P�� �%�ӓA����A�6ۻ*�2�j#���"k�6�D��VT�Ԕj�GU���2g�4Q�+O�J-B�ۺ;��h*Ɉ�O������Sw��6�����ſ1W�h��ϛU���Ylϕ��o�0`�6t�^��u�,�ٹ�%u��K�\��a�{�v�lȚ���k8����o�_�[��c�+����y��r5D�&^�% 7��Kr8V���gP(�Y�fޛ���ɀ�'L�r��wZ�9�Ѽ�������ޓuP�H��&f7KZj�Μ�2P#pPn��TӉ���+�fޝ�n@�߽�ߌ��D��l;gALԍf[���Z|>@�Z ��"i�ʣ�Uلڟ-���dy�W��2���m4�h�i2d EG�=� Rwa��#�ύV�ދ��%-V|Ce����_�<P��USHm�V�&I:���ضA�Z^S"���-G
@1/\��ڌ��T�i�����<is; �H�_5nD#����5����#��w�����x��SG���aF�'R���HQ�=@{a���tѻ�:��7�4���E��7%�NZ9�D��|��E��X
:{xm��ñ����_�#n��ױ�x��˩��ͯ$�4lu�J��	ӖD����#�S=c!bo ���Q�r��\������lN�Q��O@��??��{��{��r�0�����'R=+��%L�u��ڑ"�? �X����;�I����$���ǰ-=<i��[G�9�l�;�q�ʃ�!���F�����-ء�S502#C�c��e�佌����Q�$�ց���O�	R��<z� bb�{9+U/��:�lC�`<h�';T��哴V�{c�=��H◱��_Xcv꽾����}Ӑr��j�r� _��r��<"Q~�* 	^���M"�E�V�mF�[��
;V6{>��Ձ��D�M�D��K���	(�G�Ҙ�`W����`���{I��E��<����֠�ԁ�x�VY�5���?l]?g+w��c���9��^q�AV�m#{�Ho�u�/���{�{�x�$Ͱ1�ފ}<��}F�M�f�ڭJ15Oc'�� M>��z#Ru`/�H��J)3e�M��0E�ˀ�LBS�y�R��6ٗ[\J���AvH�È��2eVpN����?�����S����yʙ2�%�Ъ>�Þ<ŀz]��l|�
-
�&��(L�YF7�V�@�Qп\�:��Z4��\��ʦ���J��$7/�����",���?�L>��������WA�ڽ�1���=xu�"�ch��J	u��4�Z���Y�S'x������zn��������j^1��c`<���$*96~lձ�~�^Ehyt5P�2e%_F7���/�*5
:�I����kC�C�x����Ň���"By��B��/�gv��lQm՛!},+����ʯ���抅j�M�LU��K�]D���	���d\`0��`�����q����N���|*P����>�ߌ�W�R��N��E��3Ζ3xX�!����D����/<rߖG���X�jk��Y��y���HF^�5�I�7󢮑�8���\��è�)ɢ1k��.�-L�
��r�X��3�
�x�5Β��%ݽ:�*����L�Y�6�_Xns�S�ձR��L��v��)3��3��93$q�T�4C-�W�L�۷�U:�0μ�o�*r"�t���$���Bo�.�>O^X0�ߋ��.ۣ�KE�x=�h�̚�(�RF(.�v���n��hE��S��]ll�����^��SyA0���]��Qw�Mm�D��m���!�x����vk�Xv�[���s�OG�=x��v_�:���X\��gZkR��E�ŰzqR�t�]�h{�o�O��
�����{g�����\3h��;���r���7"~{��d�69»5~��RXn��"����Tr�JnF�y�9�Z�8�zz iE2�_'�]m��T=2���pŞ���(����s�=��}��h�I�;A
��$�=�6J0���oX���8*0����m`���_6G���I����\<v;�5(�]x O���������0�i�j��0�LW|`�({_��N%-I=gP�I ��r�U�No둴����2{"b����A1V�5��5og�Ӓ�v��(�
 NU�n���ցGr8�a����{��
!�Mk�]�8�%i�`��bS/��bz��x�0&��Ð�u����i��@��=՜p�X����&<:z ,�j�Qc=6�w�ܐ�CoY�YM�%���p2��I)RZ|'�8(1��&&���� �j��,v��$N����87�[��81vk[��c^=O��Z�#��"(m
�+��J�f�9�-��㑏��\ܡ`DyJyT�4��.i�O���-6�X�����_PB�:ɮ6`J�Zo��BN9�^�3�!b��:x����hDs�1��}�##��h�k1ytc�ɹ<�߾,����}�Y�X����
��)��9��uc�f�0�!�d�U^w�R��7�X�ə���͚N���#����M[���1��6�V1As��0�U?a3]"`���Y�B����� ���$��X䝕�}��?j�ts���v�^�\a�����_�a%]�,��W�@�I�f��U(�IB��5�*�cRyn!o�]=��fw��HG�����*��rv��!{��퀫�]��\n�TuH��uW��e�p���wb�/G0T�A���}��(n��o�O;�M�%pt>�y�Q�Y4ϰpҰ2���#��Ew!LT��h�/�2���$P�L2K�B��^����ֱ�S�=�"%���$u+
.B\7� ��<q}��+c�{��yq�q_��wn׋KUD�������A'g<�f�]��,�\��#I�Rՙuq�S�"���j*֒��'4c��=���*�*�XF ��'����-��D���bh�ڊz��y���^bŽԜ59L1�ΘP��ùߑF��ԝ��Z�q���E˘J��'T�kJ˳[0�U��c��{=l��8�I�����w���3�M����b������id�NlOռ�[�l'�&L�z7�k��p�>���8Q�Q`�D���.�.��� �$r�zo�w�\��bGxq��4�r�S�L��o��a�Ây�Fb'�|�N���8�N-g�,�Y�I���q�9�׽����&��5w�f��Y �鞞�K�\���>=R+B e�º�\oPj��$"��	�@�=�jk ��u��㫗�v5���&��ZU���2X�#�>N�!g�~��& �u�+4�<K[Aj�Yڟ�`��s�L��W�t�\��:i,X�U��u�p�f����?*��: "z�}Ҫ�Gʃ�m2⃆#C�j����(5�-b1��f���-iS9"En �0��5���c�tӁL���pk�x�μܧ�݃��2%br ���$i�S�NMn>�ؠ��G�5w)`�/X�.��jq�Ֆ{��ɬ�$	x��{�ëKT. �h�@�^�rh*z#B��y��Q�5U��L����[OK�ŋ�����
cz�ѫ��Q��L��U{�^/S��22OIGW'N���4E��r���%����V��i����{׊���U���(���
�?,GK7�_����p��\�#^\ŏ��(Lu��00vO����l�[��&��l�����s��ͷ7w�������Z�3K:ֻ{���U'o��P�(�ա��\LT�e�(��k��:l0a��h9�
�]�Y,F��LG�j���X�pQZa1��i4F���1�xKgx"���gt:�Zi��K`��9�w�d/(�T�U�l�q��5x�����A$`�-�6Ѡ v/_Z?����P��w�D��Z�W���L_��^�v�tx`��{ʄ�߲�b���p��b��ZӸtp�m�o��?I�;�|��i�(d�W��5����㚖aB��U�9��t�7N9�.�Iq�yA&�QH�R9��Hc�3_��6�bԽ�y���"�W6��죸�fq��#.�4w��u�l��t�sr?��n�.౪�����<l��m�Y	� �pc�{�:*���tG�(4�Aæ�=��U����RKt=��4�S|O�-��4��Ȩ��VJ"b��s����/l^8�\S��[	������j�e��;�pd9o>�D�N�t��]��u�v�/H�1�.���L�,^�����c��H.��)G�P�7	d��q�UFʭ8S�U4s	�m7�Ё�����7a��ps��ŻHR$@�aX����*OZh��U?qՕ�ӓ`09{RZ�u�+�,���>��t
 %j)ګ� !���7��V���^uA��bb�e	� ��5�*8�}��w�J���p�?�I�L���m�2m)
��w6�o�h	V��4mގ�o�C�Qt\�A5�@�_T��.��b�6Ak����s��^)�9�=������l�'gAL��`���=[�x�o���h\�l�	E��AJm�Ͳ�N�s��kgEޯc���RĀ�E���u�v5CT}iP;�Z��2cA�l�&W^��Ŭ���G{�:p����_���_���q��ţ|�G���[q�WL���#p�NoH<����nX�V�����K4�v��f{w�?��zq��\�R&�iy���/N�s$���:���s����q��{��:���ח�h>����Y5�ե�7-�Z�)/�`�`}yE�?���|��/�0���O�˕
endstream
endobj
12 0 obj
<</Type /Annot
/Subtype /Link
/F 4
/Border [0 0 0]
/Rect [277.09964 683.7146 377.21548 696.36353]
/A <</Type /Action
/S /URI
/URI (https://krea.ai/krea-2-use-policy)>>
/StructParent 4>>
endobj
13 0 obj
<</Type /Annot
/Subtype /Link
/F 4
/Border [0 0 0]
/Rect [368.85269 256.60425 468.96854 269.25317]
/A <</Type /Action
/S /URI
/URI (https://krea.ai/krea-2-use-policy)>>
/StructParent 5>>
endobj
14 0 obj
<</Filter /FlateDecode
/Length 11982>> stream
x��}ۮd�q�{E=`0��@6IÀ�G�,Ȳ ���0����u���vFUf�j6e�A�9:��qY���)���S:U�����??@��������'����������?}���������~_���O����O�s��6=�"ʸ���������X�[ki���<ه����C��������)�����w2qmt���
Rn9�~���7)%������O�i�b��4h���j:!�X/X��֋��*o�\u��z�YR������V��M��(����;���13���ڨY�1M���ݼׇ����o�������N���w�<wKOX��'�v�4j%����ʐY��[��l�j�T��Oo?�O���2�FX�v>�>SMVȚ�� �� 2H![{O����?����	�h���'\�?��q�Mʉr��E��������/Q���ߠ���4���nV\�,��	k�I���Ȩ�t��@M9l`�HjH�myn�i��l%��;�7�[F���B/6YN����ߗ�IZ[	�
��;ok+��@�uw����(�=��_��w�)��^iд<p�E�$��M����o?^>x�,0�ޞ��<����_���|+0%{��Yv3-B���t�"}�iѵ
y_[9/zM�B��R�?��Ϟ@�)���V�/�Ǖq�
����\!HTk�����ՠ�Ih`ΧE�$�T�gN�;K lE���}t�B��q�nSJ�u���ލ�4zD�`�-n9Qp���[��<4@�X�<���ԇR�ƍ�d���ۤ��w�!~p$;�g鬚�!����r�j�ܛo�zK���6XN�R����`�Ew	݋�,uA�ƍI$��p��0��u3#:����m\3�-p�\9n��p�;0��`${$�'������zQ/vw��b�=9���]����(B�,ܰ�Q��
����6�����	�zP�֒��T(Q�����/Z�,{�ZGK++� %�%l�\��l|o�/[���N��^I�*v���Y[��K�w޹���Q��9by`J�<NFH-�Z{�������g��F�N����f��t��֫o����?�����������_�o~���ik�7�9Y'�{�(ga�wH~����m��y�|S߬��o?/J�]���MjQ�_��+[ڻ׆�9�ā���,]�~p�˽�=W�ms�vSM����oS ���B�����^D����i��~נ+��dHMj��)�Ek���[�N�����]_�-�;8���h����<mrC.�;��R<�$%k���K�k�R�v(h�o�A�R���]j����vuTU@2w�|���Ԗo#i��0W֡c<?hhv4L
X�s�o�B��=WG�j���-I@���j���%��C�&�7���s�SQ����W��e��׸5ȅK�Iw�ښề2HD��M*�d�nqo	���9�?�-�UV��^D'���v���^�R[\�3�C'�*�v��K�5�541<t�zn�(d�Rt��7��c7|���v��,��Rz��|;��!U�����E�T
����K��1�O�m�Ak�^;�C\���q�{�ua���)�u�����aN��Z7Y����J$Ij����V�@L�-���Ҡ�\_��������� Y;[$��������O��]Fnw*
```

### Model card: License section (verbatim)

```text
Krea Noct is a derivative of Krea 2 and follows the Krea 2 Community License (`LICENSE.pdf`). The model itself may not be sold. Don't use it on real people; every character must be an adult.

中文：Krea 2 写实无审查融合模型，无需绕过 LoRA，也能画动漫与插画。8 步、cfg 1、euler/simple、1024×1536。int8 convrot 需 12G 显存；8G 显存请在 Civitai 页面下载 int4 版本。
```

## Family `nvidia/nemotron-3-nano-omni`

- Representative repo: https://huggingface.co/nvidia/Nemotron-3-Nano-Omni-30B-A3B-Reasoning-BF16 (103,548 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-agreement/
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

### Model card: License section (verbatim)

```text
Governing Terms: Use of this model is governed by the  [NVIDIA Open Model Agreement](https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-agreement/)<br>
```

## Family `minimaxai/minimax-m2.7`

- Representative repo: https://huggingface.co/MiniMaxAI/MiniMax-M2.7 (103,076 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: https://github.com/MiniMax-AI/MiniMax-M2.7/blob/main/LICENSE
- Gated: no

### `LICENSE` (verbatim)
Source: https://huggingface.co/MiniMaxAI/MiniMax-M2.7/blob/main/LICENSE

```text
NON-COMMERCIAL LICENSE
Non-commercial use permitted based on MIT-style terms; commercial use requires prior written authorization.
Copyright (c) 2026 MiniMax
Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the "Software"), to deal in the Software for non-commercial purposes, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or provide copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:
1. The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.
2. If the Software (or any derivative works thereof) is used for any Commercial Use, you shall prominently display "Built with MiniMax M2.7" on a related website, user interface, blogpost, about page or product documentation.
3. Any Commercial Use of the Software or any derivative work thereof is prohibited without obtaining a separate, prior written authorization from MiniMax.  To request such authorization, please contact api@minimax.io with the subject line "M2.7 licensing".
4. "Commercial Use" means any use of the Software or any derivative work thereof that is primarily intended for commercial advantage or monetary compensation, which includes, without limitation: (i) offering products or services to third parties for a fee, which utilize, incorporate, or rely on the Software or its derivatives, (ii) the commercial use of APIs provided by or for the Software or its derivatives, including to support or enable commercial products, services, or operations, whether in a cloud-based, hosted, or other similar environment, and (iii) the deployment or provision of the Software or its derivatives that have been subjected to post-training, fine-tuning, instruction-tuning, or any other form of modification, for any commercial purpose.
5. Permitted Free Uses. The following uses are expressly permitted free of charge: (a) personal use, including self-hosted deployment for coding, development of applications, agents, tools, integrations, research, experimentation, or other personal purposes; (b) use by non-profit organizations, academic institutions, and researchers for non-commercial research or educational purposes; (c) modification of the Software solely for the uses described in (a) or (b) above.
THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.

Appendix: Prohibited Uses
You agree you will not use, or allow others to use, the Software or any derivatives of the Software to:
1. Generate or disseminate content prohibited by applicable laws or regulations.
2. Assist with, engage in or otherwise support any military purpose.
3. Exploit, harm, or attempt to exploit or harm minors.
4. Generate or disseminate false or misleading information with the intent to cause harm.
5. Promote discrimination, hate speech, or harmful behavior against individuals or groups based on race or ethnic origin, religion, disability, age, nationality and national origin, veteran status, sexual orientation, gender or gender identity, caste, immigration status, or any other characteristic that is associated with systemic discrimination or marginalization.

```

## Family `onethink/onethinker`

- Representative repo: https://huggingface.co/OneThink/OneThinker-8B (84,236 downloads)
- Other repos: OneThink/OneThinker-SFT-Qwen3-8B
- HF license tags in family: (none), apache-2.0
- Current atlas tier (pre-audit): A, E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `nvidia/llama-embed-nemotron`

- Representative repo: https://huggingface.co/nvidia/llama-embed-nemotron-8b (99,806 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: LICENSE
- Gated: no

### `LICENSE` (verbatim)
Source: https://huggingface.co/nvidia/llama-embed-nemotron-8b/blob/main/LICENSE

```text
NVIDIA License

1. Definitions

“Licensor” means any person or entity that distributes its Work.
“Work” means (a) the original work of authorship made available under this license, which may include software, documentation, or other files, and (b) any additions to or derivative works  thereof  that are made available under this license.
The terms “reproduce,” “reproduction,” “derivative works,” and “distribution” have the meaning as provided under U.S. copyright law; provided, however, that for the purposes of this license, derivative works shall not include works that remain separable from, or merely link (or bind by name) to the interfaces of, the Work.
Works are “made available” under this license by including in or with the Work either (a) a copyright notice referencing the applicability of this license to the Work, or (b) a copy of this license.

2. License Grant

2.1 Copyright Grant. Subject to the terms and conditions of this license, each Licensor grants to you a perpetual, worldwide, non-exclusive, royalty-free, copyright license to use, reproduce, prepare derivative works of, publicly display, publicly perform, sublicense and distribute its Work and any resulting derivative works in any form.

3. Limitations

3.1 Redistribution. You may reproduce or distribute the Work only if (a) you do so under this license, (b) you include a complete copy of this license with your distribution, and (c) you retain without modification any copyright, patent, trademark, or attribution notices that are present in the Work.

3.2 Derivative Works. You may specify that additional or different terms apply to the use, reproduction, and distribution of your derivative works of the Work (“Your Terms”) only if (a) Your Terms provide that the use limitation in Section 3.3 applies to your derivative works, and (b) you identify the specific derivative works that are subject to Your Terms. Notwithstanding Your Terms, this license (including the redistribution requirements in Section 3.1) will continue to apply to the Work itself.

3.3 Use Limitation. The Work and any derivative works thereof only may be used or intended for use non-commercially. Notwithstanding the foregoing, NVIDIA Corporation and its affiliates may use the Work and any derivative works commercially. As used herein, “non-commercially” means for non-commercial research purposes only.

3.4 Patent Claims. If you bring or threaten to bring a patent claim against any Licensor (including any claim, cross-claim or counterclaim in a lawsuit) to enforce any patents that you allege are infringed by any Work, then your rights under this license from such Licensor (including the grant in Section 2.1) will terminate immediately.

3.5 Trademarks. This license does not grant any rights to use any Licensor’s or its affiliates’ names, logos, or trademarks, except as necessary to reproduce the notices described in this license.

3.6 Termination. If you violate any term of this license, then your rights under this license (including the grant in Section 2.1) will terminate immediately.

4. Disclaimer of Warranty.

THE WORK IS PROVIDED “AS IS” WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, EITHER EXPRESS OR IMPLIED, INCLUDING WARRANTIES OR CONDITIONS OF 
MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE, TITLE OR NON-INFRINGEMENT. YOU BEAR THE RISK OF UNDERTAKING ANY ACTIVITIES UNDER THIS LICENSE. 

5. Limitation of Liability.

EXCEPT AS PROHIBITED BY APPLICABLE LAW, IN NO EVENT AND UNDER NO LEGAL THEORY, WHETHER IN TORT (INCLUDING NEGLIGENCE), CONTRACT, OR OTHERWISE SHALL ANY LICENSOR BE LIABLE TO YOU FOR DAMAGES, INCLUDING ANY DIRECT, INDIRECT, SPECIAL, INCIDENTAL, OR CONSEQUENTIAL DAMAGES ARISING OUT OF OR RELATED TO THIS LICENSE, THE USE OR INABILITY TO USE THE WORK (INCLUDING BUT NOT LIMITED TO LOSS OF GOODWILL, BUSINESS INTERRUPTION, LOST PROFITS OR DATA, COMPUTER FAILURE OR MALFUNCTION, OR ANY OTHER DAMAGES OR LOSSES), EVEN IF THE LICENSOR HAS BEEN ADVISED OF THE POSSIBILITY OF SUCH DAMAGES.


```

### `Notice.txt` (verbatim)
Source: https://huggingface.co/nvidia/llama-embed-nemotron-8b/blob/main/Notice.txt

```text
Llama 3.1 is licensed under the Llama 3.1 Community License, Copyright © Meta Platforms, Inc. All Rights Reserved.
```

### Model card: License section (verbatim)

```text
Governing Terms for `llama-embed-nemotron-8b` model: [NVIDIA License](https://huggingface.co/nvidia/llama-embed-nemotron-8b/blob/main/LICENSE) <br>
Additional Information: [Llama-3.1 Community License Agreement](https://huggingface.co/meta-llama/Llama-3.1-70B-Instruct/blob/main/LICENSE) for meta-llama/Llama-3.1-8B. [Acceptable Use Policy](https://llama.meta.com/llama3_1/use-policy). Built with Llama.
```

## Family `was/minimax-h3-singularity-v2-pruned`

- Representative repo: https://huggingface.co/WAS/Minimax-h3_Singularity_v2_pruned (99,360 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: LICENSE
- Gated: no

### `LICENSE` (verbatim)
Source: https://huggingface.co/WAS/Minimax-h3_Singularity_v2_pruned/blob/main/LICENSE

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
Source: https://huggingface.co/WAS/Minimax-h3_Singularity_v2_pruned/blob/main/NOTICE

```text
MiniMax H3 is licensed under the MiniMax H3 Community License Agreement, Copyright © 2026 MiniMax. All Rights Reserved.

```

### Model card: License section (verbatim)

```text
MiniMax H3 Community License Agreement. See [LICENSE](LICENSE) and [NOTICE](NOTICE).
```

## Family `meta-llama/llama-4-scout`

- Representative repo: https://huggingface.co/meta-llama/Llama-4-Scout-17B-16E-Instruct (99,019 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: yes

### `LICENSE` (verbatim)
Source: https://huggingface.co/meta-llama/Llama-4-Scout-17B-16E-Instruct/blob/main/LICENSE

```text
**LLAMA 4 COMMUNITY LICENSE AGREEMENT**

Llama 4 Version Effective Date: April 5, 2025

"**Agreement**" means the terms and conditions for use, reproduction, distribution and modification of the Llama Materials set forth herein.

"**Documentation**" means the specifications, manuals and documentation accompanying Llama 4 distributed by Meta at [https://www.llama.com/docs/overview](https://llama.com/docs/overview).

"**Licensee**" or "**you**" means you, or your employer or any other person or entity (if you are entering into this Agreement on such person or entity’s behalf), of the age required under applicable laws, rules or regulations to provide legal consent and that has legal authority to bind your employer or such other person or entity if you are entering in this Agreement on their behalf.

"**Llama 4**" means the foundational large language models and software and algorithms, including machine-learning model code, trained model weights, inference-enabling code, training-enabling code, fine-tuning enabling code and other elements of the foregoing distributed by Meta at [https://www.llama.com/llama-downloads](https://www.llama.com/llama-downloads).

"**Llama Materials**" means, collectively, Meta’s proprietary Llama 4 and Documentation (and any portion thereof) made available under this Agreement.

"**Meta**" or "**we**" means Meta Platforms Ireland Limited (if you are located in or, if you are an entity, your principal place of business is in the EEA or Switzerland) and Meta Platforms, Inc. (if you are located outside of the EEA or Switzerland). 

By clicking "I Accept" below or by using or distributing any portion or element of the Llama Materials, you agree to be bound by this Agreement.

1\. **License Rights and Redistribution**.

a. Grant of Rights. You are granted a non-exclusive, worldwide, non-transferable and royalty-free limited license under Meta’s intellectual property or other rights owned by Meta embodied in the Llama Materials to use, reproduce, distribute, copy, create derivative works of, and make modifications to the Llama Materials.  

b. Redistribution and Use.  

i. If you distribute or make available the Llama Materials (or any derivative works thereof), or a product or service (including another AI model) that contains any of them, you shall (A) provide a copy of this Agreement with any such Llama Materials; and (B) prominently display "Built with Llama" on a related website, user interface, blogpost, about page, or product documentation. If you use the Llama Materials or any outputs or results of the Llama Materials to create, train, fine tune, or otherwise improve an AI model, which is distributed or made available, you shall also include "Llama" at the beginning of any such AI model name.

ii. If you receive Llama Materials, or any derivative works thereof, from a Licensee as part of an integrated end user product, then Section 2 of this Agreement will not apply to you. 

iii. You must retain in all copies of the Llama Materials that you distribute the following attribution notice within a "Notice" text file distributed as a part of such copies: "Llama 4 is licensed under the Llama 4 Community License, Copyright © Meta Platforms, Inc. All Rights Reserved."

iv. Your use of the Llama Materials must comply with applicable laws and regulations (including trade compliance laws and regulations) and adhere to the Acceptable Use Policy for the Llama Materials (available at [https://www.llama.com/llama4/use-policy](https://www.llama.com/llama4/use-policy)), which is hereby incorporated by reference into this Agreement.  
    
2\. **Additional Commercial Terms**. If, on the Llama 4 version release date, the monthly active users of the products or services made available by or for Licensee, or Licensee’s affiliates, is greater than 700 million monthly active users in the preceding calendar month, you must request a license from Meta, which Meta may grant to you in its sole discretion, and you are not authorized to exercise any of the rights under this Agreement unless or until Meta otherwise expressly grants you such rights.

3**. Disclaimer of Warranty**. UNLESS REQUIRED BY APPLICABLE LAW, THE LLAMA MATERIALS AND ANY OUTPUT AND RESULTS THEREFROM ARE PROVIDED ON AN "AS IS" BASIS, WITHOUT WARRANTIES OF ANY KIND, AND META DISCLAIMS ALL WARRANTIES OF ANY KIND, BOTH EXPRESS AND IMPLIED, INCLUDING, WITHOUT LIMITATION, ANY WARRANTIES OF TITLE, NON-INFRINGEMENT, MERCHANTABILITY, OR FITNESS FOR A PARTICULAR PURPOSE. YOU ARE SOLELY RESPONSIBLE FOR DETERMINING THE APPROPRIATENESS OF USING OR REDISTRIBUTING THE LLAMA MATERIALS AND ASSUME ANY RISKS ASSOCIATED WITH YOUR USE OF THE LLAMA MATERIALS AND ANY OUTPUT AND RESULTS.

4\. **Limitation of Liability**. IN NO EVENT WILL META OR ITS AFFILIATES BE LIABLE UNDER ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, TORT, NEGLIGENCE, PRODUCTS LIABILITY, OR OTHERWISE, ARISING OUT OF THIS AGREEMENT, FOR ANY LOST PROFITS OR ANY INDIRECT, SPECIAL, CONSEQUENTIAL, INCIDENTAL, EXEMPLARY OR PUNITIVE DAMAGES, EVEN IF META OR ITS AFFILIATES HAVE BEEN ADVISED OF THE POSSIBILITY OF ANY OF THE FOREGOING.

5\. **Intellectual Property**.

a. No trademark licenses are granted under this Agreement, and in connection with the Llama Materials, neither Meta nor Licensee may use any name or mark owned by or associated with the other or any of its affiliates, except as required for reasonable and customary use in describing and redistributing the Llama Materials or as set forth in this Section 5(a). Meta hereby grants you a license to use "Llama" (the "Mark") solely as required to comply with the last sentence of Section 1.b.i. You will comply with Meta’s brand guidelines (currently accessible at [https://about.meta.com/brand/resources/meta/company-brand/](https://about.meta.com/brand/resources/meta/company-brand/)[)](https://en.facebookbrand.com/). All goodwill arising out of your use of the Mark will inure to the benefit of Meta.

b. Subject to Meta’s ownership of Llama Materials and derivatives made by or for Meta, with respect to any derivative works and modifications of the Llama Materials that are made by you, as between you and Meta, you are and will be the owner of such derivative works and modifications.

c. If you institute litigation or other proceedings against Meta or any entity (including a cross-claim or counterclaim in a lawsuit) alleging that the Llama Materials or Llama 4 outputs or results, or any portion of any of the foregoing, constitutes infringement of intellectual property or other rights owned or licensable by you, then any licenses granted to you under this Agreement shall terminate as of the date such litigation or claim is filed or instituted. You will indemnify and hold harmless Meta from and against any claim by any third party arising out of or related to your use or distribution of the Llama Materials.

6\. **Term and Termination**. The term of this Agreement will commence upon your acceptance of this Agreement or access to the Llama Materials and will continue in full force and effect until terminated in accordance with the terms and conditions herein. Meta may terminate this Agreement if you are in breach of any term or condition of this Agreement. Upon termination of this Agreement, you shall delete and cease use of the Llama Materials. Sections 3, 4 and 7 shall survive the termination of this Agreement. 

7\. **Governing Law and Jurisdiction**. This Agreement will be governed and construed under the laws of the State of California without regard to choice of law principles, and the UN Convention on Contracts for the International Sale of Goods does not apply to this Agreement. The courts of California shall have exclusive jurisdiction of any dispute arising out of this Agreement.
```

### `USE_POLICY.md`: NOT FETCHED (gated or missing; set HF_TOKEN and accept the terms)
Link: https://huggingface.co/meta-llama/Llama-4-Scout-17B-16E-Instruct/blob/main/USE_POLICY.md

