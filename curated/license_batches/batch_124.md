# License batch 124 (2026-12-18)

> For each model family below, classify into tiers A-E per 03_license_tiers.md (strict policy: debatable cases take the more conservative tier with a treatment_note). For each, output YAML: family, license_name, tier, conditions (list: mau_cap, attribution, naming_restriction, aup, maas_restriction, region_exclusion, output_use_restriction, copyleft_scope, non_commercial), the verbatim clause (<= 2 sentences) driving each condition, effective use-case verdicts (internal_tool, saas, on_device, finetune_redistribute, api_resale: allowed / conditional / prohibited / unclear), treatment_note, and confidence. Mark anything ambiguous E.

## Family `chancharikm/qwen2.5-vl`

- Representative repo: https://huggingface.co/chancharikm/qwen2.5-vl-7b-cam-motion (411 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `kkt94/llama-v-jepa-lm-llama3.1`

- Representative repo: https://huggingface.co/kkt94/Llama-V-JEPA-LM-Llama3.1-8B (402 downloads)
- Other repos: none
- HF license tags in family: llama3.1
- Current atlas tier (pre-audit): E
- Card license_link: https://www.llama.com/llama3_1/license/
- Gated: no

### `LICENSE` (verbatim)
Source: https://huggingface.co/kkt94/Llama-V-JEPA-LM-Llama3.1-8B/blob/main/LICENSE

```text
LLAMA 3.1 COMMUNITY LICENSE AGREEMENT
Llama 3.1 Version Release Date: July 23, 2024

“Agreement” means the terms and conditions for use, reproduction, distribution and modification of the
Llama Materials set forth herein.

“Documentation” means the specifications, manuals and documentation accompanying Llama 3.1
distributed by Meta at https://llama.meta.com/doc/overview.

“Licensee” or “you” means you, or your employer or any other person or entity (if you are entering into
this Agreement on such person or entity’s behalf), of the age required under applicable laws, rules or
regulations to provide legal consent and that has legal authority to bind your employer or such other
person or entity if you are entering in this Agreement on their behalf.

“Llama 3.1” means the foundational large language models and software and algorithms, including
machine-learning model code, trained model weights, inference-enabling code, training-enabling code,
fine-tuning enabling code and other elements of the foregoing distributed by Meta at
https://llama.meta.com/llama-downloads.

“Llama Materials” means, collectively, Meta’s proprietary Llama 3.1 and Documentation (and any
portion thereof) made available under this Agreement.

“Meta” or “we” means Meta Platforms Ireland Limited (if you are located in or, if you are an entity, your
principal place of business is in the EEA or Switzerland) and Meta Platforms, Inc. (if you are located
outside of the EEA or Switzerland).

By clicking “I Accept” below or by using or distributing any portion or element of the Llama Materials,
you agree to be bound by this Agreement.

1. License Rights and Redistribution.

  a. Grant of Rights. You are granted a non-exclusive, worldwide, non-transferable and royalty-free
limited license under Meta’s intellectual property or other rights owned by Meta embodied in the Llama
Materials to use, reproduce, distribute, copy, create derivative works of, and make modifications to the
Llama Materials.

  b. Redistribution and Use.

      i. If you distribute or make available the Llama Materials (or any derivative works
thereof), or a product or service (including another AI model) that contains any of them, you shall (A)
provide a copy of this Agreement with any such Llama Materials; and (B) prominently display “Built with
Llama” on a related website, user interface, blogpost, about page, or product documentation. If you use
the Llama Materials or any outputs or results of the Llama Materials to create, train, fine tune, or
otherwise improve an AI model, which is distributed or made available, you shall also include “Llama” at
the beginning of any such AI model name.

      ii. If you receive Llama Materials, or any derivative works thereof, from a Licensee as part 
of an integrated end user product, then Section 2 of this Agreement will not apply to you.

      iii. You must retain in all copies of the Llama Materials that you distribute the following
attribution notice within a “Notice” text file distributed as a part of such copies: “Llama 3.1 is
licensed under the Llama 3.1 Community License, Copyright © Meta Platforms, Inc. All Rights
Reserved.”

      iv. Your use of the Llama Materials must comply with applicable laws and regulations
(including trade compliance laws and regulations) and adhere to the Acceptable Use Policy for the Llama
Materials (available at https://llama.meta.com/llama3_1/use-policy), which is hereby incorporated by
reference into this Agreement.

2. Additional Commercial Terms. If, on the Llama 3.1 version release date, the monthly active users
of the products or services made available by or for Licensee, or Licensee’s affiliates, is greater than 700
million monthly active users in the preceding calendar month, you must request a license from Meta,
which Meta may grant to you in its sole discretion, and you are not authorized to exercise any of the
rights under this Agreement unless or until Meta otherwise expressly grants you such rights.

3. Disclaimer of Warranty. UNLESS REQUIRED BY APPLICABLE LAW, THE LLAMA MATERIALS AND ANY
OUTPUT AND RESULTS THEREFROM ARE PROVIDED ON AN “AS IS” BASIS, WITHOUT WARRANTIES OF
ANY KIND, AND META DISCLAIMS ALL WARRANTIES OF ANY KIND, BOTH EXPRESS AND IMPLIED,
INCLUDING, WITHOUT LIMITATION, ANY WARRANTIES OF TITLE, NON-INFRINGEMENT,
MERCHANTABILITY, OR FITNESS FOR A PARTICULAR PURPOSE. YOU ARE SOLELY RESPONSIBLE FOR
DETERMINING THE APPROPRIATENESS OF USING OR REDISTRIBUTING THE LLAMA MATERIALS AND
ASSUME ANY RISKS ASSOCIATED WITH YOUR USE OF THE LLAMA MATERIALS AND ANY OUTPUT AND
RESULTS.

4. Limitation of Liability. IN NO EVENT WILL META OR ITS AFFILIATES BE LIABLE UNDER ANY THEORY OF
LIABILITY, WHETHER IN CONTRACT, TORT, NEGLIGENCE, PRODUCTS LIABILITY, OR OTHERWISE, ARISING
OUT OF THIS AGREEMENT, FOR ANY LOST PROFITS OR ANY INDIRECT, SPECIAL, CONSEQUENTIAL,
INCIDENTAL, EXEMPLARY OR PUNITIVE DAMAGES, EVEN IF META OR ITS AFFILIATES HAVE BEEN ADVISED
OF THE POSSIBILITY OF ANY OF THE FOREGOING.

5. Intellectual Property.

  a. No trademark licenses are granted under this Agreement, and in connection with the Llama
Materials, neither Meta nor Licensee may use any name or mark owned by or associated with the other
or any of its affiliates, except as required for reasonable and customary use in describing and
redistributing the Llama Materials or as set forth in this Section 5(a). Meta hereby grants you a license to
use “Llama” (the “Mark”) solely as required to comply with the last sentence of Section 1.b.i. You will
comply with Meta’s brand guidelines (currently accessible at
https://about.meta.com/brand/resources/meta/company-brand/ ). All goodwill arising out of your use
of the Mark will inure to the benefit of Meta.

  b. Subject to Meta’s ownership of Llama Materials and derivatives made by or for Meta, with
respect to any derivative works and modifications of the Llama Materials that are made by you, as
between you and Meta, you are and will be the owner of such derivative works and modifications.

  c. If you institute litigation or other proceedings against Meta or any entity (including a
cross-claim or counterclaim in a lawsuit) alleging that the Llama Materials or Llama 3.1 outputs or
results, or any portion of any of the foregoing, constitutes infringement of intellectual property or other
rights owned or licensable by you, then any licenses granted to you under this Agreement shall
terminate as of the date such litigation or claim is filed or instituted. You will indemnify and hold
harmless Meta from and against any claim by any third party arising out of or related to your use or
distribution of the Llama Materials.

6. Term and Termination. The term of this Agreement will commence upon your acceptance of this
Agreement or access to the Llama Materials and will continue in full force and effect until terminated in
accordance with the terms and conditions herein. Meta may terminate this Agreement if you are in
breach of any term or condition of this Agreement. Upon termination of this Agreement, you shall delete
and cease use of the Llama Materials. Sections 3, 4 and 7 shall survive the termination of this
Agreement.

7. Governing Law and Jurisdiction. This Agreement will be governed and construed under the laws of
the State of California without regard to choice of law principles, and the UN Convention on Contracts
for the International Sale of Goods does not apply to this Agreement. The courts of California shall have
exclusive jurisdiction of any dispute arising out of this Agreement.
```

### `LICENSE_LLAMA3_2` (verbatim)
Source: https://huggingface.co/kkt94/Llama-V-JEPA-LM-Llama3.1-8B/blob/main/LICENSE_LLAMA3_2

```text
LLAMA 3.2 COMMUNITY LICENSE AGREEMENT
Llama 3.2 Version Release Date: September 25, 2024

“Agreement” means the terms and conditions for use, reproduction, distribution 
and modification of the Llama Materials set forth herein.

“Documentation” means the specifications, manuals and documentation accompanying Llama 3.2
distributed by Meta at https://llama.meta.com/doc/overview.

“Licensee” or “you” means you, or your employer or any other person or entity (if you are 
entering into this Agreement on such person or entity’s behalf), of the age required under
applicable laws, rules or regulations to provide legal consent and that has legal authority
to bind your employer or such other person or entity if you are entering in this Agreement
on their behalf.

“Llama 3.2” means the foundational large language models and software and algorithms, including
machine-learning model code, trained model weights, inference-enabling code, training-enabling code,
fine-tuning enabling code and other elements of the foregoing distributed by Meta at 
https://www.llama.com/llama-downloads.

“Llama Materials” means, collectively, Meta’s proprietary Llama 3.2 and Documentation (and 
any portion thereof) made available under this Agreement.

“Meta” or “we” means Meta Platforms Ireland Limited (if you are located in or, 
if you are an entity, your principal place of business is in the EEA or Switzerland) 
and Meta Platforms, Inc. (if you are located outside of the EEA or Switzerland). 


By clicking “I Accept” below or by using or distributing any portion or element of the Llama Materials,
you agree to be bound by this Agreement.


1. License Rights and Redistribution.

    a. Grant of Rights. You are granted a non-exclusive, worldwide, 
non-transferable and royalty-free limited license under Meta’s intellectual property or other rights 
owned by Meta embodied in the Llama Materials to use, reproduce, distribute, copy, create derivative works 
of, and make modifications to the Llama Materials.  

    b. Redistribution and Use.  

        i. If you distribute or make available the Llama Materials (or any derivative works thereof), 
or a product or service (including another AI model) that contains any of them, you shall (A) provide
a copy of this Agreement with any such Llama Materials; and (B) prominently display “Built with Llama”
on a related website, user interface, blogpost, about page, or product documentation. If you use the
Llama Materials or any outputs or results of the Llama Materials to create, train, fine tune, or
otherwise improve an AI model, which is distributed or made available, you shall also include “Llama”
at the beginning of any such AI model name.

        ii. If you receive Llama Materials, or any derivative works thereof, from a Licensee as part
of an integrated end user product, then Section 2 of this Agreement will not apply to you. 

        iii. You must retain in all copies of the Llama Materials that you distribute the 
following attribution notice within a “Notice” text file distributed as a part of such copies: 
“Llama 3.2 is licensed under the Llama 3.2 Community License, Copyright © Meta Platforms,
Inc. All Rights Reserved.”

        iv. Your use of the Llama Materials must comply with applicable laws and regulations
(including trade compliance laws and regulations) and adhere to the Acceptable Use Policy for
the Llama Materials (available at https://www.llama.com/llama3_2/use-policy), which is hereby 
incorporated by reference into this Agreement.
  
2. Additional Commercial Terms. If, on the Llama 3.2 version release date, the monthly active users
of the products or services made available by or for Licensee, or Licensee’s affiliates, 
is greater than 700 million monthly active users in the preceding calendar month, you must request 
a license from Meta, which Meta may grant to you in its sole discretion, and you are not authorized to
exercise any of the rights under this Agreement unless or until Meta otherwise expressly grants you such rights.

3. Disclaimer of Warranty. UNLESS REQUIRED BY APPLICABLE LAW, THE LLAMA MATERIALS AND ANY OUTPUT AND 
RESULTS THEREFROM ARE PROVIDED ON AN “AS IS” BASIS, WITHOUT WARRANTIES OF ANY KIND, AND META DISCLAIMS
ALL WARRANTIES OF ANY KIND, BOTH EXPRESS AND IMPLIED, INCLUDING, WITHOUT LIMITATION, ANY WARRANTIES
OF TITLE, NON-INFRINGEMENT, MERCHANTABILITY, OR FITNESS FOR A PARTICULAR PURPOSE. YOU ARE SOLELY RESPONSIBLE
FOR DETERMINING THE APPROPRIATENESS OF USING OR REDISTRIBUTING THE LLAMA MATERIALS AND ASSUME ANY RISKS ASSOCIATED
WITH YOUR USE OF THE LLAMA MATERIALS AND ANY OUTPUT AND RESULTS.

4. Limitation of Liability. IN NO EVENT WILL META OR ITS AFFILIATES BE LIABLE UNDER ANY THEORY OF LIABILITY, 
WHETHER IN CONTRACT, TORT, NEGLIGENCE, PRODUCTS LIABILITY, OR OTHERWISE, ARISING OUT OF THIS AGREEMENT, 
FOR ANY LOST PROFITS OR ANY INDIRECT, SPECIAL, CONSEQUENTIAL, INCIDENTAL, EXEMPLARY OR PUNITIVE DAMAGES, EVEN 
IF META OR ITS AFFILIATES HAVE BEEN ADVISED OF THE POSSIBILITY OF ANY OF THE FOREGOING.

5. Intellectual Property.

    a. No trademark licenses are granted under this Agreement, and in connection with the Llama Materials, 
neither Meta nor Licensee may use any name or mark owned by or associated with the other or any of its affiliates, 
except as required for reasonable and customary use in describing and redistributing the Llama Materials or as 
set forth in this Section 5(a). Meta hereby grants you a license to use “Llama” (the “Mark”) solely as required 
to comply with the last sentence of Section 1.b.i. You will comply with Meta’s brand guidelines (currently accessible 
at https://about.meta.com/brand/resources/meta/company-brand/). All goodwill arising out of your use of the Mark 
will inure to the benefit of Meta.

    b. Subject to Meta’s ownership of Llama Materials and derivatives made by or for Meta, with respect to any
    derivative works and modifications of the Llama Materials that are made by you, as between you and Meta,
    you are and will be the owner of such derivative works and modifications.

    c. If you institute litigation or other proceedings against Meta or any entity (including a cross-claim or
    counterclaim in a lawsuit) alleging that the Llama Materials or Llama 3.2 outputs or results, or any portion
    of any of the foregoing, constitutes infringement of intellectual property or other rights owned or licensable
    by you, then any licenses granted to you under this Agreement shall terminate as of the date such litigation or
    claim is filed or instituted. You will indemnify and hold harmless Meta from and against any claim by any third
    party arising out of or related to your use or distribution of the Llama Materials.

6. Term and Termination. The term of this Agreement will commence upon your acceptance of this Agreement or access
to the Llama Materials and will continue in full force and effect until terminated in accordance with the terms
and conditions herein. Meta may terminate this Agreement if you are in breach of any term or condition of this
Agreement. Upon termination of this Agreement, you shall delete and cease use of the Llama Materials. Sections 3,
4 and 7 shall survive the termination of this Agreement. 

7. Governing Law and Jurisdiction. This Agreement will be governed and construed under the laws of the State of 
California without regard to choice of law principles, and the UN Convention on Contracts for the International
Sale of Goods does not apply to this Agreement. The courts of California shall have exclusive jurisdiction of
any dispute arising out of this Agreement. 
```

### `LICENSE_VJEPA2` (verbatim)
Source: https://huggingface.co/kkt94/Llama-V-JEPA-LM-Llama3.1-8B/blob/main/LICENSE_VJEPA2

```text
MIT License

Copyright (c) Meta Platforms, Inc. and affiliates.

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

### Model card: License section (verbatim)

```text
This model combines components under the following licences:

- **Language model: Llama 3.1 Community License.** The language-model weights and tokenizer are a fine-tuned derivative of [Llama-3.1-8B-Instruct](https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct) (Llama Materials), governed by the [Llama 3.1 Community License](https://www.llama.com/llama3_1/license/) (`LICENSE`) and the [Llama 3.1 Acceptable Use Policy](https://www.llama.com/llama3_1/use-policy/) (`USE_POLICY.md`). Llama 3.1 is licensed under the Llama 3.1 Community License, Copyright © Meta Platforms, Inc. All Rights Reserved. (`NOTICE`)
- **Video encoder: MIT License.** The encoder weights are the V-JEPA 2.1 ViT-g checkpoint `vjepa2_1_vitg_384.pt` released by Meta with [facebookresearch/vjepa2](https://github.com/facebookresearch/vjepa2) (MIT, `LICENSE_VJEPA2`), unchanged (frozen). `vjepa2_1_encoder.py` is adapted from that repository under the MIT License.
- **Bridge weights and model code** are distributed together with, and subject to, the Llama 3.1 Community License as part of this Llama derivative.
- **Training data component: Llama 3.2 Community License.** The training data include the FGQA split of [PLM-Video-Human](https://huggingface.co/datasets/facebook/PLM-Video-Human), an output of Llama 3.2 that is subject to the [Llama 3.2 Community License](https://www.llama.com/llama3_2/license/) (`LICENSE_LLAMA3_2`) and the [Llama 3.2 Acceptable Use Policy](https://www.llama.com/llama3_2/use-policy/) (`USE_POLICY_LLAMA3_2.md`); as that license requires for models trained on it, the model name begins with "Llama". Llama 3.2 is licensed under the Llama 3.2 Community License, Copyright © Meta Platforms, Inc. All Rights Reserved. (`NOTICE_LLAMA3_2`)
- **Training datasets** remain under their own terms (see [Training data](#training-data)).
```

## Family `guoyww/animatediff-sparsectrl-scribble`

- Representative repo: https://huggingface.co/guoyww/animatediff-sparsectrl-scribble (398 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `riverrider/motherlode-code-small-en-v0.1`

- Representative repo: https://huggingface.co/RiverRider/motherlode-code-small-en-v0.1 (382 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: LICENSE
- Gated: no

### `LICENSE` (verbatim)
Source: https://huggingface.co/RiverRider/motherlode-code-small-en-v0.1/blob/main/LICENSE

```text
Business Source License 1.1

Parameters

Licensor:             Sunstone North Lab LLC
Licensed Work:        motherlode-code-small-en-v0.1: the model weights in every
                      format in this repository (model.safetensors, onnx/ and
                      gguf/), and the files fitted to those weights (centring/,
                      engine/, heads/ and tower/). The configuration, tokenizer
                      and sentence-transformers files are bge-small-en-v1.5's
                      and remain under its MIT License; see NOTICE.
                      The Licensed Work is (c) 2026 Sunstone North Lab LLC.
Additional Use Grant: You may make production use of the Licensed Work and of
                      derivative works of it for any internal purpose,
                      including commercial development on your own or your
                      employer's source code and data, with no limit on seats
                      or users, provided that your use does not include:
                      (a) offering the Licensed Work or a derivative work of it
                          to third parties as a hosted or managed embedding,
                          search or retrieval service; or
                      (b) supplying the Licensed Work or a derivative work of
                          it to third parties as part of a product or service,
                          whether sold, licensed or given away.
                      For clarity, the rights the Terms below grant everyone
                      include evaluating and benchmarking the Licensed Work,
                      publishing measurements of it, and fine-tuning,
                      converting and redistributing it for non-production use
                      under this License.
Change Date:          September 15, 2030
Change License:       Apache License, Version 2.0

For a license to the uses the Additional Use Grant excludes, contact
burton@sunstonenorth.com.

Notice

The Business Source License (this document, or the "License") is not an Open
Source license. However, the Licensed Work will eventually be made available
under an Open Source License, as stated in this License.

-----------------------------------------------------------------------------

Business Source License 1.1

License text copyright © 2017 MariaDB Corporation Ab, All Rights Reserved.
"Business Source License" is a trademark of MariaDB Corporation Ab.

Terms

The Licensor hereby grants you the right to copy, modify, create derivative
works, redistribute, and make non-production use of the Licensed Work. The
Licensor may make an Additional Use Grant, above, permitting limited
production use.

Effective on the Change Date, or the fourth anniversary of the first publicly
available distribution of a specific version of the Licensed Work under this
License, whichever comes first, the Licensor hereby grants you rights under
the terms of the Change License, and the rights granted in the paragraph
above terminate.

If your use of the Licensed Work does not comply with the requirements
currently in effect as described in this License, you must purchase a
commercial license from the Licensor, its affiliated entities, or authorized
resellers, or you must refrain from using the Licensed Work.

All copies of the original and modified Licensed Work, and derivative works
of the Licensed Work, are subject to this License. This License applies
separately for each version of the Licensed Work and the Change Date may vary
for each version of the Licensed Work released by Licensor.

You must conspicuously display this License on each original or modified copy
of the Licensed Work. If you receive the Licensed Work in original or
modified form from a third party, the terms and conditions set forth in this
License apply to your use of that work.

Any use of the Licensed Work in violation of this License will automatically
terminate your rights under this License for the current and all other
versions of the Licensed Work.

This License does not grant you any right in any trademark or logo of
Licensor or its affiliates (provided that you may use a trademark or logo of
Licensor as expressly required by this License).

TO THE EXTENT PERMITTED BY APPLICABLE LAW, THE LICENSED WORK IS PROVIDED ON
AN “AS IS” BASIS. LICENSOR HEREBY DISCLAIMS ALL WARRANTIES AND CONDITIONS,
EXPRESS OR IMPLIED, INCLUDING (WITHOUT LIMITATION) WARRANTIES OF
MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE, NON-INFRINGEMENT, AND
TITLE.

MariaDB hereby grants you permission to use this License’s text to license
your works, and to refer to it using the trademark “Business Source License”,
as long as you comply with the Covenants of Licensor below.

Covenants of Licensor

In consideration of the right to use this License’s text and the “Business
Source License” name and trademark, Licensor covenants to MariaDB, and to all
other recipients of the licensed work to be provided by Licensor:

1. To specify as the Change License the GPL Version 2.0 or any later version,
   or a license that is compatible with GPL Version 2.0 or a later version,
   where “compatible” means that software provided under the Change License can
   be included in a program with software provided under GPL Version 2.0 or a
   later version. Licensor may specify additional Change Licenses without
   limitation.

2. To either: (a) specify an additional grant of rights to use that does not
   impose any additional restriction on the right granted in this License, as
   the Additional Use Grant; or (b) insert the text “None”.

3. To specify a Change Date.

4. Not to modify this License in any other way.

```

### `NOTICE` (verbatim)
Source: https://huggingface.co/RiverRider/motherlode-code-small-en-v0.1/blob/main/NOTICE

```text
motherlode-code-small-en-v0.1 is derived from BAAI/bge-small-en-v1.5
(https://huggingface.co/BAAI/bge-small-en-v1.5), released under the MIT License
below, as stated in its card and in FlagEmbedding's LICENSE
(https://github.com/FlagOpen/FlagEmbedding/blob/master/LICENSE).

These files are bge-small-en-v1.5's configuration, tokenizer and
sentence-transformers layout, and remain under that MIT License: config.json,
tokenizer.json, tokenizer_config.json, special_tokens_map.json, vocab.txt,
modules.json, sentence_bert_config.json and 1_Pooling/config.json.
The weights are a derivative work and are licensed as LICENSE states.

-----------------------------------------------------------------------------

MIT License

Copyright (c) 2022 staoxiao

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

## Family `tarka-air/tarka-embedding`

- Representative repo: https://huggingface.co/Tarka-AIR/Tarka-Embedding-150M-V1 (314 downloads)
- Other repos: Tarka-AIR/Tarka-Embedding-350M-V1
- HF license tags in family: gemma, other
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `manina-ai/manina`

- Representative repo: https://huggingface.co/manina-ai/Manina-4B-HD-1.0 (376 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: LICENSE
- Gated: no

### `LICENSE` (verbatim)
Source: https://huggingface.co/manina-ai/Manina-4B-HD-1.0/blob/main/LICENSE

```text
MANINA RESEARCH LICENSE AGREEMENT
Version 1.0 — November 2026

Copyright (c) 2026 Holomix Inc. (d/b/a Manina AI). All rights reserved.

This Manina Research License Agreement ("Agreement") governs your access to,
download, installation, copying, modification, distribution, and use of the
Manina-4B-HD-1.0 model weights, parameters, configuration files, inference
code, and accompanying documentation (collectively, the "Model Materials")
made available by Holomix Inc., doing business as Manina AI ("Manina AI",
"Licensor", "we", or "us").

By downloading, accessing, copying, modifying, distributing, or using any
portion of the Model Materials, you ("Licensee" or "you") agree to be bound
by the terms and conditions of this Agreement. If you are entering into this
Agreement on behalf of an organization, university, laboratory, or other legal
entity, you represent and warrant that you have authority to bind that entity,
and "you" includes that entity. If you do not agree to every term of this
Agreement, do not access, download, or use the Model Materials.

1. DEFINITIONS

1.1 "Commercial Use" means any use of the Model Materials, Derivative Works,
    or Outputs that is primarily intended for or directed toward commercial
    advantage, monetary compensation, or business operations, including without
    limitation:
    (a) deploying, hosting, or integrating the Model Materials or Derivative
        Works in any production system, commercial software, mobile
        application, hardware device, cloud service, or paid API;
    (b) using the Model Materials, Derivative Works, or Outputs for internal
        business operations, commercial automation, quality assurance, customer
        support, or consulting services of any for-profit entity; or
    (c) offering managed hosting, inference-as-a-service, or any fee-bearing,
        ad-supported, or subscription-gated access to the Model Materials or
        Derivative Works.

1.2 "Derivative Works" means any modification, fine-tuned checkpoint, quantized
    variant, adapter, merged model, format conversion, or other work based upon
    or incorporating all or any portion of the Model Materials.

1.3 "Non-Commercial Research Use" means use solely for:
    (a) academic or scientific research conducted at an accredited educational
        or non-profit research institution, or for peer-reviewed publication;
    (b) personal study, self-education, and non-commercial experimentation by
        individual developers or students;
    (c) reproducible, non-commercial benchmark evaluation and academic
        comparison; or
    (d) non-commercial security, safety, robustness, interpretability, and
        red-teaming research.

1.4 "Outputs" means any predictions, coordinates, bounding boxes, presence or
    confidence scores, embeddings, logits, hidden states, synthetic labels, or
    other data generated by or extracted from the Model Materials or Derivative
    Works.

2. GRANT OF NON-COMMERCIAL RESEARCH LICENSE

Subject to your continuous compliance with the terms and conditions of this
Agreement, Manina AI hereby grants you a worldwide, non-exclusive,
non-transferable, non-sublicensable, royalty-free, revocable license under
Manina AI's applicable intellectual property rights in the Model Materials to
access, download, reproduce, modify, create Derivative Works of, and
redistribute the Model Materials solely for Non-Commercial Research Use.

3. PROHIBITED USES AND RESTRICTIONS

You shall NOT, directly or indirectly (or permit or assist any third party to):

3.1 No Commercial Use. Use the Model Materials, Derivative Works, or Outputs
    for any Commercial Use. Commercial use requires a separate written
    commercial license from Manina AI or access through the official paid API
    at https://manina.ai.

3.2 No Commercial Training, Distillation, or Competing Products. Use the Model
    Materials, Derivative Works, model weights, intermediate activations,
    logits, or Outputs (including predicted coordinates, bounding boxes, or
    confidence scores) to train, pre-train, post-train, fine-tune, distill,
    align, synthetic-label, filter, score, reward-model, or otherwise develop
    or improve any machine learning model, dataset, algorithm, or software that
    is intended for Commercial Use or that competes with any commercial product
    or service offered by Manina AI.

3.3 No Circumvention or Misrepresentation. Remove, obscure, or alter any
    copyright, attribution, or license notices contained in the Model
    Materials, or imply that Manina AI endorses your Derivative Works or
    research findings without prior written permission.

3.4 Acceptable Use and Legal Compliance. Use the Model Materials in violation
    of any applicable law, regulation, privacy right, or third-party terms of
    service, including unauthorized access to computer systems or accounts,
    surveillance without consent, or deceptive or harmful automation.

4. REDISTRIBUTION AND ATTRIBUTION

If you distribute or make available the Model Materials or any Derivative Works
for Non-Commercial Research Use, you must:
(a) provide a complete copy of this Agreement (as a `LICENSE` file) and retain
    all copyright, attribution, and third-party notices set forth in Section 8;
(b) cause any modified files or Derivative Works to carry prominent notices
    stating that you changed the files and clearly indicating that the work is
    derived from Manina-4B-HD-1.0 (https://huggingface.co/manina-ai/Manina-4B-HD-1.0);
    and
(c) ensure that any recipient of the Model Materials or Derivative Works is
    subject to the terms of this Agreement (you may not relicense the Model
    Materials or Derivative Works under Apache-2.0, MIT, CC-BY, or any other
    license that permits Commercial Use).

5. INTELLECTUAL PROPERTY AND RESERVATION OF RIGHTS

Except for the limited Non-Commercial Research Use license expressly granted in
Section 2, Manina AI retains all right, title, and interest in and to the Model
Materials. No trademark rights are granted under this Agreement in the names
"Manina", "Manina AI", or "Holomix". All rights not expressly granted herein
are reserved by Manina AI.

For commercial licensing inquiries or production API access, visit:
https://manina.ai

6. DISCLAIMER OF WARRANTIES AND LIMITATION OF LIABILITY

THE MODEL MATERIALS AND OUTPUTS ARE PROVIDED "AS IS" AND "AS AVAILABLE",
WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING WITHOUT LIMITATION
ANY WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE, TITLE,
ACCURACY, OR NON-INFRINGEMENT. TO THE MAXIMUM EXTENT PERMITTED BY APPLICABLE
LAW, IN NO EVENT SHALL HOLOMIX INC. OR ITS CONTRIBUTORS BE LIABLE FOR ANY
DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, CONSEQUENTIAL, OR PUNITIVE
DAMAGES (INCLUDING LOSS OF PROFITS, DATA, OR BUSINESS INTERRUPTION) ARISING OUT
OF OR RELATING TO THIS AGREEMENT OR THE USE OF OR INABILITY TO USE THE MODEL
MATERIALS, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGES.

7. TERMINATION AND GOVERNING LAW

This Agreement and the rights granted hereunder terminate automatically without
notice if you breach any term of this Agreement. Upon termination, you must
cease all use of and delete all copies of the Model Materials and Derivative
Works in your possession or control. Sections 1, 3, 5, 6, 7, and 8 shall
survive termination. This Agreement shall be governed by and construed in
accordance with the laws of the State of Delaware, United States, without
regard to its conflict-of-laws principles.

8. THIRD-PARTY BASE MODEL NOTICE (APACHE LICENSE 2.0 ATTRIBUTION)

Built with Qwen.

Manina-4B-HD-1.0 is built upon and modifies the `Qwen/Qwen3.5-4B` base model
developed by Alibaba Cloud (Copyright (c) Alibaba Cloud), which is originally
licensed under the Apache License, Version 2.0 (the "Apache-2.0 License"). You
may obtain a copy of the Apache-2.0 License at:

    http://www.apache.org/licenses/LICENSE-2.0

In accordance with Section 4 of the Apache-2.0 License:
- The underlying `Qwen/Qwen3.5-4B` base architecture originates from Alibaba
  Cloud under the Apache-2.0 License and is provided on an "AS IS" BASIS,
  WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND.
- The fine-tuned model weights, spatial readout parameters, configuration
  files, and modifications introduced in `Manina-4B-HD-1.0` were created by
  Holomix Inc. (Manina AI) and are licensed solely under the Manina Research
  License Agreement v1.0 above.

```

### Model card: License section (verbatim)

```text
Released under the [Manina Research License 1.0](./LICENSE) (built on `Qwen/Qwen3.5-4B`).

Technical report: [arXiv:2612.00985](https://arxiv.org/abs/2612.00985).

ʼʼʼbibtex
@misc{yuan2026manina4bhd,
  title         = {Manina-4B-HD-1.0: Single-Pass Mobile GUI Grounding at a 1,280-Token Visual Budget},
  author        = {Henry Yuan},
  year          = {2026},
  eprint        = {2612.00985},
  archivePrefix = {arXiv},
  primaryClass  = {cs.CV},
  url           = {https://arxiv.org/abs/2612.00985}
}
ʼʼʼ
```

## Family `desert-ant-labs/clips`

- Representative repo: https://huggingface.co/desert-ant-labs/clips (364 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: https://license.desertant.com/
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

### Model card: License section (verbatim)

```text
[Desert Ant Labs Source-Available License](https://license.desertant.com/). Free for most
apps, and a commercial license is required at scale. Full terms are at the link.
Licensing: <licensing@desertant.com>.

Third-party notices for the weights: [`THIRD_PARTY_NOTICES.md`](https://huggingface.co/desert-ant-labs/clips/blob/main/THIRD_PARTY_NOTICES.md).
```

## Family `dphn/dolphin3.0-llama3.2`

- Representative repo: https://huggingface.co/dphn/Dolphin3.0-Llama3.2-1B (360 downloads)
- Other repos: none
- HF license tags in family: llama3.2
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `vantagewithai/sulphur-2`

- Representative repo: https://huggingface.co/vantagewithai/Sulphur-2-Base-Split (358 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `sarvamai/shuka-1`

- Representative repo: https://huggingface.co/sarvamai/shuka-1 (347 downloads)
- Other repos: none
- HF license tags in family: llama3
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

