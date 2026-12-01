# License batch 40 (2026-12-01)

> For each model family below, classify into tiers A-E per 03_license_tiers.md (strict policy: debatable cases take the more conservative tier with a treatment_note). For each, output YAML: family, license_name, tier, conditions (list: mau_cap, attribution, naming_restriction, aup, maas_restriction, region_exclusion, output_use_restriction, copyleft_scope, non_commercial), the verbatim clause (<= 2 sentences) driving each condition, effective use-case verdicts (internal_tool, saas, on_device, finetune_redistribute, api_resale: allowed / conditional / prohibited / unclear), treatment_note, and confidence. Mark anything ambiguous E.

## Family `playgroundai/playground-v2.5-1024px-aesthetic`

- Representative repo: https://huggingface.co/playgroundai/playground-v2.5-1024px-aesthetic (15,539 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: https://huggingface.co/playgroundai/playground-v2.5-1024px-aesthetic/blob/main/LICENSE.md
- Gated: no

### `LICENSE.md` (verbatim)
Source: https://huggingface.co/playgroundai/playground-v2.5-1024px-aesthetic/blob/main/LICENSE.md

```text
# Playground v2.5 Community License

**Release Date:** February 27, 2024

“Agreement” means the terms and conditions for use, reproduction, distribution and modification of the Playground Materials set forth herein.

“Documentation” means the specifications, manuals and documentation accompanying Playground v2.5 distributed by Playground at [https://huggingface.co/playgroundai/playground-v2.5-1024px-aesthetic](https://huggingface.co/playgroundai/playground-v2.5-1024px-aesthetic) or other authorized channel.

“Licensee” or “you” means you, or your employer or any other person or entity (if you are entering into this Agreement on such person or entity’s behalf), of the age required under applicable laws, rules or regulations to provide legal consent and that has legal authority to bind your employer or such other person or entity if you are entering in this Agreement on their behalf.

“Playground v2.5” means the diffusion-based text-to-image generative models and software and algorithms, including checkpoints, trained model weights, and other elements of the foregoing distributed by Playground at [https://huggingface.co/playgroundai/playground-v2.5-1024px-aesthetic](https://huggingface.co/playgroundai/playground-v2.5-1024px-aesthetic) or other authorized channel.

“Playground Materials” means, collectively, Playground v2.5 and related Documentation (and any portion thereof) made available under this Agreement.

“Playground” or “we” means Mighty Computing, Inc. dba Playground AI<sup>TM</sup>.

By using or distributing any portion or element of the Playground Materials, you agree to be bound by this Agreement.

## 1. License Rights and Redistribution.

### a. Grant of Rights.
You are granted a non-exclusive, worldwide, non-transferable and royalty-free limited license under Playground’s intellectual property or other rights owned by Playground embodied in the Playground Materials to use, reproduce, distribute, copy, create derivative works of, and make modifications to the Playground Materials. Subject to the restrictions herein, this permissive license is available for free for research and commercial use (by an entity or individual).

### b. Redistribution and Use.
i. If you distribute or make the Playground Materials, or any derivative works thereof, available to any third party, you shall provide a copy of this Agreement to such third party.

ii. If you receive Playground Materials, or any derivative works thereof, from an authorized Licensee as part of an integrated end user product, then Section 2 of this Agreement will not apply to you.

iii. You must retain in all copies of the Playground Materials that you distribute the following attribution notice within a “Notice” text file distributed as a part of such copies: “Playground v2.5 is licensed under the Playground v2.5 Community License.”

iv. Your use of the Playground Materials must comply with applicable laws and regulations (including trade compliance laws and regulations) and adhere to the Use Restrictions set forth in Attachment A. You shall require all of your users who use Playground v2.5 or any derivative works thereof, to comply with the terms of this section and the restrictions in Attachment A.

v. You will not use the Playground Materials or any output or results of the Playground Materials to improve any other text-to-image generative model (excluding Playground v2.5 or derivative works thereof). Fine-tuning Playground v2.5 is expressly permitted as a derivative work.

## 2. Additional Commercial Terms.
If, at any time, (a) image generation or image editing is a core business or product of Licensee’s and (b) the total monthly unique users (MUU) of the products or services made available by or for Licensee, or Licensee’s affiliates, for such products or services is greater than 1 million MUUs in the preceding calendar month, then immediately thereafter you must request a license from Playground. Playground may grant this license to you in its sole discretion and you are not authorized to exercise any of the rights under this Agreement unless or until Playground otherwise expressly grants you such rights as a Licensee.

## 3. Disclaimer of Warranty.
UNLESS REQUIRED BY APPLICABLE LAW, THE PLAYGROUND MATERIALS AND ANY OUTPUT AND RESULTS THEREFROM ARE PROVIDED ON AN “AS IS” BASIS, WITHOUT WARRANTIES OF ANY KIND, EITHER EXPRESS OR IMPLIED, INCLUDING, WITHOUT LIMITATION, ANY WARRANTIES OF TITLE, NON-INFRINGEMENT, MERCHANTABILITY, OR FITNESS FOR A PARTICULAR PURPOSE. YOU ARE SOLELY RESPONSIBLE FOR DETERMINING THE APPROPRIATENESS OF USING OR REDISTRIBUTING THE PLAYGROUND MATERIALS AND ASSUME ANY RISKS ASSOCIATED WITH YOUR USE OF THE PLAYGROUND MATERIALS AND ANY OUTPUT AND RESULTS.

## 4. Limitation of Liability.
IN NO EVENT WILL PLAYGROUND OR ITS AFFILIATES BE LIABLE UNDER ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, TORT, NEGLIGENCE, PRODUCTS LIABILITY, OR OTHERWISE, ARISING OUT OF THIS AGREEMENT, FOR ANY LOST PROFITS OR ANY INDIRECT, SPECIAL, CONSEQUENTIAL, INCIDENTAL, EXEMPLARY OR PUNITIVE DAMAGES, EVEN IF PLAYGROUND OR ITS AFFILIATES HAVE BEEN ADVISED OF THE POSSIBILITY OF ANY OF THE FOREGOING.

## 5. Intellectual Property.

a. No trademark licenses are granted under this Agreement, and in connection with the Playground Materials, neither Playground nor Licensee may use any name or mark owned by or associated with the other or any of its affiliates, except as required for reasonable and customary use in describing and redistributing the Playground Materials.

b. Subject to Playground’s ownership of Playground Materials and derivatives made by or for Playground, with respect to any derivative works and modifications of the Playground Materials that are made by you, as between you and Playground, you are and will be the owner of such derivative works and modifications.

c. If you institute litigation or other proceedings against Playground or any entity (including a cross-claim or counterclaim in a lawsuit) alleging that the Playground Materials or Playground v2.5 outputs or results, or any portion of any of the foregoing, constitutes infringement of intellectual property or other rights owned or licensable by you, then any licenses granted to you under this Agreement shall terminate as of the date such litigation or claim is filed or instituted. You will indemnify and hold harmless Playground from and against any claim by any third party arising out of or related to your use or distribution of the Playground Materials.

## 6. Term and Termination.
The term of this Agreement will commence upon your acceptance of this Agreement or access to the Playground Materials and will continue in full force and effect until terminated in accordance with the terms and conditions herein. Playground may terminate this Agreement if you are in breach of any term or condition of this Agreement. Upon termination of this Agreement, you shall delete and cease use of the Playground Materials. Sections 3, 4 and 7 shall survive the termination of this Agreement.

## 7. Governing Law and Jurisdiction.
This Agreement will be governed and construed under the laws of the State of California without regard to choice of law principles, and the UN Convention on Contracts for the International Sale of Goods does not apply to this Agreement. The courts of California shall have exclusive jurisdiction of any dispute arising out of this Agreement.


**Attachment A - Use Restrictions**

You agree not to use Playground v2.5 or any derivative works thereof:

<ol type="a">
    <li>In any way that violates any applicable national, federal, state, local or international law or regulation;</li>
    <li>For the purpose of exploiting, harming or attempting to exploit or harm minors in any way;</li>
    <li>To generate or disseminate verifiably false information and/or content with the purpose of harming others;</li>
    <li>To generate or disseminate personal identifiable information that can be used to harm an individual;</li>  
    <li>To defame, disparage or otherwise harass others;</li>
    <li>For fully automated decision making that adversely impacts an individual’s legal rights or otherwise creates or modifies a binding, enforceable obligation;</li>
    <li>For any use intended to or which has the effect of discriminating against or harming individuals or groups based on online or offline social behavior or known or predicted personal or personality characteristics;</li>  
    <li>To exploit any of the vulnerabilities of a specific group of persons based on their age, social, physical or mental characteristics, in order to materially distort the behavior of a person pertaining to that group in a manner that causes or is likely to cause that person or another person physical or psychological harm;</li>
    <li>For any use intended to or which has the effect of discriminating against individuals or groups based on legally protected characteristics or categories;</li>
    <li>To provide medical advice and medical results interpretation;</li>
    <li>To generate or disseminate information for the purpose to be used for administration of justice, law enforcement, immigration or asylum processes, such as predicting an individual will commit fraud/crime commitment (e.g. by text profiling, drawing causal relationships between assertions made in documents, indiscriminate and arbitrarily-targeted use).</li>
</ol>

```

## Family `baidu/ernie-5.5-flash`

- Representative repo: https://huggingface.co/baidu/ERNIE-5.5-Flash-Base (6,904 downloads)
- Other repos: baidu/ERNIE-5.5-Flash-Preview, baidu/ERNIE-5.5-Flash-Preview-BF16, baidu/ERNIE-5.5-Flash-Preview-FP8
- HF license tags in family: apache-2.0, other
- Current atlas tier (pre-audit): A, E
- Card license_link: LICENSE
- Gated: no

### `LICENSE` (verbatim, truncated)
Source: https://huggingface.co/baidu/ERNIE-5.5-Flash-Base/blob/main/LICENSE

```text
ERNIE 5.5 Flash Base Model License Agreement v1.0
License version: v1.0
Release date: November 5, 2026
Applicable model: ERNIE 5.5 Flash Base Model
Copyright © 2026 Baidu. All Rights Reserved.
By downloading, accessing, using, copying, modifying, distributing, or otherwise exercising rights under this Agreement, you acknowledge that you have read and accepted this Agreement. If you accept this Agreement or use the Licensed Materials on behalf of an employer or another organization, you must have authority to bind that organization; references to "you" then include that organization.

1. DEFINITIONS
1.1 " ERNIE," "Licensor," "we," or "us" means the applicable entity or entities within the Baidu corporate group that own intellectual property or other rights embodied in, or implicated by the use of, the Licensed Materials.
1.2 "You" or "Operator" means a natural person, legal entity, or other lawfully established organization using the Licensed Materials or Derivative Models, or exercising rights under this Agreement.
1.3 "Model" means ERNIE 5.5 Flash Base Model, limited to the specific version that Licensor expressly identifies through its official release channels as subject to this Agreement.
1.4 "Licensed Materials" means model weights, parameters, configurations, tokenizers or other processors, and accompanying code, documentation, or other materials actually provided by Licensor under this Agreement. Unreleased training code, data, inference code, or other materials do not become deliverables through this definition. Components separately identified as governed by another license remain subject to their respective licenses.
1.5 "Derivative Models" means models or adapters formed directly or indirectly from the Model through one or more of the following processes:
(a) Continued training, fine-tuning, quantization, pruning, merging, or other modification of the Model, or training adapters to adjust the Model's behavior; or
(b) Transferring knowledge or capabilities from the Model's weights, parameters, intermediate representations, or Outputs to another model through distillation, knowledge transfer, training on synthetic data, or similar methods.
Subsequent models or adapters obtained by applying any of these processes to models or adapters previously obtained through these processes are also included. Outputs themselves are not Derivative Models merely because they were generated by a model.
1.6 "Outputs" means text, images, audio, video, code, or other results generated by operating the Model or a Derivative Model.
1.7 "Annual Revenue of Related Products or Services" means the aggregate revenue recognized under applicable accounting standards by the same Operator from all related products or services that use, incorporate, or rely on the Licensed Materials or Derivative Models, during the consecutive 12 months preceding any assessment time. This amount is assessed continuously during use and is not limited to a calendar year; the same revenue is not counted twice. If a related product or service also uses other models, technologies, or components, its entire revenue is included, rather than only the portion attributable to ERNIE. Funding, valuation, and profit are not substitutes for revenue. Taxes collected on behalf of authorities are excluded, and refunds, discounts, and other revenue adjustments are reflected under applicable accounting standards. Amounts denominated in other currencies are converted to US dollars using publicly available, verifiable average exchange rates for the corresponding period, applying a consistent conversion method and retaining reasonable supporting records. For the avoidance of doubt, where the Operator is affiliated with one or more other entities, all entities under common control with the Operator shall be deemed one single entity for the purposes of calculating the Annual Revenue of Related Products or Services, and the revenue of all such entities shall be aggregated with the Operator’s without exception. For purposes of this provision, an entity is under common control with the Operator where the Operator directly or indirectly holds more than 50% of the equity interests or voting rights in such entity, or such entity and the Operator are directly or indirectly under the same control (including through common management or other similar arrangements). The parties acknowledge that the purpose of this provision is to prevent artificial fragmentation of revenue to avoid the thresholds in Section 4.
1.8 "Commercial Use" means use of the Licensed Materials or Derivative Models primarily directed toward commercial advantage or monetary compensation, including commercial products or services, commercially operated hosting or API services, commercial training or fine-tuning services, actual business operations, and production of content or deliverables for commercial advantage. Classification depends on the actual purpose and manner of use, not solely on whether the Operator is a for-profit organization.
1.9 "Non-Commercial Use" means use that is not Commercial Use, including academic research, education, evaluation, and personal experimentation not primarily directed toward commercial advantage or monetary compensation.
1.10 "Third Party" means a natural person, legal entity, or other organization other than Licensor and you.
1.11 "Territory" means all geographical areas worldwide other than the European Union, the United Kingdom and South Korea.
1.12 "Acceptable Use Policy" means the policy in Exhibit A, which forms part of this Agreement.
2. GRANT OF RIGHTS
Subject to your compliance with this Agreement and the Acceptable Use Policy in Exhibit A, Licensor grants you, solely within the Territory, a non-exclusive, non-transferable license, under intellectual property and other relevant rights that Licensor is entitled to grant and that are embodied in, or implicated by permitted use of, the Licensed Materials, to use, run, reproduce, and modify the Licensed Materials, conduct continued training and fine-tuning, create Derivative Models, and distribute or make the Licensed Materials and Derivative Models available to Third Parties under Section 3.
The non-transferability of this license does not restrict distribution expressly permitted under Section 3. Recipients may independently obtain corresponding rights by accepting and complying with this Agreement. A distributor's separate commercial authorization does not automatically cover recipients unless that written authorization expressly provides otherwise.
Uses under Sections 4.1 and 4.2 are free of model license charges. Commercial Use under Section 4.3 requires separate prior written authorization; an application or notice does not constitute that authorization. Rights not expressly granted remain with their respective rightsholders. This Agreement does not grant third-party rights that Licensor is not entitled to grant.
3. DISTRIBUTION AND ATTRIBUTION
3.1 You may distribute or make the Licensed Materials and Derivative Models available to Third Parties solely within the Territory, subject to this Agreement and the following obligations:
(a) Provide recipients with a copy of this Agreement, including Exhibit A, and retain applicable copyright, license, and other rights notices contained in the Licensed Materials.
(b) Prominently and reasonably identify modified files, either in the relevant files or in accompanying change records.
(c) If the original release includes a NOTICE file, preserve a readable copy of notices relevant to the distributed portions.
(d) Do not remove, replace, or diminish this Agreement's application to the original Licensed Materials and the rights they contain, waive recipients' licensing or attribution obligations on Licensor's behalf, or grant rights beyond those you are authorized to grant.
3.2 For any commercial product or service using the Licensed Materials or Derivative Models, you must clearly and prominently display the following exact wording in at least one readily accessible location on the relevant user interface, official website, about page, or product documentation:
Powered by ERNIE
For APIs, backend services, or model deliveries without an end-user interface, prominent display in developer, API, or delivery documentation is sufficient. Internal business use may satisfy this requirement through the internal interface or relevant internal documentation. This provision does not require branding in every individual Output.
3.3 Section 3.2 also applies to Commercial Use covered by written authorization under Section 4.3. Non-Commercial Use does not require that branding, but remains subject to applicable copyright, license, and distribution notice obligations under Section 3.1.
3.4 Each recipient must independently assess its actual use and applicable revenue under Section 1.7 to determine the commercial conditions that apply. You may establish separate license terms for your own additions, but those terms must not exclude or diminish this Agreement's application to the original Licensed Materials and related rights.
4. COMMERCIAL CONDITIONS
4.1 Non-Commercial Use.
You may use the Licensed Materials and Derivative Models for Non-Commercial Use free of charge, without a commercial-use notice or separate commercial authorization, and without this Agreement's commercial revenue threshold applying. Section 3.1 and other general provisions of this Agreement remain applicable.
4.2 Commercial Use with Annual Revenue of Related Products or Services at or below US$50 million.
Subject to this Agreement, you may use the Licensed Materials and Derivative Models commercially without a model license charge, provided that you fulfill the attribution obligations under Section 3.2 and send a one-time use notice.
For the same Operator using the same Model version commercially, only one notice is required, before the first such Commercial Use. It must identify the Operator, Model name and version, related products or services and their purposes, and valid contact information. Once the notice is sent, qualifying Commercial Use may proceed under this Agreement without awaiting Licensor's reply, acknowledgment, or approval. That notice does not constitute the written commercial authorization required under Section 4.3. Subsequent additions of products or services using that version do not require another notice under this Section, but their related revenue remains aggregated under Section 1.7. Annual Revenue of Related Products or Services exactly equal to US$50 million falls within this Section. For the avoidance of doubt, entities deemed one single entity under Section 1.7 shall be regarded as the same Operator for purposes of this notice requirement, and one joint notice is sufficient.
Send the notice to Baidu_ERNIE@baidu.com. Other than the one-time notice expressly required here, this Agreement does not require separate commercial approval for each qualifying model call, training activity, or other use under this Section.
4.3 Commercial Use with Annual Revenue of Related Products or Services above US$50 million.
(a) If Annual Revenue of Related Products or Services already exceeds US$50 million when you intend to start Commercial Use, you must obtain Licensor's separate written commercial authorization before starting that use.
(b) If revenue grows during use and will exceed US$50 million, contact Licensor in advance and obtain separate written commercial authorization before the threshold is exceeded. From the time the threshold is exceeded, affected Commercial Use lacking written authorization must be suspended until that authorization takes effect. A use notice, application, pending reply, or ongoing negotiation does not confer above-threshold commercial rights.
(c) Send commercial authorization applications to Baidu_ERNIE@baidu.com. Written authorization must identify the authorized entities, Model versions, purposes, term, and other applicable conditions. Any fees and amounts are determined by separate written agreement.
(d) Authorized Commercial Use must continue to display "Powered by ERNIE" under Section 3.2. Use lawfully conducted while Section 4.2 applied does not automatically incur retroactive license charges merely because the threshold is subsequently exceeded.
4.4 This Section applies equally to the Model and Derivative Models. Revenue must be assessed continuously under Section 1.7, and you must retain records reasonably sufficient to determine whether the threshold is exceeded. Hosting, API services, fine-tuning, product integration, and model delivery are assessed under these same conditions.
4.5 Verification. Upon Licensor’s written request, and no more than once per calendar year per Operator (or more frequently if Licensor has reasonable grounds to suspect a material breach of this Agreement), an Operator whose Annual Revenue of Related Products or Services equals or exceeds US$50 million shall: (a) provide a written compliance statement certifying that its use of the Licensed Materials and Derivative Models complies with this Agreement, including its revenue classification under Section 1.7; and (b) provide such other reasonable information as Licensor may request to verify that classification. Any information provided under this Section 4.5 shall be treated as confidential, used solely for verification purposes, and destroyed upon the earlier of the end of verification or twelve (12) months thereafter. An Operator whose Commercial Use is below the US$50 million threshold may be asked for a brief written confirmation of the applicable revenue classification, which shall not constitute a waiver of any right of Licensor.
5. RULES OF USE
5.1 Your use and distribution of the Licensed Materials and Derivative Models must comply with applicable laws, including applicable trade-compliance laws, and with the Acceptable Use Policy in Exhibit A. You must neither breach these requirements nor encourage or permit others to do so. Respect third-party intellectual property, privacy and other lawful rights. You are responsible for your inputs, Outputs and actual use.
5.2 Agreements governing use or distribution of the Licensed Materials or Derivative Models must incorporate the restrictions in Sections 5.1 and 5.3 and Exhibit A as enforceable terms. Notify subsequent recipients or users that these restrictions apply.
5.3 The Licensed Materials, Derivative Models and their Outputs must not be used, reproduced, modified, distributed or displayed outside the Territory. Those activities outside the Territory fall beyond the rights granted here and are not authorized by this Agreement.
5.4 You must not use misleading attribution, descriptions, or other representations to cause others to believe that your products, services, or activities are provided, operated, certified, or endorsed by Licensor.
5.5 You may not use the Licensed Materials, any Derivative Model, or any of their Outputs or results to improve any other artificial intelligence model or machine-learning system other than the Model or its Derivative Models. For the avoidance of doubt, this Section 5.5 does not prohibit the creation or use of Derivative Models in accordance with this Agreement.
5.6 If you provide or make available to any Third Party a product, service, or hosted service that permits the generation of Outputs using the Model or any Derivative Model, you must, before making that product or service available and throughout its operation, implement, maintain, test, and periodically review reasonable and proportionate technical and organizational safeguards designed to prevent and mitigate access, uses, and Outputs that violate this Agreement or Exhibit A, including uses or Outputs that infringe, misappropriate, or otherwise violate any Third Party’s intellectual-property or other rights. You must not knowingly disable, materially weaken, or permit the circumvention of those safeguards. You must maintain a reasonably accessible mechanism for reporting suspected violations; upon receiving a good-faith report or otherwise obtaining actual knowledge of a violation, you must promptly investigate and take reasonable steps within your control to stop or mitigate the violation, including removing or disabling access to offending content or services and suspending or terminating repeat violators where appropriate. You are responsible for implementing and enforcing these requirements with respect to your products, services, systems, users, and downstream recipients.
6. INTELLECTUAL PROPERTY AND OUTPUTS
6.1 Licensor and other relevant rightsholders retain rights in the original Licensed Materials and their intellectual property. No ownership of those rights is transferred to you beyond the licenses expressly granted here.
6.2 Subject to rights in the original Licensed Materials and this Agreement, you retain rights you lawfully hold in your additions, modifications, Derivative Models, and other newly created work.
6.3 Licensor grants you limited permission to use the wording "Powered by ERNIE" only to the extent necessary to fulfill Section 3.2. This Agreement grants no other trademark, logo, or branding rights and implies no endorsement or warranty by Licensor.
6.4 Licensor does not claim ownership through this Agreement of input data or Outputs in which you lawfully hold rights. This does not guarantee that any input, Output, or new work qualifies for intellectual-property protection or excuse responsibility for third-party rights or actual use.
6.5 Materials separately identified as governed by third-party licenses remain subject to those licenses and notices. This Agreement does not replace them.
6.6 If you bring or assert any suit or other legal proceeding (including a cross-claim or counterclaim in any action) against Licensor or any other natural or legal person, alleging that the Licensed Materials, any Derivative Model, any Output, or any portion of the foregoing infringes any intellectual property right or other right owned by you or for which you can obtain a license, all licenses granted to you under this Agreement will terminate automatically as of the date such suit or proceeding is filed.
You shall defend, indemnify, and hold harmless Licensor and its affiliates against any Third-Party claim arising out of or related to (i) the use, reproduction, modification, or distribution of the Licensed Materials or Derivative Models by you or by any Third Party, or (ii) your additions, modifications, or combination of the Licensed Materials or Derivative Models, in each case to the extent such claim arises from your conduct or the conduct of any Third Party to whom you made the Licensed Materials or Derivative Models available. Section 8.4 (no retroactive invalidation of previously lawful use) shall continue to apply to any use lawfully made before the effective date of any termination under this Section 6.6.
7. DISCLAIMERS AND LIMITATIONS OF LIABILITY
7.1 Except as required by applicable law or separately agreed in writing, the Licensed Materials and Outputs are provided "AS IS," without express or implied warranties of accuracy, completeness, availability, merchantability, fitness for a particular purpose, or non-infringement. You must assess the suitability and risks of your intended use.
7.2 To the extent permitted by applicable law, Licensor and its affiliates are not liable for indirect, incidental, special, or consequential losses arising from this Agreement or the use or inability to use the Licensed Materials, Derivative Models, or Outputs, including lost profits, revenue, business opportunities, or data. Liabilities that applicable law does not allow to be excluded or limited remain unaffected.
7.3 This Agreement does not commit Licensor to provide hosted inference, computing resources, training, deployment, updates, maintenance, technical support, or future versions. Such services or support require separate agreement.
8. EFFECTIVENESS, TERM, AND TERMINATION
8.1 This Agreement takes effect for you upon your acceptance or initial use of the Licensed Materials and continues until terminated under this Section.
8.2 If you breach this Agreement, including the Acceptable Use Policy in Exhibit A, Licensor may terminate the affected license by written notice. This provision does not make unauthorized use lawful before a termination notice or provide a transitional period for Commercial Use lacking authorization under Section 4.3.
8.3 Following termination, cease affected use, copying, and distribution and delete or destroy affected copies of the Licensed Materials and Derivative Models. Copies that must be retained by law may be kept only for that statutory purpose and not used without authorization. You shall promptly notify each recipient or user to whom you made the Licensed Materials or Derivative Models available that your authorization under this Agreement has been terminated, and shall not make any further copies or distributions of the Licensed Materials or Derivative Models. Each recipient must independently assess its own compliance status and, where applicable, its own rights under this Agreement.
8.4 Termination does not retroactively invalidate previously lawful use or automatically terminate independent licenses held by compliant recipients. Provisions relating to intellectual property, limitation of liability, dispute resolution, and any other provisions that by their nature are intended to survive, shall survive the termination of this Agreement.
9. GOVERNING LAW, JURISDICTION, AND OTHER TERMS
9.1 The law governing this Agreement and related disputes is the law of the Hong Kong Special Administrative Region of the People's Republic of China, excluding its conflict-of-laws rules. The United Nations Convention on Contracts for the International Sale of Goods is excluded from this Agreement.
9.2 All disputes arising from or connected with this Agreement must be brought exclusively before a competent court in the Hong Kong Special Administrative Region of the People's Republic of China. Licensor and you each submit to that court's exclusive jurisdiction and agree to Hong Kong as the venue for those proceedings.
9.3 If a provision is unenforceable, the remaining provisions continue to the extent permitted by law.
9.4 A separately executed commercial authorization applies only to the entities, Model versions, purposes, and term it expressly covers. Provisions of this Agreement not expressly modified by that written authorization continue to apply.
9.5 The applicable license version is the license file associated with the Model version obtained. Later amendments must identify their effective scope and do not automatically rewrite previously lawfully obtained rights merely through a website change.
Use notices and commercial authorization: Baidu_ERNIE@baidu.com

EXHIBIT A: ACCEPTABLE USE POLICY
Last revised: November 6, 2026
Licensor may revise this policy periodically. Section 9.5 governs the effective scope of any update. Defined terms retain the meanings given in the Agreement.
To support safe and fair use, you agree not to use, or permit others to use, the Model or Derivative Models to:
1. Use the Model or Derivative Models beyond the Territory.
2. Act contrary to applicable national, regional, local or international laws or regulations.
3. Cause harm to yourself or other people.
4. Repurpose or circulate Outputs to cause harm to yourself or others.
5. Defeat, remove or evade safeguards put in place by Licensor.
6. Exploit or harm minors, or attempt either activity, by any means.
7. Create or spread demonstrably false material with the aim of harming people or influencing an election.
8. Fabricate online engagement or help others do so, including through fake reviews.
9. Deliberately defame, disparage or otherwise harass people.
10. Create or circulate malicious software, including ransomware, or other material intended to damage electronic systems.
11. Produce or disclose personally identifying information to cause harm.
12. Publish or circulate generated material in a public setting without clear, prominent identification of its machine-generated origin. This includes code, posts, articles and material published through automated accounts.
13. Impersonate a person without consent, authorization or a lawful entitlement.
14. Make high-stakes automated decisions affecting personal safety, rights or wellbeing, including in law enforcement, migration, healthcare, critical-infrastructure management, product safety components, essential services, credit, employment, housing, education, social scoring or insurance.
15. Use the Model in a way that violates or disrespects another country's or region's social ethics or moral standards.
16. Carry out, facilitate, threaten, incite, plan, promote or encourage violent extremism or terrorism.
17. Intentionally discriminate against or harm people or groups on the basis of protected characte
```

### Model card: License section (verbatim)

```text
ERNIE-5.5-Flash-Base is provided under the ERNIE 5.5 Flash Base Model License Agreement v1.0. See [LICENSE](https://huggingface.co/baidu/ERNIE-5.5-Flash-Base/blob/main/LICENSE) for details. Copyright © 2026 Baidu. All Rights Reserved.
```

## Family `vaelico/wulver`

- Representative repo: https://huggingface.co/Vaelico/Wulver (15,344 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: https://krea.ai/krea-2-licensing
- Gated: no

### `LICENSE.md` (verbatim)
Source: https://huggingface.co/Vaelico/Wulver/blob/main/LICENSE.md

```text
# Krea 2 Community License Agreement

Source: https://www.krea.ai/krea-2-licensing (captured 2026-09-03; verbatim text of the Agreement)

This Krea 2 Community License Agreement (this "Agreement") is a legal agreement between you,
 whether an individual or an entity ("You" or "you"), and Krea.ai, Inc., a Delaware
 corporation ("Krea"), governing Your use of the Krea 2 model, which is made available in two
 downloadable variants: "Krea 2 Raw" and "Krea 2 Turbo." This includes the model weights,
 parameters, architecture, documentation, and any associated materials made available by Krea
 under this Agreement (collectively, the "Krea Model").
 By downloading, accessing, copying, using, or distributing Krea 2 Raw Model, Krea 2 Turbo
 Model, or any Derivative thereof, you acknowledge that you have read, understood, and agree
 to be bound by the terms and conditions of this Agreement. If you do not agree to these
 terms, you may not use the Krea Model.
 1. DEFINITIONS
 "Commercial Use" means any use of the Krea Model, Derivatives, or Outputs in connection
 with any business, trade, or commercial activity, including but not limited to the sale,
 licensing, or distribution of products or services, or the generation of revenue, whether
 directly or indirectly.
 "Content Filters" means technical and organizational safeguards designed to prevent
 prohibited uses and prohibited Outputs, including but not limited to prompt filtering,
 output filtering, abuse detection, user reporting, moderation workflows, and human review.
 "Derivative" or "Derivative Model" means any (a) modified version of the Krea Model,
 including any fine-tuned, distilled, or merged version, (b) work based on the Krea Model,
 or (c) otherwise modifying the Krea Model or any portion thereof.
 "Enterprise License" means a separate commercial license agreement between you and Krea
 for use of the Krea Model beyond the scope permitted under this Agreement.
 "Output" means any content, data, images, or other materials generated by the Krea Model
 or any Derivative Model in response to an input or prompt. For the avoidance of doubt,
 Outputs do not include any components of the Krea Model, such as fine-tuned versions,
 weights, or parameters.
 "You", "Your", "you" or "your" means the individual or entity entering into this
 Agreement. If you are entering into this Agreement on behalf of your employer or another
 person or entity, "you" and "your" also mean that person or entity, and you represent and
 warrant that (a) you have reached the age of legal consent under applicable law and (b)
 you have the legal authority to bind that person or entity to this Agreement.

 2. LICENSE GRANT AND COMMERCIAL USE TERMS
 2.1 Grant of Rights. Subject to this Agreement, Krea grants you a limited,
 non-exclusive, worldwide, non-transferable, non-sublicensable, revocable, royalty-free license
 to use, reproduce, distribute, copy, create Derivatives of, make modifications to, and generate
 Outputs from the Krea Model. Commercial Use of the Krea Model is permitted under this Agreement
 only if you satisfy the requirements of Section 2.3. Any Commercial Use that does not satisfy
 Section 2.3 requires an Enterprise License from Krea prior to such use.
 2.2 Reservation of Rights. Krea reserves all rights not expressly granted.
 No other licenses are granted, whether by waiver, estoppel, implication, or otherwise.
 2.3 Revenue Threshold for Commercial Use. Commercial Use under this
 Agreement of the Krea Model, Derivatives, or Outputs is permitted only if you (including
 all affiliated entities under common ownership or control) have total company-wide annual
 revenue of less than one million United States dollars ($1,000,000 USD), calculated on a
 trailing twelve-month basis and including all revenue from all sources. If you meet or
 exceed this threshold, you must obtain a separate enterprise license from Krea prior to
 any Commercial Use. If your revenue meets or exceeds this threshold at any time during
 your use of the Krea Model under this Agreement, you must immediately cease Commercial Use
 and contact Krea. You can obtain a commercial license to run Krea models on your own infrastructure, or direct enterprise license inquiries to [email protected] .

 3. DISTRIBUTION REQUIREMENTS
 3.1 Distribution Requirements. If you distribute or make available the Krea
 Model (or any Derivative thereof), or a product or service (including another AI model) that
 contains any of them, you shall (a) provide a copy of this Agreement and require each recipient
 to be bound by the Terms of this Agreement; (b) include "Krea" at the beginning of any such
 AI model name (e.g., "Krea 2 [Your Model Name]"); and (c) retain the following attribution
 notice within a "Notice" text file distributed as part of such copies: "Krea 2 is licensed
 under the Krea 2 Community License Agreement. For more information, visit https://krea.ai/krea-2-licensing."
 3.2 Derivative Distribution Requirements. In the case of distribution of Derivatives
 made by you: (a) your attribution notice must state that you have modified the Krea Model;
 (b) any terms you impose on recipients of your Derivatives must not conflict with this Agreement,
 must not restrict their rights to use the Krea Model under this Agreement, and must include
 warranty and liability protections for Krea that are at least as strong as those in this Agreement;
 and (c) you must not represent that your Derivatives are official Krea products or endorsed
 by Krea, unless Krea authorizes you to do so in writing.
 3.3 No Removal of Notices. You shall not remove, alter, or obscure any copyright
 notices, license terms, attribution notices, or other proprietary markings contained in or
 accompanying the Krea Model.

 4. RESTRICTIONS AND PROHIBITED USES
 4.1 General Restrictions. You shall not, and shall not permit any third party
 to:
 (a) Use the Krea Model, any Derivative, or any Output in violation of applicable law,
 regulation, this Agreement, or the Acceptable Use Policy ;

 (b) Sublicense, sell, lease, or otherwise transfer the Krea Model or any rights therein,
 except as expressly permitted under Section 3 (Distribution Requirements);

 (c) Circumvent or remove any security, usage restrictions, content provenance, or
 watermarking mechanisms in the Krea Model; or

 (d) Use or distribute the Krea Model in any manner that does not comply with applicable
 trade compliance laws and regulations, including United States export control and
 sanctions laws.

 4.2 Content Filtering Requirement. You must implement reasonable and appropriate
 Content Filter measures to detect, prevent, and mitigate the generation or distribution of
 prohibited, harmful, or unlawful content through your deployment of the Krea Model or any Derivative.
 Such measures may include, but are not limited to: (a) open-source content classifiers, such
 as Falconsai/nsfw_image_detection, NudeNet, or CompVis safety checker; (b) commercial content
 moderation APIs, such as Hive Moderation or Microsoft Azure AI Content Safety; (c) manual human
 review processes; and/or (d) any combination of the foregoing or other technically appropriate
 measures.
 The foregoing Content Filters are provided as examples only and do not constitute an
 endorsement, recommendation, or warranty by Krea. Krea is not responsible for the
 accuracy, availability, licensing terms, or performance of any third-party Content
 Filters. You are solely responsible for evaluating and selecting Content Filters
 appropriate to your use case and applicable legal requirements.
 4.3 Content Provenance and AI Disclosure. Where required by applicable law,
 regulation, or platform policy, you must clearly disclose that Outputs were generated using
 artificial intelligence. You are solely responsible for compliance with all applicable content
 provenance, labeling, and disclosure requirements.
 4.4 Acceptable Use Policy Compliance. You must comply with the Acceptable Use Policy , which is incorporated herein by
 reference.

 5. INTELLECTUAL PROPERTY
 5.1 Krea's Ownership. As between you and Krea, Krea retains all right, title,
 and interest in and to the Krea Model, including all intellectual property rights therein.
 Nothing in this Agreement transfers or assigns to you any ownership interest in the Krea Model.
 5.2 Ownership of Derivatives. Subject to Krea's ownership of the underlying
 Krea Model, you own all right, title, and interest in and to any Derivatives that you create,
 including any original contributions, modifications, or improvements made by you. Such ownership
 is subject to and does not limit Krea's rights in the underlying Krea Model or your obligations
 under this Agreement.
 5.3 Outputs. You own all Outputs you generate, subject to your compliance
 with this Agreement. Krea claims no ownership of Outputs. You are solely and exclusively responsible
 for all Outputs, including their content, accuracy, legality, and any and all consequences
 of their use or distribution.
 5.4 Trademarks and Implied Licenses. You may use the Krea name only as set
 forth in Section 3 (Distribution Requirements). No other license or right in any Krea intellectual
 property is granted or implied.

 6. DISCLAIMER OF WARRANTIES
 Unless required by applicable law, the Krea Model is provided "as is" and "with all
 faults" without warranty of any kind, express or implied, including but not limited to the
 warranties of merchantability, fitness for a particular purpose, title, non-infringement,
 or accuracy. Krea does not warrant that the Krea Model will meet your requirements, that
 the operation of the Krea Model will be uninterrupted or error-free, or that defects in
 the Krea Model will be corrected.
 Krea makes no representations or warranties regarding the accuracy, reliability,
 completeness, or quality of any Outputs generated by the Krea Model. You acknowledge that
 Outputs may contain errors, inaccuracies, biases, content that infringes or
 misappropriates third-party intellectual property or other rights, or objectionable
 content, and you assume all risk associated with your use of any Outputs. You are solely
 responsible for determining the appropriateness of using the Krea Model and assume all
 risks associated with your use of the Krea Model and any Outputs.

 7. LIMITATION OF LIABILITY
 To the maximum extent permitted by applicable law, in no event shall Krea, its affiliates,
 officers, directors, employees, agents, licensors, or suppliers be liable for any
 indirect, incidental, special, consequential, punitive, or exemplary damages, including
 but not limited to damages for loss of profits, goodwill, use, data, or other intangible
 losses, arising out of or in connection with this Agreement or your use of or inability to
 use the Krea Model, regardless of the theory of liability (contract, tort, products
 liability, strict liability, warranty or otherwise) and even if Krea has been advised of
 the possibility of such damages. The limitations of liability set forth in this section
 shall apply notwithstanding any failure of essential purpose of any limited remedy.

 8. INDEMNIFICATION
 You will indemnify, defend, and hold harmless Krea and its affiliates, officers,
 directors, employees, agents, licensors, and suppliers from and against any and all
 claims, demands, actions, suits, proceedings, losses, damages, liabilities, costs, and
 expenses (including reasonable attorneys' fees and court costs) arising out of or in
 connection with: (a) your access to, use, deployment, or distribution of the Krea Model,
 any Derivative, or any Output; (b) any Derivative created by you or any Output generated
 by you, including any claim arising from the content, accuracy, or legality of such
 Output; (c) your breach of this Agreement, including your failure to implement content
 filters where required (d) your violation of any applicable law, regulation, or
 third-party right; and (e) any claim that your use of the Krea Model, any Derivative, or
 any Output infringes, misappropriates, or otherwise violates any intellectual property,
 privacy, publicity, or other right of any third party.
 Krea reserves the right, at your expense, to assume the exclusive defense and control of
 any matter subject to indemnification by you, and you agree to cooperate with Krea's
 defense of such claims. You shall not settle any claim without Krea's prior written
 consent.
 For the avoidance of doubt, Krea has no obligation to indemnify, defend, or hold harmless
 you or any third party for any claim, loss, or liability arising from or related to the
 Krea Model, any Derivative, any Output, or this Agreement. All indemnification obligations
 under this Agreement run solely from you to Krea.

 9. TERMINATION
 9.1 Termination for Breach. This Agreement and all rights granted hereunder
 will terminate automatically and immediately upon any breach by you of any term or condition
 of this Agreement.
 9.2 Termination for Convenience. Krea may terminate this Agreement or any
 rights granted to you under this Agreement for any reason upon thirty (30) days' prior written
 or electronic notice to you.
 9.3 Litigation Termination. If you bring any legal claim or initiate any legal
 proceeding (including any cross-claim or counterclaim) against Krea or any other person or
 entity arising out of or relating to the Krea Model, any Derivative, any Output, or this Agreement,
 all licenses granted to you under this Agreement will automatically terminate as of the date
 such claim or proceeding is filed.
 9.4 Effect of Termination. Upon termination of this Agreement for any reason,
 you must immediately cease all use of the Krea Model and any Derivatives, and destroy all copies
 of the Krea Model and any Derivatives in your possession or control. Termination shall not
 relieve you of any obligations accrued prior to termination, including indemnification obligations.
 9.5 Survival. Sections 1, 4, 5, 6, 7, 8, 9.4, 9.5, and 10 shall survive any
 termination or expiration of this Agreement.

 10. GENERAL
 10.1 Governing Law. This Agreement shall be governed by and construed in accordance
 with the laws of the State of Delaware, United States of America, without regard to its conflict
 of laws principles.
 10.2 Entire Agreement. This Agreement, together with the Acceptable Use Policy
 incorporated herein by reference, constitutes the entire agreement between you and Krea with
 respect to the subject matter hereof and supersedes all prior or contemporaneous communications,
 representations, or agreements, whether oral or written.
 10.3 Severability and Waiver. If any provision of this Agreement is held invalid
 or unenforceable, the remaining provisions continue in full force and effect. Krea's failure
 to exercise or enforce any right or provision of this Agreement will not operate as a waiver
 of such right or provision.

```

### `NOTICE` (verbatim)
Source: https://huggingface.co/Vaelico/Wulver/blob/main/NOTICE

```text
Krea 2 - Wulver (v0.5; the v0.1 beta files are also in this repository)

This model is a modified version (full fine-tune / Derivative) of the Krea 2 model by Krea.

Krea 2 is licensed under the Krea 2 Community License Agreement. For more information, visit https://krea.ai/krea-2-licensing.

Modifications (v0.5): full-parameter fine-tune of Krea 2 Raw on a curated anthro/furry/kemono/anime dataset with multi-format captions and artist tokens (13 epochs at 512 px, the last one with a learning-rate anneal, followed by an artist pass at 512 px and a final curated pass at 1024 px). The Turbo files merge the official Krea 2 Turbo LoRA by Krea into these weights at strength 1.0. The fp8, int8 ConvRot and W4A8 ConvRot files are format conversions of the same weights.

Modifications (v0.1): full-parameter fine-tune of Krea 2 Raw on a curated anthro/furry/kemono/anime dataset with multi-format captions; the Turbo files merge the official Krea 2 Turbo LoRA at a tuned strength.

Weights, text encoder and VAE architecture unchanged.

This Derivative is distributed under the same Krea 2 Community License Agreement (see LICENSE.md), including its Acceptable Use Policy (https://www.krea.ai/krea-2-use-policy). Recipients are bound by that Agreement. Not affiliated with or endorsed by Krea.

```

### Model card: License section (verbatim)

```text
This is a modified version of the **Krea 2** model by Krea.
Krea 2 is licensed under the [Krea 2 Community License Agreement](https://krea.ai/krea-2-licensing) —
by using this model you agree to its terms (including the [Acceptable Use Policy](https://www.krea.ai/krea-2-use-policy)).
The full license text is included as `LICENSE.md` and the attribution notice as `NOTICE` in this repository.
Not affiliated with or endorsed by Krea.

<div align="center">
  <img src="assets/vaelico-logo.png" width="40" alt="Vaelico"><br>
  <em>by Vaelico — generate online shortly at <a href="https://vaelico.ai">vaelico.ai</a></em>
</div>
```

## Family `ine007/wainsfwillustrious-v140`

- Representative repo: https://huggingface.co/Ine007/waiNSFWIllustrious_v140 (15,216 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: https://freedevproject.org/faipl-1.0-sd/
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `nvidia/fixer`

- Representative repo: https://huggingface.co/nvidia/Fixer (15,209 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

### Model card: License section (verbatim)

```text
Your use of the model is governed by the [NVIDIA Open Model License Agreement](https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/).
```

## Family `unsloth/gemma-2`

- Representative repo: https://huggingface.co/unsloth/gemma-2-2b-it (15,017 downloads)
- Other repos: none
- HF license tags in family: gemma
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `llamaindex/ocria-nano-1`

- Representative repo: https://huggingface.co/llamaindex/OCRia-nano-1 (14,857 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: LICENSE
- Gated: no

### `LICENSE` (verbatim)
Source: https://huggingface.co/llamaindex/OCRia-nano-1/blob/main/LICENSE

```text
                    OCRia-nano-1 MODEL LICENSE

Licensor: LlamaIndex, Inc.
Based on the AI Pubs Open RAIL-M License, Version 0.1, March 2, 2023 (http://licenses.ai/), as modified below.

LICENSING INQUIRIES: Anyone interested in licensing the Model or the Licensed Code, including for uses that Attachment A restricts, may contact LlamaIndex at https://www.llamaindex.ai/contact. This notice does not change the terms below.

PLEASE READ THESE TERMS CAREFULLY BEFORE USING THE MODEL, THE LICENSED CODE OR A DERIVATIVE WORK OF EITHER MADE AVAILABLE IN CONNECTION WITH THESE TERMS.  BY DOWNLOADING, REPRODUCING, DISTRIBUTING OR USING THE MODEL, THE LICENSED CODE OR A DERIVATIVE WORK OF EITHER IN ANY MANNER, YOU (“YOU”) AGREE TO BE BOUND BY THESE TERMS (THE “AGREEMENT”) TO THE EXCLUSION OF ALL OTHER TERMS. YOU REPRESENT AND WARRANT THAT YOU HAVE THE AUTHORITY TO ENTER INTO THIS AGREEMENT; IF YOU ARE ENTERING INTO THIS AGREEMENT ON BEHALF OF AN ORGANIZATION OR ENTITY, REFERENCES TO AND “YOU” IN THIS AGREEMENT, REFER TO THAT ORGANIZATION OR ENTITY. IF YOU DO NOT AGREE TO ALL OF THE FOLLOWING, YOU MAY NOT DOWNLOAD, REPRODUCE, DISTRIBUTE OR USE THE MODEL, THE LICENSED CODE OR A DERIVATIVE WORK OF EITHER IN ANY MANNER.
 Section  I:  PREAMBLE
This OpenRAIL-M License, as modified, is generally applicable to any machine-learning Model.
The “Open” nomenclature indicates that the licensed Model is be freely accessible to downstream and other users.  The “RAIL” nomenclature indicates that there are use restrictions prohibiting the use of the Model. These restrictions are intended to avoid potential misuse. This License specifies that the  use restrictions in the original License must apply to such derivatives. As modified, this License also covers the Licensed Code that Licensor distributes with the Model, on the same terms as the Model (see paragraph 1A).
NOW THEREFORE, You and Licensor agree as follows:
1. Definitions
(a) “Complementary Material” means the applicable source code and scripts used to define, run, load, benchmark or evaluate the Model, and used to prepare data for training or evaluation, if any. This includes any accompanying documentation, tutorials, examples, and any related information, if any. Complementary Material is not licensed under this License, except for the Licensed Code, which is.
(b) "Contribution" means any work, including the original version of the Model and any modifications or additions to that Model or Derivatives of the Model thereof, that is intentionally submitted to Licensor for inclusion in the Model by the rights owner or by an individual or legal entity authorized to submit on behalf of the rights owner. For the purposes of this definition, “submitted” means any form of electronic, verbal, or written communication sent to the Licensor or its representatives, including but not limited to communication on electronic mailing lists, source code control systems, and issue tracking systems that are managed by, or on behalf of, the Licensor for the purpose of discussing and improving the Model, but excluding communication that is conspicuously marked or otherwise designated in writing by the rights owner as "Not a Contribution."
(c) "Contributor"  means Licensor and any individual or legal entity on behalf of whom a Contribution has been received by Licensor and subsequently incorporated within the Model.
(d) “Data” means a collection of information and/or content extracted from the dataset used with the Model, including to train, pretrain, or otherwise evaluate the Model. The Data is not licensed under this License.
(e) “Derivatives of the Model” means all modifications to the Model, works based on the Model, or any other model which is created or initialized by transfer of patterns of the weights, parameters, activations or output of the Model, to the other model, in order to cause the other model to perform similarly to the Model, including - but not limited to - distillation methods entailing the use of intermediate data representations or methods based on the generation of synthetic data by the Model for training the other model.
(f) “Distribution” means any transmission, reproduction, publication, distribution, or other sharing of the Licensed Materials to a third party, including providing the Model or the Licensed Code as a hosted service made available by electronic or other remote means, including but not limited to API-based or web access.
(g) “Harm” includes but is not limited to physical, mental, psychological, financial and reputational damage, pain, or loss
(h) "License" means the terms and conditions for use, reproduction, and Distribution as defined in this document.
(i) “Licensor” means LlamaIndex, Inc., the rights owner of the Model, together with any entity authorized by it to distribute the Model.
(j) “Model” means any accompanying machine-learning based assemblies (including checkpoints), consisting of learnt weights, parameters (including optimizer states), corresponding to the model architecture as embodied in the Complementary Material, that have been trained or tuned, in whole or in part on the Data, using the Complementary Material.
(k) “Output” means the results of operating a Model or the Licensed Code as embodied in informational content resulting therefrom, including transcriptions and layout boxes.
(l) “Third Parties” means individuals or legal entities that are not under common control with Licensor or You.
(m) "You" (or "Your")  means an individual or legal entity exercising permissions granted by this License and/or making use of the Model for whichever purpose and in any field of use, including usage of the Model in an end-use application, including but not limited to a chatbot, translator, or image generator.
(n) “Research Purposes” means (i) non-commercial research, teaching and study, including at academic and non-profit institutions; (ii) evaluating or benchmarking the Model, by any person or organization, including publishing the results; and (iii) internal research and development that does not use the Model, its Derivatives or its Output in a product, service or production workflow offered to or used for third parties or for Your business operations.
(o) “Competing Service” means any product or service, including any API, hosted service or software, that offers document parsing, optical character recognition, or extraction of text, tables, charts or fields from documents, and that competes with any product or service offered by Licensor or its affiliates, including LlamaParse and LlamaCloud.
(p) “Licensed Code” means the configuration and data files (including character sets and model metadata), and any source code, that Licensor distributes together with the Model under this License in the repository in which Licensor publishes the Model, and any other file Licensor marks as licensed under this License. LiteParse, the software Licensor publishes to run the Model, is licensed separately under the Apache License, Version 2.0, and is not Licensed Code.
(q) “Derivatives of the Licensed Code” means any modification of the Licensed Code, any work based on or derived from the Licensed Code, including a translation or port of it to another programming language or framework, and any software that incorporates the Licensed Code in whole or in part.
(r) “Licensed Materials” means the Model, Derivatives of the Model, the Licensed Code and Derivatives of the Licensed Code.
1A. Licensed Code. Every grant, condition, use-based restriction and other provision of this License that applies to the Model applies equally to the Licensed Code, and every provision that applies to Derivatives of the Model applies equally to Derivatives of the Licensed Code. In particular, the Licensed Code may be used, reproduced, modified and Distributed only as this License permits for the Model, and the use-based restrictions of Attachment A, including its revenue and funding thresholds and the Competing Service restriction, apply to the Licensed Code and to its Output. The Licensed Code is not open-source software.
                                              Section II:   INTELLECTUAL PROPERTY RIGHTS
Both copyright and patent grants may apply to the Model and Derivatives of the Model. The Model and Derivatives of the Model are subject to additional terms as described in Section III, which shall govern the use of the Model and Derivatives of the Model even in the event Section II is held unenforceable.
2. Grant of Copyright License. Subject to the terms and conditions of this License, each Contributor hereby grants to You a perpetual, worldwide, non-exclusive, no-charge, royalty-free, irrevocable copyright license to reproduce, prepare, publicly display, publicly perform, sublicense, and distribute the Model and Derivatives of the Model.
3. Grant of Patent License. Subject to the terms and conditions of this License and where and as applicable, each Contributor hereby grants to You a perpetual, worldwide, non-exclusive, no-charge, royalty-free, irrevocable (except as stated in this paragraph) patent license to make, have made, use, offer to sell, sell, import, and otherwise transfer the Model and/or Derivatives of the Model where such license applies only to those patent claims licensable by such Contributor that are necessarily infringed by their Contribution(s) alone or by combination of their Contribution(s) with the Model or Derivatives of the Model to which such Contribution(s) was submitted. If You institute patent litigation against any entity (including a cross-claim or counterclaim in a lawsuit) alleging that the Model or Derivative of the Model and/or a Contribution incorporated within the Model or Derivative of the Model constitutes direct or contributory patent infringement, then any patent licenses granted to You under this License for the Model and/or Derivative of the Model shall terminate as of the date such litigation is asserted or filed.
Section III: CONDITIONS OF USAGE, DISTRIBUTION AND REDISTRIBUTION
4. Distribution and Redistribution. You may host the Model or Derivatives of the Model for remote access by Third Parties, including but not limited to  software-as-a-service, reproduce,  or Distribute copies of the Model or Derivatives of the Model thereof in any medium, with or without modifications, provided that You meet the conditions in this Section III:
(a) Use-based restrictions in paragraph 5 MUST be included as an enforceable provision by You in any type of legal agreement (for example, a license) governing the use and/or distribution of the Model or Derivatives of the Model, and You shall give notice to subsequent users You Distribute to, that the Model and Derivatives of the Model are subject to paragraph 5;
(b) You must give any Third Party recipients of the Model or Derivatives of the Model a copy of this License;
(c) You must cause any modified files to carry prominent notices stating that You changed the files; and
(d) You must retain all copyright, patent, trademark, and attribution notices excluding those notices that do not pertain to any part of the Model or  Derivatives of the Model.
You may add Your own copyright statement to Your modifications and may provide additional or different license terms and conditions, consistent with paragraph 4.a., for use, reproduction, or Distribution of Your modifications, or for any such Derivatives of the Model as a whole, provided Your use, reproduction, and Distribution of the Model otherwise complies with the conditions stated in this License.
5. Use-based restrictions. The restrictions set forth in Attachment A are considered Use-based restrictions. Accordingly, You cannot use the Model or the Derivatives of the Model in violation of such restrictions. You may use the Model subject to this License, including only for lawful purposes and in accordance with the License. Use may include creating any content with, fine-tuning, updating, running, training, evaluating and/or re-parametrizing the Model. You shall require all of Your users who use the Model or a Derivative of the Model to comply with the terms of this paragraph 5.
6.  The Output You Generate. Except as set forth herein, Licensor claims no rights in the Output You generate using the Model. You are solely responsible for the Output you generate and its subsequent uses. No use of the Output can contravene any provision as stated in the License.
7.  Attribution.  In connection with any use or Distribution of any Model or Derivatives of the Model, You agree to give appropriate credit and attribution to Licensor, provide a link to the original Model or Derivatives of the Model, provide a copy of this License, and identify any changes You have made to the Model or Derivatives of the Model (collectively, the “Attribution”).  The Attribution must not suggest endorsement by any Licensor.
8.  Share-a-Like.  As a condition to the license and authorizations herein, You agree to apply this License (to the exclusion of all others) to any and all copies of the Model, Derivatives of the Model, and any changes or improvements to the Model or Derivatives of the Model. This paragraph does not apply to Output, except that Output may not be used to create a Derivative of the Model (for example, by distillation) other than for Research Purposes.
Section IV: OTHER PROVISIONS
9. Updates and Runtime Restrictions. To the maximum extent permitted by law, Licensor reserves the right to restrict (remotely or otherwise) usage of the Model in violation of this License, update the Model through electronic means, or cause modification to the Output resulting from updates to the Model based.
10. Trademarks and related. Nothing in this License permits You to make use of Licensors’ trademarks, trade names, logos or to otherwise suggest endorsement or misrepresent the relationship between the parties; and any rights not expressly granted herein are reserved by the Licensors.
11. Disclaimer of Warranty. Unless required by applicable law or agreed to in writing, Licensor provides the Model (and each Contributor provides its Contributions) on an "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied, including, without limitation, any warranties or conditions of TITLE, NON-INFRINGEMENT, MERCHANTABILITY, or FITNESS FOR A PARTICULAR PURPOSE. You are solely responsible for determining the appropriateness of using or redistributing the Model and Derivatives of the Model, and assume any risks associated with Your exercise of permissions under this License.
12. Limitation of Liability. In no event and under no legal theory, whether in tort (including negligence), contract, or otherwise, unless required by applicable law (such as deliberate and grossly negligent acts) or agreed to in writing, shall any Contributor be liable to You for damages, including any direct, indirect, special, incidental, or consequential damages of any character arising as a result of this License or out of the use or inability to use the Model (including but not limited to damages for loss of goodwill, work stoppage, computer failure or malfunction, or any and all other commercial damages or losses), even if such Contributor has been advised of the possibility of such damages.
13. Accepting Warranty or Additional Liability. While Distributing the Model or Derivatives of the Model, You may choose to charge a fee in exchange for support, warranty, indemnity, or other obligations and/or rights consistent with this License. However, in accepting such obligations, You may act only on Your own behalf and on Your sole responsibility, not on behalf of any other Contributor or Licensor, and only if You agree to indemnify, defend, and hold each Contributor and the Licensor harmless for any liability incurred by, or claims asserted against, such Contributor or Licensor by reason of your accepting any such warranty or additional liability.
14. If any provision of this License is held to be invalid, illegal or unenforceable, the remaining provisions shall be unaffected thereby and remain valid as if such provision had not been set forth herein.
END OF TERMS AND CONDITIONS

 Attachment A
USE RESTRICTIONS
As conditions to the Licenses set forth in this Agreement, You agree not to use, reproduce, modify, create or Distribute the Licensed Materials or Output (collectively, “Use”)  in any of the following ways:
1. Legal:
(a) In any way that violates any applicable national, federal, state, local or international law or regulation; or
(b) to directly or indirectly infringe or misappropriate any third party intellectual property rights (including those of Licensor or any Contributor)
2. Commercial:
(a) for any purpose if You (your employer, or the entity you are affiliated with) generated more than two million US Dollars ($2,000,000) in gross revenue in the prior year, except where Your Use is limited to personal use or Research Purposes;
(b) for any purpose if You (your employer, or the entity you are affiliated with) has raised more than two million US dollars ($2,000,000) in total equity or debt funding from any source, except where Your Use is limited to personal use or Research Purposes; or
(c) to provide, or as part of, a Competing Service, whatever Your revenue or funding, except for Research Purposes.
Anyone interested in licensing the Model or the Licensed Code, including commercial and broader use licenses for the uses restricted above, may contact LlamaIndex at: https://www.llamaindex.ai/contact

Attachment B
THIRD-PARTY NOTICE
The Model was trained by Licensor and does not include third-party model weights. Part of its training labels were produced by OCRia-1, a model of Licensor; training also used public datasets under their own licenses, as listed in the Model's technical report. The Data is not licensed under this License.
The Model is run by LiteParse (https://github.com/run-llama/liteparse), licensed under the Apache License, Version 2.0, and by ONNX Runtime (https://github.com/microsoft/onnxruntime), licensed under the MIT License, or tract (https://github.com/sonos/tract), licensed under the Apache License, Version 2.0 or the MIT License. None of these are included in the Model, and each is governed by its own license.

```

### Model card: License section (verbatim)

```text
The weights are released under the [OCRia-nano-1 Model License](LICENSE), based on the AI Pubs Open RAIL-M license:

- **Free for research:** academic and non-profit research, teaching, evaluation and benchmarking by anyone (including
  publishing the results), and internal R&D that does not reach a product or production workflow.
- **Free for personal use, and for commercial use** by organizations under $2M in annual revenue and under $2M in
  total funding.
- **Commercial license needed** above those thresholds, and for any use in a document parsing, OCR or extraction
  product or service that competes with LlamaParse or LlamaCloud, whatever your size.

**Licensing:** anyone interested in licensing OCRia-nano-1 may contact LlamaIndex at
[https://www.llamaindex.ai/contact](https://www.llamaindex.ai/contact).

You own your outputs. [LiteParse](https://github.com/run-llama/liteparse), which runs the models, is open source under
the Apache License 2.0 and is not covered by this license; ONNX Runtime (MIT), which LiteParse downloads to run them,
keeps its own license. See Attachment B of the license.
```

## Family `johnny-z/anima-light-lavender`

- Representative repo: https://huggingface.co/Johnny-Z/Anima-Light-Lavender (14,525 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: https://huggingface.co/circlestone-labs/Anima/resolve/main/LICENSE.md
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `digiplay/dreamshaper-8`

- Representative repo: https://huggingface.co/digiplay/DreamShaper_8 (14,098 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `apple/mobilevit-xx-small`

- Representative repo: https://huggingface.co/apple/mobilevit-xx-small (13,940 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

### `LICENSE` (verbatim)
Source: https://huggingface.co/apple/mobilevit-xx-small/blob/main/LICENSE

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

* Term and Termination: The term of this Agreement will begin upon your
  acceptance of this Agreement or use of the Apple Machine Learning Research
  Model and will continue until terminated in accordance with the following
  terms. Apple may terminate this Agreement at any time if You are in breach of
  any term or condition of this Agreement. Upon termination of this Agreement,
  You must cease to use all Apple Machine Learning Research Models and Model
  Derivatives and permanently delete any copy thereof. Sections 3, 6 and 7 will
  survive termination.

* Disclaimer and Limitation of Liability: This Apple Machine Learning Research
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

* Governing Law: This Agreement will be governed by and construed under the laws
  of the State of California without regard to its choice of law principles. The
  Convention on Contracts for the International Sale of Goods shall not apply to
  the Agreement except that the arbitration clause and any arbitration hereunder
  shall be governed by the Federal Arbitration Act, Chapters 1 and 2. 

Copyright (C) 2025 Apple Inc. All Rights Reserved.

```

