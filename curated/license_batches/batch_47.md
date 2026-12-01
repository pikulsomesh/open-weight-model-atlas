# License batch 47 (2026-12-01)

> For each model family below, classify into tiers A-E per 03_license_tiers.md (strict policy: debatable cases take the more conservative tier with a treatment_note). For each, output YAML: family, license_name, tier, conditions (list: mau_cap, attribution, naming_restriction, aup, maas_restriction, region_exclusion, output_use_restriction, copyleft_scope, non_commercial), the verbatim clause (<= 2 sentences) driving each condition, effective use-case verdicts (internal_tool, saas, on_device, finetune_redistribute, api_resale: allowed / conditional / prohibited / unclear), treatment_note, and confidence. Mark anything ambiguous E.

## Family `llava-hf/llava-interleave-qwen`

- Representative repo: https://huggingface.co/llava-hf/llava-interleave-qwen-0.5b-hf (18,478 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: LICENSE
- Gated: no

### `LICENSE` (verbatim)
Source: https://huggingface.co/llava-hf/llava-interleave-qwen-0.5b-hf/blob/main/LICENSE

```text
Tongyi Qianwen RESEARCH LICENSE AGREEMENT

Tongyi Qianwen Release Date: November 30, 2023

By clicking to agree or by using or distributing any portion or element of the Tongyi Qianwen Materials, you will be deemed to have recognized and accepted the content of this Agreement, which is effective immediately.

1. Definitions
    a. This Tongyi Qianwen RESEARCH LICENSE AGREEMENT (this "Agreement") shall mean the terms and conditions for use, reproduction, distribution and modification of the Materials as defined by this Agreement.
    b. "We"(or "Us") shall mean Alibaba Cloud.
    c. "You" (or "Your") shall mean a natural person or legal entity exercising the rights granted by this Agreement and/or using the Materials for any purpose and in any field of use.
    d. "Third Parties" shall mean individuals or legal entities that are not under common control with Us or You.
    e. "Tongyi Qianwen" shall mean the large language models, and software and algorithms, consisting of trained model weights, parameters (including optimizer states), machine-learning model code, inference-enabling code, training-enabling code, fine-tuning enabling code and other elements of the foregoing distributed by Us.
    f. "Materials" shall mean, collectively, Alibaba Cloud's proprietary Tongyi Qianwen and Documentation (and any portion thereof) made available under this Agreement.
    g. "Source" form shall mean the preferred form for making modifications, including but not limited to model source code, documentation source, and configuration files.
    h. "Object" form shall mean any form resulting from mechanical transformation or translation of a Source form, including but not limited to compiled object code, generated documentation,
 and conversions to other media types.
    i. "Non-Commercial" shall mean for research or evaluation purposes only.

2. Grant of Rights
    a. You are granted a non-exclusive, worldwide, non-transferable and royalty-free limited license under Alibaba Cloud's intellectual property or other rights owned by Us embodied in the Materials to use, reproduce, distribute, copy, create derivative works of, and make modifications to the Materials FOR NON-COMMERCIAL PURPOSES ONLY.
    b. If you are commercially using the Materials, You shall request a license from Us.

3. Redistribution
You may reproduce and distribute copies of the Materials or derivative works thereof in any medium, with or without modifications, and in Source or Object form, provided that You meet the following conditions:
    a. You shall give any other recipients of the Materials or derivative works a copy of this Agreement;
    b. You shall cause any modified files to carry prominent notices stating that You changed the files;
    c. You shall retain in all copies of the Materials that You distribute the following attribution notices within a "Notice" text file distributed as a part of such copies: "Tongyi Qianwen is licensed under the Tongyi Qianwen RESEARCH LICENSE AGREEMENT, Copyright (c) Alibaba Cloud. All Rights Reserved."; and
    d. You may add Your own copyright statement to Your modifications and may provide additional or different license terms and conditions for use, reproduction, or distribution of Your modifications, or for any such derivative works as a whole, provided Your use, reproduction, and distribution of the work otherwise complies with the terms and conditions of this Agreement.

4. Rules of use
    a. The Materials may be subject to export controls or restrictions in China, the United States or other countries or regions. You shall comply with applicable laws and regulations in your use of the Materials.
    b. You can not use the Materials or any output therefrom to improve any other large language model (excluding Tongyi Qianwen or derivative works thereof).

5. Intellectual Property
    a. We retain ownership of all intellectual property rights in and to the Materials and derivatives made by or for Us. Conditioned upon compliance with the terms and conditions of this Agreement, with respect to any derivative works and modifications of the Materials that are made by you, you are and will be the owner of such derivative works and modifications.
    b. No trademark license is granted to use the trade names, trademarks, service marks, or product names of Us, except as required to fulfill notice requirements under this Agreement or as required for reasonable and customary use in describing and redistributing the Materials.
    c. If you commence a lawsuit or other proceedings (including a cross-claim or counterclaim in a lawsuit) against Us or any entity alleging that the Materials or any output therefrom, or any part of the foregoing, infringe any intellectual property or other right owned or licensable by you, then all licences granted to you under this Agreement shall terminate as of the date such lawsuit or other proceeding is commenced or brought.
6. Disclaimer of Warranty and Limitation of Liability
    a. We are not obligated to support, update, provide training for, or develop any further version of the Tongyi Qianwen Materials or to grant any license thereto.
    b. THE MATERIALS ARE PROVIDED "AS IS" WITHOUT ANY EXPRESS OR IMPLIED WARRANTY OF ANY KIND INCLUDING WARRANTIES OF MERCHANTABILITY, NONINFRINGEMENT, OR FITNESS FOR A PARTICULAR PURPOSE. WE MAKE NO WARRANTY AND ASSUME NO RESPONSIBILITY FOR THE SAFETY OR STABILITY OF THE MATERIALS AND ANY OUTPUT THEREFROM.
    c. IN NO EVENT SHALL WE BE LIABLE TO YOU FOR ANY DAMAGES, INCLUDING, BUT NOT LIMITED TO ANY DIRECT, OR INDIRECT, SPECIAL OR CONSEQUENTIAL DAMAGES ARISING FROM YOUR USE OR INABILITY TO USE THE MATERIALS OR ANY OUTPUT OF IT, NO MATTER HOW IT’S CAUSED.
    d. You will defend, indemnify and hold harmless Us from and against any claim by any third party arising out of or related to your use or distribution of the Materials.

7. Survival and Termination.
    a. The term of this Agreement shall commence upon your acceptance of this Agreement or access to the Materials and will continue in full force and effect until terminated in accordance with the terms and conditions herein.
    b. We may terminate this Agreement if you breach any of the terms or conditions of this Agreement. Upon termination of this Agreement, you must delete and cease use of the Materials. Sections 6 and 8 shall survive the termination of this Agreement.

8. Governing Law and Jurisdiction.
    a. This Agreement and any dispute arising out of or relating to it will be governed by the laws of China, without regard to conflict of law principles, and the UN Convention on Contracts for the International Sale of Goods does not apply to this Agreement.
    b. The People's Courts in Hangzhou City shall have exclusive jurisdiction over any dispute arising out of this Agreement.
9. Other Terms and Conditions.
    a. Any arrangements, understandings, or agreements regarding the Material not stated herein are separate from and independent of the terms and conditions of this Agreement. You shall request a seperate license from Us, if You use the Materials in ways not expressly agreed to in this Agreement.
    b. We shall not be bound by any additional or different terms or conditions communicated by You unless expressly agreed.
```

### Model card: License section (verbatim)

```text
This project utilizes certain datasets and checkpoints that are subject to their respective original licenses. Users must comply with all terms and conditions of these original licenses, including but not limited to the OpenAI Terms of Use for the dataset and the specific licenses for base language models for checkpoints trained using the dataset [Tongyi Qianwen LICENSE AGREEMENT](https://github.com/QwenLM/Qwen/blob/main/Tongyi%20Qianwen%20LICENSE%20AGREEMENT) and [META LLAMA 3 COMMUNITY LICENSE AGREEMENT](https://llama.meta.com/llama3/license/)). This project does not impose any additional constraints beyond those stipulated in the original licenses. Furthermore, users are reminded to ensure that their use of the dataset and checkpoints is in compliance with all applicable laws and regulations.
```

## Family `migtissera/tess-2.0-llama-3`

- Representative repo: https://huggingface.co/migtissera/Tess-2.0-Llama-3-8B (18,336 downloads)
- Other repos: none
- HF license tags in family: llama3
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `aubmindlab/aragpt2`

- Representative repo: https://huggingface.co/aubmindlab/aragpt2-base (18,236 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

### `LICENSE` (verbatim)
Source: https://huggingface.co/aubmindlab/aragpt2-base/blob/main/LICENSE

```text
==========================================
SOFTWARE LICENSE AGREEMENT - AraGPT2
==========================================

* NAME:  AraGPT2: Pre-Training Text Discriminatorsfor Arabic Language Understanding

* ACKNOWLEDGMENTS

This [software] was generated by [American
University of Beirut] (“Owners”). The statements
made herein are solely the responsibility of the author[s].

 The following software programs and programs have been used in the
 generation of [AraGPT2]:

	+ gpt-2-simple
	   - Max Woolf, 2020.
	   - License and link : https://github.com/minimaxir/gpt-2-simple

	+ GPT2-ML
	   - Zhibo Zhang, GPT2-ML: GPT-2 for Multiple Languages, 2019
	   - License and link : https://github.com/imcaspar/gpt2-ml

	+ PyArabic
	   - T. Zerrouki, Pyarabic, An Arabic language library for Python,
	        https://pypi.python.org/pypi/pyarabic/, 2010
	   - License and link: https://github.com/linuxscout/pyarabic/

* LICENSE

This software and database is being provided to you, the LICENSEE,
by the Owners under the following license. By obtaining, using and/or
copying this software and database, you agree that you have read,
understood, and will comply with these terms and conditions.  You
further agree that you have read and you will abide by the license
agreements provided in the above links under “acknowledgements”:
Permission to use, copy, modify and distribute this software and
database and its documentation for any purpose and without fee or
royalty is hereby granted, provided that you agree to comply with the
following copyright notice and statements, including the disclaimer,
and that the same appear on ALL copies of the software, database and
documentation, including modifications that you make for internal use
or for distribution. [AraGPT2] Copyright 2020 by [American University
of Beirut]. All rights reserved. If you remix, transform, or build
upon the material, you must distribute your contributions under the
same license as this one. You may not apply legal terms or technological
measures that legally restrict others from doing anything this license
permits. THIS SOFTWARE IS PROVIDED "AS IS" AND THE OWNERS MAKE NO
REPRESENTATIONS OR WARRANTIES, EXPRESS OR IMPLIED. BY WAY OF EXAMPLE,
BUT NOT LIMITATION, THE OWNERS MAKE NO REPRESENTATIONS OR WARRANTIES OF
MERCHANT-ABILITY OR FITNESS FOR ANY PARTICULAR PURPOSE OR THAT THE USE OF
THE LICENSED SOFTWARE, DATABASE OR DOCUMENTATION WILL NOT INFRINGE ANY THIRD
PARTY PATENTS, COPYRIGHTS, TRADEMARKS OR OTHER RIGHTS. The name of the
Owners may not be used in advertising or publicity pertaining to
distribution of the software and/or database. Title to copyright in
this software, database and any associated documentation shall at all
times remain with the Owners and LICENSEE agrees to preserve same.

The use of AraGPT2 should be cited as follows:

@inproceedings{antoun-etal-2021-aragpt2,
    title = "{A}ra{GPT}2: Pre-Trained Transformer for {A}rabic Language Generation",
    author = "Antoun, Wissam  and
      Baly, Fady  and
      Hajj, Hazem",
    booktitle = "Proceedings of the Sixth Arabic Natural Language Processing Workshop",
    month = apr,
    year = "2021",
    address = "Kyiv, Ukraine (Virtual)",
    publisher = "Association for Computational Linguistics",
    url = "https://www.aclweb.org/anthology/2021.wanlp-1.21",
    pages = "196--207",
}

[AraGPT2] Copyright 2020 by [American University of Beirut].
All rights reserved.
==========================================
```

## Family `ncair1/hausa-asr`

- Representative repo: https://huggingface.co/NCAIR1/Hausa-ASR (18,168 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: yes

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

### Model card: License section (verbatim)

```text
**Effective Date:** September 2025  
**Version:** 1.0  

---

## 1. Introduction & Scope  
Awarri Technologies, in partnership with the Federal Government of Nigeria, hereby releases **Hausa-ASR**, an Automatic Speech Recognition (ASR) model for the Hausa language, based on the Whisper Small architecture. This model is one of the components of N-ATLaS (Nigeria – Automatic Transcription and Language Systems).  

Hausa-ASR is released under an Open-Source Research and Innovation License inspired by permissive licenses such as Apache 2.0 and MIT, but with additional restrictions tailored for responsible use in Nigeria and globally.  

The model is intended to support:  

- Research and academic study  
- Education and capacity development  
- Civic technology and accessibility initiatives  
- Linguistic and cultural preservation, and community projects  

⚠️ Hausa-ASR is *not* an enterprise-grade or commercial system. Commercial or large-scale enterprise use requires a separate licensing agreement (see Section 3).  

---

## 2. License Grant  
Subject to compliance with these Terms, users are granted a worldwide, royalty-free, non-exclusive, non-transferable license to:  

- Download, use, and run Hausa-ASR for permitted purposes  
- Modify, adapt, and create derivative works of Hausa-ASR  
- Redistribute Hausa-ASR and derivative works under these same Terms  

**Conditions:**  
1. Attribution must be given to:  
   > “Awarri Technologies and the Federal Government of Nigeria, developers of N-ATLaS (Hausa-ASR).”  

2. Derivative works must be released under the same license, ensuring consistency and traceability.  
3. If Hausa-ASR or its derivatives are renamed, they must carry the suffix: **“Powered by Awarri.”**  

---

## 3. User License Cap (1000 Users)  
Use of Hausa-ASR is limited to organizations, institutions, or projects with no more than **1000 active end-users**.  

- An *active end-user* is an individual who directly interacts with Hausa-ASR outputs (e.g., via an app, website, or integrated service) within a rolling 30-day period.  
- Organizations exceeding the 1000-user cap must obtain a **commercial license** directly from Awarri Technologies in partnership with the Federal Ministry of Communications, Innovation, and Digital Economy.  

---

## 4. Acceptable Use  

### ✅ Permitted Use Cases include (but are not limited to):  
- Academic and non-profit research  
- Accessibility for persons with disabilities  
- Language and cultural preservation projects  
- Civic technology and public benefit applications  
- Education, training, and community innovation  

### ❌ Prohibited Use Cases include (but are not limited to):  
- Surveillance or unlawful monitoring  
- Discriminatory profiling or exclusionary practices  
- Disinformation, impersonation, or synthetic fraud  
- Military, intelligence, or weaponized deployment  
- Exploitative, harmful, or unlawful applications  

---

## 5. Limitations & Disclaimer  
- Hausa-ASR is released **“as-is”**, without warranties of any kind, express or implied.  

**Known limitations include:**  
- Dialectal coverage: Some regional dialects of Hausa may have varying accuracy levels  
- Code-switching: Reduced performance when mixing Hausa with English or other languages  
- Audio quality: Performance degrades with poor audio or excessive background noise  
- Children’s speech: Limited training data for younger speakers  

Neither Awarri Technologies nor the Federal Government of Nigeria shall be liable for damages arising from the use of Hausa-ASR.  

---

## 6. Ethical & Cultural Considerations  
Users must:  

- Respect Nigeria’s cultural and linguistic diversity, particularly within Hausa-speaking communities  
- Ensure transparent reporting of accuracy, bias, and limitations  
- Uphold human rights and privacy standards in all deployments  

---

## 7. Data & Privacy  
- All training data used in Hausa-ASR was either publicly available or government-approved for use.  
- Users are strictly prohibited from using Hausa-ASR for unauthorized personal data scraping, collection, or profiling.  

---

## 8. Governance & Updates  
- Governance and oversight are led by the Federal Ministry of Communications, Innovation, and Digital Economy, in collaboration with the National Centre for Artificial Intelligence & Robotics (NCAIR).  
- Awarri Technologies shall act as the technical maintainer and custodian of Hausa-ASR.  
- Updates, improvements, and community contributions will be published periodically.  
- Users must comply with the specific Terms attached to each version release.  

---

## 9. Legal & Jurisdiction  
- These Terms are governed by the laws of the Federal Republic of Nigeria.  
- In the event of a dispute, parties agree to seek resolution first through mediation under the auspices of the Federal Ministry of Justice, before pursuing litigation in Nigerian courts.  

---

## 10. Termination  
The Federal Government of Nigeria and Awarri Technologies reserve the right to revoke, suspend, or terminate usage rights if these Terms are violated.  

Termination may apply to individual users, institutions, or organizations found in breach.  

---

## 11. Contact & Attribution  

For licensing, inquiries, and commercial partnerships regarding Hausa-ASR, contact:  

**Awarri Technologies**  
- Email: [datasupport@awarri.com](mailto:datasupport@awarri.com)  
- Website: [awarri.com](https://awarri.com)  

**Federal Ministry of Communications, Innovation, and Digital Economy**  
- Email: [ncair@nitda.gov.ng]  
- Website: [https://ncair.nitda.gov.ng/]  

**Required attribution in all public use:**  
> “Hausa-ASR is powered by Awarri Technologies in an initiative of the Federal Ministry of Communications, Innovation and Digital Economy”  

If renamed, the model must carry the suffix:  
> **“Powered by Awarri.”**  

---

*This model contributes to digital inclusion, cultural preservation, and the advancement of indigenous language technologies in Ni
```

## Family `ncair1/yoruba-asr`

- Representative repo: https://huggingface.co/NCAIR1/Yoruba-ASR (18,074 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: yes

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

### Model card: License section (verbatim)

```text
**Effective Date:** September 2025  
**Version:** 1.0  

---

## 1. Introduction & Scope  
Awarri Technologies, in partnership with the Federal Government of Nigeria, hereby releases **Yoruba-ASR**, an Automatic Speech Recognition (ASR) model for the Yoruba language, based on the Whisper Small architecture.   

Yoruba-ASR is released under an Open-Source Research and Innovation License inspired by permissive licenses such as Apache 2.0 and MIT, but with additional restrictions tailored for responsible use in Nigeria and globally.  

The model is intended to support:  

- Research and academic study  
- Education and capacity development  
- Civic technology and accessibility initiatives  
- Linguistic and cultural preservation, and community projects  

⚠️ Yoruba-ASR is *not* an enterprise-grade or commercial system. Commercial or large-scale enterprise use requires a separate licensing agreement (see Section 3).  

---

## 2. License Grant  
Subject to compliance with these Terms, users are granted a worldwide, royalty-free, non-exclusive, non-transferable license to:  

- Download, use, and run Yoruba-ASR for permitted purposes  
- Modify, adapt, and create derivative works of Yoruba-ASR  
- Redistribute Yoruba-ASR and derivative works under these same Terms  

**Conditions:**  
1. Attribution must be given to:  
   > “Awarri Technologies and the Federal Government of Nigeria, developers of N-ATLaS (Yoruba-ASR).”  

2. Derivative works must be released under the same license, ensuring consistency and traceability.  
3. If Yoruba-ASR or its derivatives are renamed, they must carry the suffix: **“Powered by Awarri.”**  

---

## 3. User License Cap (1000 Users)  
Use of Yoruba-ASR is limited to organizations, institutions, or projects with no more than **1000 active end-users**.  

- An *active end-user* is an individual who directly interacts with Yoruba-ASR outputs (e.g., via an app, website, or integrated service) within a rolling 30-day period.  
- Organizations exceeding the 1000-user cap must obtain a **commercial license** directly from Awarri Technologies in partnership with the Federal Ministry of Communications, Innovation, and Digital Economy.  

---

## 4. Acceptable Use  

### ✅ Permitted Use Cases include (but are not limited to):  
- Academic and non-profit research  
- Accessibility for persons with disabilities  
- Language and cultural preservation projects  
- Civic technology and public benefit applications  
- Education, training, and community innovation  

### ❌ Prohibited Use Cases include (but are not limited to):  
- Surveillance or unlawful monitoring  
- Discriminatory profiling or exclusionary practices  
- Disinformation, impersonation, or synthetic fraud  
- Military, intelligence, or weaponized deployment  
- Exploitative, harmful, or unlawful applications  

---

## 5. Limitations & Disclaimer  
- Yoruba-ASR is released **“as-is”**, without warranties of any kind, express or implied.  

**Known limitations include:**  
- Dialectal coverage: Some regional dialects of Yoruba may have varying accuracy levels  
- Code-switching: Reduced performance when mixing Yoruba with English or other languages  
- Audio quality: Performance degrades with poor audio or excessive background noise  
- Children’s speech: Limited training data for younger speakers  

Neither Awarri Technologies nor the Federal Government of Nigeria shall be liable for damages arising from the use of Yoruba-ASR.  

---

## 6. Ethical & Cultural Considerations  
Users must:  

- Respect Nigeria’s cultural and linguistic diversity, particularly within Yoruba speaking communities  
- Ensure transparent reporting of accuracy, bias, and limitations  
- Uphold human rights and privacy standards in all deployments  

---

## 7. Data & Privacy  
- All training data used in Yoruba-ASR was either publicly available or government-approved for use.  
- Users are strictly prohibited from using Yoruba-ASR for unauthorized personal data scraping, collection, or profiling.  

---

## 8. Governance & Updates  
- Governance and oversight are led by the Federal Ministry of Communications, Innovation, and Digital Economy, in collaboration with the National Centre for Artificial Intelligence & Robotics (NCAIR).  
- Awarri Technologies shall act as the technical maintainer and custodian of Yoruba-ASR.  
- Updates, improvements, and community contributions will be published periodically.  
- Users must comply with the specific Terms attached to each version release.  

---

## 9. Legal & Jurisdiction  
- These Terms are governed by the laws of the Federal Republic of Nigeria.  
- In the event of a dispute, parties agree to seek resolution first through mediation under the auspices of the Federal Ministry of Justice, before pursuing litigation in Nigerian courts.  

---

## 10. Termination  
The Federal Government of Nigeria and Awarri Technologies reserve the right to revoke, suspend, or terminate usage rights if these Terms are violated.  

Termination may apply to individual users, institutions, or organizations found in breach.  

---

## 11. Contact & Attribution  

For licensing, inquiries, and commercial partnerships regarding Yoruba-ASR, contact:  

**Awarri Technologies**  
- Email: [datasupport@awarri.com](mailto:datasupport@awarri.com)  
- Website: [awarri.com](https://awarri.com)  

**Federal Ministry of Communications, Innovation, and Digital Economy**  
- Email: [ncair@nitda.gov.ng](mailto:ncair@nitda.gov.ng)  
- Website: [NCAIR](https://ncair.nitda.gov.ng/)  

**Required attribution in all public use:**  
> “Yoruba-ASR is developed by Awarri Technologies in partnership with the Federal Government of Nigeria.”  

If renamed, the model must carry the suffix:  
> **“Powered by Awarri.”**  


---

*This model contributes to digital inclusion, cultural preservation, and the advancement of indigenous language technologies in Nigeria.*
```

## Family `nvidia/segformer-b2-finetuned-cityscapes-1024-1024`

- Representative repo: https://huggingface.co/nvidia/segformer-b2-finetuned-cityscapes-1024-1024 (17,941 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

### Model card: License section (verbatim)

```text
The license for this model can be found [here](https://github.com/NVlabs/SegFormer/blob/master/LICENSE).
```

## Family `akhooli/arabic-sbert`

- Representative repo: https://huggingface.co/akhooli/Arabic-SBERT-100K (17,744 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `stablediffusionapi/majicmixrealistic`

- Representative repo: https://huggingface.co/stablediffusionapi/majicmixrealistic (17,620 downloads)
- Other repos: none
- HF license tags in family: creativeml-openrail-m
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `google/functiongemma`

- Representative repo: https://huggingface.co/google/functiongemma-270m-it (17,545 downloads)
- Other repos: none
- HF license tags in family: gemma
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: yes

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `ncair1/igbo-asr`

- Representative repo: https://huggingface.co/NCAIR1/Igbo-ASR (17,505 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: yes

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

### Model card: License section (verbatim)

```text
*(Part of N-ATLaS: Nigeria – Automatic Transcription and Language Systems)*  

**Effective Date:** September 2025  
**Version:** 1.0  

---

## 1. Introduction & Scope  
Awarri Technologies, in partnership with the Federal Government of Nigeria, hereby releases **Igbo-ASR**, an Automatic Speech Recognition (ASR) model for the Igbo language, based on the Whisper Small architecture. This model is one of the components of N-ATLaS (Nigeria – Automatic Transcription and Language Systems).  

Igbo-ASR is released under an Open-Source Research and Innovation License inspired by permissive licenses such as Apache 2.0 and MIT, but with additional restrictions tailored for responsible use in Nigeria and globally.  

The model is intended to support:  

- Research and academic study  
- Education and capacity development  
- Civic technology and accessibility initiatives  
- Linguistic and cultural preservation, and community projects  

⚠️ Igbo-ASR is *not* an enterprise-grade or commercial system. Commercial or large-scale enterprise use requires a separate licensing agreement (see Section 3).  

---

## 2. License Grant  
Subject to compliance with these Terms, users are granted a worldwide, royalty-free, non-exclusive, non-transferable license to:  

- Download, use, and run Igbo-ASR for permitted purposes  
- Modify, adapt, and create derivative works of Igbo-ASR  
- Redistribute Igbo-ASR and derivative works under these same Terms  

**Conditions:**  
1. Attribution must be given to:  
   > “Awarri Technologies and the Federal Government of Nigeria, developers of N-ATLaS (Igbo-ASR).”  

2. Derivative works must be released under the same license, ensuring consistency and traceability.  
3. If Igbo-ASR or its derivatives are renamed, they must carry the suffix: **“Powered by Awarri.”**  

---

## 3. User License Cap (1000 Users)  
Use of Igbo-ASR is limited to organizations, institutions, or projects with no more than **1000 active end-users**.  

- An *active end-user* is an individual who directly interacts with Igbo-ASR outputs (e.g., via an app, website, or integrated service) within a rolling 30-day period.  
- Organizations exceeding the 1000-user cap must obtain a **commercial license** directly from Awarri Technologies in partnership with the Federal Ministry of Communications, Innovation, and Digital Economy.  

---

## 4. Acceptable Use  

### ✅ Permitted Use Cases include (but are not limited to):  
- Academic and non-profit research  
- Accessibility for persons with disabilities  
- Language and cultural preservation projects  
- Civic technology and public benefit applications  
- Education, training, and community innovation  

### ❌ Prohibited Use Cases include (but are not limited to):  
- Surveillance or unlawful monitoring  
- Discriminatory profiling or exclusionary practices  
- Disinformation, impersonation, or synthetic fraud  
- Military, intelligence, or weaponized deployment  
- Exploitative, harmful, or unlawful applications  

---

## 5. Limitations & Disclaimer  
- Igbo-ASR is released **“as-is”**, without warranties of any kind, express or implied.  

**Known limitations include:**  
- Dialectal coverage: Some regional dialects of Igbo may have varying accuracy levels  
- Code-switching: Reduced performance when mixing Igbo with English or other languages  
- Audio quality: Performance degrades with poor audio or excessive background noise  
- Children’s speech: Limited training data for younger speakers  

Neither Awarri Technologies nor the Federal Government of Nigeria shall be liable for damages arising from the use of Igbo-ASR.  

---

## 6. Ethical & Cultural Considerations  
Users must:  

- Respect Nigeria’s cultural and linguistic diversity, particularly within Igbo speaking communities  
- Ensure transparent reporting of accuracy, bias, and limitations  
- Uphold human rights and privacy standards in all deployments  

---

## 7. Data & Privacy  
- All training data used in Igbo-ASR was either publicly available or government-approved for use.  
- Users are strictly prohibited from using Igbo-ASR for unauthorized personal data scraping, collection, or profiling.  

---

## 8. Governance & Updates  
- Governance and oversight are led by the Federal Ministry of Communications, Innovation, and Digital Economy, in collaboration with the National Centre for Artificial Intelligence & Robotics (NCAIR).  
- Awarri Technologies shall act as the technical maintainer and custodian of Igbo-ASR.  
- Updates, improvements, and community contributions will be published periodically.  
- Users must comply with the specific Terms attached to each version release.  

---

## 9. Legal & Jurisdiction  
- These Terms are governed by the laws of the Federal Republic of Nigeria.  
- In the event of a dispute, parties agree to seek resolution first through mediation under the auspices of the Federal Ministry of Justice, before pursuing litigation in Nigerian courts.  

---

## 10. Termination  
The Federal Government of Nigeria and Awarri Technologies reserve the right to revoke, suspend, or terminate usage rights if these Terms are violated.  

Termination may apply to individual users, institutions, or organizations found in breach.  

---

## 11. Contact & Attribution  

For licensing, inquiries, and commercial partnerships regarding Igbo-ASR, contact:  

**Awarri Technologies**  
- Email: [datasupport@awarri.com](mailto:datasupport@awarri.com)  
- Website: [awarri.com](https://awarri.com)  

**Federal Ministry of Communications, Innovation, and Digital Economy**  
- Email: [ncair@nitda.gov.ng] 
- Website: [https://ncair.nitda.gov.ng/]  

**Required attribution in all public use:**  
> “Igbo-ASR is powered by Awarri Technologies in an initiative of the Federal Ministry of Communications, Innovation and Digital Economy.”  

If renamed, the model must carry the suffix:  
> **“Powered by Awarri.”**  


---

*This model contributes to digital inclusion, cultural preservation, an
```

