# License batch 07 (2026-12-07)

> For each model family below, classify into tiers A-E per 03_license_tiers.md (strict policy: debatable cases take the more conservative tier with a treatment_note). For each, output YAML: family, license_name, tier, conditions (list: mau_cap, attribution, naming_restriction, aup, maas_restriction, region_exclusion, output_use_restriction, copyleft_scope, non_commercial), the verbatim clause (<= 2 sentences) driving each condition, effective use-case verdicts (internal_tool, saas, on_device, finetune_redistribute, api_resale: allowed / conditional / prohibited / unclear), treatment_note, and confidence. Mark anything ambiguous E.

<<<<<<< HEAD
## Family `meta-llama/llama-3.2`

- Representative repo: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct (1,516,696 downloads)
- Other repos: meta-llama/Llama-3.2-1B, meta-llama/Llama-3.2-3B-Instruct, meta-llama/Llama-3.2-3B, meta-llama/Llama-3.2-11B-Vision-Instruct, meta-llama/Llama-3.2-90B-Vision-Instruct
- HF license tags in family: llama3.2
- Current atlas tier (pre-audit): B
- Card license_link: https://github.com/meta-llama/llama-models/blob/main/models/llama3_2/LICENSE
- Gated: yes

### `LICENSE.txt` (verbatim)
Source: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct/blob/main/LICENSE.txt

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

### `USE_POLICY.md`: NOT FETCHED (gated or missing; set HF_TOKEN and accept the terms)
Link: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct/blob/main/USE_POLICY.md

## Family `qwen/qwen3-tts-12hz`

- Representative repo: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice (1,082,136 downloads)
=======
## Family `qwen/qwen3-tts-12hz`

- Representative repo: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice (1,033,817 downloads)
>>>>>>> origin/main
- Other repos: Qwen/Qwen3-TTS-12Hz-0.6B-Base, Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign, Qwen/Qwen3-TTS-12Hz-0.6B-CustomVoice
- HF license tags in family: apache-2.0
- Current atlas tier (pre-audit): A
- Card license_link: https://www.apache.org/licenses/LICENSE-2.0
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `lightricks/ltx-2.5`

- Representative repo: https://huggingface.co/Lightricks/LTX-2.5 (3,164,041 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: https://github.com/Lightricks/LTX-2/blob/main/LICENSE-2_x
- Gated: yes

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `systran/faster-whisper`

<<<<<<< HEAD
- Representative repo: https://huggingface.co/Systran/faster-whisper-base (3,068,960 downloads)
=======
- Representative repo: https://huggingface.co/Systran/faster-whisper-base (3,026,378 downloads)
>>>>>>> origin/main
- Other repos: none
- HF license tags in family: mit
- Current atlas tier (pre-audit): A
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `jonatasgrosman/wav2vec2-large-xlsr-53-russian`

<<<<<<< HEAD
- Representative repo: https://huggingface.co/jonatasgrosman/wav2vec2-large-xlsr-53-russian (3,046,253 downloads)
- Other repos: none
- HF license tags in family: apache-2.0
- Current atlas tier (pre-audit): A
- Card license_link: https://www.apache.org/licenses/LICENSE-2.0
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `timm/efficientnetv2-rw-s.ra2-in1k`

- Representative repo: https://huggingface.co/timm/efficientnetv2_rw_s.ra2_in1k (3,001,556 downloads)
=======
- Representative repo: https://huggingface.co/jonatasgrosman/wav2vec2-large-xlsr-53-russian (2,970,822 downloads)
>>>>>>> origin/main
- Other repos: none
- HF license tags in family: apache-2.0
- Current atlas tier (pre-audit): A
- Card license_link: https://www.apache.org/licenses/LICENSE-2.0
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `qwen/qwen3-coder`

<<<<<<< HEAD
- Representative repo: https://huggingface.co/Qwen/Qwen3-Coder-30B-A3B-Instruct (1,829,813 downloads)
- Other repos: Qwen/Qwen3-Coder-30B-A3B-Instruct-FP8, Qwen/Qwen3-Coder-480B-A35B-Instruct-FP8, Qwen/Qwen3-Coder-480B-A35B-Instruct
=======
- Representative repo: https://huggingface.co/Qwen/Qwen3-Coder-30B-A3B-Instruct (1,852,005 downloads)
- Other repos: Qwen/Qwen3-Coder-30B-A3B-Instruct-FP8, Qwen/Qwen3-Coder-480B-A35B-Instruct, Qwen/Qwen3-Coder-480B-A35B-Instruct-FP8
>>>>>>> origin/main
- HF license tags in family: apache-2.0
- Current atlas tier (pre-audit): A
- Card license_link: https://www.apache.org/licenses/LICENSE-2.0
- Gated: no

### `LICENSE`: standard apache-2.0 text, not copied (spot-check that it is unmodified): https://huggingface.co/Qwen/Qwen3-Coder-30B-A3B-Instruct/blob/main/LICENSE

## Family `openai/whisper-large-v3`

<<<<<<< HEAD
- Representative repo: https://huggingface.co/openai/whisper-large-v3 (2,910,238 downloads)
=======
- Representative repo: https://huggingface.co/openai/whisper-large-v3 (2,928,824 downloads)
>>>>>>> origin/main
- Other repos: none
- HF license tags in family: apache-2.0
- Current atlas tier (pre-audit): A
- Card license_link: https://www.apache.org/licenses/LICENSE-2.0
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `qwen/qwen3-asr`

<<<<<<< HEAD
- Representative repo: https://huggingface.co/Qwen/Qwen3-ASR-1.7B (1,961,195 downloads)
=======
- Representative repo: https://huggingface.co/Qwen/Qwen3-ASR-1.7B (1,964,342 downloads)
>>>>>>> origin/main
- Other repos: Qwen/Qwen3-ASR-1.7B-hf, Qwen/Qwen3-ASR-0.6B-hf, Qwen/Qwen3-ASR-0.6B
- HF license tags in family: apache-2.0
- Current atlas tier (pre-audit): A
- Card license_link: https://www.apache.org/licenses/LICENSE-2.0
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `sentence-transformers/distiluse`
<<<<<<< HEAD

- Representative repo: https://huggingface.co/sentence-transformers/distiluse-base-multilingual-cased-v1 (1,756,045 downloads)
- Other repos: sentence-transformers/distiluse-base-multilingual-cased-v2, sentence-transformers/distiluse-base-multilingual-cased
=======

- Representative repo: https://huggingface.co/sentence-transformers/distiluse-base-multilingual-cased-v1 (1,750,918 downloads)
- Other repos: sentence-transformers/distiluse-base-multilingual-cased-v2, sentence-transformers/distiluse-base-multilingual-cased
- HF license tags in family: apache-2.0
- Current atlas tier (pre-audit): A
- Card license_link: https://www.apache.org/licenses/LICENSE-2.0
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `hindsight-ai/hs-rerank-1`

- Representative repo: https://huggingface.co/hindsight-ai/hs-rerank-1 (2,702,735 downloads)
- Other repos: none
- HF license tags in family: mit
- Current atlas tier (pre-audit): A
- Card license_link: https://opensource.org/license/mit
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

### Model card: License section (verbatim)

```text
MIT
```

## Family `timm/efficientnetv2-rw-s.ra2-in1k`

- Representative repo: https://huggingface.co/timm/efficientnetv2_rw_s.ra2_in1k (2,669,722 downloads)
- Other repos: none
>>>>>>> origin/main
- HF license tags in family: apache-2.0
- Current atlas tier (pre-audit): A
- Card license_link: https://www.apache.org/licenses/LICENSE-2.0
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

<<<<<<< HEAD
=======
## Family `google/gemma-4-e2b`

- Representative repo: https://huggingface.co/google/gemma-4-E2B-it (2,567,929 downloads)
- Other repos: google/gemma-4-E2B, google/gemma-4-E2B-it-qat-q4_0-unquantized, google/gemma-4-E2B-it-assistant, google/gemma-4-E2B-it-qat-q4_0-unquantized-assistant
- HF license tags in family: apache-2.0
- Current atlas tier (pre-audit): A
- Card license_link: https://www.apache.org/licenses/LICENSE-2.0
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

>>>>>>> origin/main
