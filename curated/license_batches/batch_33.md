# License batch 33 (2026-12-01)

> For each model family below, classify into tiers A-E per 03_license_tiers.md (strict policy: debatable cases take the more conservative tier with a treatment_note). For each, output YAML: family, license_name, tier, conditions (list: mau_cap, attribution, naming_restriction, aup, maas_restriction, region_exclusion, output_use_restriction, copyleft_scope, non_commercial), the verbatim clause (<= 2 sentences) driving each condition, effective use-case verdicts (internal_tool, saas, on_device, finetune_redistribute, api_resale: allowed / conditional / prohibited / unclear), treatment_note, and confidence. Mark anything ambiguous E.

## Family `internlm/internlm2`

- Representative repo: https://huggingface.co/internlm/internlm2-chat-7b (57,945 downloads)
- Other repos: internlm/internlm2-chat-1_8b
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `nvidia/music-flamingo`

- Representative repo: https://huggingface.co/nvidia/music-flamingo-hf (62,590 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

### Model card: License section (verbatim)

```text
The model is released under the [NVIDIA OneWay Noncommercial License](static/NVIDIA-OneWay-Noncommercial-License_22Mar2022-academic.docx). Portions of the dataset generation are also subject to the [Qwen Research License](https://huggingface.co/Qwen/Qwen2.5-3B/blob/main/LICENSE) and OpenAI’s [Terms of Use](https://openai.com/policies/terms-of-use).
```

## Family `diffusers/stable-diffusion-xl-1.0-inpainting-0.1`

- Representative repo: https://huggingface.co/diffusers/stable-diffusion-xl-1.0-inpainting-0.1 (62,429 downloads)
- Other repos: none
- HF license tags in family: openrail++
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `state-spaces/mamba`

- Representative repo: https://huggingface.co/state-spaces/mamba-130m-hf (49,909 downloads)
- Other repos: state-spaces/mamba-2.8b-hf, state-spaces/mamba-1.4b-hf, state-spaces/mamba-370m-hf, state-spaces/mamba-790m-hf
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `bigcode/starcoder2`

- Representative repo: https://huggingface.co/bigcode/starcoder2-3b (36,581 downloads)
- Other repos: bigcode/starcoder2-7b, bigcode/starcoder2-15b
- HF license tags in family: bigcode-openrail-m
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

### Model card: License section (verbatim)

```text
The model is licensed under the BigCode OpenRAIL-M v1 license agreement. You can find the full agreement [here](https://huggingface.co/spaces/bigcode/bigcode-model-license-agreement).
```

## Family `sentence-transformers/multi-qa-distilbert-cos-v1`

- Representative repo: https://huggingface.co/sentence-transformers/multi-qa-distilbert-cos-v1 (60,826 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `baichuan-inc/baichuan2`

- Representative repo: https://huggingface.co/baichuan-inc/Baichuan2-7B-Chat (60,545 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: https://huggingface.co/baichuan-inc/Baichuan2-7B-Chat/blob/main/Community%20License%20for%20Baichuan2%20Model.pdf
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `baai/bge-multilingual-gemma2`

- Representative repo: https://huggingface.co/BAAI/bge-multilingual-gemma2 (60,527 downloads)
- Other repos: none
- HF license tags in family: gemma
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `silvermoong/silvermoonmix-anima-evolved`

- Representative repo: https://huggingface.co/silvermoong/SilvermoonMix-Anima-Evolved (59,938 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: LICENSE.md
- Gated: no

### `LICENSE.md` (verbatim)
Source: https://huggingface.co/silvermoong/SilvermoonMix-Anima-Evolved/blob/main/LICENSE.md

```text
CircleStone Labs Non-Commercial License v1.2

CircleStone Labs LLC (“we” or “our” or “Company”) is pleased to make the weights, parameters, and inference code for the CircleStone Models (as defined below) freely available for your non-commercial and non-production use as set forth in this CircleStone Labs Non-Commercial License (“License”).  “Models” includes all model elements, such as weights, algorithms, software, checkpoints, parameters, source code (inference code, evaluation code, and if applicable, fine-tuning code) and any other materials associated with the CircleStone AI models made available by Company under this License, including if any, the technical documentation, manuals, and instructions for the use and operation thereof (individually and collectively, the “CircleStone Models”). Note that we may also make available certain elements of what is included in the definition of “CircleStone Model” under a separate license, such as the inference code, and nothing in this License will be deemed to restrict or limit any other licenses granted by us in such elements.

By downloading, accessing, using, Distributing (as defined below), or creating a Derivative (as defined below) of the CircleStone Model, you agree to the terms of this License. If you do not agree to this License, then you do not have any rights to access, use, Distribute or create a Derivative of the CircleStone Model and you must immediately cease using the CircleStone Model. If you are agreeing to be bound by the terms of this License on behalf of your employer or other entity, you represent and warrant to us that you have full legal authority to bind your employer or such entity to this License. If you do not have the requisite authority, you may not accept the License or access the CircleStone Model on behalf of your employer or other entity.

1. Definitions.
- a. “Derivative”  means any (i) modified version of the CircleStone Model (including but not limited to any customized or fine-tuned version thereof), (ii) work based on the CircleStone Model, including Low-rank Adaptations (“LoRAs”) and textual inversions based on a CircleStone Model, or (iii) any other derivative work thereof. For the avoidance of doubt, Outputs are not considered Derivatives under this License.
- b. “Distribution” or “Distribute” or “Distributing” means providing or making available, by any means, a copy of the CircleStone Models and/or the Derivatives as the case may be, including by making the CircleStone Models and/or the Derivatives available to third-parties on a hosted basis.
- c. “Non-Commercial Purpose” means any of the following uses, but only so far as you do not receive any direct or indirect payment arising from the use of the CircleStone Model, or Derivatives: (i) personal use for research, experimentation, and testing for the benefit of public knowledge, personal study, private entertainment, hobby projects, or otherwise not directly or indirectly connected to any commercial activities, business operations, or employment responsibilities; (ii) internal use by commercial or for-profit entities for testing, evaluation, or non-commercial research and development in a non-production environment; and (iii) use by any charitable organization for charitable purposes, or for testing or evaluation. For clarity, use (a) for revenue-generating activity, (b) in direct interactions with or that has impact on third-party end users, or (c) to train, fine tune, or distill other models for commercial use, in each case, is not a Non-Commercial Purpose.
- d. “Outputs” means any content generated by the operation of the CircleStone Models or Derivatives from an input (such as an image input) or prompt (i.e., text instructions) provided by users. For the avoidance of doubt, Outputs do not include any components of the CircleStone Models, such as any fine-tuned versions of the CircleStone Models, any LoRAs or textual inversions, the weights, or parameters.
- e. “you” or “your” means the individual or entity entering into this License with Company.

2. License Grant.
- a. License. Subject to your compliance with this License, Company grants you a non-exclusive, worldwide, non-transferable, non-sublicensable, revocable, royalty free, and limited license to access, use, create Derivatives of, and Distribute the CircleStone Models and Derivatives solely for your Non-Commercial Purposes. The foregoing license is personal to you, and you may not assign or sublicense this License or any other rights or obligations under this License without Company’s prior written consent; any such assignment or sublicense will be void and will automatically and immediately terminate this License.  Any restrictions set forth herein regarding the CircleStone Model also apply to any Derivative you create or that are created on your behalf.
- b. Non-Commercial Use Only.  You may only access, use, Distribute, or create Derivatives of the CircleStone Model or Derivatives for Non-Commercial Purposes, unless otherwise expressly granted by this License.  If you want to use a CircleStone Model or a Derivative for any purpose that is not expressly authorized under this License, such as for a commercial activity, you must request a license from Company, which Company may grant to you in Company’s sole discretion and which additional use may be subject to a fee, royalty or other revenue share. Please refer to the details in the Model Card if you would like a commercial license.
- c. Selling Derivatives. Persons operating in an individual capacity may sell Derivatives owned or created by them. This includes (i) requiring payment to download model weights, (ii) paid commissions for the creation of Derivatives, whether the resulting model is published publicly or delivered privately to the Commissioner, (iii) collecting donations or payments of any kind for the creation of a Derivative. This right to sell Derivatives extends solely to the model weights, and not to any larger product, tool, or feature which incorporates the Model.
- d. Reserved Rights. The grant of rights expressly set forth in this License are the complete grant of rights to you in the CircleStone Model, and no other licenses are granted, whether by waiver, estoppel, implication, equity, or otherwise except as otherwise agreed in writing by Company. Company and its licensors reserve all rights not expressly granted by this License.
- e. Outputs. We claim no ownership rights in and to the Outputs. You are solely responsible for the Outputs you generate and their subsequent uses in accordance with this License. You may use Outputs for any purpose (including for commercial purposes), except as expressly prohibited herein.
- f. You are solely responsible for your use of all Outputs generated through the Models and/or any Derivatives, including for ensuring that such Outputs are used in a manner that is non-infringing and otherwise compliant with all applicable laws, rules and regulations.

3. Distribution. Subject to this License, you may Distribute copies of the CircleStone Model and/or Derivatives made by you, under the following conditions:
- a. you must make available a copy of this License to third-party recipients of the CircleStone Models and/or Derivatives you Distribute, and specify that any rights to use the CircleStone Models and/or Derivatives shall be directly granted by Company to said third-party recipients pursuant to this License;
- b. you must prominently display the following notice alongside the Distribution of the CircleStone Model or Derivative (such as via a “Notice” text file distributed as part of such CircleStone Model or Derivative) (the “Attribution Notice”):

“The CircleStone Model is licensed by CircleStone Labs LLC under the CircleStone Non-Commercial License. Copyright CircleStone Labs LLC.
IN NO EVENT SHALL CIRCLESTONE LABS LLC BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH USE OF THIS MODEL.”

- c. with respect to each licensee who purchases a commercial license to the Models, you agree that such licensee shall have the right to exercise such commercial license with respect to all Derivatives developed by you pursuant to the same terms and conditions agreed by the Company and such commercial licensee with respect to the Models; provided, that, you will not be entitled to receive any royalty fees, license fees or other remuneration in connection with the commercial licensee’s use of your Derivatives under such commercial license, and you hereby waive all right to receive any consideration in connection therewith;
- d. in the case of Distribution of Derivatives made by you: (i) you must also include in the Attribution Notice a statement that you have modified the applicable CircleStone Model; (ii) any terms and conditions you impose on any third-party recipients relating to Derivatives made by or for you shall neither limit such third-party recipients’ use of the CircleStone Model or any Derivatives made by or for Company in accordance with this License nor conflict with any of its terms and conditions and must include disclaimer of warranties and limitation of liability provisions that are at least as protective of Company as those set forth herein; and (iii) you must not misrepresent or imply, through any means, that the Derivatives made by or for you and/or any modified version of the CircleStone Model you Distribute under your name and responsibility is an official product of the Company or has been endorsed, approved or validated by the Company, unless you are authorized by Company to do so in writing; and

4. Restrictions.  You will not, and will not permit, assist or cause any third party to
- a. use, modify, copy, reproduce, create Derivatives of, or Distribute the CircleStone Model (or any Derivative thereof, or any data produced by the CircleStone Model), in whole or in part, (i) for any commercial or production purposes (with the exception that Outputs may be used commercially as per 2(d)), (ii) in any manner that infringes, misappropriates, or otherwise violates (or is likely to infringe, misappropriate, or otherwise violate) any third party’s legal rights, including rights of publicity or “digital replica” rights, (iii) in any unlawful, fraudulent, defamatory, or abusive activity, (iv) to generate unlawful content, including child sexual abuse material, or non-consensual intimate images; or (v) in any manner that violates any applicable laws, rules, regulations, directives, or governmental requirements;
- b. alter or remove copyright and other proprietary notices which appear on or in any portion of the CircleStone Model;
- c. utilize any equipment, device, software, or other means to circumvent or remove any security or protection used by Company in connection with the CircleStone Model, or to circumvent or remove any usage restrictions, or to enable functionality disabled by CircleStone Model;
- d. offer or impose any terms on the CircleStone Model that alter, restrict, or are inconsistent with the terms of this License; and
- e. directly or indirectly Distribute, export, or otherwise transfer CircleStone Model (i) to any individual, entity, or country prohibited by any applicable U.S. and non-U.S. export control and trade sanctions laws (“Export Laws”); (ii) to anyone on U.S. or non-U.S. government restricted parties lists; (iii) for any purpose prohibited by Export Laws, including nuclear, chemical or biological weapons, or missile technology applications; or (iv) use or download CircleStone Model if you or they are (a) located in a comprehensively sanctioned jurisdiction, (b) currently listed on any U.S. or non-U.S. restricted parties list, or (c) for any purpose prohibited by Export Laws.

5. DISCLAIMERS.  THE CIRCLESTONE MODELS ARE PROVIDED “AS IS” AND “WITH ALL FAULTS” WITH NO WARRANTY OF ANY KIND, EXPRESS OR IMPLIED. COMPANY EXPRESSLY DISCLAIMS ALL REPRESENTATIONS AND WARRANTIES, EXPRESS OR IMPLIED, WHETHER BY STATUTE, CUSTOM, USAGE OR OTHERWISE AS TO ANY MATTERS RELATED TO THE CIRCLESTONE MODELS, INCLUDING BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE, TITLE, SATISFACTORY QUALITY, OR NON-INFRINGEMENT. COMPANY MAKES NO WARRANTIES OR REPRESENTATIONS THAT THE CIRCLESTONE MODELS WILL BE ERROR FREE OR FREE OF VIRUSES OR OTHER HARMFUL COMPONENTS, OR PRODUCE ANY PARTICULAR RESULTS.

6. LIMITATION OF LIABILITY.  TO THE FULLEST EXTENT PERMITTED BY LAW, IN NO EVENT WILL COMPANY BE LIABLE TO YOU OR YOUR EMPLOYEES, AFFILIATES, USERS, OFFICERS OR DIRECTORS (A) UNDER ANY THEORY OF LIABILITY, WHETHER BASED IN CONTRACT, TORT, NEGLIGENCE, STRICT LIABILITY, WARRANTY, OR OTHERWISE UNDER THIS LICENSE, OR (B) FOR ANY INDIRECT, CONSEQUENTIAL, EXEMPLARY, INCIDENTAL, PUNITIVE OR SPECIAL DAMAGES OR LOST PROFITS, EVEN IF COMPANY HAS BEEN ADVISED OF THE POSSIBILITY OF SUCH DAMAGES. THE CIRCLESTONE MODELS, THEIR CONSTITUENT COMPONENTS, AND ANY OUTPUT (COLLECTIVELY, “MODEL MATERIALS”) ARE NOT DESIGNED OR INTENDED FOR USE IN ANY APPLICATION OR SITUATION WHERE FAILURE OR FAULT OF THE MODEL MATERIALS COULD REASONABLY BE ANTICIPATED TO LEAD TO SERIOUS INJURY OF ANY PERSON, INCLUDING POTENTIAL DISCRIMINATION OR VIOLATION OF AN INDIVIDUAL’S PRIVACY RIGHTS, OR TO SEVERE PHYSICAL, PROPERTY, OR ENVIRONMENTAL DAMAGE (EACH, A “HIGH-RISK USE”). IF YOU ELECT TO USE ANY OF THE MODEL MATERIALS FOR A HIGH-RISK USE, YOU DO SO AT YOUR OWN RISK. YOU AGREE TO DESIGN AND IMPLEMENT APPROPRIATE DECISION-MAKING AND RISK-MITIGATION PROCEDURES AND POLICIES IN CONNECTION WITH A HIGH-RISK USE SUCH THAT EVEN IF THERE IS A FAILURE OR FAULT IN ANY OF THE MODEL MATERIALS, THE SAFETY OF PERSONS OR PROPERTY AFFECTED BY THE ACTIVITY STAYS AT A LEVEL THAT IS REASONABLE, APPROPRIATE, AND LAWFUL FOR THE FIELD OF THE HIGH-RISK USE.

7. INDEMNIFICATION. You will indemnify, defend and hold harmless Company and our subsidiaries and affiliates, and each of our respective shareholders, directors, officers, employees, agents, successors, and assigns (collectively, the “Company Parties”) from and against any losses, liabilities, damages, fines, penalties, and expenses (including reasonable attorneys’ fees) incurred by any Company Party in connection with any claim, demand, allegation, lawsuit, proceeding, or investigation (collectively, “Claims”) arising out of or related to  (a) your access to or use of the CircleStone Models (including in connection with any Output, results or data generated from such access or use), including any High-Risk Use; (b) your violation of this License; or (c) your violation, misappropriation or infringement of any rights of another (including intellectual property or other proprietary rights and privacy rights). You will promptly notify the Company Parties of any such Claims, and cooperate with Company Parties in defending such Claims. You will also grant the Company Parties sole control of the defense or settlement, at Company’s sole option, of any Claims. This indemnity is in addition to, and not in lieu of, any other indemnities or remedies set forth in a written agreement between you and Company or the other Company Parties.

8. Termination; Survival.
- a. This License will automatically terminate upon any breach by you of the terms of this License.
- b. If you initiate any legal action or proceedings against Company or any other entity (including a cross-claim or counterclaim in a lawsuit), alleging that the CircleStone Models, any Derivative, or any part thereof, infringe upon intellectual property or other rights owned or licensable by you, then any licenses granted to you under this License will immediately terminate as of the date such legal action or claim is filed or initiated.
- c. Upon termination of this License, you must cease all use, access or Distribution of the CircleStone Model and any Derivatives.  The following sections survive termination of this License: 2(c), 2(d), 4-11.

9. Third Party Materials. The CircleStone Models may contain third-party software or other components (including free and open source software) (all of the foregoing, “Third Party Materials”), which are subject to the license terms of the respective third-party licensors. Your dealings or correspondence with third parties and your use of or interaction with any Third Party Materials are solely between you and the third party. Company does not control or endorse, and makes no representations or warranties regarding, any Third Party Materials, and your access to and use of such Third Party Materials are at your own risk.

10. Trademarks. You have not been granted any trademark license as part of this License and may not use any name, logo or trademark associated with Company without the prior written permission of Company, except to the extent necessary to make the reference required in the Attribution Notice as specified above or as is reasonably necessary in describing the CircleStone Model and its creators.

11. General. This License will be governed and construed under the laws of the State of Delaware without regard to conflicts of law provisions. If any provision or part of a provision of this License is unlawful, void or unenforceable, that provision or part of the provision is deemed severed from this License, and will not affect the validity and enforceability of any remaining provisions. The failure of Company to exercise or enforce any right or provision of this License will not operate as a waiver of such right or provision. This License does not confer any third-party beneficiary rights upon any other person or entity. This License, together with the documentation, contains the entire understanding between you and Company regarding the subject matter of this License, and supersedes all other written or oral agreements and understandings between you and Company regarding such subject matter.  Notwithstanding the foregoing, if you enter into a commercial license with the Company, then such commercial license will supersede this License in all respects.
```

### `NOTICE` (verbatim)
Source: https://huggingface.co/silvermoong/SilvermoonMix-Anima-Evolved/blob/main/NOTICE

```text
The CircleStone Model is licensed by CircleStone Labs LLC under the CircleStone Non-Commercial License. Copyright CircleStone Labs LLC.
IN NO EVENT SHALL CIRCLESTONE LABS LLC BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH USE OF THIS MODEL.

SilvermoonMix-Anima-Evolved is a modification of the Anima model by silvermoong. It is not an official CircleStone Labs product and does not imply their endorsement, approval, or validation.

Rights to use the Anima model and its derivatives are granted directly by CircleStone Labs under the accompanying CircleStone Labs Non-Commercial License v1.2 in LICENSE.md.

Built on NVIDIA Cosmos.
Anima is a derivative of nvidia/Cosmos-Predict2-2B-Text2Image and is subject to the NVIDIA Open Model License Agreement insofar as it applies to derivative models:
https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
```

### Model card: License section (verbatim)

```text
Use is subject to the [CircleStone Labs Non-Commercial License v1.2](LICENSE.md), including its stated exceptions. Generated images may be used commercially under its terms. Rights to use the Anima model and its derivatives are granted directly by CircleStone Labs under that license.

SilvermoonMix-Anima-Evolved is a modification of Anima by silvermoong. It is not an official CircleStone Labs product and does not imply their endorsement, approval, or validation.

> The CircleStone Model is licensed by CircleStone Labs LLC under the CircleStone Non-Commercial License. Copyright CircleStone Labs LLC.
> IN NO EVENT SHALL CIRCLESTONE LABS LLC BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH USE OF THIS MODEL.

Built on NVIDIA Cosmos. Anima is a derivative of [Cosmos-Predict2-2B-Text2Image](https://huggingface.co/nvidia/Cosmos-Predict2-2B-Text2Image); the [NVIDIA Open Model License Agreement](https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/) applies insofar as it governs derivative models. See also [NOTICE](NOTICE).
```

## Family `bosonai/higgs-tts-3`

- Representative repo: https://huggingface.co/bosonai/higgs-tts-3-4b (59,596 downloads)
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

