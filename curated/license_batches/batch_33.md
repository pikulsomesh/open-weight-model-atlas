# License batch 33 (2026-11-30)

> For each model family below, classify into tiers A-E per 03_license_tiers.md (strict policy: debatable cases take the more conservative tier with a treatment_note). For each, output YAML: family, license_name, tier, conditions (list: mau_cap, attribution, naming_restriction, aup, maas_restriction, region_exclusion, output_use_restriction, copyleft_scope, non_commercial), the verbatim clause (<= 2 sentences) driving each condition, effective use-case verdicts (internal_tool, saas, on_device, finetune_redistribute, api_resale: allowed / conditional / prohibited / unclear), treatment_note, and confidence. Mark anything ambiguous E.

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

## Family `noctaluna/krea2-noct-uncensored`

- Representative repo: https://huggingface.co/Noctaluna/Krea2-Noct-Uncensored (59,473 downloads)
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

## Family `snunlp/kr-sbert-v40k-kluenli-augsts`

- Representative repo: https://huggingface.co/snunlp/KR-SBERT-V40K-klueNLI-augSTS (58,750 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `cagliostrolab/animagine-xl-3.0`

- Representative repo: https://huggingface.co/cagliostrolab/animagine-xl-3.0 (56,278 downloads)
- Other repos: none
- HF license tags in family: openrail++
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

### Model card: License section (verbatim)

```text
This model is licensed under the [CreativeML Open RAIL++-M License](https://huggingface.co/stabilityai/stable-diffusion-xl-base-1.0/blob/main/LICENSE.md).

To ensure full compatibility with the upstream SDXL ecosystem and standard usage rights, this model adheres strictly to the original SDXL terms, which include:

- ✅ **Permitted**: Commercial use, modifications, distribution, private use
- ❌ **Prohibited**: Illegal activities, harmful content generation, discrimination, exploitation

*Note: This license supersedes any previous community license tags (e.g., FAIPL) applied to earlier versions of this repository, ensuring full compatibility with the standard SDXL ecosystem.*

Please refer to the [full license agreement](https://huggingface.co/stabilityai/stable-diffusion-xl-base-1.0/blob/main/LICENSE.md) for complete details.
```

## Family `liquidai/lfm2`

- Representative repo: https://huggingface.co/LiquidAI/LFM2-350M (18,341 downloads)
- Other repos: LiquidAI/LFM2-1.2B, LiquidAI/LFM2-2.6B, LiquidAI/LFM2-700M, LiquidAI/LFM2-350M-Extract, LiquidAI/LFM2-350M-PII-Extract-JP, LiquidAI/LFM2-350M-Math
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: LICENSE
- Gated: no

### `LICENSE` (verbatim)
Source: https://huggingface.co/LiquidAI/LFM2-350M/blob/main/LICENSE

```text
LICENSE TEXT




LFM Open License v1.0 
TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION
1. Definitions.
"License" shall mean the terms and conditions for use, reproduction, and distribution as defined by this document.
"Licensor" shall mean Liquid AI, Inc.
"Legal Entity" shall mean the union of the acting entity and all other entities that control, are controlled by, or are under common control with that entity. For the purposes of this definition, "control" means (i) the power, direct or indirect, to cause the direction or management of such entity, whether by contract or otherwise, or (ii) ownership of fifty percent (50%) or more of the outstanding shares, or (iii) beneficial ownership of such entity.
"You" (or "Your") shall mean an individual or Legal Entity exercising permissions granted by this License.
"Source" form shall mean the preferred form for making modifications, including but not limited to software source code, documentation source, and configuration files.
"Object" form shall mean any form resulting from mechanical transformation or translation of a Source form, including but not limited to compiled object code, generated documentation, and conversions to other media types.
"Work" shall mean the work of authorship, whether in Source or Object form, made available under the License, as indicated by a copyright notice that is included in or attached to the work.
"Derivative Works" shall mean any work, whether in Source or Object form, that is based on (or derived from) the Work and for which the editorial revisions, annotations, elaborations, or other modifications represent, as a whole, an original work of authorship. For the purposes of this License, Derivative Works shall not include works that remain separable from, or merely link (or bind by name) to the interfaces of, the Work and Derivative Works thereof.
"Contribution" shall mean any work of authorship, including the original version of the Work and any modifications or additions to that Work or Derivative Works thereof, that is intentionally submitted to Licensor for inclusion in the Work by the copyright owner or by an individual or Legal Entity authorized to submit on behalf of the copyright owner. For the purposes of this definition, "submitted" means any form of electronic, verbal, or written communication sent to the Licensor or its representatives, including but not limited to communication on electronic mailing lists, source code control systems, and issue tracking systems that are managed by, or on behalf of, the Licensor for the purpose of discussing and improving the Work, but excluding communication that is conspicuously marked or otherwise designated in writing by the copyright owner as "Not a Contribution."
"Contributor" shall mean Licensor and any individual or Legal Entity on behalf of whom a Contribution has been received by Licensor and subsequently incorporated within the Work.
"Commercial Use" shall mean any use of the Work for direct or indirect commercial advantage or monetary compensation.
"Qualified Non-Profit Organization" shall mean a Legal Entity that is organized and operated exclusively for religious, charitable, scientific, testing for public safety, literary, or educational purposes, and which is exempt from federal income tax under Section 501(c)(3) of the United States Internal Revenue Code of 1986, as amended, or any equivalent non-profit or charitable organization in a foreign jurisdiction.
"Non-Commercial or Research Purposes" shall mean purposes that do not involve any use of the Work or a Derivative Work for Commercial Use.
"Threshold" shall mean annual revenue of 10 million United States dollars ($10,000,000) or more.
2. Grant of Copyright License. Subject to the terms and conditions of this License, including the Commercial Use limitation set forth in Section 5, each Contributor hereby grants to You a perpetual, worldwide, non-exclusive, no-charge, royalty-free, irrevocable copyright license to reproduce, prepare Derivative Works of, publicly display, publicly perform, sublicense, and distribute the Work and such Derivative Works in Source or Object form.
3. Grant of Patent License. Subject to the terms and conditions of this License, including the Commercial Use limitation set forth in Section 5, each Contributor hereby grants to You a perpetual, worldwide, non-exclusive, no-charge, royalty-free, irrevocable (except as stated in this section) patent license to make, have made, use, offer to sell, sell, import, and otherwise transfer the Work, where such license applies only to those patent claims licensable by such Contributor that are necessarily infringed by their Contribution(s) alone or by combination of their Contribution(s) with the Work to which such Contribution(s) was submitted. If You institute patent litigation against any entity (including a cross-claim or counterclaim in a lawsuit) alleging that the Work or a Contribution incorporated within the Work constitutes direct or contributory patent infringement, then any patent licenses granted to You under this License for that Work shall terminate as of the date such litigation is filed.
4. Redistribution. You may reproduce and distribute copies of the Work or Derivative Works thereof in any medium, with or without modifications, and in Source or Object form, provided that You meet the following conditions:
(a) You must give any other recipients of the Work or Derivative Works a copy of this License; and
(b) You must cause any modified files to carry prominent notices stating that You changed the files; and
(c) You must retain, in the Source form of any Derivative Works that You distribute, all copyright, patent, trademark, and attribution notices from the Source form of the Work, excluding those notices that do not pertain to any part of the Derivative Works; and
(d) If the Work includes a "NOTICE" text file as part of its distribution, then any Derivative Works that You distribute must include a readable copy of the attribution notices contained within such NOTICE file, excluding those notices that do not pertain to any part of the Derivative Works, in at least one of the following places: within a NOTICE text file distributed as part of the Derivative Works; within the Source form or documentation, if provided along with the Derivative Works; or, within a display generated by the Derivative Works, if and wherever such third-party notices normally appear. The contents of the NOTICE file are for informational purposes only and do not modify the License. You may add Your own attribution notices within Derivative Works that You distribute, alongside or as an addendum to the NOTICE text from the Work, provided that such additional attribution notices cannot be construed as modifying the License.
You may add Your own copyright statement to Your modifications and may provide additional or different license terms and conditions for use, reproduction, or distribution of Your modifications, or for any such Derivative Works as a whole, provided Your use, reproduction, and distribution of the Work otherwise complies with the conditions stated in this License.
5. Commercial Use Limitation.
(a) The rights granted under this License for Commercial Use are conditioned upon You or Your Legal Entity not exceeding the Threshold.
(b) Any Commercial Use of the Work or a Derivative Work by a Legal Entity that exceeds the Threshold is not licensed under this Agreement.
(c) The Threshold shall not apply to a Qualified Non-Profit Organization's use of the Work or a Derivative Work for Non-Commercial or Research Purposes.
6. Submission of Contributions. Unless You explicitly state otherwise, any Contribution intentionally submitted for inclusion in the Work by You to the Licensor shall be under the terms and conditions of this License, without any additional terms or conditions. Notwithstanding the above, nothing herein shall supersede or modify the terms of any separate license agreement you may have executed with Licensor regarding such Contributions.
7. Trademarks. This License does not grant permission to use the trade names, trademarks, service marks, or product names of the Licensor, except for the reasonable and customary use in describing the origin of the Work and reproducing the content of the NOTICE file.
8. Disclaimer of Warranty. Unless required by applicable law or agreed to in writing, Licensor provides the Work (and each Contributor provides its Contributions) on an "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied, including, without limitation, any warranties or conditions of TITLE, NON-INFRINGEMENT, MERCHANTABILITY, or FITNESS FOR A PARTICULAR PURPOSE. You are solely responsible for determining the appropriateness of using or redistributing the Work and assume any risks associated with Your exercise of permissions under this License.
9. Limitation of Liability. In no event and under no legal theory, whether in tort (including negligence), contract, or otherwise, unless required by applicable law (such as deliberate and grossly negligent acts) or agreed to in writing, shall any Contributor be liable to You for damages, including any direct, indirect, special, incidental, or consequential damages of any character arising as a result of this License or out of the use or inability to use the Work (including but not limited to damages for loss of goodwill, work stoppage, computer failure or malfunction, or any and all other commercial damages or losses), even if such Contributor has been advised of the possibility of such damages.
10. Accepting Warranty or Additional Liability. While redistributing the Work or Derivative Works thereof, You may choose to offer, and charge a fee for, acceptance of support, warranty, indemnity, or other liability obligations and/or rights consistent with this License. However, in accepting such obligations, You may act only on Your own behalf and on Your sole responsibility, not on behalf of any other Contributor, and only if You agree to indemnify, defend, and hold each Contributor harmless for any liability incurred by, or claims asserted against, such Contributor by reason of your accepting any such warranty or additional liability.
11. Termination. This License will terminate automatically and immediately if You fail to comply with any of its terms and conditions. Upon termination, You must cease all use of the Work and any Derivative Works and delete all copies in Your possession.
END OF TERMS AND CONDITIONS
```

## Family `timm/mobilevit-s.cvnets-in1k`

- Representative repo: https://huggingface.co/timm/mobilevit_s.cvnets_in1k (53,877 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `bigcode/tiny-starcoder-py`

- Representative repo: https://huggingface.co/bigcode/tiny_starcoder_py (53,422 downloads)
- Other repos: none
- HF license tags in family: bigcode-openrail-m
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

### Model card: License section (verbatim)

```text
The model is licensed under the BigCode OpenRAIL-M v1 license agreement. You can find the full agreement [here](https://huggingface.co/spaces/bigcode/bigcode-model-license-agreement).
```

