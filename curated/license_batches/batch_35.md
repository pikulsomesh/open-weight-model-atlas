# License batch 35 (2026-12-23)

> For each model family below, classify into tiers A-E per 03_license_tiers.md (strict policy: debatable cases take the more conservative tier with a treatment_note). For each, output YAML: family, license_name, tier, conditions (list: mau_cap, attribution, naming_restriction, aup, maas_restriction, region_exclusion, output_use_restriction, copyleft_scope, non_commercial), the verbatim clause (<= 2 sentences) driving each condition, effective use-case verdicts (internal_tool, saas, on_device, finetune_redistribute, api_resale: allowed / conditional / prohibited / unclear), treatment_note, and confidence. Mark anything ambiguous E.

## Family `sentence-transformers/msmarco-minilm-l6-cos-v5`

- Representative repo: https://huggingface.co/sentence-transformers/msmarco-MiniLM-L6-cos-v5 (10,969 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `supertone/supertonic-2`

- Representative repo: https://huggingface.co/Supertone/supertonic-2 (10,968 downloads)
- Other repos: none
- HF license tags in family: openrail
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

### `LICENSE` (verbatim)
Source: https://huggingface.co/Supertone/supertonic-2/blob/main/LICENSE

```text
BigScience Open RAIL-M License
dated August 18, 2022

Section I: PREAMBLE

This Open RAIL-M License was created by BigScience, a collaborative open innovation project aimed at
the responsible development and use of large multilingual datasets and Large Language Models
(“LLMs”). While a similar license was originally designed for the BLOOM model, we decided to adapt it
and create this license in order to propose a general open and responsible license applicable to other
machine learning based AI models (e.g. multimodal generative models).
In short, this license strives for both the open and responsible downstream use of the accompanying
model. When it comes to the open character, we took inspiration from open source permissive licenses
regarding the grant of IP rights. Referring to the downstream responsible use, we added use-based
restrictions not permitting the use of the Model in very specific scenarios, in order for the licensor to be
able to enforce the license in case potential misuses of the Model may occur. Even though downstream
derivative versions of the model could be released under different licensing terms, the latter will always
have to include - at minimum - the same use-based restrictions as the ones in the original license (this
license).
The development and use of artificial intelligence (“AI”), does not come without concerns. The world has
witnessed how AI techniques may, in some instances, become risky for the public in general. These risks
come in many forms, from racial discrimination to the misuse of sensitive information.
BigScience believes in the intersection between open and responsible AI development; thus, this License
aims to strike a balance between both in order to enable responsible open-science in the field of AI.
This License governs the use of the model (and its derivatives) and is informed by the model card
associated with the model.

NOW THEREFORE, You and Licensor agree as follows:

1. Definitions
(a) "License" means the terms and conditions for use, reproduction, and Distribution as defined in
this document.
(b) “Data” means a collection of information and/or content extracted from the dataset used with the
Model, including to train, pretrain, or otherwise evaluate the Model. The Data is not licensed under
this License.
(c)“Output” means the results of operating a Model as embodied in informational content resulting
therefrom.
(d)“Model” means any accompanying machine-learning based assemblies (including checkpoints),
consisting of learnt weights, parameters (including optimizer states), corresponding to the model
architecture as embodied in the Complementary Material, that have been trained or tuned, in whole or
in part on the Data, using the Complementary Material.
(e) “Derivatives of the Model” means all modifications to the Model, works based on the Model, or any
other model which is created or initialized by transfer of patterns of the weights, parameters,
activations or output of the Model, to the other model, in order to cause the other model to perform
similarly to the Model, including - but not limited to - distillation methods entailing the use of
intermediate data representations or methods based on the generation of synthetic data by the Model
for training the other model.
(f)“Complementary Material” means the accompanying source code and scripts used to define,
run, load, benchmark or evaluate the Model, and used to prepare data for training or evaluation, if
any. This includes any accompanying documentation, tutorials, examples, etc, if any.
(g) “Distribution” means any transmission, reproduction, publication or other sharing of the Model or
Derivatives of the Model to a third party, including providing the Model as a hosted service made
available by electronic or other remote means - e.g. API-based or web access.
(h) “Licensor” means the copyright owner or entity authorized by the copyright owner that is
granting the License, including the persons or entities that may have rights in the Model and/or
distributing the Model.
(i) "You" (or "Your") means an individual or Legal Entity exercising permissions granted by this
License and/or making use of the Model for whichever purpose and in any field of use, including
usage of the Model in an end-use application - e.g. chatbot, translator, image generator.
(j) “Third Parties” means individuals or legal entities that are not under common control with
Licensor or You.
(k) "Contribution" means any work of authorship, including the original version of the Model and
any modifications or additions to that Model or Derivatives of the Model thereof, that is
intentionally submitted to Licensor for inclusion in the Model by the copyright owner or by an
individual or Legal Entity authorized to submit on behalf of the copyright owner. For the
purposes of this definition,
“submitted” means any form of electronic, verbal, or written
communication sent to the Licensor or its representatives, including but not limited to
communication on electronic mailing lists, source code control systems, and issue tracking
systems that are managed by, or on behalf of, the Licensor for the purpose of discussing and
improving the Model, but excluding communication that is conspicuously marked or otherwise
designated in writing by the copyright owner as "Not a Contribution."
(l) "Contributor" means Licensor and any individual or Legal Entity on behalf of whom a
Contribution has been received by Licensor and subsequently incorporated within the Model.


Section II: INTELLECTUAL PROPERTY RIGHTS

Both copyright and patent grants apply to the Model, Derivatives of the Model and Complementary
Material. The Model and Derivatives of the Model are subject to additional terms as described in Section III.

2. Grant of Copyright License. Subject to the terms and conditions of this License, each Contributor
hereby grants to You a perpetual, worldwide, non-exclusive, no-charge, royalty-free, irrevocable copyright license to reproduce, prepare, publicly display, publicly perform, sublicense, and distribute the
Complementary Material, the Model, and Derivatives of the Model.

3. Grant of Patent License. Subject to the terms and conditions of this License and where and as
applicable, each Contributor hereby grants to You a perpetual, worldwide, non-exclusive, no-charge,
royalty-free, irrevocable (except as stated in this paragraph) patent license to make, have made, use, offer
to sell, sell, import, and otherwise transfer the Model and the Complementary Material, where such
license applies only to those patent claims licensable by such Contributor that are necessarily infringed by
their Contribution(s) alone or by combination of their Contribution(s) with the Model to which such
Contribution(s) was submitted. If You institute patent litigation against any entity (including a cross-claim
or counterclaim in a lawsuit) alleging that the Model and/or Complementary Material or a Contribution
incorporated within the Model and/or Complementary Material constitutes direct or contributory patent
infringement, then any patent licenses granted to You under this License for the Model and/or Work shall
terminate as of the date such litigation is asserted or filed.
Section III: CONDITIONS OF USAGE, DISTRIBUTION AND REDISTRIBUTION

4. Distribution and Redistribution. You may host for Third Party remote access purposes (e.g.
software-as-a-service), reproduce and distribute copies of the Model or Derivatives of the Model thereof
in any medium, with or without modifications, provided that You meet the following conditions:

a. Use-based restrictions as referenced in paragraph 5 MUST be included as an enforceable provision
by You in any type of legal agreement (e.g. a license) governing the use and/or distribution of the
Model or Derivatives of the Model, and You shall give notice to subsequent users You Distribute to,
that the Model or Derivatives of the Model are subject to paragraph 5. This provision does not apply
to the use of Complementary Material.

b. You must give any Third Party recipients of the Model or Derivatives of the Model a copy of this
License;

c. You must cause any modified files to carry prominent notices stating that You changed the files;

d. You must retain all copyright, patent, trademark, and attribution notices excluding those notices
that do not pertain to any part of the Model, Derivatives of the Model.
You may add Your own copyright statement to Your modifications and may provide additional or
different license terms and conditions - respecting paragraph 4.a.
- for use, reproduction, or Distribution
of Your modifications, or for any such Derivatives of the Model as a whole, provided Your use,
reproduction, and Distribution of the Model otherwise complies with the conditions stated in this License.

5. Use-based restrictions. The restrictions set forth in Attachment A are considered Use-based restrictions.
Therefore You cannot use the Model and the Derivatives of the Model for the specified restricted uses. You
may use the Model subject to this License, including only for lawful purposes and in accordance with the
License. Use may include creating any content with, finetuning, updating, running, training, evaluating and/or
reparametrizing the Model. You shall require all of Your users who use the Model or a Derivative of the Model
to comply with the terms of this paragraph (paragraph 5).

6. The Output You Generate. Except as set forth herein, Licensor claims no rights in the Output You
generate using the Model. You are accountable for the Output you generate and its subsequent uses. No
use of the output can contravene any provision as stated in the License.

Section IV: OTHER PROVISIONS

7. Updates and Runtime Restrictions. To the maximum extent permitted by law, Licensor reserves the
right to restrict (remotely or otherwise) usage of the Model in violation of this License, update the Model
through electronic means, or modify the Output of the Model based on updates. You shall undertake
reasonable efforts to use the latest version of the Model.

8. Trademarks and related. Nothing in this License permits You to make use of Licensors’ trademarks,
trade names, logos or to otherwise suggest endorsement or misrepresent the relationship between the
parties; and any rights not expressly granted herein are reserved by the Licensors.

9. Disclaimer of Warranty. Unless required by applicable law or agreed to in writing, Licensor provides
the Model and the Complementary Material (and each Contributor provides its Contributions) on an "AS
IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied,
including, without limitation, any warranties or conditions of TITLE, NON-INFRINGEMENT,
MERCHANTABILITY , or FITNESS FOR A PARTICULAR PURPOSE. You are solely responsible for
determining the appropriateness of using or redistributing the Model, Derivatives of the Model, and the
Complementary Material and assume any risks associated with Your exercise of permissions under this
License.

10. Limitation of Liability. In no event and under no legal theory, whether in tort (including negligence),
contract, or otherwise, unless required by applicable law (such as deliberate and grossly negligent acts) or
agreed to in writing, shall any Contributor be liable to You for damages, including any direct, indirect,
special, incidental, or consequential damages of any character arising as a result of this License or out of
the use or inability to use the Model and the Complementary Material (including but not limited to
damages for loss of goodwill, work stoppage, computer failure or malfunction, or any and all other
commercial damages or losses), even if such Contributor has been advised of the possibility of such
damages.

11. Accepting Warranty or Additional Liability. While redistributing the Model, Derivatives of the
Model and the Complementary Material thereof, You may choose to offer, and charge a fee for, acceptance
of support, warranty, indemnity, or other liability obligations and/or rights consistent with this License.
However, in accepting such obligations, You may act only on Your own behalf and on Your sole
responsibility, not on behalf of any other Contributor, and only if You agree to indemnify, defend, and
hold each Contributor harmless for any liability incurred by, or claims asserted against, such Contributor
by reason of your accepting any such warranty or additional liability.

12. If any provision of this License is held to be invalid, illegal or unenforceable, the remaining
provisions shall be unaffected thereby and remain valid as if such provision had not been set forth herein.

END OF TERMS AND CONDITIONS

Attachment A

Use Restrictions

You agree not to use the Model or Derivatives of the Model:
(a) In any way that violates any applicable national, federal, state, local or international law
or regulation;
(b) For the purpose of exploiting, harming or attempting to exploit or harm minors in any
way;
(c) To generate or disseminate verifiably false information and/or content with the purpose of
harming others;
(d) To generate or disseminate personal identifiable information that can be used to harm an
individual;
(e) To generate or disseminate information and/or content (e.g. images, code, posts, articles),
and place the information and/or content in any context (e.g. bot generating tweets)
without expressly and intelligibly disclaiming that the information and/or content is
machine generated;
(f) To defame, disparage or otherwise harass others;
(g) To impersonate or attempt to impersonate (e.g. deepfakes) others without their consent;
(h) For fully automated decision making that adversely impacts an individual’s legal rights or
otherwise creates or modifies a binding, enforceable obligation;
(i) For any use intended to or which has the effect of discriminating against or harming
individuals or groups based on online or offline social behavior or known or predicted
personal or personality characteristics;
(j) To exploit any of the vulnerabilities of a specific group of persons based on their age,
social, physical or mental characteristics, in order to materially distort the behavior of a
person pertaining to that group in a manner that causes or is likely to cause that person or
another person physical or psychological harm;
(k) For any use intended to or which has the effect of discriminating against individuals or
groups based on legally protected characteristics or categories;
(l) To provide medical advice and medical results interpretation;
(m) To generate or disseminate information for the purpose to be used for administration of
justice, law enforcement, immigration or asylum processes, such as predicting an
individual will commit fraud/crime commitment (e.g. by text profiling, drawing causal
relationships between assertions made in documents, indiscriminate and
arbitrarily-targeted use).

```

### Model card: License section (verbatim)

```text
This project’s sample code is released under the MIT License. - see the [LICENSE](https://github.com/supertone-inc/supertonic?tab=MIT-1-ov-file) for details.

The accompanying model is released under the OpenRAIL-M License. - see the [LICENSE](https://huggingface.co/Supertone/supertonic-2/blob/main/LICENSE) file for details.

This model was trained using PyTorch, which is licensed under the BSD 3-Clause License but is not redistributed with this project. - see the [LICENSE](https://docs.pytorch.org/FBGEMM/general/License.html) for details.

Copyright (c) 2026 Supertone Inc.
```

## Family `uer/gpt2-chinese-cluecorpussmall`

- Representative repo: https://huggingface.co/uer/gpt2-chinese-cluecorpussmall (10,818 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `ghost-x/ghost`

- Representative repo: https://huggingface.co/ghost-x/ghost-8b-beta-1608 (10,655 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: https://ghost-x.org/ghost-open-llms-license
- Gated: no

### `LICENSE` (verbatim)
Source: https://huggingface.co/ghost-x/ghost-8b-beta-1608/blob/main/LICENSE

```text

```

### Model card: License section (verbatim)

```text
The Ghost 8B Beta model is released under the [Ghost Open LLMs LICENSE](https://ghost-x.org/ghost-open-llms-license), [Llama 3 LICENSE](https://huggingface.co/meta-llama/Meta-Llama-3-8B/blob/main/LICENSE).

- For individuals, the model is free to use for personal and research purposes.
- For commercial use of Ghost 8B Beta, it's also free, but please contact us for confirmation. You can email us at "lamhieu.vk [at] gmail.com" with a brief introduction of your project. If possible, include your logo so we can feature it as a case study. We will confirm your permission to use the model. For commercial use as a service, no email confirmation is needed, but we'd appreciate a notification so we can keep track and potentially recommend your services to partners using the model.

Additionally, it would be great if you could mention or credit the model when it benefits your work.
```

## Family `facebook/mask2former-swin-tiny-cityscapes-semantic`

- Representative repo: https://huggingface.co/facebook/mask2former-swin-tiny-cityscapes-semantic (10,627 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `genspi/vidu-s3`

- Representative repo: https://huggingface.co/GensPI/Vidu-S3 (10,624 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: https://huggingface.co/GensPI/Vidu-S3/blob/main/LICENSE
- Gated: no

### `LICENSE` (verbatim)
Source: https://huggingface.co/GensPI/Vidu-S3/blob/main/LICENSE

```text
Vidu S3 Community Model License Agreement
Vidu S3 release data/License date: December 6, 2026

This Vidu S3 Community Model License Agreement (this “Agreement”) is entered into by and between Beijing Shengshu Technology Co., Ltd., a company duly incorporated and existing under the laws of the People's Republic of China (the “Licensor”), and the individual or entity exercising the rights granted under this Agreement (“Licensee”).

By clicking to accept, or by using, reproducing, modifying, distributing, running, or displaying any portion or element of the Vidu S3 Materials, Licensee agrees to be bound by this Agreement.

1. Definitions
For purposes of this Agreement:
1. “Vidu S3” means the artificial intelligence model developed by Licensor and designated as Vidu S3, including the model weights and other components expressly made available by Licensor under this Agreement.
2. “Vidu S3 Materials” means the model weights, source code, inference code, documentation, technical materials, and other materials relating to Vidu S3 that Licensor expressly releases or makes available under this Agreement. For clarity, any component not expressly released by Licensor is excluded from the Vidu S3 Materials.
3. “Derivative Models” means models created by modifying, fine-tuning, adapting, or otherwise developing from Vidu S3 or its model weights. For clarity, a model independently developed without using Vidu S3 Materials or Vidu S3 Outputs to train, distill, or otherwise develop such model shall not be deemed a Derivative Model.
4. “Outputs” means any content, information, or other results generated through the use of Vidu S3.
5. “Affiliate” means an entity that directly or indirectly controls, is controlled by, or is under common control with a party.
6. “Excluded Territories” means the European Union, the United Kingdom, the United States, and the Republic of Korea.
7. “Applicable Territory” means all countries and regions worldwide, excluding the Excluded Territories.
8. “Annual Revenue Threshold” means annual gross revenue exceeding USD 1,000,000 generated by Licensee and its Affiliates from products or services that incorporate, are powered by, or are materially derived from Vidu S3 or any Derivative Model, excluding applicable taxes, refunds, and rebates.

II. Grant of Rights
1. Subject to Licensee's compliance with this Agreement, Licensor grants Licensee a non-exclusive, non-transferable, royalty-free license, during the term of this Agreement, to:
  a. access, download, install, and use Vidu S3 Materials;
  b. reproduce and modify the Vidu S3 Materials;
  c. fine-tune, adapt, and create Derivative Models based on Vidu S3;
  d. use, reproduce, and distribute Outputs generated through the use of Vidu S3; and
  e. use the Vidu S3 Materials and Derivative Models for commercial and non-commercial purposes,
in each case solely within the Applicable Territory and subject to the restrictions set forth in this Agreement.
2. The rights granted under this Agreement include the right to use, reproduce, modify, distribute, sublicense, and commercially exploit the Vidu S3 Materials and Derivative Models within the Applicable Territory, subject to the terms of this Agreement.
3. Notwithstanding the territorial restrictions in this Agreement, including those in Sections V and VIII and Exhibit A, Licensee may exercise rights in an Excluded Territory solely to the extent expressly permitted under separate written authorization issued by Licensor or a party duly authorized by Licensor.
4. No rights are granted to any model components, datasets, source code, or other materials that Licensor has not expressly made available.
5. The accompanying Third-Party Notices (THIRD_PARTY_NOTICES.md) identify the third-party components provided with the Vidu S3 Materials and their applicable upstream license terms. Licensee’s rights and obligations with respect to each such component are governed by its applicable upstream terms.
6. If Licensee or its Affiliates exceed the Annual Revenue Threshold, Licensee must proactively notify Licensor that the threshold has been exceeded and obtain separate written authorization from Licensor before continuing to commercially exploit Vidu S3, any Derivative Model, or any product or service incorporating or powered by them.
7. The license granted under this Agreement does not include any right to use Licensor's trademarks, logos, or other brand assets, except for the attribution expressly permitted or required under this Agreement.

III. Distribution and Redistribution
1. Licensee may reproduce, distribute, publish, or otherwise make available the Vidu S3 Materials or any Derivative Model, in whole or in part, to third parties within the Applicable Territory, provided that Licensee:
  a. provides a copy of this Agreement to each recipient;
  b. ensures that each recipient's use of the Vidu S3 Materials and any Derivative Model is subject to terms no less protective of Licensor than this Agreement;
  c. clearly indicates any modifications made to the Vidu S3 Materials;
  d. retains all copyright, trademark, patent, and other proprietary notices included in the original Vidu S3 Materials; and
  e. includes the following notice in a reasonably accessible location in the distributed materials or accompanying documentation: “This product is based on Vidu S3.”
2. Licensee shall include a copy of this Agreement and any applicable NOTICE file provided by Licensor with each redistribution of the Vidu S3 Materials to Third Parties, other than through Hosted Services.
3. Licensee is encouraged to include the attribution “Powered by Vidu S3” in products or services incorporating Vidu S3, where reasonably practicable.
4. Licensee shall not remove, obscure, or alter any proprietary notices or attribution requirements contained in the Vidu S3 Materials.

IV. Additional Commercial Terms
1. Commercial Use. Licensee may use Vidu S3 and Derivative Models for commercial purposes within the Applicable Territory, subject to this Agreement.
2. Revenue Threshold. If Licensee or its Affiliates exceed the Annual Revenue Threshold, Licensee must proactively notify Licensor that the threshold has been exceeded and obtain separate written authorization from Licensor before continuing any commercial exploitation described in Section II. Licensor may determine the scope, conditions, and applicable fees of such authorization separately.
3. Agency and Resale. Licensee may provide agency, resale, distribution, or other commercialization services relating to Vidu S3 and Derivative Models within the Applicable Territory, provided that Licensee ensures that its customers, distributors, agents, and other downstream users comply with the applicable restrictions under this Agreement.
4. Flow-Down Obligations. The “Required Flow-Down Terms” are the applicable terms that Licensee must communicate to and make binding on its recipients, channel partners, or downstream users under this Agreement. A breach of the Required Flow-Down Terms by any such party constitutes a material breach of this Agreement by Licensee. Under Section VIII.2, Licensor may require Licensee to cause the relevant downstream party to cease the breach within thirty (30) days of receiving written notice. Licensor may terminate this Agreement immediately if the grounds in Section VIII.3 are met.
5. Attribution. Licensee shall prominently display “Vidu S3” on the user interface of any commercial product or service that uses Vidu S3 or any Derivative Model.

6. SaaS and API Services. Licensee may provide Vidu S3 and Derivative Models through SaaS, API, cloud-based, or other hosted services within the Applicable Territory, provided that Licensee:
  a. maintains reasonable technical and organizational security measures to protect the Vidu S3 Materials and related systems;
  b. does not disable, circumvent, or materially impair any safety mechanisms or guardrails provided with Vidu S3;
  c. establishes reasonable mechanisms for users to report abuse or potentially harmful use; and
  d. periodically reviews the safety and compliance of its services and takes appropriate remedial measures where necessary.
7. Output Restrictions. Licensee shall not use Outputs generated by Vidu S3 to train, fine-tune, distill, or otherwise improve any artificial intelligence model other than Vidu S3 and its Derivative Models.

V. Use Restrictions
1. Licensee shall not, and shall not permit any third party to:
  a. use Vidu S3, the Vidu S3 Materials, or any Derivative Model outside the Applicable Territory, except to the extent expressly permitted under the separate written authorization described in Section II;
  b. use Vidu S3 or any Derivative Model in violation of applicable laws or regulations;
  c. use Vidu S3 or any Derivative Model to develop, facilitate, or engage in military, warfare, weapons-related, or other prohibited activities;
  d. use Vidu S3 or any Derivative Model to generate, distribute, or facilitate illegal, harmful, discriminatory, or abusive content;
  e. use Vidu S3 or any Derivative Model for high-risk automated decision-making that may have significant effects on individuals, including decisions concerning employment, education, credit, insurance, healthcare, or access to essential services, without appropriate human oversight and safeguards;
  f. use Outputs to train, fine-tune, distill, or otherwise improve any artificial intelligence model other than Vidu S3 and its Derivative Models;
  g. remove, disable, bypass, or circumvent safety mechanisms, content filters, or other safeguards incorporated into Vidu S3;
  h. misrepresent Outputs as human-generated content where disclosure or labeling is required by applicable laws or regulations;
  i. use Vidu S3 or any Derivative Model to infringe, misappropriate, or otherwise violate any third party's intellectual property, privacy, publicity, or other legal rights; or
  j. Licensee shall not remove, obscure, alter, or otherwise tamper with any AI-generated content identifiers or watermarks embedded in or otherwise associated with the Outputs by Licensor, except as expressly permitted by Licensor or applicable laws and regulations, or
  k. engage in any activity prohibited under Exhibit A (Acceptable Use Policy).
2. Licensee shall comply with all applicable laws and regulations relating to artificial intelligence, data protection, privacy, intellectual property, cybersecurity, content moderation, and the labeling or disclosure of AI-generated content.
3. Licensee is responsible for its own use and deployment of Vidu S3 and any Derivative Model, including the use, publication, distribution, and commercialization of Outputs.
4. Third-Party Components. If Licensee uses or distributes T5Gemma provided with the Vidu S3 Materials, or any Model Derivative of that T5Gemma as defined in the Gemma Terms of Use, Licensee shall comply with the use restrictions in Section 3.2 of the Gemma Terms of Use, including the Gemma Prohibited Use Policy incorporated therein. If Licensee distributes any such component or model, including by making it or its functionality available through a Hosted Service as defined in the Gemma Terms of Use, Licensee shall incorporate those restrictions as enforceable terms in the applicable downstream agreement, notify downstream recipients of those restrictions, and comply with the other applicable requirements of Section 3.1 of the Gemma Terms of Use.

VI. Intellectual Property
1. Subject to Licensor’s rights in Vidu S3 and the Vidu S3 Materials (and the intellectual property therein), and to Licensee’s compliance with this Agreement, as between Licensor and Licensee, Licensee will own the modifications and derivative works of the Vidu S3 Materials created by or on behalf of Licensee, as well as any Derivative Models.
2. Except for the limited license expressly granted in this paragraph, no trademark license is granted under this Agreement. Licensee may not use any name or mark owned by or associated with Licensor or its Affiliates, except as reasonably and customarily necessary to describe and distribute the Vidu S3 Materials. Licensor grants Licensee a limited, non-exclusive, non-transferable license to use the “Vidu S3” mark within the Applicable Territory solely for the purpose of complying with Section III.3, subject to applicable trademark laws. All goodwill arising from such use shall inure to the benefit of Licensor.
3. If Licensee brings or asserts any suit or other legal proceeding (including any cross-claim or counterclaim) against Licensor or any other person alleging that the Vidu S3 Materials, any Output, or any portion thereof infringes any intellectual property or other right owned by or licensable by Licensee, all licenses granted under this Agreement shall terminate upon the filing of such suit or proceeding. Licensee shall defend, indemnify, and hold harmless Licensor and its Affiliates against any Third-Party claim arising out of or relating to the use or distribution of the Vidu S3 Materials by Licensee or any Third Party.
4. Licensor claims no ownership rights in the Outputs generated by Licensee or its users. Licensee and its users are solely responsible for the Outputs and any subsequent use thereof.

VII. Disclaimers and Limitation of Liability
1. THE VIDU S3 MATERIALS AND ANY OUTPUTS ARE PROVIDED “AS IS” AND “AS AVAILABLE”, WITHOUT WARRANTIES, REPRESENTATIONS OR CONDITIONS OF ANY KIND, WHETHER EXPRESS, IMPLIED, STATUTORY OR OTHERWISE, INCLUDING ANY WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE, NON-INFRINGEMENT, ACCURACY, COMPLETENESS, RELIABILITY, AVAILABILITY OR UNINTERRUPTED OPERATION.
2. TO THE MAXIMUM EXTENT PERMITTED BY APPLICABLE LAW, LICENSOR SHALL NOT BE LIABLE FOR ANY CLAIMS, LOSSES, DAMAGES, LIABILITIES, COSTS OR EXPENSES ARISING OUT OF OR IN CONNECTION WITH THIS AGREEMENT, THE VIDU S3 MATERIALS OR ANY OUTPUTS, WHETHER IN CONTRACT, TORT (INCLUDING NEGLIGENCE), STRICT LIABILITY OR OTHERWISE, INCLUDING ANY INDIRECT, INCIDENTAL, SPECIAL, CONSEQUENTIAL, EXEMPLARY OR PUNITIVE DAMAGES, OR ANY LOSS OF PROFITS, REVENUE, DATA, GOODWILL, BUSINESS OPPORTUNITIES OR BUSINESS INTERRUPTION, REGARDLESS OF WHETHER LICENSOR HAS BEEN ADVISED OF THE POSSIBILITY OF SUCH DAMAGES.
3. Nothing in this Agreement excludes or limits any liability that cannot be excluded or limited under applicable law.

VIII. Term and Termination
1. This Agreement takes effect when Licensee first accesses, downloads, installs, uses, modifies, or distributes any portion of the Vidu S3 Materials, and shall remain effective until terminated in accordance with this Section.
2. Licensor may terminate this Agreement if Licensee materially breaches any provision of this Agreement and fails to remedy such breach within thirty (30) days after receiving written notice from Licensor, where such breach is capable of remedy.
3. Licensor may immediately suspend or terminate the rights granted under this Agreement if Licensee:
  a. uses Vidu S3 or any Derivative Model outside the Applicable Territory, except to the extent expressly permitted under the separate written authorization described in Section II;
  b. engages in any activity prohibited under Section V or Exhibit A;
  c. after the Annual Revenue Threshold is exceeded, continues any commercial exploitation described in Section II without obtaining the written authorization required under that Section; or
  d. commits a breach that cannot reasonably be remedied.
4. Upon termination of this Agreement, Licensee shall immediately cease accessing, using, reproducing, distributing, and commercializing the Vidu S3 Materials and any Derivative Models, cease using and delete or destroy all copies of the Vidu S3 Materials in its possession or control, and notify all downstream recipients that its authorization under this Agreement has terminated.
5. Sections that by their nature should survive termination, including provisions relating to intellectual property, use restrictions, disclaimers, limitation of liability, and dispute resolution, shall survive termination.

IX. Governing Law and Dispute Resolution
1. This Agreement shall be governed by and construed in accordance with the laws of the People's Republic of China.
2. Any dispute, controversy, or claim arising out of or in connection with this Agreement, including any question regarding its existence, validity, interpretation, performance, breach, or termination, shall be submitted to the Beijing International Arbitration Court for arbitration in Beijing in accordance with its arbitration rules in effect at the time of applying for arbitration.
3. The arbitral award shall be final and binding upon both parties.

X. Contact Us
For technical inquiries, please contact us at [openvidus@shengshu.ai] For business inquiries or licensing matters, please contact us at [vidu-s.maas@shengshu.ai] or website contact form (https://platform.vidu.com/vidu-stream/s3-license-request).

Exhibit A – Acceptable Use Policy
This Acceptable Use Policy (“AUP”) forms an integral part of the Vidu S3 License Agreement. Licensee shall ensure that its use of Vidu S3, the Vidu S3 Materials, Derivative Models, and Outputs complies with this AUP.
Licensee shall not use, or permit any third party to use, Vidu S3 or any Derivative Model to:
1. Generate, distribute, or facilitate content involving child sexual abuse or exploitation, sexual exploitation, or any other form of abuse or exploitation of minors.
2. Create or distribute content that threatens, harasses, intimidates, defames, or incites violence against any individual or group.
3. Generate or facilitate discriminatory content or conduct based on protected characteristics, including race, ethnicity, nationality, gender, religion, disability, or other legally protected status.
4. Promote, facilitate, or provide instructions for acts of violence, terrorism, extremism, or other serious physical harm.
5. Develop, manufacture, acquire, or facilitate weapons, explosives, chemical or biological agents, or other dangerous materials for unlawful or harmful purposes.
6. Develop, distribute, or deploy malware, ransomware, viruses, or other malicious software, or facilitate unauthorized access to systems, networks, or data.
7. Conduct phishing, fraud, scams, identity theft, impersonation, or other deceptive or fraudulent activities.
8. Generate content that impersonates a real person or misleads others about the identity, endorsement, or participation of a real person without appropriate authorization.
9. Infringe, misappropriate, or otherwise violate any third party's intellectual property, privacy, publicity, or other legal rights.
10. Circumvent, disable, or interfere with safety mechanisms, content moderation systems, access controls, or other technical safeguards incorporated into Vidu S3.
11. Use Outputs generated by Vidu S3 to train, fine-tune, distill, or otherwise improve any artificial intelligence model other than Vidu S3 and its Derivative Models.
12. Use Vidu S3 or any Derivative Model for military, warfare, weapons-related, or other prohibited purposes.
13. Use Vidu S3 or any Derivative Model in the Excluded Territories, except to the extent expressly permitted under the separate written authorization described in Section II.
14. Engage in any other activity that violates applicable laws or regulations or that may reasonably result in material harm to individuals, society, or public interests.
15. Use Vidu S3 or any Derivative Model to generate or facilitate fake online engagement, including fake reviews, fabricated interactions, or other deceptive activities intended to manipulate public opinion or mislead the public.
16. Engage in any unauthorized or unlicensed professional activity, including financial, legal, medical, healthcare, or other regulated professional services.
Licensee shall take reasonable measures to prevent violations of this AUP by its employees, contractors, customers, distributors, and other downstream users. Licensor reserves the right to suspend or terminate the license in accordance with this Agreement in the event of a violation of this AUP.

```

### `NOTICE` (verbatim)
Source: https://huggingface.co/GensPI/Vidu-S3/blob/main/NOTICE

```text
Vidu-S3
Copyright (c) 2026 Shengshu Vidu S team

Components distributed in this repository
-----------------------------------------
- avatar-pro/, avatar-mini/, editing-pro/, editing-mini/ and refiner/ :
  Avatar and Editing Pro, Mini, and Refiner weights are licensed under the
  Vidu S3 Community Model License Agreement in the root LICENSE.
- lightvae/ :
  The LightVAE decoder was initialized from pretrained Wan VAE weights and
  trained by the Shengshu Vidu S team. The decoder weights are released under
  the Vidu S3 Community Model License Agreement.
  The runtime front and four-GPU validation use the Wan2.2 encoder for encoding
  and the pruned LightVAE decoder for decoding.
  Wan-derived code: Copyright 2024-2025 The Alibaba Wan Team Authors,
  Apache-2.0; see lightvae/LICENSE.Wan-Apache-2.0 and lightvae/NOTICE.
- audio_vae/ : architecture and portions of the inference code based on
  Descript Audio Codec (DAC).
  DAC-derived code: Copyright (c) 2023-present, Descript, MIT License.
  See audio_vae/LICENSE.DAC-MIT.
  Weights trained from scratch: Copyright (c) 2026 Shengshu Vidu S team,
  MIT License. No upstream DAC pretrained weights were used for initialization
  or fine-tuning. See audio_vae/LICENSE and audio_vae/NOTICE.

Third-party components fetched at runtime (not redistributed here)
------------------------------------------------------------------
The local/ directory is an excluded local cache, not part of the intended
weight release. Its cached files remain subject to the upstream licenses.

- google/t5gemma-9b-9b-prefixlm-it
  Gemma Terms of Use: https://ai.google.dev/gemma/terms

- Wan-AI/Wan2.2-TI2V-5B (Wan2.2_VAE.pth)
  Apache-2.0: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B

- facebook/wav2vec2-base-960h
  Apache-2.0: https://huggingface.co/facebook/wav2vec2-base-960h

```

### Model card: License section (verbatim)

```text
Vidu S3 is released under the [Vidu S3 Community Model License Agreement](https://huggingface.co/GensPI/Vidu-S3/blob/main/LICENSE), which includes the Acceptable Use Policy and usage requirements. See [Third-Party Notices](THIRD_PARTY_NOTICES.md) for upstream licenses.
```

## Family `jica98/qwen3.5`

- Representative repo: https://huggingface.co/jica98/qwen3.5-4B-super-coder (10,610 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `deepseek-ai/deepseek-prover-v2`

- Representative repo: https://huggingface.co/deepseek-ai/DeepSeek-Prover-V2-7B (8,336 downloads)
- Other repos: deepseek-ai/DeepSeek-Prover-V2-671B
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

### `LICENSE` (verbatim)
Source: https://huggingface.co/deepseek-ai/DeepSeek-Prover-V2-7B/blob/main/LICENSE

```text
MIT License

Copyright (c) 2023 DeepSeek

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

## Family `mihuai/turkish-stt`

- Representative repo: https://huggingface.co/mihuai/turkish-stt-66m-v2 (10,379 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: LICENSE
- Gated: no

### `LICENSE` (verbatim)
Source: https://huggingface.co/mihuai/turkish-stt-66m-v2/blob/main/LICENSE

```text
mihu Community License
Version 1.0

These terms govern all use of the turkish-stt and turkish-stt-66m-v2 materials released by mihu
("mihu", "Licensor"). By downloading, accessing, or otherwise using the Materials, you
("Licensee") accept and agree to be bound by this License.

1. DEFINITIONS
   1.1 "Materials" — the turkish-stt and turkish-stt-66m-v2 model weights, model card, and any
       accompanying code, documentation, or related artifacts released under this License.
   1.2 "Outputs" — anything produced by running the Materials.
   1.3 "Derivative" — any work created from, adapted from, or built upon the Materials.
   1.4 "Annual Revenue" — the combined worldwide gross revenue of Licensee together with
       its affiliates over the preceding twelve months.

2. COMMUNITY GRANT
   Provided Licensee's Annual Revenue stays below USD 500,000, and subject to every term
   below, Licensor grants Licensee a worldwide, non-exclusive, non-transferable,
   royalty-free, no-cost right to use, reproduce, and make Derivatives of the Materials.
   This covers, without limitation:
     (a) research and academic work;
     (b) personal and other non-commercial use;
     (c) commercial use within the revenue limit above, once any commercial-use
         registration that Licensor requires has been completed.

3. ABOVE THE THRESHOLD
   Once Licensee's Annual Revenue reaches USD 500,000 or more, no use is permitted under
   the Community Grant. Licensee must first secure a separate commercial agreement from
   mihu. Write to support@mihu.ai to arrange terms.

4. ATTRIBUTION
   Licensee shall (a) keep this License intact, together with any copyright or attribution
   notices, in a "NOTICE" file shipped alongside the Materials or any Derivative, and
   (b) show "Powered by mihu" clearly in any product, service, interface, or documentation
   that builds on the Materials or their Outputs.

5. RESTRICTIONS
   Licensee shall not:
     (a) use the Materials or Outputs to train, build, or refine any competing speech,
         foundational, or general-purpose AI model;
     (b) strip, hide, or modify any attribution or proprietary notice;
     (c) use the mihu name, logo, or marks beyond the attribution required in Section 4
         (no trademark rights are granted here);
     (d) use the Materials unlawfully or contrary to any Acceptable Use Policy that
         Licensor may publish;
     (e) sublicense, sell, or redistribute the Materials except where this License
         expressly allows it.

6. OWNERSHIP
   Between the parties, Licensor keeps all right, title, and interest in the Materials.
   Licensee holds the Derivatives it lawfully makes and the Outputs it generates, always
   subject to Licensor's rights in the underlying Materials. Nothing beyond the rights
   stated here is granted, by implication or otherwise.

7. NO WARRANTY
   THE MATERIALS ARE SUPPLIED "AS IS", WITH NO WARRANTY OF ANY KIND, WHETHER EXPRESS OR
   IMPLIED, INCLUDING ANY IMPLIED WARRANTY OF MERCHANTABILITY, FITNESS FOR A PARTICULAR
   PURPOSE, OR NON-INFRINGEMENT.

8. LIMITATION OF LIABILITY
   TO THE FULLEST EXTENT THE LAW ALLOWS, LICENSOR IS NOT LIABLE FOR ANY INDIRECT,
   INCIDENTAL, SPECIAL, CONSEQUENTIAL, OR EXEMPLARY DAMAGES CONNECTED TO THE MATERIALS OR
   THIS LICENSE.

9. TERMINATION
   This License ends automatically if (a) Licensee's Annual Revenue reaches or passes
   USD 500,000 without a commercial agreement in place, (b) Licensee breaches any term, or
   (c) Licensee brings litigation or a patent claim against Licensor over the Materials.
   On termination, Licensee must stop all use and delete every copy of the Materials. To
   keep using them, arrange a commercial agreement via support@mihu.ai.

10. GENERAL
   This License is the complete agreement covering the Materials. It is governed by the
   laws of Licensor's principal place of business, disregarding conflict-of-law rules.

© mihu. All rights reserved.

turkish-stt, turkish-stt-66m-v2 and the mihu Community License are provided by Hunters AI, operating
under the mihu brand. "mihu" is a trademark of Hunters AI.

```

### Model card: License section (verbatim)

```text
**mihu Community License** — see [`LICENSE`](LICENSE) for full terms.

---
```

## Family `facebook/mask2former-swin-tiny-coco-panoptic`

- Representative repo: https://huggingface.co/facebook/mask2former-swin-tiny-coco-panoptic (9,882 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

