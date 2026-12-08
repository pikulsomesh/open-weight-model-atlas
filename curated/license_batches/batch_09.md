# License batch 09 (2026-12-07)

> For each model family below, classify into tiers A-E per 03_license_tiers.md (strict policy: debatable cases take the more conservative tier with a treatment_note). For each, output YAML: family, license_name, tier, conditions (list: mau_cap, attribution, naming_restriction, aup, maas_restriction, region_exclusion, output_use_restriction, copyleft_scope, non_commercial), the verbatim clause (<= 2 sentences) driving each condition, effective use-case verdicts (internal_tool, saas, on_device, finetune_redistribute, api_resale: allowed / conditional / prohibited / unclear), treatment_note, and confidence. Mark anything ambiguous E.

## Family `intfloat/e5-small-v2`

- Representative repo: https://huggingface.co/intfloat/e5-small-v2 (2,301,926 downloads)
- Other repos: none
- HF license tags in family: mit
- Current atlas tier (pre-audit): A
- Card license_link: https://opensource.org/license/mit
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `mahmoudashraf/mms`

- Representative repo: https://huggingface.co/MahmoudAshraf/mms-300m-1130-forced-aligner (2,299,071 downloads)
- Other repos: none
- HF license tags in family: cc-by-nc-4.0
- Current atlas tier (pre-audit): D
- Card license_link: https://creativecommons.org/licenses/by-nc/4.0/legalcode
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `black-forest-labs/flux.2-klein`

<<<<<<< HEAD
- Representative repo: https://huggingface.co/black-forest-labs/FLUX.2-klein-4b-fp8 (738,817 downloads)
=======
- Representative repo: https://huggingface.co/black-forest-labs/FLUX.2-klein-4b-fp8 (730,298 downloads)
>>>>>>> origin/main
- Other repos: black-forest-labs/FLUX.2-klein-base-4B, black-forest-labs/FLUX.2-klein-4B, black-forest-labs/FLUX.2-klein-base-4b-fp8, black-forest-labs/FLUX.2-klein-9B, black-forest-labs/FLUX.2-klein-9b-fp8, black-forest-labs/FLUX.2-klein-base-9B, black-forest-labs/FLUX.2-klein-base-9b-fp8, black-forest-labs/FLUX.2-klein-9b-kv-fp8, black-forest-labs/FLUX.2-klein-4b-nvfp4, black-forest-labs/FLUX.2-klein-9b-kv
- HF license tags in family: apache-2.0, other
- Current atlas tier (pre-audit): A, D
- Card license_link: https://www.apache.org/licenses/LICENSE-2.0
- Gated: no

### `LICENSE.md` (verbatim)
Source: https://huggingface.co/black-forest-labs/FLUX.2-klein-4b-fp8/blob/main/LICENSE.md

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

```

## Family `vikhyatk/moondream2`

<<<<<<< HEAD
- Representative repo: https://huggingface.co/vikhyatk/moondream2 (2,153,514 downloads)
=======
- Representative repo: https://huggingface.co/vikhyatk/moondream2 (2,156,928 downloads)
>>>>>>> origin/main
- Other repos: none
- HF license tags in family: apache-2.0
- Current atlas tier (pre-audit): A
- Card license_link: https://www.apache.org/licenses/LICENSE-2.0
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `systran/faster-whisper-tiny`

<<<<<<< HEAD
- Representative repo: https://huggingface.co/Systran/faster-whisper-tiny (2,150,223 downloads)
- Other repos: none
- HF license tags in family: mit
- Current atlas tier (pre-audit): A
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `systran/faster-whisper-base.en`

- Representative repo: https://huggingface.co/Systran/faster-whisper-base.en (2,090,833 downloads)
=======
- Representative repo: https://huggingface.co/Systran/faster-whisper-tiny (2,136,228 downloads)
>>>>>>> origin/main
- Other repos: none
- HF license tags in family: mit
- Current atlas tier (pre-audit): A
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `systran/faster-whisper-small.en`

<<<<<<< HEAD
- Representative repo: https://huggingface.co/Systran/faster-whisper-small.en (2,087,833 downloads)
=======
- Representative repo: https://huggingface.co/Systran/faster-whisper-small.en (2,060,689 downloads)
>>>>>>> origin/main
- Other repos: none
- HF license tags in family: mit
- Current atlas tier (pre-audit): A
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `sentence-transformers/paraphrase-mpnet`

<<<<<<< HEAD
- Representative repo: https://huggingface.co/sentence-transformers/paraphrase-mpnet-base-v2 (2,029,876 downloads)
=======
- Representative repo: https://huggingface.co/sentence-transformers/paraphrase-mpnet-base-v2 (2,044,320 downloads)
>>>>>>> origin/main
- Other repos: none
- HF license tags in family: apache-2.0
- Current atlas tier (pre-audit): A
- Card license_link: https://www.apache.org/licenses/LICENSE-2.0
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

<<<<<<< HEAD
## Family `facebook/musicgen-medium`

- Representative repo: https://huggingface.co/facebook/musicgen-medium (1,997,111 downloads)
=======
## Family `systran/faster-whisper-base.en`

- Representative repo: https://huggingface.co/Systran/faster-whisper-base.en (2,036,236 downloads)
- Other repos: none
- HF license tags in family: mit
- Current atlas tier (pre-audit): A
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `google/gemma-3`

- Representative repo: https://huggingface.co/google/gemma-3-4b-it (987,317 downloads)
- Other repos: google/gemma-3-12b-it, google/gemma-3-1b-it, google/gemma-3-27b-it, google/gemma-3-4b-pt, google/gemma-3-270m, google/gemma-3-1b-pt, google/gemma-3-270m-it, google/gemma-3-1b-it-qat-q4_0-unquantized
- HF license tags in family: gemma
- Current atlas tier (pre-audit): B
- Card license_link: https://ai.google.dev/gemma/terms
- Gated: yes

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `facebook/musicgen-medium`

- Representative repo: https://huggingface.co/facebook/musicgen-medium (1,988,358 downloads)
>>>>>>> origin/main
- Other repos: none
- HF license tags in family: cc-by-nc-4.0
- Current atlas tier (pre-audit): D
- Card license_link: https://creativecommons.org/licenses/by-nc/4.0/legalcode
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

<<<<<<< HEAD
## Family `google/gemma-3`

- Representative repo: https://huggingface.co/google/gemma-3-4b-it (975,409 downloads)
- Other repos: google/gemma-3-12b-it, google/gemma-3-1b-it, google/gemma-3-27b-it, google/gemma-3-4b-pt, google/gemma-3-270m, google/gemma-3-1b-pt, google/gemma-3-270m-it, google/gemma-3-1b-it-qat-q4_0-unquantized
- HF license tags in family: gemma
- Current atlas tier (pre-audit): B
- Card license_link: https://ai.google.dev/gemma/terms
- Gated: yes

_No LICENSE / USE_POLICY / NOTICE file in the repo root._
=======
## Family `deepseek-ai/deepseek-r1`

- Representative repo: https://huggingface.co/deepseek-ai/DeepSeek-R1 (1,951,408 downloads)
- Other repos: none
- HF license tags in family: mit
- Current atlas tier (pre-audit): A
- Card license_link: https://opensource.org/license/mit
- Gated: no

### `LICENSE`: standard mit text, not copied (spot-check that it is unmodified): https://huggingface.co/deepseek-ai/DeepSeek-R1/blob/main/LICENSE
>>>>>>> origin/main

## Family `deepseek-ai/deepseek-ocr`

- Representative repo: https://huggingface.co/deepseek-ai/DeepSeek-OCR (1,950,787 downloads)
- Other repos: none
- HF license tags in family: mit
- Current atlas tier (pre-audit): A
- Card license_link: https://opensource.org/license/mit
- Gated: no

### `LICENSE`: standard mit text, not copied (spot-check that it is unmodified): https://huggingface.co/deepseek-ai/DeepSeek-OCR/blob/main/LICENSE

