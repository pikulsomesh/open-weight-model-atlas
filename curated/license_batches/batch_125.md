# License batch 125 (2026-12-11)

> For each model family below, classify into tiers A-E per 03_license_tiers.md (strict policy: debatable cases take the more conservative tier with a treatment_note). For each, output YAML: family, license_name, tier, conditions (list: mau_cap, attribution, naming_restriction, aup, maas_restriction, region_exclusion, output_use_restriction, copyleft_scope, non_commercial), the verbatim clause (<= 2 sentences) driving each condition, effective use-case verdicts (internal_tool, saas, on_device, finetune_redistribute, api_resale: allowed / conditional / prohibited / unclear), treatment_note, and confidence. Mark anything ambiguous E.

## Family `artigenz/artigenz-coder-ds`

- Representative repo: https://huggingface.co/Artigenz/Artigenz-Coder-DS-6.7B (65 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: LICENSE
- Gated: no

### `LICENSE` (verbatim)
Source: https://huggingface.co/Artigenz/Artigenz-Coder-DS-6.7B/blob/main/LICENSE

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

## Family `maziyarpanahi/calme-2.1-qwen2.5`

- Representative repo: https://huggingface.co/MaziyarPanahi/calme-2.1-qwen2.5-72b (65 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: https://huggingface.co/Qwen/Qwen2.5-72B-Instruct/blob/main/LICENSE
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `syzygyresearch/miniac-embed`

- Representative repo: https://huggingface.co/SyzygyResearch/miniac-embed (62 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `orcarouter/gigachat4`

- Representative repo: https://huggingface.co/orcarouter/GigaChat4-37B-A4B-abliterated (56 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: https://huggingface.co/orcarouter/GigaChat4-37B-A4B-abliterated/blob/main/LICENSE.txt
- Gated: yes

### `LICENSE.txt` (verbatim)
Source: https://huggingface.co/orcarouter/GigaChat4-37B-A4B-abliterated/blob/main/LICENSE.txt

```text
# Noncommercial License for individuals 1.0

Copyright (c) 2026 Giga

## Acceptance

In order to get any license under these terms, you must agree
to them as both strict obligations and conditions to all
your licenses.

## Copyright License

The licensor grants you a copyright license for the software
to do everything you might do with the software that would
otherwise infringe the licensor's copyright in it for any
permitted purpose, other than distributing the software or
making changes or new works based on the software.

## Model Modifications and Distribution

For purposes of these terms, "model" means any machine learning
model provided by the licensor as part of the software, including
its weights and checkpoints. "Derivatives" means modified versions
of the model, adapters and other model components derived from it,
and models trained to reproduce or transfer its capabilities using
it as a teacher or its outputs as training data. In the definition
of Derivatives, references to the model also include its Derivatives.
Outputs are not Derivatives merely because the model or a Derivative
generated them.

Notwithstanding the restrictions on distribution and on making
changes or new works above, the licensor grants you an additional
copyright license to use, reproduce, modify, and distribute the
model and to create, use, reproduce, modify, and distribute
Derivatives, solely for noncommercial purposes. You agree to use
the model and all Derivatives solely for noncommercial purposes.
Using the model or Derivatives to generate outputs for
commercial purposes is prohibited.

When distributing the model or Derivatives, you must include
a copy of these terms and retain existing copyright and
license notices. Each recipient receives an offer directly
from the licensor to exercise the rights granted under these
terms. You must make the same offer under these terms for
the copyright you hold in your contributions to distributed
Derivatives, and must not grant permissions for the model or
Derivatives that conflict with these terms. All other terms
remain applicable.

## Noncommercial Purposes

Any noncommercial purpose is a permitted purpose.

## Personal Uses

Personal use for research, experiment, and testing for
the benefit of public knowledge, personal study, private
entertainment, hobby projects, amateur pursuits, or religious
observance, without any anticipated commercial application,
is use for a permitted purpose.

## Noncommercial Organizations

Use by any charitable organization, educational institution,
public research organization, public safety or health
organization, environmental protection organization,
or government institution is prohibited.

## Fair Use

You may have "fair use" rights for the software under the
law. These terms do not limit them.

## No Other Rights

These terms do not allow you to sublicense or transfer any of
your licenses to anyone else, or prevent the licensor from
granting licenses to anyone else. These terms do not imply
any other licenses.

## Patent Defense

If you make any written claim that the software infringes or
contributes to infringement of any patent, your patent license
for the software granted under these terms ends immediately. If
your company makes such a claim, your patent license ends
immediately for work on behalf of your company.

## Violations

The first time you are notified in writing that you have
violated any of these terms, or done anything with the software
not covered by your licenses, your licenses can nonetheless
continue if you come into full compliance with these terms,
and take practical steps to correct past violations, within
10 days of receiving notice.  Otherwise, all your licenses
end immediately.

## No Liability

***As far as the law allows, the software comes as is, without
any warranty or condition, and the licensor will not be liable
to you for any damages arising out of these terms or the use
or nature of the software, under any kind of legal claim.***

## Definitions

The **licensor** is the individual or entity offering these
terms, and the **software** is the software the licensor makes
available under these terms.

**You** refers to the individual agreeing to these
terms.

**Your licenses** are all the licenses granted to you for the
software under these terms.

**Use** means anything you do with the software requiring one
of your licenses.

```

### Model card: License section (verbatim)

```text
The [**Noncommercial License for individuals 1.0**](./LICENSE.txt), inherited from the base model
[`ai-sage/GigaChat4-37B-A4B`](https://huggingface.co/ai-sage/GigaChat4-37B-A4B). These are modified weights:
the tensors listed under *Abliteration recipe* were changed. See the license for its terms.

---

<h2 align="center">One Gateway. Every Model.</h2>

<p align="center"><strong>Route Smarter · Ship Safer · Spend Less</strong></p>

<p align="center">
  <a href="https://www.orcarouter.ai">Website</a> ·
  <a href="https://www.orcarouter.ai/models">Models</a> ·
  <a href="https://github.com/Continuum-AI-Corp">GitHub</a> ·
  <a href="https://discord.gg/yAh6Tex6kx">Discord</a> ·
  <a href="https://x.com/OrcaRouter">X</a>
</p>
```

## Family `google/codegemma-1.1`

- Representative repo: https://huggingface.co/google/codegemma-1.1-2b (54 downloads)
- Other repos: none
- HF license tags in family: gemma
- Current atlas tier (pre-audit): E
- Card license_link: https://ai.google.dev/gemma/terms
- Gated: yes

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `zero-vision/llama-3-mixsensev1-1`

- Representative repo: https://huggingface.co/Zero-Vision/Llama-3-MixSenseV1_1 (47 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

### `LICENSE` (verbatim)
Source: https://huggingface.co/Zero-Vision/Llama-3-MixSenseV1_1/blob/main/LICENSE

```text
META LLAMA 3 COMMUNITY LICENSE AGREEMENT

Meta Llama 3 Version Release Date: April 18, 2024
“Agreement” means the terms and conditions for use, reproduction, distribution and modification of the Llama Materials set forth herein.

“Documentation” means the specifications, manuals and documentation accompanying Meta Llama 3 distributed by Meta at https://llama.meta.com/get-started/.

“Licensee” or “you” means you, or your employer or any other person or entity (if you are entering into this Agreement on such person or entity’s behalf), of the age required under applicable laws, rules or regulations to provide legal consent and that has legal authority to bind your employer or such other person or entity if you are entering in this Agreement on their behalf.

“Meta Llama 3” means the foundational large language models and software and algorithms, including machine-learning model code, trained model weights, inference-enabling code, training-enabling code, fine-tuning enabling code and other elements of the foregoing distributed by Meta at https://llama.meta.com/llama-downloads.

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
	a. No trademark licenses are granted under this Agreement, and in connection with the Llama Materials, neither Meta nor Licensee may use any name or mark owned by or associated with the other or any of its affiliates, except as required for reasonable and customary use in describing and redistributing the Llama Materials or as set forth in this Section 5(a). Meta hereby grants you a license to use “Llama 3” (the “Mark”) solely as required to comply with the last sentence of Section 1.b.i. You will comply with Meta’s brand guidelines (currently accessible at https://about.meta.com/brand/resources/meta/company-brand/  ). All goodwill arising out of your use of the Mark will inure to the benefit of Meta.
	b. Subject to Meta’s ownership of Llama Materials and derivatives made by or for Meta, with respect to any derivative works and modifications of the Llama Materials that are made by you, as between you and Meta, you are and will be the owner of such derivative works and modifications.
	c. If you institute litigation or other proceedings against Meta or any entity (including a cross-claim or counterclaim in a lawsuit) alleging that the Llama Materials or Meta Llama 3 outputs or results, or any portion of any of the foregoing, constitutes infringement of intellectual property or other rights owned or licensable by you, then any licenses granted to you under this Agreement shall terminate as of the date such litigation or claim is filed or instituted. You will indemnify and hold harmless Meta from and against any claim by any third party arising out of or related to your use or distribution of the Llama Materials.

6. Term and Termination. The term of this Agreement will commence upon your acceptance of this Agreement or access to the Llama Materials and will continue in full force and effect until terminated in accordance with the terms and conditions herein. Meta may terminate this Agreement if you are in breach of any term or condition of this Agreement. Upon termination of this Agreement, you shall delete and cease use of the Llama Materials. Sections 3, 4 and 7 shall survive the termination of this Agreement. 

7. Governing Law and Jurisdiction. This Agreement will be governed and construed under the laws of the State of California without regard to choice of law principles, and the UN Convention on Contracts for the International Sale of Goods does not apply to this Agreement. The courts of California shall have exclusive jurisdiction of any dispute arising out of this Agreement. 


Meta Llama 3 Acceptable Use Policy
Meta is committed to promoting safe and fair use of its tools and features, including Meta Llama 3. If you access or use Meta Llama 3, you agree to this Acceptable Use Policy (“Policy”). The most recent copy of this policy can be found at https://llama.meta.com/llama3/use-policy
Prohibited Uses
We want everyone to use Meta Llama 3 safely and responsibly. You agree you will not use, or allow others to use, Meta Llama 3 to: 
1. Violate the law or others’ rights, including to:
	a. Engage in, promote, generate, contribute to, encourage, plan, incite, or further illegal or unlawful activity or content, such as: 
      		i. Violence or terrorism 
      		ii. Exploitation or harm to children, including the solicitation, creation, acquisition, or dissemination of child exploitative content or failure to report Child Sexual Abuse Material
      		iii. Human trafficking, exploitation, and sexual violence
      		iv. The illegal distribution of information or materials to minors, including obscene materials, or failure to employ legally required age-gating in connection with such information or materials.
      		v. Sexual solicitation
      		vi. Any other criminal activity
   	b. Engage in, promote, incite, or facilitate the harassment, abuse, threatening, or bullying of individuals or groups of individuals
   	c. Engage in, promote, incite, or facilitate discrimination or other unlawful or harmful conduct in the provision of employment, employment benefits, credit, housing, other economic benefits, or other essential goods and services
   	d. Engage in the unauthorized or unlicensed practice of any profession including, but not limited to, financial, legal, medical/health, or related professional practices 
   	e. Collect, process, disclose, generate, or infer health, demographic, or other sensitive personal or private information about individuals without rights and consents required by applicable laws
   	f. Engage in or facilitate any action or generate any content that infringes, misappropriates, or otherwise violates any third-party rights, including the outputs or results of any products or services using the Llama Materials
   	g. Create, generate, or facilitate the creation of malicious code, malware, computer viruses or do anything else that could disable, overburden, interfere with or impair the proper working, integrity, operation or appearance of a website or computer system 

2. Engage in, promote, incite, facilitate, or assist in the planning or development of activities that present a risk of death or bodily harm to individuals, including use of Meta Llama 3 related to the following:
   	a. Military, warfare, nuclear industries or applications, espionage, use for materials or activities that are subject to the International Traffic Arms Regulations (ITAR) maintained by the United States Department of State
   	b. Guns and illegal weapons (including weapon development)
   	c. Illegal drugs and regulated/controlled substances
   	d. Operation of critical infrastructure, transportation technologies, or heavy machinery
   	e. Self-harm or harm to others, including suicide, cutting, and eating disorders
   	f. Any content intended to incite or promote violence, abuse, or any infliction of bodily harm to an individual

3. Intentionally deceive or mislead others, including use of Meta Llama 3 related to the following:
   	a. Generating, promoting, or furthering fraud or the creation or promotion of disinformation
   	b. Generating, promoting, or furthering defamatory content, including the creation of defamatory statements, images, or other content
   	c. Generating, promoting, or further distributing spam
   	d. Impersonating another individual without consent, authorization, or legal right
   	e. Representing that the use of Meta Llama 3 or outputs are human-generated
   	f. Generating or facilitating false online engagement, including fake reviews and other means of fake online engagement 
   	g. Fail to appropriately disclose to end users any known dangers of your AI system 

Please report any violation of this Policy, software “bug,” or other problems that could lead to a violation of this Policy through one of the following means:
   	* Reporting issues with the model: https://github.com/meta-llama/llama3
   	* Reporting risky content generated by the model: developers.facebook.com/llama_output_feedback
   	* Reporting bugs and security concerns: facebook.com/whitehat/info
   	* Reporting violations of the Acceptable Use Policy or unlicensed uses of Meta Llama 3: LlamaUseReport@meta.com

```

### Model card: License section (verbatim)

```text
This project utilizes certain datasets and checkpoints that are subject to their respective original licenses. Users must comply with all terms and conditions of these original licenses.including but not limited to  Llama3 and SigLIP. Meta Llama 3 is licensed under the [Meta Llama 3 Community License](https://llama.meta.com/llama3/license/), Copyright © Meta Platforms, Inc. All Rights Reserved. And [MIT LICENSE](https://www.apache.org/licenses/LICENSE-2.0) for Florence2 model. The project itself is licensed under the [Apache LICENSE 2.0](https://www.apache.org/licenses/LICENSE-2.0) .
```

## Family `yifanzhang114/slime-llama3`

- Representative repo: https://huggingface.co/yifanzhang114/SliME-Llama3-8B (44 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

### Model card: License section (verbatim)

```text
Llama 3 is licensed under the LLAMA 3 Community License, 
Copyright (c) Meta Platforms, Inc. All Rights Reserved.

**Where to send questions or comments about the model:**
https://github.com/yfzhang114/SliME/issues
```

## Family `caskcsg/llama-3`

- Representative repo: https://huggingface.co/caskcsg/Llama-3-8B-NExtLong-512K-Instruct (11 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

### `LICENSE` (verbatim)
Source: https://huggingface.co/caskcsg/Llama-3-8B-NExtLong-512K-Instruct/blob/main/LICENSE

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

## Family `jcorners/ingot`

- Representative repo: https://huggingface.co/JCorners/Ingot-8B-R3 (0 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: https://voxell.ai/forge
- Gated: yes

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `literal-labs/whittle`

- Representative repo: https://huggingface.co/literal-labs/whittle-9b (0 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: LICENSE.md
- Gated: yes

### `LICENSE-Qwen3.5.txt`: NOT FETCHED (gated or missing; set HF_TOKEN and accept the terms)
Link: https://huggingface.co/literal-labs/whittle-9b/blob/main/LICENSE-Qwen3.5.txt

### `LICENSE.md` (verbatim, truncated)
Source: https://huggingface.co/literal-labs/whittle-9b/blob/main/LICENSE.md

```text
# Literal Labs Non-Production Licence

**Licence version 1.0 – issued 1 December 2026**

## 1. Definitions

“**Acceptable Use Policy**” means Literal Labs’ acceptable use of AI policy available at https\://www\.literal-labs.ai/about/acceptable-use-of-ai-policy.html, as updated by Literal Labs from time to time.

“**Agreement**” means this licence agreement governing the access, use, and Distribution of the Models and Derivatives.

“**Derivative**” means (except for Outputs) any: (a) modified version of the Model (including any customised or fine-tuned version); (b) work based on the Model; (c) any other derivative work of the Model; or (d) artificial-intelligence or machine-learning model trained, fine-tuned, or distilled using Intermediate Values to replicate or transfer the capabilities of a Model or Derivative and intended to serve as a substitute for it in performing substantially the same functions.

“**Distribution**”, “**Distributing**”, “**Distribute**”, or “**Distributed**” means providing or making available, by any means, a copy of the Models and/or the Derivatives, subject to Section 4\.

“**Intermediate Values**” means activations, logits, embeddings, gradients, attention maps, and other intermediate values or representations generated by, computed from, or extracted from any Model or Derivative in connection with its operation, testing, evaluation, or modification, whether or not exposed or returned as intended results.

“**Literal Labs**”, “**We**”, “**Our**”, or “**Us**” means LITERAL LABS LTD, a company registered in England and Wales under company number 14746541, whose registered office is at 3rd Floor Maybrook House, 27-35 Grainger Street, Newcastle upon Tyne NE1 5JE, United Kingdom.

“**Model**” means the artificial intelligence model(s) and all associated software to which this Agreement is attached or with which it is otherwise made available by Literal Labs under this Agreement, including, to the extent supplied as part of the relevant release, model weights, parameters, checkpoints, algorithms, source code and object code (including inference code, evaluation code, and, if applicable, fine-tuning code), any other associated elements, and any technical documentation, manuals, and instructions for their use and operation, but excluding Literal Labs’ underlying model-production or training process and Literal Labs’ proprietary platform known at the date of this Agreement as ModelMill.

“**Non-Production Environment**” means any setting, use case, or application of the Models or Derivatives in which: (a) use is specifically and solely for research, testing, internal evaluation, or non-commercial development activity regarding the Model and/or Derivative prior to the same being placed on any market or put into service; (b) commercial exploitation and any activity intended to generate revenue are expressly excluded (but, for clarity, internal business evaluation is permitted under Section 4.2); (c) use is never in any real-world conditions; and (d) direct interactions with or impacts on third-party end users are expressly excluded.

“**Outputs**” means any content generated by the Models or the Derivatives in response to prompts, instructions, or other inputs entered by You. Outputs do not include Models, Derivatives (including fine-tuned versions of Models), any components of either (including weights or parameters), or Intermediate Values.

“**User Data**” means code, data, information, files, materials, inputs, and other content supplied or used by You or on Your behalf in connection with the Models or Derivatives.

“**You**” or “**Your**” means the individual or entity entering into this Agreement with Literal Labs (and, to the extent that You are an entity, any individual engaged or employed by You to use the Models and/or Derivatives on Your behalf).

## 2. Scope and acceptance

**2.1. Scope of the Agreement.** Except to the extent that Your use, modification, or Distribution of a Model or Derivative, or Your use, copying, or sharing of Intermediate Values is expressly governed by a Commercial Agreement (as defined below) in force between You and Literal Labs, this Agreement applies to any such activities, regardless of the source from which You obtained the relevant Model, Derivative, or Intermediate Values. This Agreement does not permit commercial use, other than internal business evaluation permitted under Section 4.2, or use in real-world environments of any Model, Derivative, or Intermediate Values. You must contact Literal Labs and enter into a separate written agreement with Literal Labs expressly permitting any such use not permitted by this Agreement (a “**Commercial Agreement**”) before commencing that use. Entering into a Commercial Agreement does not affect any rights, remedies, obligations, or liabilities accrued under this Agreement before that Commercial Agreement takes effect.

**2.2. Acceptance.** By accessing, using, modifying, or Distributing a Model, by creating, using, or Distributing a Derivative of the Model, or by accessing, using, copying, or sharing Intermediate Values, You agree to be bound by this Agreement. You represent and warrant that You have legal capacity to enter into this Agreement. If You accept this Agreement on behalf of Your employer or another person or entity, You warrant and represent that You have the authority to act and accept this Agreement on their behalf. You must ensure that anyone acting on Your behalf in connection with this Agreement complies with it, and You are responsible for their acts and omissions as if they were Your own.

## 3. Licence

**3.1. Grant of rights.** Subject to the terms of this Agreement, Literal Labs grants to You a revocable, non-exclusive, royalty-free, non-sublicensable, non-transferable, and limited licence to use, copy, modify, and Distribute the Model and any Derivatives made by or for Literal Labs, and to create Derivatives of the Model.

**3.2. Distribution of Model and Derivatives made by or for Literal Labs.** Subject to Section 4 below, You may Distribute copies of the Model and/or Derivatives made by or for Literal Labs, under the following conditions:

- You must make available a copy of this Agreement to third-party recipients of the Models and/or Derivatives made by or for Literal Labs that You Distribute. Rights to use those Models and/or Derivatives will be granted directly by Literal Labs to those third-party recipients under this Agreement; and

- You must retain in all copies of the Models the following attribution notice within a “Notice” text file distributed as part of such copies: “Licensed by Literal Labs under the Literal Labs Non-Production Licence (version 1.0)”.

**3.3. Distribution of Derivatives made by or for You.** You are not required to publish or otherwise Distribute Derivatives made by or for You. Subject to Section 4, You may Distribute any such Derivatives, provided that:

- You grant to each third-party recipient a licence to Your rights in those Derivatives on the same terms as the licence granted by Literal Labs under this Agreement and provide each recipient with a copy of this Agreement in a licence file, which You must include in each published repository and with every copy of those Derivatives that You Distribute. The use and modification of the underlying Model and/or Derivatives made by or for Literal Labs remain governed by this Agreement;

- You include in any such Derivatives made by or for You prominent notices stating that You modified the relevant Model, as well as a “Notice” text file containing the attribution notice specified in Section 3.2 in each published repository and with every copy of those Derivatives that You Distribute;

- You do not Distribute any such Derivatives for commercial gain or in return for monetary consideration; and

- You do not impose, on any third-party recipients of those Derivatives, terms relating to Derivatives made by or for You that: (a) restrict those recipients’ rights under this Agreement to use the Model or any Derivatives made by or for Literal Labs; or (b) conflict with this Agreement.

## 4. Restrictions

**4.1. Misrepresentation.** You must not misrepresent or imply, by any means, that any of the Derivatives made by or for You and/or modified versions of the Model You Distribute under Your name and responsibility is an official product of Literal Labs or has been endorsed, approved, or validated by Literal Labs, unless You are expressly authorised by Us to do so in writing.

**4.2. Usage limitation.**

- You must only use the Models and Derivatives (whether or not created by Literal Labs) for non-commercial development, testing, research, or internal evaluation purposes in Non-Production Environments (and, for clarity, never in any real-world conditions or, except for internal business evaluation as described in this paragraph, for commercial gain or exploitation). Internal evaluation by a business solely to assess the capabilities or suitability of the Models or Derivatives for potential future procurement or separately licensed commercial use is permitted, notwithstanding that business’s commercial objectives, provided it meets the other requirements of a Non-Production Environment. This exception does not permit production deployment, use in real-world conditions, or providing products or services to third parties;

- Subject to the foregoing, You must not supply the Models or Derivatives to a third party in the course of a commercial activity, whether in return for payment or free of charge, in any medium or form, including through a hosted or managed service (for example, SaaS or cloud instances), or behind a software layer;

- You must not: (a) circumvent any applicable licence, access, or usage restrictions, protective measures, or safety mitigations, or work around any technical limitations in the Models or Derivatives that restrict how they may be used; (b) remove, minimise, obscure, block, or modify any copyright, trade mark, licence, attribution, or other proprietary notices of Literal Labs or its licensors or suppliers in the Models or Derivatives; (c) use the Models, Derivatives, or Outputs in any way that is against the law or to create or propagate malware; (d) except as expressly permitted by this Agreement, share, publish, Distribute, lease, or otherwise make available the Models or Derivatives to any third party, whether as a stand-alone offering or otherwise; (e) assign or transfer this Agreement or any rights granted to You under it to any third party without Literal Labs' prior express written permission; (f) reverse-engineer, decompile, or disassemble the Models or Derivatives or any part of them, or otherwise attempt to derive their source code, except (i) solely for research permitted by this Agreement, but never for commercial exploitation or creating products or services that directly compete with Literal Labs’ business, (ii) in respect only of the relevant open-source components, to the extent permitted by the applicable third-party licences governing those components, or (iii) to the extent that the restriction cannot lawfully be imposed under applicable law; or (g) use any Model, Derivative, Output, or Intermediate Values as training material or otherwise to replicate or transfer the capabilities of a Model or Derivative into another artificial-intelligence or machine-learning model intended to serve (whether for commercial or non-commercial purposes, including research and development activities) as a substitute for that Model or Derivative in performing substantially the same functions, including through training, fine-tuning, distillation, or synthetic training data; and

- You must comply with the Acceptable Use Policy, incorporated into this Agreement with these adaptations: (a) “Software” means the Models and Derivatives; (b) “Agreement”, “User Data”, and “Outputs” have the meanings given in this Agreement; (c) DPA references apply only to a data protection addendum expressly agreed between You and Us that applies to the relevant processing; (d) the “EU AI Act” paragraph is replaced by: “You must not use the Models, Derivatives, or Outputs: (i) for activities prohibited by Article 5 of Regulation (EU) 2024/1689 (the “**EU AI Act**”); or (ii) except as expressly agreed with Us in a separate, legally binding written agreement, for any military, defence, or national security purpose or for any activity outside Non-Production Environments falling within the scope of Article 6 or Annex III of the EU AI Act”; and (e) the “Updates to this AUP” paragraph is replaced by: “We may update this AUP by publishing the updated version at the website address specified in the definition of Acceptable Use Policy. You must check it regularly. Changes take effect 30 calendar days after publication, without individual notification. Your continued access to or use of the Models or Derivatives after that date constitutes acceptance of the updated AUP”. Despite the AUP, You may conduct research and benchmarking otherwise permitted by this Agreement and publish the methods, results, analyses, and comments without Our prior consent. You may use and copy Intermediate Values only for research, testing, internal evaluation, or non-commercial development otherwise permitted by this Agreement in Non-Production Environments, and may publish the results of such research, testing, and internal evaluation, provided this does not expose or divulge the Intermediate Values in raw form. You must make a copy of the applicable version of this Agreement available to recipients of Derivatives, either directly or through an accessible link, and include a prominent notice that their use is subject to this Agreement. Any publication that also includes a Model or Derivative, or a component of either, remains subject to Section 3\. The AUP’s restrictions on load or security testing and automated data extraction do not prevent such permitted activities on local copies of the Models or Derivatives in Your possession or control (but this does not authorise unauthorised access to, or interference with, Our or any third party’s systems, services, or infrastructure, prohibited circumvention, or infringement of third-party rights). The AUP’s words “or disparage” do not apply. In any conflict with the AUP, the other terms of this Agreement prevail.

**4.3. Audit and inspection.** You must allow and procure access for Us and Our authorised representatives to the relevant systems on which any Model or Derivative is, or We reasonably believe may be, installed, integrated, or used, to the extent necessary to verify compliance with this Agreement by You and any individuals acting on Your behalf (and, if You are a business, then You must extend such right of access to Your premises, equipment, and hardware). Any such audit or inspection will be undertaken by remote access (or, if You are a business, physical attendance at the relevant premises) at reasonable times. You must, at Your own cost, provide reasonable assistance and cooperation to Us and Our authorised representatives. If any such audit or inspection identifies unauthorised use of any Model or Derivative or other non-compliance with this Agreement, You must, in addition to and without affecting Our other rights and remedies: (a) take all steps reasonably necessary to remedy that unauthorised use or non-compliance within 30 calendar days of Our request; and (b) on first demand fully reimburse Us for Our costs incurred in conducting the audit or inspection. That remediation period does not authorise any continued breach of this Agreement or limit Our termination rights.

**4.4. Additional permissions.** If You wish to use a Model or a Derivative for any purpose not expressly authorised under this Agreement (including, without limitation, commercial exploitation), You must request a licence from Literal Labs at [service@literal-labs.ai](mailto:service@literal-labs.ai). Literal Labs may grant the licence in its sole and absolute discretion, but makes no representation that it will do so.

## 5. Intellectual property

**5.1. Reservation of rights.** All intellectual property rights, title, and interest in and to the Models remain owned by Literal Labs or, as applicable, its licensors. Except for the rights and licences expressly granted to You under this Agreement, You acquire no right, title, or interest in or to any Model or any part of it. Literal Labs and its licensors reserve all rights not expressly granted to You. We do not sell any part of any Model to You under this Agreement. Third-party components or materials included in the Models or Derivatives remain subject to their applicable third-party licences and notices. Nothing in this Agreement limits rights or imposes additional conditions in respect of those components or materials where doing so would conflict with those licences. This does not grant rights in separate Literal Labs materials not covered by those licences. Nothing in this Agreement transfers ownership of Your modifications or Derivatives to Us; Our and Our licensors’ rights in the underlying Models remain unaffected.

**5.2. Trade marks.** No trade mark licences are granted under this Agreement, and in connection with the Models, You may not use any name or mark owned by or associated with Literal Labs or any of its affiliates, except (i) as required for reasonable and customary use in describing and Distributing the Models and Derivatives made by or for Literal Labs and (ii) for attribution purposes as required by this Agreement.

**5.3. Outputs and Intermediate Values.** We claim no ownership rights in and to the Outputs. You are solely responsible for the Outputs You generate and their subsequent uses in accordance with this Agreement. You must exercise independent judgement when reviewing any Outputs and are solely responsible for any decisions that You make using the Models or Derivatives. Outputs are only for the purposes permitted by Section 4.2 and must not be relied upon in any live or production setting. Outputs may be inaccurate, erroneous, objectionable, derogatory, inappropriate, offensive, or otherwise unsuitable for Your intended purpose. There is no human involvement in generating Outputs to verify their accuracy, quality, or fitness for any particular use, reliance, or consumption. Outputs and how they are generated do not reflect Our views and are not endorsed or approved by Us. We do not guarantee that any information in an Output is accurate, complete, up to date, or applicable to Your or anyone else's needs. Subject to the first sentence of Section 6.1 and to the fullest extent permitted by applicable law, use of that information is solely at Your own risk, and We accept no responsibility for Your decisions after receiving or reviewing Outputs or Your interpretation of Outputs and exclude Our liability for any consequences of Your acts, omissions, or delays and any errors, omissions, or inaccuracies in Outputs.

**5.4. Derivatives.** Any Derivatives made by or for You are subject to the restrictions in Section 4\.

**5.5. Feedback.** You are encouraged to send feedback, suggestions, error reports, and evaluation or benchmark results concerning the Models or Derivatives ("**Feedback**") to Us at [service@literal-labs.ai](mailto:service@literal-labs.ai). Feedback is voluntary and is not a condition of Your rights under this Agreement. We may use any Feedback provided by You without limitation as to time, territory, or exploitation method (including for the commercialisation of Our products and services and use in Our marketing materials) and without further compensation to You. If You are an entity, You also authorise Us to identify You by Your business name as a user of the Models in Our publicity and marketing materials, provided that We do not imply Your endorsement.

## 6. Liability

**6.1. LIMITATION OF LIABILITY.** NOTHING IN THIS AGREEMENT WILL LIMIT OR EXCLUDE LIABILITY FOR (I) DEATH OR PERSONAL INJURY CAUSED BY NEGLIGENCE; (II) FRAUD OR FRAUDULENT MISREPRESENTATION; OR (III) ANY MATTER IN RESPECT OF WHICH IT WOULD BE UNLAWFUL TO EXCLUDE OR RESTRICT LIABILITY. SUBJECT TO THE FOREGOING, IN NO EVENT, UNLESS AGREED TO IN WRITING, WILL LITERAL LABS BE LIABLE TO YOU FOR ANY INDIRECT, SPECIAL, INCIDENTAL, CONSEQUENTIAL, PUNITIVE, OR EXEMPLARY LOSSES, LIABILITIES, OR DAMAGES OF ANY CHARACTER ARISING AS A RESULT OF THIS AGREEMENT OR OUT OF THE USE OR INABILITY TO USE THE MODELS, DERIVATIVES, INTERMEDIATE VALUES, OR OUTPUTS, OR ANY DIRECT OR INDIRECT LOSSES, LIABILITIES, OR DAMAGES FOR LOSS OF OR DAMAGE TO DATA (INCLUDING USER DATA AND OUTPUTS), SOFTWARE, OR INFORMATION, LOSS OF OR DAMAGE TO GOODWILL, PROFIT, SALES, SAVINGS, BUSINESS, OPPORTUNITY, REVENUE, TURNOVER, AGREEMENTS, OR REPUTATION, WASTED COSTS OR EXPENDITURE (INCLUDING MANAGEMENT TIME), LOSS OF USE OR CORRUPTION OF SOFTWARE, DATA, OR INFORMATION, WORK STOPPAGE, COMPUTER FAILURE OR MALFUNCTION, OR ANY DAMAGE CAUSED BY MALWARE OR SECURITY BREACHES, EVEN IF LITERAL LABS HAS BEEN ADVISED OF THE POSSIBILITY OF SUCH DAMAGES.

SUBJECT TO THE FIRST SENTENCE OF THIS SECTION 6.1, LITERAL LABS WILL HAVE NO LIABILITY WHATSOEVER, HOWSOEVER ARISING, WHETHER IN CONTRACT, TORT (INCLUDING NEGLIGENCE), OR OTHERWISE, FOR ANY DIRECT OR INDIRECT LOSSES ARISING OUT OF THE LAWFUL TERMINATION OF THIS AGREEMENT OR ANY LOSSES, LIABILITIES, COSTS, CLAIMS, DAMAGES, OR EXPENSES ARISING DIRECTLY OR INDIRECTLY OUT OF YOUR ACCESS TO OR USE OF THE MODELS, DERIVATIVES, INTERMEDIATE VALUES, OR OUTPUTS IN A LIVE ENVIRONMENT OR OTHERWISE IN BREACH OF THIS AGREEMENT. LITERAL LABS WILL HAVE NO LIABILITY FOR ANY DELAY OR FAILURE TO PERFORM ANY OF ITS OBLIGATIONS CAUSED BY EVENTS OUTSIDE ITS REASONABLE CONTROL.

SUBJECT TO THE FIRST SENTENCE OF THIS SECTION 6.1, LITERAL LABS' TOTAL LIABILITY FOR ANY LOSSES, COSTS, CLAIMS, EXPENSES, OR DAMAGES RESULTING FROM ANY CLAIM ARISING OUT OF OR RELATING TO THIS AGREEMENT, INCLUDING BUT NOT LIMITED TO LIABILITY IN CONTRACT, TORT (INCLUDING NEGLIGENCE), BREACH OF STATUTORY DUTY, MISREPRESENTATION, RESTITUTION, OR OTHERWISE, WILL NOT IN THE AGGREGATE EXCEED £1,000 GBP.

**6.2. DISCLAIMER.** UNLESS REQUIRED BY APPLICABLE LAW OR AGREED TO IN WRITING, THE MODELS, DERIVATIVES, INTERMEDIATE VALUES, AND OUTPUTS ARE PROVIDED ON AN "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, EITHER EXPRESS OR IMPLIED, INCLUDING, WITHOUT LIMITATION, ANY WARRANTIES OR CONDITIONS OF TITLE, ACCURACY, NON-INFRINGEMENT, MERCHANTABILITY, OR FITNESS FOR A PARTICULAR PURPOSE. LITERAL LABS DOES NOT REPRESENT OR WARRANT THAT THE MODELS AND DERIVATIVES WILL BE ERROR-FREE, MEET YOUR OR ANY THIRD PARTY’S REQUIREMENTS, BE SECURE, OR ALLOW YOU OR ANY THIRD PARTY TO ACHIEVE ANY KIND OF RESULT OR GENERATE ANY KIND OF CONTENT. YOU ARE SOLELY RESPONSIBLE FOR DETERMINING THE APPROPRIATENESS OF USING OR DISTRIBUTING THE MODELS AND DERIVATIVES OR USING OR SHARING OUTPUTS AND INTERMEDIATE VALUES AND ASSUME ANY RISKS ASSOCIATED WITH YOUR EXERCISE OF RIGHTS UNDER THIS AGREEMENT.

**6.3. INDEMNIFICATION.** TO THE FULLEST EXTENT PERMITTED BY APPLICABLE LAWS, YOU AGREE ON FIRST DEMAND TO FULLY INDEMNIFY AND HOLD HARMLESS LITERAL LABS AND KEEP LITERAL LABS FULLY INDEMNIFIED FROM AND AGAINST ANY CLAIMS, DAMAGES, LOSSES, COSTS, EXPENSES, OR LIABILITIES ARISING DIRECTLY OR INDIRECTLY OUT OF OR RELATED TO (i) YOUR USE OR DISTRIBUTION OF THE MODELS AND DERIVATIVES, YOUR USE OR SHARING OF OUTPUTS OR INTERMEDIATE VALUES, OR ANY BREACH BY YOU OF SECTIONS 3 OR 4; OR (ii) ANY THIRD-PARTY CLAIM THAT ANY USER DATA VIOLATES OR INFRINGES ANYONE'S RIGHTS, INCLUDING WITHOUT LIMITATION ANY INTELLECTUAL PROPERTY RIGHTS.

## 7. Trade sanctions and export control compliance

7.1. **Compliance**. You must comply with all applicable laws, rules, and regulations in connection with the Models and Derivatives (or any part of them) and Your activities under this Agreement. The Models, Derivatives, and Your activities under this Agreement are subject to applicable import, export, re-export, transfer, use, and economic or trade sanctions laws, regulations, restrictions, and embargoes. You must comply with all such requirements of any jurisdiction applicable to You, Literal Labs, or the relevant transaction. You are responsible, at Your own expense, for obtaining and maintaining all licences, consents, and authorisations required for Your activities before undertaking them. You must not directly or indirectly export, re-export, transfer, Distribute, make available, access, or use any Model or Derivative (or any part of them), or permit anyone else to do so, in breach of those requirements, including for any prohibited destination, recipient, or end use.

**7.2. Eligibility.** You represent and warrant, on accepting this Agreement and throughout its duration, that You are not prohibited or restricted under applicable export-control or sanctions requirement
```

### `NOTICE`: NOT FETCHED (gated or missing; set HF_TOKEN and accept the terms)
Link: https://huggingface.co/literal-labs/whittle-9b/blob/main/NOTICE

### Model card: License section (verbatim)

```text
Model weights: the [Literal Labs Non-Production Licence (version 1.0)](LICENSE.md); the latest version is always at [literal-labs.ai/about/non-production-licence.html](https://www.literal-labs.ai/about/non-production-licence.html). For any other use, contact [service@literal-labs.ai](mailto:service@literal-labs.ai). [NOTICE](NOTICE) carries the licence's attribution line and Qwen3.5-9B's Apache-2.0 notice.

whittle-engine is released under the Literal Labs Non-Production Licence (version 1.0); parts derived from llama.cpp are under its MIT licence. Whittle 9B is built from [Qwen/Qwen3.5-9B](https://huggingface.co/Qwen/Qwen3.5-9B), released under Apache-2.0.
```

