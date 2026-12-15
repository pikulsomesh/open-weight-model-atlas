# License batch 40 (2026-12-15)

> For each model family below, classify into tiers A-E per 03_license_tiers.md (strict policy: debatable cases take the more conservative tier with a treatment_note). For each, output YAML: family, license_name, tier, conditions (list: mau_cap, attribution, naming_restriction, aup, maas_restriction, region_exclusion, output_use_restriction, copyleft_scope, non_commercial), the verbatim clause (<= 2 sentences) driving each condition, effective use-case verdicts (internal_tool, saas, on_device, finetune_redistribute, api_resale: allowed / conditional / prohibited / unclear), treatment_note, and confidence. Mark anything ambiguous E.

## Family `unsloth/llama-3`

- Representative repo: https://huggingface.co/unsloth/llama-3-8b-Instruct (29,149 downloads)
- Other repos: unsloth/llama-3-8b
- HF license tags in family: llama3
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

### `LICENSE` (verbatim)
Source: https://huggingface.co/unsloth/llama-3-8b-Instruct/blob/main/LICENSE

```text
META LLAMA 3 COMMUNITY LICENSE AGREEMENT

Meta Llama 3 Version Release Date: April 18, 2024
“Agreement” means the terms and conditions for use, reproduction, distribution and modification of the Llama Materials set forth herein.
“Documentation” means the specifications, manuals and documentation accompanying Meta Llama 3 distributed by Meta at https://llama.meta.com/get-started/.
“Licensee” or “you” means you, or your employer or any other person or entity (if you are entering into this Agreement on such person or entity’s behalf), of the age required under applicable laws, rules or regulations to provide legal consent and that has legal authority to bind your employer or such other person or entity if you are entering in this Agreement on their behalf.
“MetaLlama 3” means the foundational large language models and software and algorithms, including machine-learning model code, trained model weights, inference-enabling code, training-enabling code, fine-tuning enabling code and other elements of the foregoing distributed by Meta at https://llama.meta.com/llama-downloads.
“Llama Materials” means, collectively, Meta’s proprietary Meta Llama 3 and Documentation (and any portion thereof) made available under this Agreement.
“Meta” or “we” means Meta Platforms Ireland Limited (if you are located in or, if you are an entity, your principal place of business is in the EEA or Switzerland) and Meta Platforms, Inc. (if you are located outside of the EEA or Switzerland).

By clicking “I Accept” below or by using or distributing any portion or element of the Llama Materials, you agree to be bound by this Agreement.
1. License Rights and Redistribution.
a. Grant of Rights. You are granted a non-exclusive, worldwide, non-transferable and royalty-free limited license under Meta’s intellectual property or other rights owned by Meta embodied in the Llama Materials to use, reproduce, distribute, copy, create derivative works of, and make modifications to the Llama Materials.
b. Redistribution and Use.

i. If you distribute or make available the Llama Materials (or any derivative works thereof), or a product or service that uses any of them, including another AI model, you shall (A) provide a copy of this Agreement with any such Llama Materials; and (B) prominently display “Built with Meta Llama 3” on a related website, user interface, blogpost, about page, or product documentation. If you use the Llama Materials to create, train, fine tune, or otherwise improve an AI model, which is distributed or made available, you shall also include “Llama 3” at the beginning of any such AI model name.

ii. If you receive Llama Materials, or any derivative works thereof, from a Licensee as part of an integrated end user product, then Section 2 of this Agreement will not apply to you.

iii. You must retain in all copies of the Llama Materials that you distribute the following attribution notice within a “Notice” text file distributed as a part of such copies: “Meta Llama 3 is licensed under the Meta Llama 3 Community License, Copyright © Meta Platforms, Inc. All Rights Reserved.”
iv. Your use of the Llama Materials must comply with applicable laws and regulations (including trade compliance laws and regulations) and adhere to the Acceptable Use Policy for the Llama Materials (available at https://llama.meta.com/llama3/use-policy), which is hereby incorporated by reference into this Agreement.

v. You will not use the Llama Materials or any output or results of the Llama Materials to improve any other large language model (excluding Meta Llama 3 or derivative works thereof).
2. Additional Commercial Terms. If, on the Meta Llama 3 version release date, the monthly active users of the products or services made available by or for Licensee, or Licensee’s affiliates, is greater than 700 million monthly active users in the preceding calendar month, you must request a license from Meta, which Meta may grant to you in its sole discretion, and you are not authorized to exercise any of the rights under this Agreement unless or until Meta otherwise expressly grants you such rights.
3. Disclaimer of Warranty. UNLESS REQUIRED BY APPLICABLE LAW, THE LLAMA MATERIALS AND ANY OUTPUT AND RESULTS THEREFROM ARE PROVIDED ON AN “AS IS” BASIS, WITHOUT WARRANTIES OF ANY KIND, AND META DISCLAIMS ALL WARRANTIES OF ANY KIND, BOTH EXPRESS AND IMPLIED, INCLUDING, WITHOUT LIMITATION, ANY WARRANTIES OF TITLE, NON-INFRINGEMENT, MERCHANTABILITY, OR FITNESS FOR A PARTICULAR PURPOSE. YOU ARE SOLELY RESPONSIBLE FOR DETERMINING THE APPROPRIATENESS OF USING OR REDISTRIBUTING THE LLAMA MATERIALS AND ASSUME ANY RISKS ASSOCIATED WITH YOUR USE OF THE LLAMA MATERIALS AND ANY OUTPUT AND RESULTS.
4. Limitation of Liability. IN NO EVENT WILL META OR ITS AFFILIATES BE LIABLE UNDER ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, TORT, NEGLIGENCE, PRODUCTS LIABILITY, OR OTHERWISE, ARISING OUT OF THIS AGREEMENT, FOR ANY LOST PROFITS OR ANY INDIRECT, SPECIAL, CONSEQUENTIAL, INCIDENTAL, EXEMPLARY OR PUNITIVE DAMAGES, EVEN IF META OR ITS AFFILIATES HAVE BEEN ADVISED OF THE POSSIBILITY OF ANY OF THE FOREGOING.
5. Intellectual Property.
a. No trademark licenses are granted under this Agreement, and in connection with the Llama Materials, neither Meta nor Licensee may use any name or mark owned by or associated with the other or any of its affiliates, except as required for reasonable and customary use in describing and redistributing the Llama Materials or as set forth in this Section 5(a). Meta hereby grants you a license to use “Llama 3” (the “Mark”) solely as required to comply with the last sentence of Section 1.b.i. You will comply with Meta’s brand guidelines (currently accessible at https://about.meta.com/brand/resources/meta/company-brand/). All goodwill arising out of your use of the Mark will inure to the benefit of Meta.

b. Subject to Meta’s ownership of Llama Materials and derivatives made by or for Meta, with respect to any derivative works and modifications of the Llama Materials that are made by you, as between you and Meta, you are and will be the owner of such derivative works and modifications.

c. If you institute litigation or other proceedings against Meta or any entity (including a cross-claim or counterclaim in a lawsuit) alleging that the Llama Materials or Meta Llama 3 outputs or results, or any portion of any of the foregoing, constitutes infringement of intellectual property or other rights owned or licensable by you, then any licenses granted to you under this Agreement shall terminate as of the date such litigation or claim is filed or instituted. You will indemnify and hold harmless Meta from and against any claim by any third party arising out of or related to your use or distribution of the Llama Materials.
6. Term and Termination. The term of this Agreement will commence upon your acceptance of this Agreement or access to the Llama Materials and will continue in full force and effect until terminated in accordance with the terms and conditions herein. Meta may terminate this Agreement if you are in breach of any term or condition of this Agreement. Upon termination of this Agreement, you shall delete and cease use of the Llama Materials. Sections 3, 4 and 7 shall survive the termination of this Agreement.
7. Governing Law and Jurisdiction. This Agreement will be governed and construed under the laws of the State of California without regard to choice of law principles, and the UN Convention on Contracts for the International Sale of Goods does not apply to this Agreement. The courts of California shall have exclusive jurisdiction of any dispute arising out of this Agreement.
```

## Family `zai-org/chatglm3`

- Representative repo: https://huggingface.co/zai-org/chatglm3-6b (38,059 downloads)
- Other repos: zai-org/chatglm3-6b-128k
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `alibaba-pai/minimax-h3-fun-controlnet-union`

- Representative repo: https://huggingface.co/alibaba-pai/MiniMax-H3-Fun-Controlnet-Union (38,154 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: LICENSE
- Gated: no

### `LICENSE` (verbatim)
Source: https://huggingface.co/alibaba-pai/MiniMax-H3-Fun-Controlnet-Union/blob/main/LICENSE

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
Source: https://huggingface.co/alibaba-pai/MiniMax-H3-Fun-Controlnet-Union/blob/main/NOTICE

```text
MiniMax H3 is licensed under the MiniMax H3 Community License Agreement, Copyright © 2026 MiniMax. All Rights Reserved.

```

### Model card: License section (verbatim)

```text
This model is a derivative of MiniMax-H3 and is released under the [MiniMax H3 Community License Agreement](https://huggingface.co/alibaba-pai/MiniMax-H3-Fun-Controlnet-Union/blob/main/LICENSE). Please read the license carefully, especially the territorial restrictions and the Acceptable Use Policy, before use.
```

## Family `google/paligemma2`

- Representative repo: https://huggingface.co/google/paligemma2-3b-ft-docci-448 (17,388 downloads)
- Other repos: google/paligemma2-3b-mix-224, google/paligemma2-3b-pt-448, google/paligemma2-3b-pt-224, google/paligemma2-3b-mix-448
- HF license tags in family: gemma
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: yes

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `baichuan-inc/baichuan`

- Representative repo: https://huggingface.co/baichuan-inc/Baichuan-7B (38,127 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

### `License Agreement for Baichuan-7B Model.pdf` (verbatim, truncated)
Source: https://huggingface.co/baichuan-inc/Baichuan-7B/blob/main/License Agreement for Baichuan-7B Model.pdf

```text
%PDF-1.3
%���������
3 0 obj
<< /Filter /FlateDecode /Length 3273 >>
stream
x�[M�ܸ��W0�d��vv7��M���[zOr����H���H���^̡�E���X��f~1���>[�������kݠ������vu��'���4]�u}o�?�i��cm;-n4�:Vϟ���gg�y���������4������N?���7��d��Է���W���ؙk����!�E:o�̯��������*�!����e�=p�^�����db��L��nǩ�,"i����n5~�_�/bI��ٮ�Cج���Ne�U�ՇN?�f&��#�L��ҵb%%�u�Xyc{�^����Ʋ�؉���IW���m�����d����Y{�>bK7�v�Ֆ��$Fu(�p��.�h�&NE׸x���Zd>_���&�y�?�7�/��jq��EU%4�l�e�&'ZJ����_�w��ɉG~=��έ[Fg�)�V� �مO�M0�I����3�K�O����p��%y���]�W���:l,��A/�#�s�f�����z�aȂ��O��H��V��P|1 �q�$RŃ`Z��W��dP�4h�l�W7�`����E�p�1nW%?�@;G�L��飄�AҾ[�v��X��D�~q�T<6�)��]��V_��Ì�ZT�ih��}���9�ɶ}?I*v�����Q�6_'���T����5O���0���R�h�/\[k�i�q�۪�#ߎ��0	X�h_BD��Ō�xj|�l��
�S"�$���������7�G�f�~lgq����w'�{�;���璜�D��^�6˃�z����d�֮�����3l��(Jr��%���P��SȌ�1���r��1���5�5��
��3���0d���x'V(2�0#U
����隨1F�U��-p4�a-&	���C��3� LЎX�D~BB��ʗ|�+׆�G���|��s-�=���I��B��+C�N8ya��{����?Ġ�Ab+p����ą��ZJ� &���e�"�LCߺu�� �	��jڂ jڦw{zg]A�EmF0�:����'�W���ɇ~5�;��uK+G%��ź5N���0j2�8	|B7��_��!L������}v���?+QL��R���0+� ��V5����b�����"$`�e�0�7�Oߦq�`���浕,��4�䧀�!�]I�栠m���T�4`����$���<��(��"�ݛ���b����WV�jAU�q'��8Q��6uζ�lG`/�f��q�3�'0��
������&�����AJM>X�����#��s�T���,�{�NpS$�N��c��f�p� ޯo�6�]��s��ٝ�2(�N�p'uސNd`)�d�~��/I��L��9�]��ڸ�_q���;%�-5�)]�څ:-]�q�"����@wAN���(/�C����xHE���«��L�,���e�l�Ђ��	�R1'��J`;���Xf-�OwSl_�E�� ��{%=�S�p�e�'G9�)�J����8�S��&=���.����|X�۱��] [x$|h����nG��G��vm�i��`*�`
�h�$ؾ�=���vG8��96�,���}�><C�/��A����ᇏ��4��i�mI-����HZ��Gה�R���M�c�M m�D�j#�Y����؝B/�e��Y��C�W�<��;�b��,h¶��ǜ|���b�:q3��>E,�~؜uD1Hͬ�^���` PϽuk;y�c�3�p9_���D>_0���fJ-��y��=��'�+���e��S׎��1n�=T<�&� <�����+��ΛJ��N��^ʦ>�/}����uz���DﮐqԓJ%�<~Dd���aW��Cȁ� ��
�@�!�-�vj��y�dx�T=��:r��>y#������T�0/vl'7ϟ�\Z�i!S�S���#�\�j>h&|K�N�����ٵk�I&�����T7��7�I��i}/f?�����?h�n�WG�񓑄��`M{�J�|3A��'qMኖ��㱵�0+�{/��3j�J�`��,|a�����u�*!H�6>r��HKH���.R8�V���T�( %���`�G�3jL,��]�R���3�*��_vȱԳ�M��������,OF�(��*8�N�=��	奔e��w+���I�x�������V�NE+�K�S�#������*�J�z�����J�r��K%��j���)�^�EX:�h�Xp!J�JQ� Ϸ�nO����ُ��4��ߚE�mC0%*�LB��}� ��ظ
d>��2<�E/RU���%Tp�;�Hf ��w� yg�����*/M�������������D1E�(��F
*�s����h:!]!!��K�w "'�G,v�����dv��(ӄIp/Va*�V CҲa�p�E{�;`YJ�<��H	��J� �埰	�2��X������V���=��$��J�$��,W��O@ H9� s4�h3��i#&9�`-��kU3�;URl��~���E�8�ě-A��=<�J���{�l�s�I�)�GZ�٬(��5Y�- �#hgy+1�� �?)YE��(��QF̕4M�� <ߏ�4܌�b�ZR����%�����弔�t��7�}n����[J�&�A����X~��X�M��J�Ю�7Kt��2 �}@1"F��BS'�������a��W/�8Q�,��:�ٱ+��\Q�Kܖ[u�)�y&���
�/�X(J���D���٪>b6u48F\��#F�X�HW�@�!~���zuԙ��u��y��\���c�[�핷��j���J�ci�{��7�I��.U�@�'����&�����qy�kT��Av�V�Y!�:�
�~#�S�D��ȋ����бs�����y4U��؃`
"<�rڮ����v5�ɾ!�()��P��*D`5����ص�d��p��oJ:Մ)�p�J0���E�߀�`>\�b^�P7�pnsu�$�o��,�'~A	����q�yf�Г�V���C�&(,���/��m��:[��Y
�$�23��
�J�F�eJ5�~?�F�N	+R'�	"��i)2���.#�K�)"��H�#-iKs�����c:u�����A�;E^j���ڧpG�]�ae/��r��������w��Ȑ�ץ��0�E<��Lj_dg�/��X�k�Z(o~�?��"[
endstream
endobj
1 0 obj
<< /Type /Page /Parent 2 0 R /Resources 4 0 R /Contents 3 0 R /MediaBox [0 0 595 842]
>>
endobj
4 0 obj
<< /ProcSet [ /PDF /Text ] /ColorSpace << /Cs1 5 0 R >> /Font << /TT2 7 0 R
/TT4 9 0 R /TT6 11 0 R >> >>
endobj
12 0 obj
<< /N 3 /Alternate /DeviceRGB /Length 2612 /Filter /FlateDecode >>
stream
x��wTS��Ͻ7��" %�z	 �;HQ�I�P��&vDF)VdT�G�"cE��b�	�P��QDE�݌k	�5�ޚ��Y�����g�}׺ P���tX�4�X���\���X��ffG�D���=���HƳ��.�d��,�P&s���"7C$ 
E�6<~&��S��2����)2�12�	��"�įl���+�ɘ�&�Y��4���Pޚ%ᣌ�\�%�g�|e�TI� ��(����L 0�_��&�l�2E�� ��9�r��9h� x�g��Ib�טi���f��S�b1+��M�xL����0��o�E%Ym�h�����Y��h����~S�=�z�U�&�ϞA��Y�l�/� �$Z����U �m@��O�  � �ޜ��l^���'���ls�k.+�7���oʿ�9�����V;�?�#I3eE妧�KD����d�����9i���,�����UQ�	��h��<�X�.d
���6'~�khu_ }�9P�I�o= C#$n?z}�[1
Ⱦ�h���s�2z���\�n�LA"S���dr%�,�߄l��t�
4�.0,`�3p�  ��H�.Hi@�A>� 
A1�v�jp ԁz�N�6p\W�p�G@
��K0ށi���A����B�ZyCAP8�C���@��&�*���CP=�#t�]���� 4�}���a� ��ٰ;G���Dx����J�>���� ,�_@��FX�DB�X$!k�"��E�����H�q���a���Y��bVa�bJ0՘c�VL�6f3����bձ�X'�?v	6��-�V`�`[����a�;���p~�\2n5��׌�����&�x�*���s�b|!�
ߏƿ'�	Zk�!� $l$T����4Q��Ot"�y�\b)���A�I&N�I�$R$)���TIj"]&=&�!��:dGrY@^O�$� _%�?P�(&OJEB�N9J�@y@yC�R�n�X����ZO�D}J}/G�3���ɭ���k��{%O�חw�_.�'_!J����Q�@�S���V�F��=�IE���b�b�b�b��5�Q%�����O�@��%�!BӥyҸ�M�:�e�0G7��ӓ�����	e%e[�(����R�0`�3R��������4�����6�i^��)��*n*|�"�f����LUo�՝�m�O�0j&jaj�j��.��ϧ�w�ϝ_4����갺�z��j���=���U�4�5�n�ɚ��4ǴhZ�Z�Z�^0����Tf%��9�����-�>�ݫ=�c��Xg�N��]�.[7A�\�SwBOK/X/_�Q�>Q�����G�[��� �`�A�������a�a��c#����*�Z�;�8c�q��>�[&���I�I��MS���T`�ϴ�k�h&4�5�Ǣ��YY�F֠9�<�|�y��+=�X���_,�,S-�,Y)YXm�����Ěk]c}ǆj�c�Φ�浭�-�v��};�]���N����"�&�1=�x����tv(��}�������'{'��I�ߝY�)�Σ��-r�q�r�.d.�_xp��Uە�Z���M׍�v�m���=����+K�G�ǔ����^���W�W����b�j�>:>�>�>�v��}/�a��v���������O8�	�
�FV>2	u�����/�_$\�B�Cv�<	5]�s.,4�&�y�Ux~xw-bEDCĻH����G��KwF�G�E�GME{E�EK�X,Y��F�Z� �={$vr����K����
��.3\����r���Ϯ�_�Yq*���©�L��_�w�ד������+��]�e�������D��]�cI�II�OA��u�_�䩔���)3�ѩ�i�����B%a��+]3='�/�4�0C��i��U�@ёL(sYf����L�H�$�%�Y�j��gGe��Q�����n�����~5f5wug�v����5�k��֮\۹Nw]������m mH���Fˍe�n���Q�Q��`h����B�BQ�-�[l�ll��f��jۗ"^��b���O%ܒ��Y}W�����������w�vw����X�bY^�Ю�]�����W�Va[q`i�d��2���J�jGէ������{�����׿�m���>���Pk�Am�a�����꺿g_D�H��G�G��u�;��7�7�6�Ʊ�q�o���C{��P3���8!9�����<�y�}��'�����Z�Z���։��6i{L{��ӝ�-?��|������gKϑ���9�w~�Bƅ��:Wt>���ҝ����ˁ��^�r�۽��U��g�9];}�}��������_�~i��m��p���㭎�}��]�/���}������.�{�^�=�}����^?�z8�h�c��'
O*��?�����f�����`ϳ�g���C/����O�ϩ�+F�F�G�Gό���z����ˌ��ㅿ)����ѫ�~w��gb���k��?Jި�9���m�d���wi獵�ޫ�?�����c�Ǒ��O�O���?w|	��x&mf������
endstream
endobj
5 0 obj
[ /ICCBased 12 0 R ]
endobj
14 0 obj
<< /Filter /FlateDecode /Length 4371 >>
stream
x�\I����W������FԮxI챓x��sr�4@|0���|��W�DʹZ����k�,־���Z�X�Z�z��+��V6�����QS���-_�\�����|�K��C9�J|��X��PCS<�R�zx����?e��}�����Qp���v�ި�~*���+ �Ջ{�������*<ᛏ�f�/Eu�������|�湸�\�=���
�@��v�/]��C���M~��j� �i����U|8'O�����1�p_�5�D��7��jH�:Ť�Fwi�.l��޲k�'��Z���=ɹ��a��d����x���e��a��~��TU�T�LT��?V� 4x�/w�{���}�}Au��ěl� �R�m(�|��0�צ����6���0
.��'����\_~M�������z)U��Lb�Xu����.a8��5_��y�W�!��}��tð�eP�L>�J>�,O�X-�
{%���׋-3�Q�����黢r�wE�4z"dJ��Ms�e
�{͞�c&@��v�M$�F?sH@�6ָn�ѹZYp	}�)3+�/��i�w7����Js�q9�	�Ƹ�oȯ������9/]�N;tV<TsxK� v���O�xmW���+����B��q���i��|x��.��n�y-�ꛯ�<�{7-���S�C<������ÃNNԉ��U{��j�
y6�W����;.���:�/9<ofK/4��&�D;�'i0R�ߴ7ߒ`�緌",��좺ܙAF\n֌�����u�TO�֍�2�ʮ���T9�BK�#��* ��jS��ԁ�&:W���Q��dj24]݉��LMV�����4,~۫_�T> ��͛���g˓��mIV^Lw|q���B8F�����2P�=���Ű������%�ST�b���6jt��<?�����)=#ߘmJ;x��s�u�TF֘��/g��"�L1<M�n	�`Eh��s�����7
��an��+	�7쫠����QW����@��|����H�9��}O�׬%`�]{��q$�ks�)n�J�69z�=�6+A�E��B���ǵ�y�v��u�2?�^��~�C\�$�W�ǎ+V}�~깙����9�Y�����c�x���s�z,B��A��.�za[B��ߒ����[�RT��s\���Ґ�b�J�aO��/� {�sz~��^7�$�pO�Z�QXy�WZ��O�o�plrsQ��q�7H�!N�m�ʨL8#Ɖ�D&��+����8��ܲ� x�o<	 �xc�no�M`�!KcRԎ��u�۫��6�q�������E_99���څ�4v.�+��|�]���Ks3�Zm�z�$����/*��1�L�[� ����BH�E��n������V9���p_���][O(���� ��*�OVAY���n��E��)R�%��2*��JQH��ʷ�	
}GɁ
��v���f��%
�vD�v��	�XY��:-P�6DČY�
F^Y�+�#�^v.�$�{t�!�Ɯ���(�Gq{��+��i�OI��/F�c%��f�?�eb'�lY�g�j!i�)8k����Z��H���P��:}�A���v����ó'+�O�6��\�B�����Q;�h�o1��gD�̸����X�Z����f�2�h@�l�cy+U� TSN*�y�2vkM���YJ����4�g�g&G��g\3;����ݜ]�hY�oK��g���oQ�߲��#�yf���Z����cP�.�"�h,d�6��m���/�-�n�D�RHPO�
ElzD_�/�Ji����$!�;�_���C���[%&��C~���07��� ���Y��vk=l�b���
�V �aEֈ,������HN�� 3G�����p[J����8 >��HH=��6Jn��p�ݞ�%�0�=��M�8�+��{�VR���{�k[�I��ϩ7s.�XwӞXp�]�X�
�]X�oqު�D�ލ�Ng_�D"��Ys^���%�oo(x�J�dw|ND���z���U���1t�ڍ��	��'���Ԏ	�uZM�^�*T;�KZ�\�"V3;n� �;"�K<.��rO�?��I@9���:ۏm�wÊ�a��r���^Z�7������(�9_���Sx���������BR�.>/�5|�EW��������4�cy�H�)�K��}��{.��'���?v�;0�ή�����jX8���<z'^���kLҜA�5��SE� ���rƧ�:`���S�>u��h��P��`��Ӄ�0���_�QQh�U�/��W�rIb�
N>���t�����Q�{"�|e�H+3�����Z 6]��L<�Y2O1-ok�Z6d	ko��f�7y����/q���D�pRV?��;MH�q�X��h6;$�������u�7̫�:�;���(	I].����⡣���h�J<Y����/���[L����Y!ؔ��Q�q���D���K8YԵEI����J����3Y���Tv-�D}(������$FK��2����V7=�b'���zvQh}Hw�$�; �)�Nw�z�eڸ='T7����劐�ZI�3�pC��\%�9M�h��>:�D1Lf~8�R��3yc�ԫ ��3����5�4Lֲ�$u5:Jz2�ӡ'�k�g�;�i2Fd (�x�hǦ�i�Q��@1����Q�!���\��˧Bq��'e;A4��+���E��kͷ�q���ɀ� &�*c
U��@T'S�Du\�i�Ȥ��3���ؠ��%�"R+`j���7D�(�����ӈ ���:Ac��.ZP���ځ�hb�n��ٯ��?C�k0��0RHV'v(UȸfU�k�-��	,�T�b��ȳ�q���S {$�@�@�Q�FL��[�&�Ye,M���9$��!L{��b��t����OF=yk_��"�B��,�L&�/4�����Pﻤ�[qU���52�����O�{�ۗ��/�t)2d�f0�K���ܘhPkt"n<z���+�S��;]�e�)��QzVל��3���䇛�
UR���[w��	��&�?�l��/y�:_z� L*�Q��C18��,Hn�p�Ѕ��nDy�"�+q�8(M�sC>���m�5��m�΋�֞�"m~�0J-�:Ξ̙�f��~�̤r�=9D��v!�C�ab���;��^&�K#�~���_�x����l1ֽ�Fm��?9V���u�2�����i�S��u�g
(	:L��bg7��R���슦#����8����һa�t~�,�e摤�T��\�jzr?��P��G[#?�P2�ң��v��߁��)񐨂'��P�6 7Cnj������$�{2$����mA�	�]�+�|s���6ֱ�܎�e�1��QF1�D�7|L�]DQb�ͼ_��#ƚ�@��S򙩅�	�B`:����}|6�_���C��X��Tz�:M4��b��̮ᷖG ��p8�/���ڙ�����^��ƧK��Ie�@&˸3���L���l1\��2(c=#yN�Q*�r"N!��V���x(��'����g-���89�PC�镈���J������ڲ�ؖU�[���#�Eoo{5��[�/DNW�1P�n*�s-�	�Oq�e�/[�Q��G�`�a�ꭤ�?�>�$\�Ԗ������>i1�CO,f�\�=Y�1�^_�^~�LB�x�����M���z D{�k�Ĕ���[��C�� 5
3����J�;*5$�iϝÏy0y�[[v��W2��d�$�h��"�ޣ��2 �z"�jƹ\���A���FXv�H�I/�ԠF�Ƨ��P��5��teI��L�J�f��2�h;��ZzO�EՓ;��;��n�o���y �������p1cTR���}��-�Χ_��	��E�ڎ3r���N1Ǳ�p1�HR�� v��o�۶������Lf<K�7�~;���]]���S3�!Ʈfr��s 3�i]tD�s}sV���~1�j��֬g���ul�bw.w������W����G����7�.�)v��f�İ�-1f� ���17��i���K� 5�6��Y���L�QElD0���[�;fy8�i�g-�I��5�XC�K��z'�5!r+nXwƧcwF��;����d�n0������ST==%�}4P��p�%�kOax?-2�ҿ���,J�mHSL�9���Se��*Y�r]k��G�Q�ĠZ���DMD+�J�oSb�\J:̦�n���w�O]񝴍e���P�a��� ��������Q
endstream
endobj
13 0 obj
<< /Type /Page /Parent 2 0 R /Resources 15 0 R /Contents 14 0 R /MediaBox
[0 0 595 842] >>
endobj
15 0 obj
<< /ProcSet [ /PDF /Text ] /ColorSpace << /Cs1 5 0 R >> /Font << /TT4 9 0 R
/TT6 11 0 R /TT8 17 0 R >> >>
endobj
19 0 obj
<< /Filter /FlateDecode /Length 3862 >>
stream
x�\I����W��I[��4�v�=	�q��p&i8[�4@|0��y����U�*u�P-�||�Fj~�?�?�o�2��Oy��}�(Cu�t�l�0S>4�������Oy�3姭M��u��}�=���}z�������o����{r����Uߛ��~q\׍�XO1<��������Ԙ���b*��ix�`����=����C�ޖ�`��F��D/e��;E/ȟ�$�ɬ��g����2(_r||�n��<v��2a���#߂�o��C�ɸ&�l�8�4"g�m��rހ��6�	�6��אR٨(���f�&z�N�h(@�Ѭ�a;�݀��	��7@��w���yj��T��X��]��軲���/�ԁ�V�e�0��Vm^<�Zb(�%����8�Ty�A����������='B�	f��A�Q �p��5�#0��YyA4bK�q<�
@X�v.H�j�
�s�D[�#H`G狔���DI�*1��`�rz6V- ؎�N%A���H��RƠ�(j�2��%��;ey�<⋅�+ҙz��ͅ-K�+��K���� ���l�x�̿�~H#��w|@�}�[�]X������`��x�d��3��`���4��p�K/F�.Q
����b��+�E�D۹����*��\��Y1�����#F�xs0�5M]u���Xo�lO��0Ӭ]<~�'K!�<, �%K�1�B��!��j΋�S�=ԕ��M�,�H�/���:
I�T���
d�i�s����($Q0��s�~>d�ٝ�3�U?�|�������'!ݘ�^��\��y��V���]R��c�[;4� ��V^�n^Iʵ����GH��h�Q/��KD�2���Z碯(�����]e�B��_�09�?�C3[�p!P�	��npKEa86C�L�$���e������^*�-p;4+v��]�� �n�GD�Y{4״UW7���B��	!�O[�%�;���1�!�n��Z/��"U�׫<�ܒЩ9��N�=�N*R��ܣ�	�i5�a\&���2�יV+�����`��s՘9�]W��G+�ꧾ���K���:W�~󝸐#�ljr];b�"�ͩ!Rҩ�����"4ܹ8<��b�	��t�ܑ~5GH�87B�9o	���JB/�)\c�c{��c /�!�!�e����N�.Қ����Dr����n�yy��EW�7�vk����< [�W.
������
~��y���$�<��./�Q��B�F�p_�����RZ��-1�L!���x�Ǭ��,0S��"�2%i�&1��N�3(�S�Vr�B#��3L������DX�ܼn��=99=pc��;��LW��Xh(�i��$���HHl�Q��	>!�T�'NZ�qE���n�����QC	)�mٿC�I4	ޠV��x�,L�)��O�Gc��c���'�N���u�t�� ��'� &;^y�x����f��T�r��_�TL!�7�����7�9L+s0�U��YI1;����N���Uq����qa�6e��BT'�2��E�S��GM�eJ����H�r٬pn�ԳU��3��50�4��k���v�.�Q��J�*���'PC+RQեT�'�K/�DE�ڔڡV:@gE+�p9L[�rt�ā�A�ez�o�[�0��X� >462�H3p�Tx�����$������I�t!1�u���,$Ho��dÁ�R�H�v�,#�a�M��0�>�sO�0黆�[چ	<�#��}C��M3Yg����a��9+������p�y�����H>6�^N��Aa	C1����� �	p��_K�"��`ҏ��X��*�i&4�s��M7H�`�'�����h�Șn. ���g�?�gF���DW����V�J`e�{����Tͭrf	P��*���Q$^�ǝ*�#H
��q� tC9Ni���sk/[l��T(��D|U����8r��H2:50D�~ۏbFi�')<�R`Or$@ˡ��T�JNG���à��N`pn���P�����P��M�cao�	�
OV�:����r&�F`�b�����E��pjy��U%��ݘx��nL ~V��~�l������ T�t��wf=	簾��G�)aݮ�'��S��t��'�Ia"�@ޒ�$ C�Ay����[��kk�G���s�{�in;$AO�u�����\��Sg.B��&2ϣ\��.G�k����\W�2g	Q�Ħ�N W�ź��Ԥ�!��[�.�h��`��wev��������\{l�q�u��
+d��B!��4�Hλ���_�0d>��UV���d0*X$�n��I���ph��9��I1�J'Py��l�6/���CY�#&:��B���:e�܄V"1;�~�σ�r�Xt4�n������8J�'Wi)KK= �(�X?oB�/�b�GedM͒R3Y����P���e�����Eh�B����WL����}d7T`����0|I˲�]���]�i�Q'!�X.0�SUi<n@��@�R�,w0)�S��Le�z�`R]"&7�ɜ���L����E��dcsҐ�p��nEѣ�1r3�� ѿ	���N��ҴuZ^bGـ�@cA��Ȝ[4R�K�(�^X"� a��F�RFj�
�mT��]���^D4i�Z1U��r�HO%Ol�Rz�p�.ny��侨�'نua�p�����~�V���'�`�py��X}����tu�|z8��)^�k���u+��I���9�� ᦗ�hD�ָ7�-�;���Q��զ����r1�ѓ;\F%�u�v�N8�c)��!�j�D�;C��śc�`�WC+��y��>�:J|\#��d[��oW�[|/X�ў9�+��T�	�m7U�0HO2�QT��UAg�%�q�ЫTV�gc���,�����諦v�)��yYAK$��°></�xaS!��Et	�QS!@Mm@>6�5r/[�Ío(\.��Q��=f�.����ҠZ:��PE��E(�d���r��'g��J�(	�M����ע�@(�/��ʕ�G3\�"�;%��&�Xy��8 {��}�ٵ�t�v���6����2p���pb[�?鱅�;�K�}�;�M�<U�ޱBu�/�.A}�6���O�&I�ƺoEu���(T'�XʗL��B��-]�P�	D�Ϧ+~�Wv�Ӵj���8Q���� ��n��.����Ь^>K��.�ڧ��3@��כ4�ЗYft�%U��w�)�A�B[0#P0��0���3�@7*,4_iU��[&�JX�.�a���O���<���$Q&j���dy* j��a��K6��P�[!:�t�>`,����e�r�Sn�Drr��C�� J����P����/Z"��W�>���=�kT,�O�W'�~���R�Ґd����d񪗳(�C��4yW�zɭ�{�?�
v�Ⱥ��I.���L?����L���g��_S����$��&�8�"��:�/ݥN?�K$^��`�6Т���V�<�G�w���{j0s��A`+~% ���.�P�$��Xa3_2�� �(�8�>�%#i4CKp<�/�~N��u,`���Wd����\r_���k���V�m������,���p�S݌�D��ێQ���!Cu���2���0�/����_2xM�M�X7
Q)�oaߺ���P#�q��FPN���h�I�N�� ?�$��?G��A>�ǀT�� �ީ[)�ŭA�B��o�����p��	��WV) _��'-)H�@s���q�%]a��^��Z�1��1+����8�}�::
endstream
endobj
18 0 obj
<< /Type /Page /Parent 2 0 R /Resources 20 0 R /Contents 19 0 R /MediaBox
[0 0 595 842] >>
endobj
20 0 obj
<< /ProcSet [ /PDF /Text ] /ColorSpace << /Cs1 5 0 R >> /Font << /TT4 9 0 R
/TT8 17 0 R >> >>
endobj
22 0 obj
<< /Filter /FlateDecode /Length 3903 >>
stream
x�\K����W��d�i�������� 8@L#���!���?�"��W���U�8�è�b�^��������|��W~��l¿_>�PS����n.���K[~����R�t�\OCӖ���?��|�O�cY��>zDe�|�|,/a��1��:>pDa���R'�w][euv�B_�F���:���8�"yH~����E�����B9Hi`3G�RG���������,�]>����sP�Q=���j'
��D�.���s��J���:	�Q��ć���ǫ���R��(K4�~�ʭi�{(.�P/�i�B�"�zNv>��d6Q#��hty:ۼ3��]�8b�V���\�\�i�8Y.��qH�������$�d�Ώ��{�[Wi`k�>y�F����j!UL*#�[�6g�Cn�Q���!cɲ7��#�vt�I^6�ʦ��� ��R��QL{��L�����
�)���o�)F1u�/�ċ��s:����%�9�ݭ����,L�#�
�]Y	�z�KfV	P.�_��ͺdvb*�;�v����( ׆�/�1�&��n�G�DA;����Pn���& (+���	E��9`�HI�ĺ<�D�*���?)l�VE�+�%m6Z��)
��v�-�g5w��h4��0W�}��<�u@P�k�M�����nW�d]&j��_a�[gqc�fhsc�qd��,��O4[Jl�8�P��g�	P��`)�����+������8MeƗ�Y���DV���'ڒ�ۈ�z���w!�z�߬�j��=��~��fN�Y���ǲ�_V�1�.�Fբ�e^<���.���w�
��y4�"i �4�׽��rX$�W���� 9�O㧨�H�L3BмB�=��~�'7�B�*q�ۛ�~�3����^��d�Ц�j(7uM��!a�%T��L���z�"�bU����fV��U�[h�h�t�ʨ�������B��D�[�1I`���*�!V	�o��aJ���t�l�
I����c�,>�ՂAa�@�Z_� T���a1L����g���;�
�nM0-�/�A �F˴�#�O���̉��9N����`���	R�I�9f4�~W���<�!|#�$�/�� �k�s�^T�P��^������F����ed�";�=uf1w����&�l��t8c�K�^*�qȲc��ã�}jWz�1�
����Oϝ�hn�����8��c[w��:ow��"Ns�K�l,���.
���[#|S���R���C�D'Z3l�{��$��* �-A��)�O�t��:f�08	����ݹF�é�6���0���S���\'�A�'�7f�������go�G�o2f�	B�I�"E��nl;�ӗPXʳ��P��s�a.�/� E�:`�Ǎ��#t�P?�T�+�4�(��M�H��D��^s	z\��_O�6E�}��N������ic̕@j�^Zl��J~5��x�u������	��KH�R?Ԗ�IصSyQ
�g ���.�Bh�I��I'����ɢ�4�����{��:�o���۪fk8���>�@sB_(�%�x��X�2���%�I�@�����E��'��-VĎ��e3]�́�er�%��K�(����I�0�1�o��o�͖�wŊ%5�2�,dV�{@�6"N����'��������n��ւz�)�A��Hdr�알�Ck&�e�^Cx�f�Y���[�f�#���Hպ���=ݲ�PѺU��%��2՛BiG]���V��]���ejh��ao)�VLDm��H�M�w|�ۙ�X���7���p�nT?�iDH�;|ߩ�erIAO|����㫈|�������{��悺�7N�	���QE�{cAv��e�ͳ�����1����=+�zP��l��۟u� ��ۑ�[s�ߘC�����Ć�Wʉ���<͠�$~��8
����z0�E�0%;��3�R×�Ѣ�~t��z��)Egi�\�(�:��6���,��A�u��[F�C���gJv^/��%2�:��+AǴ0�Co�� ��ł��y|��z@ВB��*%7>��v��h��ֶ]��E���P� �Ь���@�C�0L"(!_˘f���G(�%4.'�;����I��^���U^H3/.����i]��s��<y�+)>9%�
�r��x��,�Q�����1�}�ۈ�����kg���5�/S�E"���%�H��I�_���:�`?z@�_�>��d`57,�(b첛n0����ԜRB������o:�L�BL)d�GĠyc-Iͣ^6�s?�	��H��PFh��#q��Rڑ�#�_�� ����{��K����0��'�)e�6ơ&
|�(��P���Q�:��� ���"�^�
�*}^�Fi����pR�(��t��vl��iݯQL f�	x���ݔ5 @��kp��>ѯQ:S�.�]j���C�F1}�̈́�f(G�;`�*�����(��܀0 �ք`]�_E���M��G��X!U�F��+o
AS� A7�#v^���ZZ/6��y���|-���j��so��eO����x�&���l�c����i�&+VMZ�����7K_�ĘY=e|��d��q�8Nr�5�I�=Td�|\�W1~�P�8�w�D6�)X�K)�5��ء G�o�.>+�1j����n���28�'�!�p��{��g��� ������ײ.�� ���顋7�R����B;
ˉ�����TM�q�ٟ�p���z��G���=2��$�M%s��(�\)~�=��|�QN�ՏE3Iă|╏���4@x��L�(;!=�#r27n�XF�:{%���6��@/~�)V$b"���F���*]����Uu���uD����>�1iK�����9��cf�'�S:�t,�Ӱ�	����\�Z]�a�j�y1�Q��䐡1��
ɍ�Ml�����j�7A8�;�P2g���c�2��I�������Raۓ�/�^�O���� "��I��b"�J�&U��w��q�ӎ9{5c���%���I@�9s���+�t��fTv5����D�a��b�H0�@U��c/�2�䤫��۫�ڧ+�����4l��bV�Xh�i*<��b�O�-�%X�"D+�sx�s�@��8��~�,h4��D~�L������ �z�˫�=�2�_~�izk�X���VV���h�p+�r¨Ŝg���t���T�o4�y�,���o�$��˵R��A���s������/��\����=[�CZ���.� ��/��qL.F��:�W������/צ����	I��%��AfXb')2fd)U��Z0Z�v]���x��A-�^���A����g�R�?L�0d��$���@�1�@px*��+��>���)��1i�r���UE��E�m"�0�\�`��G���O��u('��d��_ GЉ���A�?�����K��*E��Ư�F�2��0�!�;���q�/�[!�|8IV���7M���i��$��7�[����[�O?9�Ϸ<���T�'�T>��
��~�����Cҋ���n1����2A�=�s����P8�ê�?#h���;Y��N`|�\l���RJA�^-����OQ�E?i��&`XK&���۷y+_n���uKux�'�wr���/���inn
����&̘VT}��$���$�L�.�] LƘ0�!C���`�;��CUO��]'߀��ڊ6>�ȇt9ƾ�^Øԫ�5� �҉ｗ8��j�t�<+�����}�|w1
+z3QU{��R�Z<(���as��b�oꦑ�b�?&��[�|�"٥������7���W1��<`��
endstream
endobj
21 0 obj
<< /Type /Page /Parent 2 0 R /Resources 23 0 R /Contents 22 0 R /MediaBox
[0 0 595 842] >>
endobj
23 0 obj
<< /ProcSet [ /PDF /Text ] /ColorSpace << /Cs1 5 0 R >> /Font << /TT4 9 0 R
/TT8 17 0 R /TT6 11 0 R >> >>
endobj
25 0 obj
<< /Filter /FlateDecode /Length 3930 >>
stream
x�\K����Wh=�m;��V��c�g�ر����!���?�"Y�ǒ��U���Cw��zW�X��o�O�o��������e���A�����o����غzi���_>�C���n��ih�r��������X�����e�ޔgATV_�˄/͛��뮬��!�7�f�W��8���\�U�����0\���UE������ˊԾ4�pꟘ�I�^�+�3��z��9փ3"�31�Ȁ�"ȷ���+Of��n�$I���^����N�D�K�D��/�÷���1.��~�JzA!^P����]���]=�\F��ʭh�{���Xx�G��/h�V�	&fܺ���+�_��I��N��o���8so��r�
���R�-*.͡�W�>
�듁PT���"�vÐw
!��S�CSBJ�H$Z7�Z�.�T��<X�֍�
e�Y�I��K�*�h��������"�!���@�`b"��h�FӘK��W�^O/2b;���P��R$QT��EF��O^1��Ī���v�H�!C�YuST�&VK�eЕ5���q�!�ӯ(*�|q��x���*-+
�pyEQ�"��TB`�`̑�`1������r�}��؍Mʽ��9r��|O������G"��{��H]����~o���@*<������zh�2�����&��o��$Q�ᳵ����`����NJ�3EIRr̅��W��|�
�;�&BB31���$R���R����4�:�P�Z�0���4�͵\��K�*rri�s��Ff�s� �Gmд�L�!JB���H���!Y��T_@��Mu�wjq#���9�v Ҟ��ϒ3��+P�ϔ-'L!e� �,$�Ȯw�4�y�`��3���W� տl6Y�
�'y��h)�`GP:H�oJ�y�XT1E�Z���6]��N,E:D�e*��X"g	Q\[ޟ]���Y
ɔ
�'E�:ܙU�DT�NtgR���}U(z�W��s,����*����\չy�]�	Q*ENʚ�>�n榞�J�9��/7�bqꭎ��N�1�C�~sr8C8��'`���0|o�����9�ui��M.vw�����Á��LBj;�����c�z���z�2O;Z�����#� ���@AD��$���Uiߺ��c0��h_i��'J�6��f�Eq
�Qd´�x	��,S�1���[�C`c�b���6��I��j�J�DW4������BIS0!D�F�=f�CΙoZ�R�n	d5;B���#�7�<.�B����o�O-�ù�>9$B_�T����v�q��~p�)���m0E?x���	�|���^�rX�%$,
F���}��^]���zj�RdS�Hq��}���H�����@B�l<Nm=t]��s��G�G�=V��	�P�
�a�v�oxȌ�H��k��F�0�UV_Ʀ^�q�AhP��������12!EM�4R�.�4�<�kq�d��ڛ��'9(J�Go�]�^��L%�kIOL��%�M���.>7LM�wO���|���ǩ�y��Ց���p�v�t{sG�	/E������G�{C(���4c���Д#��Y����e�>�ܓ�qC��^��^p`)��{�.�걺=9T T�Eb�$ԝ�j��t�1��A���0E���NT���J2"�i�`p�m`���H2Q��E�LX��a�`
�dOE/��(� �	�4��d�u���[�w�$jhc?aQy��3����f)}���v"��琱�s+��
�����QfV�篥Fw���<�:~�!!�Rxĥ&Db���	���I�)!��H.coDhB �F�s�3ā2�,�j	�v�K�%%&ͻ���uBJ�B�ǋ��OL.�w�����d�I�i)�՟\���t+f^�����H6:�T��ֳ!)ԟ����������ٳ�]4��"�;g��[f,�/������뎚�Ph3H�����!
�*(`�q�zpiU�%P�-��-�l�mV�-�0��]���97ʶ5O���J`�BB�a�c»�W�Ts��i �nSJ�w"��}�7�=�7tfR������|�wu�xf�A�C/�,����ug�A�Q9:Hy�!�l��.�B�s|�N��E�k䛛A��^N�F����Bk�Bsv��1������Y�[��=��˳��	�HY�!tR�KY���N���_"��@�Ny	huRJ�ɐP	@E%O"B�ZC`��Ȱ����>�xxҤ�4
:�e#=P�Dؔ��k\1�ZK��\���1c�=dKs���D�R��(�{�d8�N�M(��(ߥ�&��F0��NP�-r �q $�@�`��z+����?�{f��F��&���M���Q�/��9ƻ��*�~]	��
����Ri+���VId/���M�ьmԤ�?�'o�u����2�7���](&��d�2V�JM#C�ǋ��c[��P9�Fz�����b�cG����bY�M!�*S��T"�E����^�0Ǐ.�P
K�|��E\c�Bic��W�~w�>���]�e�������<�����{�) �����xgd�b�ZJ uf��Nv�2͚��$,)�/�.\�m����R����c\{h�2�
B%	ʗ�.r��;��H�'�P%o���u�gm�,�����j�|�����}w�ҿ����&��H=:b��K)m�+��:�)��~Y���us�j��R<�-R�����g.Qv|ԑ%(#��8W%�4���: iS^G��';]���T@�>1C��V��z����U���ˠވg[�*0��L4Zb�ևB2�Ŝ;�>[+���\�$�����N��U��{�~�9D��as�=�ה���ZU�q���ϯ��q��i}����~�z|۷���~�o8j~�\q�3�	���G�
7H�p��P����Mm_7��I��|��
�C���{l˕c4��c�j�F�����j.�z�Ǟ�fʼ���<� &��H�:��0B���]ho�� K@����������Əx��Y��.�U��r�r#[đ�2���X^���Y.�{���ef����Ci_n[}�ˑ���ीAy�S�az*`0��s}��ڨX�u|�ĹU#������b��%q��v��n�t>P"έW����&�dˏt��!^	By�HZ-J.SOђ)	�˙P�:��n�����'�U"�qf�VA}ML��4��.����I�TG��X�DB#��d�N�Io"���votݖ�)���DȈ��ؐ~��Ý[!}�T������D1W��NJ�T���{{x��aǪUY�Q`�5м!�!��t�f��۵�]*�<���S�5n;,�ׁC'�i�e!�y>ze�e�Q��E�� 6�h��V�yrR����U� �S]"��]��CGL2�eq��v(��^��e_����=ɏ]V)Z�3���,0�����]�`�KI�8�m��d@�eE	�i�e�T&�-;���E�&H'wb�P��A^ޙ��X�����qmd{ 0��ޱw���r?��c龎L�+25�W����QB�.�c�z���ǻ(��5�Ľ$�����N��1VG%�b���pu����c�E�3�zi~G�tyJ>9_��F�)���������P�|b��a(*���И?	�!�rЪ���9�B�R5�n���/Z�.Ic���f40���n��Ch�Z�Hb�4�i3E�^;
���҆j��]<)B:�5�9h.x�Z�Z���Ͻ��P��8����ו<PR};�-��'<�O��f@��ؔ�}D�x�L�o\'��i�Ǯq�n6�1hkͻ�7#7��4�'�0r��5Z��&|���;sw�1�Θg�Ft�)hU�u}H�&��;���O�|d���0��@Ν<i�����
k俾8�����s
endstream
endobj
24 0 obj
<< /Type /Page /Parent 2 0 R /Resources 26 0 R /Contents 25 0 R /MediaBox
[0 0 595 842] >>
endobj
26 0 obj
<< /ProcSet [ /PDF /Text ] /ColorSpace << /Cs1 5 0 R >> /Font << /TT6 11 0 R
/TT4 9 0 R /TT8 17 0 R /TT10 28 0 R >> >>
endobj
30 0 obj
<< /Filter /FlateDecode /Length 1975 >>
stream
x�Z[��4~ϯpw��ޔ�q�81�"�	*J[�SxX�B�}���%�c��ef�ڇ����\�ss��x'>��/�hq�E��ߗ;zT�Ƅ{�a�\#�>�{х���8���]W�O��~O������_܈�?����V~mkT;�7D~��bg�Xk���!�Q�\B^�x}�|�m|p��~�M1$V���ߋ���*l�^�Úwg)\k�tu#L3w���ggq��:�1�O1�W}=��"b�#�G;W0+٠j\���?�wp��G�<$��:�������W�����	a4�p�cZ!˫���Ѣf8�V��!m�eh��<p��A_d�u"���-���w���K���ˆv{_<��0���mZ�g��p ߒ2c�^NDsN0}�&�`�
4+�m,�ް�Rp�{�`����̯��"��Neb��&A�Sl������<g�x2)hTH���`��,����	�B�o�^s/lșż�0v���`Gv�Ag�^q&S��o���邔8G����L'��P��.E6w3=���[���aL���!�|��s9��'��++�UI�?�uJ��%�
P�m�b-�C�a���&'.Z�k5F��Z�->\��u�����P"�D��4��6� :����+��h�1gװU1!EЗ�w�|H���)
��ׅqFo�q^5SO��Ih����z!IR�-�b(�t���k��#/�#U.bR(����J�&��:Ј���3���^��+Ǽ�R�!�-1l�A���掐�����ζ���Pu��rS\/�EԠmH�iѐ_oPb�]�)cWؽ=����ٽ>��kוݒĖ���UV�ۑ�x�* �B& *�B�Wey�ٹ�\H��%۩oI>�d/�ĭS�z��iU'$7���>�K�;u���<��j��ن=���
�JNt�2G��-B�oVM�؇A��������<���A�߰�푩�VYӃp��<f���:\�@����Ӵ�o�
yK�3���_'�5ږ�#�b�1!���QP��x9 s�\$�f傩	��f��-d{rh����v4�5��ef�|l���C� �(��$'���?�9c��cQ�U]����Τt�[�k;
9m�ժrCB]�,�X�
S�1�X74}�u!�mP�Z��c�V: ��0'�l��Ϻ[�!Ʃ�AP͋�;��PL���� \�����+P�A�;: �`��'��Q�����ӡ���*��[��_��Y�8ge2i-��1L��+��A��7���䢗��'T��sLBo���O����1Ƭ_[�Z8RSS=z�W��]$���� ���;tb¯�3��A��z���b��1��t3�t�-u��l@��F首x�����:�{��8�nk��ҽ���E5���~KS�d7P�H���0}�:��D�H+6�ca��vͬ�'�1�W��`>ږ��^ȼO�̅�An�|_�W�ƺ4�b�WS��T">h�f��s%�u:�	
�l��GW�׷��2}�����X���Ĵ�j"��H4�z�O��5e���ޖ ��^���� �l�R��w��U����K��������9�C�74���3��x$pB�"��1��Ӄ�.ۂ�$���7��]�=)��DJ\���=���lΠڰu�Y�)�f�ނ�b�g������s�?r�u�g��%N9l��O1L�~G���<��.�w����08���m�yc"������z��/K?T�����|��s[@��4�-rǬ�'�]ӧc-�{6}k�,��VQ���F:�0�����)��|������O�Ǝk駥��jh\�O7��sÎI@H �k:��o* u|41?2�euf&+a�b����ӑ����yQ�x{}
=��*{�$R����*�����;Z�x�?$	u��j��mX��E�����q��N�g;3�}�ٻ"i7�
endstream
endobj
29 0 obj
<< /Type /Page /Parent 2 0 R /Resources 31 0 R /Contents 30 0 R /MediaBox
[0 0 595 842] >>
endobj
31 0 obj
<< /ProcSet [ /PDF /Text ] /ColorSpace << /Cs1 5 0 R >> /Font << /TT4 9 0 R
/TT8 17 0 R /TT12 33 0 R >> >>
endobj
35 0 obj
<< /Filter /FlateDecode /Length 3498 >>
stream
x�[m��F��_�쑋g���~wA��K����`"�ND�CJ��%�ꪧ�m������]]]�/m�O��O囷����/e���������0�c�-�}(�~,��O���2�]9�x�P�y|z��C�ϲ��P�@����Ӄ�,�s�~f��?�ߗ�ߔ|�L<�c�;�c�?�2�ah&ٱ�C�[V�����F0��5�n��-��1�&B��'������]"8�}?�S3�����������j>��աP�S�����1d�_�����j��
�= ���7��Qy�F�#��
<�ǜ�������#Y3t��ۋ֜�e��2=88U@�PE��>��7y�.�B��S��:��/ncOo���� �_����k����
```

## Family `upskyy/bge-m3-korean`

- Representative repo: https://huggingface.co/upskyy/bge-m3-korean (37,491 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `obadx/muaalem-model-v3-2`

- Representative repo: https://huggingface.co/obadx/muaalem-model-v3_2 (37,122 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: LICENSE
- Gated: no

### `LICENSE` (verbatim, truncated)
Source: https://huggingface.co/obadx/muaalem-model-v3_2/blob/main/LICENSE

```text
                     QURAN MUAALEM LICENSE (QML)
                          Version 1.0

   Copyright (c) 2025 obadx

   This License is the Apache License, Version 2.0 (the "Base License"),
   modified by the Additional Conditions in Section 2 of this file. The
   complete text of the Base License is reproduced in Appendix A and
   forms part of this single License. Where an Additional Condition
   conflicts with the Base License, the Additional Condition prevails.
   Sections 7, 8, and 9 of the Base License apply unchanged.

--------------------------------------------------------------------------

PREAMBLE

The Quran is received through oral transmission (mushafahah) at the hands
of proficient, authorized teachers. Software may assist a learner, but it
must never be presented as a substitute for a proficient, authorized Quran
teacher.

This License therefore takes the permissive Apache License, Version 2.0
as its base, and adds the Additional Conditions set out in Section 2: a
mandatory AI advisory notice, adherence to the rulings of Islamic Sharia,
an absolute prohibition on advertisements, and a guaranteed free-access
path for those who cannot pay.

This Preamble is for interpretation only. The binding obligations are in
the numbered Sections.

--------------------------------------------------------------------------

SECTION 1 - BASE LICENSE AND DEFINITIONS

1.1  "Base License" means the Apache License, Version 2.0, January 2004,
     whose complete text is reproduced in Appendix A and incorporated in
     this License. Within Appendix A, "License" and "this License" have
     the meanings given by the Base License itself; elsewhere in this
     file, "this License" means the Base License as modified by the
     Additional Conditions in Section 2.

1.2  Except as expressly modified by the Additional Conditions, all
     definitions, grants, conditions, disclaimers, and limitations of
     the Base License apply unchanged.

1.3  Capitalized terms not defined in this License have the meanings
     given in the Base License.

1.4  Additional definitions used in this License:

     "Model" means any trained machine-learning model, including its
     weights, parameters, configuration, and tokenizer or processor
     files, that is distributed by the Licensor as part of the Work.

     "Model Derivative" means any model that is trained, fine-tuned,
     distilled, pruned, quantized, merged, converted, or otherwise
     derived from the Model or from another Model Derivative. For the
     purposes of this License, a Model Derivative is a Derivative Work.

     "Outputs" means the results that the Work or a Model Derivative
     produces when run. Outputs are not restricted by this License, but
     Sections 2.1 and 2.2 continue to govern how You present them to
     End Users.

     "End User" means a natural person who uses the Work, a Derivative
     Work, or a Covered Product through an Interface.

     "Interface" means any screen, web page, command line, voice or
     other means through which an End User interacts with the Work, a
     Derivative Work, or a Covered Product.

     "Interface Provider" means the person or entity that presents an
     Interface to End Users, whether or not it is the same person or
     entity that distributes the Work.

     "Hosted Service" means any offering of the Work, a Derivative Work,
     or a Covered Product to others over a network or as a service,
     without distributing copies of it.

     "Covered Product" means any application, website, or service, taken
     as a whole, that includes, runs, or is built upon the Work or a
     Derivative Work, including as a Hosted Service. A separate product
     that does not include or run the Work or a Derivative Work, and only
     sends or receives data through a public interface, is not a Covered
     Product by that fact alone.

     "Advertisement" means any content presented to End Users in return
     for payment or other consideration from a third party, or to promote
     the products, services, or interests of a third party, in any form
     (display, video, audio, in-stream, sponsored or promoted content,
     affiliate or referral links, or "rewarded" advertising).


--------------------------------------------------------------------------

SECTION 2 - ADDITIONAL CONDITIONS

The Licensor, as copyright holder, grants the rights in this License
subject to the Additional Conditions below, imposed pursuant to Section 4
of the Base License. They apply to every use, reproduction, modification,
distribution, and making available (including offering the Work or any
Derivative Work as a Hosted Service) of the Work and of Derivative Works,
by You and by anyone who receives the Work or a Derivative Work from You.

2.1  AI ADVISORY NOTICE

     (a) Duty. You must ensure that every End User of every Covered
         Product is shown the notice in paragraph (b), clearly and
         conspicuously:

           (i)  before first use; and
          (ii)  at all times afterwards, reachable from the main menu or
                an About or Help screen.

     (b) Text and languages. The notice must be shown in each language
         in which the Interface is offered, and always also in Arabic.
         It must be substantially equivalent to the text below and must
         keep all four of its elements: (1) it is an AI model that may
         make mistakes; (2) it is for assistance only and must not be
         relied upon; (3) it is not a replacement for a proficient,
         authorized teacher; and (4) the Quran is received only through
         oral transmission (mushafahah). If versions differ, the Arabic
         text controls. Where the product is not a teacher (for example,
         a search-only tool), "This tool" may replace "This Quranic
         Teacher". Using the official translations that the Licensor
         publishes in the project repository, word for word, satisfies
         the language requirement for those languages.

       EN: "This Quranic Teacher is an artificial-intelligence model that
            may make mistakes. It is intended for assistance only and must
            not be relied upon. It is not a replacement for a proficient,
            authorized teacher, because the Quran is only received
            through oral transmission (mushafahah)."

       AR: "هذا المعلّم القرآني نموذج ذكاء اصطناعي قد يخطئ؛ فهو للإعانة
            فقط ولا يُعتمد عليه، وليس بديلاً عن معلّمٍ مُتقِنٍ مُجاز؛ لأنّ
            القرآن لا يُؤخذ إلا بالمشافهة."

     (c) Who must comply. The duty in paragraph (a) falls on the
         Interface Provider. If You distribute the Work or a Derivative
         Work as a library, API, or other component without presenting
         an Interface to End Users, You must include this requirement
         in Your documentation and require those who build Interfaces
         on it to comply.

     (d) Prominence. The notice must be at least as prominent as the
         product's other legal or "About" information and no smaller
         than ordinary body text. Removing, obscuring, bypassing, or
         making the notice materially less prominent is a material
         breach of this License.

     (e) Source distributions. Source distributions must carry an
         equivalent notice in the NOTICE file, the README, and a
         prominent place in the program.

     (f) No substitution claims. You must not present the Work, a
         Derivative Work, or their Outputs as a substitute for a
         proficient, authorized teacher.

2.2  ISLAMIC SHARIA COMPLIANCE

     Islamic Sharia is the source of law for the Work and its Derivative
     Works. Every use, modification, distribution, and deployment must
     adhere to the rulings of Islamic Sharia. Any use not adhering to
     those rulings is unlicensed and a material breach of this License.
     This Section is incorporated as a contractual condition within
     applicable law.

2.3  COMMERCIAL USE CONDITIONS

     Commercial use, commercial distribution, and charging fees for the
     Work or Derivative Works are permitted, subject to paragraphs (a)
     and (b):

     (a) NO ADVERTISEMENTS. This paragraph applies to everyone, whether
         or not the use is commercial. The Work, Derivative Works, and
         every Covered Product must never include Advertisements, and
         must never include or run advertisement-serving code,
         advertisement attribution or conversion-measurement code for
         advertising campaigns, cross-app or cross-site tracking for
         advertising purposes, or code that sells or shares End User
         data for advertising purposes. General analytics and crash
         reporting are not prohibited, provided they are not used for
         any of these purposes. This paragraph does not prohibit:

           (i)   informing End Users of Your own products and services;
          (ii)   accepting donations, and acknowledging donors or
                 sponsors by name without promotional content;
         (iii)   charging the fees contemplated by paragraph (b);
          (iv)   offering, for a fee or commission, human teaching
                 services that You or the teacher provide, provided there
                 is no paid placement or paid ranking; or
           (v)   Advertisements shown by a third-party hosting or
                 distribution platform (such as a download site or
                 package mirror) outside the Interface and not under
                 Your control.

     (b) FREE ACCESS FOR THOSE WHO CANNOT PAY. If You charge any fee to
         End Users for access to the Work, a Derivative Work, or a
         Covered Product (including subscriptions, one-time purchases,
         or paywalls), You must also provide a clear, easy-to-access,
         no-cost method of using the featues offered by this work:

           (i) automatically, with no request by the End User and no
               verification of the End User's circumstances, for End
               Users located in economies classified by the World Bank
               as "Low income" or "Lower-middle income" in the
               classification in effect on the date of access. You may
               determine location by commercially reasonable methods
               (such as IP address, app-store region, or device locale)
               and may rely on them in good faith. If location cannot
               be determined, path (ii) must be offered; and

          (ii) for individuals anywhere who cannot afford the fee,
               through a simple path reachable inside the application
               interface (for example, self-declaration or a community
               code, meaning a code issued by You, a community, or an
               institution that unlocks free access), without intrusive
               verification, means-testing, or the need to contact
               support.

         The free path must be visible to the End User before any
         payment is requested. An End User is not "charged" if a school,
         employer, or other institution pays on their behalf and they
         pay nothing themselves.

2.4  NO REMOVAL OF THE ADDITIONAL CONDITIONS

     You may add Your own license terms for Your modifications, or for
     Derivative Works as a whole, provided the resulting terms preserve
     the Additional Conditions in Section 2 in full force. Every
     distribution of the Work or Derivative Works must reproduce this
     License in full, including Appendix A.

2.5  TERMINATION

     Notwithstanding the word "irrevocable" in Sections 2 and 3 of the
     Base License, if You breach this License and do not cure the
     breach within thirty (30) days after the earlier of (i) written
     notice from the Licensor, or (ii) the time You
     become aware of it, all licenses granted to You under this License
     terminate automatically. If You cure the breach within that
     period, Your licenses remain in force. Each person who receives
     the Work or a Derivative Work from You receives a license directly
     from the Licensor on the terms of this License;
     termination of Your licenses does not terminate the licenses of
     recipients who comply with this License.

2.6  SEVERABILITY

     If any provision of this License is held invalid or unenforceable,
     it shall be reformed to the minimum extent necessary to make it
     enforceable, and the remaining provisions shall remain in full
     force.

2.7  ACCEPTANCE

     By using, reproducing, modifying, distributing, or making
     available the Work, a Model, or a Derivative Work (including by
     downloading or running a Model), You accept this License. The
     Licensor may require an explicit acceptance step, such as a gated
     download, for the Model.

--------------------------------------------------------------------------

SECTION 3 - GENERAL TERMS

3.1  Compliance with law. Nothing in this License requires You to
     violate applicable law, including sanctions and export-control
     laws. If a legal restriction prevents You from meeting a
     requirement of Section 2.3(b) in a particular country, You must
     still meet it everywhere else.

3.2  Languages. The English text of this License controls. Any
     translation is provided for convenience only. (The Arabic text of
     the notice in Section 2.1 controls as stated in Section 2.1(b).)

3.3  Versions. The Licensor may publish revised versions of this
     License. Work released under Version 1.0 remains under Version 1.0
     unless the Licensor states otherwise in a later release, and the
     Licensor may license new releases of the Work under a later
     version.

--------------------------------------------------------------------------

APPENDIX A - THE BASE LICENSE: APACHE LICENSE, VERSION 2.0

The following is the official text of the Apache License, Version 2.0,
January 2004, reproduced without modification, except that the Apache
License's own informational appendix ("How to apply the Apache License
to your work") is replaced by Appendix B of this License.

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
      editorial revisions, annotations, elaborations, or other
      modifications represent, as a whole, an original work of
      authorship. For the purposes of this License, Derivative Works shall
      not include works that remain separable from, or merely link (or
      bind by name) to the interfaces of, the Work and Derivative Works
      thereof.

      "Contribution" shall mean any work of authorship, including
      the original version of the Work and any modifications or additions
      to that Work or Derivative Works thereof, that is intentionally
      submitted to Licensor for inclusion in the Work by the copyright
      owner or by an individual or Legal Entity authorized to submit on
      behalf of the copyright owner. For the purposes of this definition,
      "submitted" means any form of electronic, verbal, or written
      communication sent to the Licensor or its representatives, including
      but not limited to communication on electronic mailing lists, source
      code control systems, and issue tracking systems that are managed by,
      or on behalf of, the Licensor for the purpose of discussing and
      improving the Work, but excluding communication that is conspicuously
      marked or otherwise designated in writing by the copyright owner as
      "Not a Contribution."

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
          distribution, then any Derivative Works that You distribute
          must include a readable copy of the attribution notices
          contained within such NOTICE file, excluding those notices
          that do not pertain to any part of the Derivative Works, in
          at least one of the following places: within a NOTICE text
          file distributed as part of the Derivative Works; within the
          Source form or documentation, if provided along with the
          Derivative Works; or, within a display generated by the
          Derivative Works, if and wherever such third-party notices
          normally appear. The contents of the NOTICE file are for
          informational purposes only and do not modify the License.
          You may add Your own attribution notices within Derivative
          Works that You distribute, alongside or as an addendum to the
          NOTICE text from the Work, provided that such additional
          attribution notices cannot be construed as modifying the
          License.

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
      except as required for reasonable and customary use in describing
      the origin of the Work and reproducing the content of the NOTICE
      file.

   7. Disclaimer of Warranty. Unless required by applicable law or
      agreed to in writing, Licensor provides the Work (and each
      Contributor provides its Contributions) on an "AS IS" BASIS,
      WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or
      implied, including, without limitation, any warranties or conditions
      of TITLE, NON-INFRINGEMENT, MERCHANTABILITY, or FITNESS FOR A
      PARTICULAR PURPOSE. You are solely responsible for determining the
      appropriateness of using or redistributing the Work and assume any
      risks associated with Your exercise of permissions under this
      License.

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

--------------------------------------------------------------------------

APPENDIX B - HOW TO APPLY THIS LICENSE TO YOUR WORK

For source files, attach the following notice, replacing the fields in
brackets:

   Copyright [yyyy] [name of copyright owner]

   Licensed under the Quran Muaalem License (QML), Version 1.0 (the
   "License"); you may not use this file except in compliance with the
   License. You may obtain a copy of the License at

       [URL OF THE LICENSE IN THE PROJECT REPOSITORY]

   Unless required by applicable law or agreed to in writing, software
   distributed under t
```

### `NOTICE` (verbatim)
Source: https://huggingface.co/obadx/muaalem-model-v3_2/blob/main/NOTICE

```text
Quran Muaalem
Copyright (c) 2025 obadx and contributors

This project is licensed under the Quran Muaalem License (QML), Version 1.0.
See the LICENSE file for the full license text.

AI Advisory Notice

English:
This Quranic Teacher is an artificial-intelligence model that may make mistakes.
It is intended for assistance only and must not be relied upon. It is not a
replacement for a proficient, authorized teacher, because the Quran is only
received through oral transmission (mushafahah).

العربية:
هذا المعلّم القرآني نموذج ذكاء اصطناعي قد يخطئ؛ فهو للإعانة فقط ولا يُعتمد عليه، وليس بديلاً عن معلّمٍ مُتقِنٍ مُجاز؛ لأنّ القرآن لا يُؤخذ إلا بالمشافهة.

বাংলা:
এই কুরআন শিক্ষক একটি কৃত্রিম বুদ্ধিমত্তা (AI) মডেল, যা ভুল করতে পারে। এটি কেবল সহায়তার জন্য, এবং এর উপর নির্ভর করা যাবে না। এটি একজন দক্ষ ও অনুমোদিত শিক্ষকের বিকল্প নয়, কারণ কুরআন কেবল মুখে মুখে (মুশাফাহা) গ্রহণ করা হয়।

Nederlands:
Deze Koranleraar is een model van kunstmatige intelligentie dat fouten kan
maken. Het is uitsluitend bedoeld als hulpmiddel en mag niet worden vertrouwd.
Het vervangt geen bekwame, bevoegde leraar, omdat de Koran alleen via
mondelinge overlevering (mushafahah) wordt doorgegeven.

Français:
Cet Enseignant du Coran est un modèle d'intelligence artificielle qui peut
commettre des erreurs. Il n'est destiné qu'à l'assistance et ne doit pas être
considéré comme fiable. Il ne remplace pas un enseignant compétent et dûment
autorisé, car le Coran n'est reçu que par transmission orale (mushafahah).

Deutsch:
Dieser Koranlehrer ist ein Modell künstlicher Intelligenz, das Fehler machen
kann. Er dient ausschließlich als Unterstützung und darf nicht als verlässlich
angesehen werden. Er ersetzt keinen fachkundigen, autorisierten Lehrer, denn
der Koran wird ausschließlich durch mündliche Überlieferung (Mushafahah)
weitergegeben.

Hausa:
Wannan Malamin Alkur'ani model ne na basirar wucin gadi wanda zai iya yin
kuskure. An yi shi ne don taimako kawai kuma ba za a dogara da shi ba. Ba ya
maye gurbin ƙwararren malami da aka ba da izini, domin Alkur'ani ana karɓarsa
ne kawai ta hanyar baka (mushafahah).

हिन्दी:
यह क़ुरआन शिक्षक एक कृत्रिम बुद्धिमत्ता (AI) मॉडल है जो ग़लतियाँ कर सकता है। यह केवल सहायता के लिए है और इस पर भरोसा नहीं किया जाना चाहिए। यह किसी कुशल और अधिकृत शिक्षक का विकल्प नहीं है, क्योंकि क़ुरआन केवल मौखिक परंपरा (मुशाफ़हा) से प्राप्त होता है।

Bahasa Indonesia:
Guru Al-Qur'an ini adalah model kecerdasan buatan yang dapat membuat
kesalahan. Ia hanya dimaksudkan untuk membantu dan tidak boleh diandalkan. Ia
bukan pengganti guru yang mahir dan berwenang, karena Al-Qur'an hanya diterima
melalui transmisi lisan (musyafahah).

Italiano:
Questo Insegnante del Corano è un modello di intelligenza artificiale che può
commettere errori. È destinato solo all'assistenza e non deve essere considerato
affidabile. Non sostituisce un insegnante competente e debitamente autorizzato,
poiché il Corano si riceve solo attraverso la trasmissione orale (mushafahah).

日本語:
このクルアーン教師は、誤りを犯す可能性がある人工知能モデルです。これはあくまで補助を目的とするものであり、依拠してはなりません。クルアーンは口頭伝承（ムシャーファハ）によってのみ受け継がれるため、これは熟練した正式な資格を持つ教師の代わりにはなりません。

한국어:
이 꾸란 교사는 오류를 범할 수 있는 인공지능 모델입니다. 이는 오직 보조용이며 의존해서는 안 됩니다. 꾸란은 오직 구전(무샤파하)을 통해서만 전수되므로, 숙련되고 정식으로 인가된 교사를 대체할 수 없습니다.

Bahasa Melayu:
Guru Al-Quran ini ialah model kecerdasan buatan yang mungkin melakukan
kesilapan. Ia hanya bertujuan untuk membantu dan tidak boleh dijadikan
sandaran. Ia bukan pengganti guru yang mahir dan bertauliah, kerana Al-Quran
hanya diterima melalui penyampaian lisan (musyafahah).

فارسی:
این معلم قرآن یک مدل هوش مصنوعی است که ممکن است اشتباه کند. این مدل تنها برای کمک است و نباید به آن اتکا کرد. جایگزین معلمی ماهر و مجاز نیست، زیرا قرآن تنها از طریق انتقال شفاهی (مشافهه) دریافت می‌شود.

Português:
Este Professor do Alcorão é um modelo de inteligência artificial que pode
cometer erros. Destina-se apenas a auxiliar e não deve ser considerado
confiável. Não substitui um professor competente e devidamente autorizado,
pois o Alcorão só é recebido por transmissão oral (mushafahah).

Русский:
Этот учитель Корана — модель искусственного интеллекта, которая может
ошибаться. Она предназначена только для помощи, и на неё нельзя полагаться.
Она не заменяет опытного, уполномоченного учителя, поскольку Коран
передаётся только устно (мушафаха).

中文（简体）:
这位《古兰经》教师是一个人工智能模型，可能会出错。它仅供辅助使用，不应被依赖。它不能替代一位精通且获得正式授权的教师，因为《古兰经》只能通过口传（mushafahah，即口耳相传）传承。

Español:
Este Maestro del Corán es un modelo de inteligencia artificial que puede
cometer errores. Está destinado únicamente a servir de apoyo y no se debe
confiar en él. No sustituye a un maestro competente y debidamente autorizado,
porque el Corán solo se recibe mediante transmisión oral (mushafahah).

Kiswahili:
Mwalimu huyu wa Qur'ani ni modeli ya akili bandia inayoweza kufanya makosa.
Ni kwa ajili ya msaada tu na haipaswi kutegemewa. Si mbadala wa mwalimu mahiri
na mwenye idhini, kwa sababu Qur'ani hupokelewa tu kwa njia ya mdomo
(mushafahah).

Türkçe:
Bu Kur'an Öğretmeni, hata yapabilecek bir yapay zekâ modelidir. Yalnızca
yardım amaçlıdır ve ona güvenilmemelidir. Kur'an yalnızca sözlü aktarım
(müşafehe) yoluyla alındığından, ehil ve icazetli bir öğretmenin yerini tutmaz.

اردو:
یہ قرآنی معلّم ایک مصنوعی ذہانت (AI) کا ماڈل ہے جو غلطیاں کر سکتا ہے۔ یہ صرف مدد کے لیے ہے اور اس پر بھروسا نہیں کیا جانا چاہیے۔ یہ کسی ماہر اور مجاز معلّم کا متبادل نہیں ہے، کیونکہ قرآن صرف مشافہہ (زبانی روایت) سے حاصل کیا جاتا ہے۔

Tiếng Việt:
Giáo viên Kinh Qur'an này là một mô hình trí tuệ nhân tạo có thể mắc lỗi. Nó
chỉ nhằm mục đích hỗ trợ và không được coi là đáng tin cậy. Nó không thay thế
một người thầy thành thạo và được ủy quyền, vì Kinh Qur'an chỉ được tiếp nhận
qua truyền khẩu (mushafahah).

Note: In case of any discrepancy, the Arabic text controls.
ملاحظة: في حال وجود أي اختلاف، يُعتمد النص العربي.

```

### Model card: License section (verbatim)

```text
This model is released under the **Quran Muaalem License (QML), Version 1.0** — the Apache License 2.0 plus additional conditions. Commercial use is permitted under those conditions. The additional conditions cannot be removed.

See [`LICENSE`](LICENSE) for the full text and [`NOTICE`](NOTICE) for the attribution and AI advisory notice. QML v1 requires an AI advisory notice for end users, Sharia-compliant use, no advertisements or tracking, and a free-access path where applicable.

### AI advisory notice

**English:** This Quranic Teacher is an artificial-intelligence model that may make mistakes. It is intended for assistance only and must not be relied upon. It is not a replacement for a proficient, authorized teacher, because the Quran is only received through oral transmission (mushafahah).

**العربية:** هذا المعلّم القرآني نموذج ذكاء اصطناعي قد يخطئ؛ فهو للإعانة فقط ولا يُعتمد عليه، وليس بديلاً عن معلّمٍ مُتقِنٍ مُجاز؛ لأنّ القرآن لا يُؤخذ إلا بالمشافهة.
```

## Family `fremycompany/biolord-2023-c`

- Representative repo: https://huggingface.co/FremyCompany/BioLORD-2023-C (36,966 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: https://www.nlm.nih.gov/databases/umls.html
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

### Model card: License section (verbatim)

```text
My own contributions for this model are covered by the MIT license.
However, given the data used to train this model originates from UMLS and SnomedCT, you will need to ensure you have proper licensing of UMLS and SnomedCT before using this model. Both UMLS and SnomedCT are free of charge in most countries, but you might have to create an account and report on your usage of the data yearly to keep a valid license.
```

## Family `facebook/sapiens2-seg`

- Representative repo: https://huggingface.co/facebook/sapiens2-seg-0.4b (15,099 downloads)
- Other repos: facebook/sapiens2-seg-1b, facebook/sapiens2-seg-5b, facebook/sapiens2-seg-0.8b
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: https://github.com/facebookresearch/sapiens2/blob/main/LICENSE.md
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

### Model card: License section (verbatim)

```text
Released under the [Sapiens2 License](https://github.com/facebookresearch/sapiens2/blob/main/LICENSE.md).
```

## Family `fixie-ai/ultravox`

- Representative repo: https://huggingface.co/fixie-ai/ultravox-v0_5-llama-3_2-1b (21,348 downloads)
- Other repos: fixie-ai/ultravox-v0_6-gemma-3-27b, fixie-ai/ultravox-v0_5-llama-3_1-8b, fixie-ai/ultravox-v0_6-qwen-3-32b, fixie-ai/ultravox-v0_7-glm-4_6, fixie-ai/ultravox-v0_6-llama-3_3-70b, fixie-ai/ultravox-v0_3, fixie-ai/ultravox-v0_4, fixie-ai/ultravox-v0_2, fixie-ai/ultravox-v0_6-llama-3_1-8b, fixie-ai/ultravox-v0_4_1-mistral-nemo, fixie-ai/ultravox-v0_4_1-llama-3_1-8b
- HF license tags in family: mit
- Current atlas tier (pre-audit): A, E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

