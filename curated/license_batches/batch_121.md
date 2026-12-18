# License batch 121 (2026-12-18)

> For each model family below, classify into tiers A-E per 03_license_tiers.md (strict policy: debatable cases take the more conservative tier with a treatment_note). For each, output YAML: family, license_name, tier, conditions (list: mau_cap, attribution, naming_restriction, aup, maas_restriction, region_exclusion, output_use_restriction, copyleft_scope, non_commercial), the verbatim clause (<= 2 sentences) driving each condition, effective use-case verdicts (internal_tool, saas, on_device, finetune_redistribute, api_resale: allowed / conditional / prohibited / unclear), treatment_note, and confidence. Mark anything ambiguous E.

## Family `keremberke/yolov8m-protective-equipment-detection`

- Representative repo: https://huggingface.co/keremberke/yolov8m-protective-equipment-detection (569 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `opengvlab/internvl2-llama3`

- Representative repo: https://huggingface.co/OpenGVLab/InternVL2-Llama3-76B (568 downloads)
- Other repos: none
- HF license tags in family: llama3
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

### Model card: License section (verbatim)

```text
This project is released under the MIT License. This project uses the pre-trained Hermes-2-Theta-Llama-3-70B as a component, which is licensed under the Llama 3 Community License.
```

## Family `guoyww/animatediff-motion-adapter-v1-5`

- Representative repo: https://huggingface.co/guoyww/animatediff-motion-adapter-v1-5 (565 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `nvidia/nv-segment-ct`

- Representative repo: https://huggingface.co/nvidia/NV-Segment-CT (565 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
- Gated: no

### `LICENSE` (verbatim)
Source: https://huggingface.co/nvidia/NV-Segment-CT/blob/main/LICENSE

```text
Code License

This license applies to all files except the model weights in the directory.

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

------------------------------------------------------------------------------

Model Weights License

This license applies to model weights in the directory.

NVIDIA Open Model License Agreement

https://www.nvidia.com/content/dam/en-zz/Solutions/license-agreements/enterprise-software/nvidia-open-model-license-agreements-24-10-2025.pdf


This NVIDIA Open Model License Agreement (the “Agreement”) is a legal agreement between the Legal Entity You represent, or if no
entity is identified, You and NVIDIA Corporation and its Affiliates (“NVIDIA”) and governs Your use of the Models that NVIDIA provides
to You under this Agreement. NVIDIA and You are each a “party” and collectively the “parties.”
NVIDIA models released under this Agreement are intended to be used permissively and enable the further development of AI
technologies. Subject to the terms of this Agreement, NVIDIA confirms that:

• Models are commercially usable.
• You are free to create and distribute Derivative Models.
• NVIDIA does not claim ownership to any outputs generated using the Models or Derivative Models.

By using, reproducing, modifying, distributing, performing or displaying any portion or element of the Model or Derivative Model, or
otherwise accepting the terms of this Agreement, you agree to be bound by this Agreement.

```

### Model card: License section (verbatim)

```text
## Code License

This project includes code licensed under the Apache License 2.0.
You may obtain a copy of the License at

   http://www.apache.org/licenses/LICENSE-2.0

## Model Weights License

NVIDIA Open Model License Agreement 

  https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
```

## Family `allenai/robotdlss`

- Representative repo: https://huggingface.co/allenai/RobotDLSS (556 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: LICENSE
- Gated: no

### `LICENSE` (verbatim)
Source: https://huggingface.co/allenai/RobotDLSS/blob/main/LICENSE

```text
# DINOv3 License

*Last Updated: August 19, 2025*

**“Agreement”** means the terms and conditions for use, reproduction, distribution and modification of the DINO Materials set forth herein.

**“DINO Materials”** means, collectively, Documentation and the models, software and algorithms, including machine-learning model code, trained model weights, inference-enabling code, training-enabling code, fine-tuning enabling code, and other elements of the foregoing distributed by Meta and made available under this Agreement.

**“Documentation”** means the specifications, manuals and documentation accompanying
DINO Materials distributed by Meta.

**“Licensee”** or **“you”** means you, or your employer or any other person or entity (if you are entering into this Agreement on such person or entity’s behalf), of the age required under applicable laws, rules or regulations to provide legal consent and that has legal authority to bind your employer or such other person or entity if you are entering in this Agreement on their behalf.

**“Meta”** or **“we”** means Meta Platforms Ireland Limited (if you are located in or, if you are an entity, your principal place of business is in the EEA or Switzerland) or Meta Platforms, Inc. (if you are located outside of the EEA or Switzerland).

**“Sanctions”** means any economic or trade sanctions or restrictions administered or enforced by the United States (including the Office of Foreign Assets Control of the U.S. Department of the Treasury (“OFAC”), the U.S. Department of State and the U.S. Department of Commerce), the United Nations, the European Union, or the United Kingdom.

**“Trade Controls”** means any of the following: Sanctions and applicable export and import controls.

By clicking “I Accept” below or by using or distributing any portion or element of the DINO Materials, you agree to be bound by this Agreement.

## 1. License Rights and Redistribution.

a. <ins>Grant of Rights</ins>. You are granted a non-exclusive, worldwide, non-transferable and royalty-free limited license under Meta’s intellectual property or other rights owned by Meta embodied in the DINO Materials to use, reproduce, distribute, copy, create derivative works of, and make modifications to the DINO Materials.

b. <ins>Redistribution and Use</ins>.

i. Distribution of DINO Materials, and any derivative works thereof, are subject to the terms of this Agreement. If you distribute or make the DINO Materials, or any derivative works thereof, available to a third party, you may only do so under the terms of this Agreement and you shall provide a copy of this Agreement with any such DINO Materials.

ii.  If you submit for publication the results of research you perform on, using, or otherwise in connection with DINO Materials, you must acknowledge the use of DINO Materials in your publication.

iii. Your use of the DINO Materials must comply with applicable laws and regulations, including Trade Control Laws and applicable privacy and data protection laws.

iv. Your use of the DINO Materials will not involve or encourage others to reverse engineer, decompile or discover the underlying components of the DINO Materials.

v. You are not the target of Trade Controls and your use of DINO Materials must comply with Trade Controls. You agree not to use, or permit others to use, DINO Materials for any activities subject to the International Traffic in Arms Regulations (ITAR) or end uses prohibited by Trade Controls, including those related to military or warfare purposes, nuclear industries or applications, espionage, or the development or use of guns or illegal weapons.

## 2. User Support.

Your use of the DINO Materials is done at your own discretion; Meta does not process any information nor provide any service in relation to such use.  Meta is under no obligation to provide any support services for the DINO Materials. Any support provided is “as is”, “with all faults”, and without warranty of any kind.

## 3. Disclaimer of Warranty.

UNLESS REQUIRED BY APPLICABLE LAW, THE DINO MATERIALS AND ANY OUTPUT AND RESULTS THEREFROM ARE PROVIDED ON AN “AS IS” BASIS, WITHOUT WARRANTIES OF ANY KIND, AND META DISCLAIMS ALL WARRANTIES OF ANY KIND, BOTH EXPRESS AND IMPLIED, INCLUDING, WITHOUT LIMITATION, ANY WARRANTIES OF TITLE, NON-INFRINGEMENT, MERCHANTABILITY, OR FITNESS FOR A PARTICULAR PURPOSE. YOU ARE SOLELY RESPONSIBLE FOR DETERMINING THE APPROPRIATENESS OF USING OR REDISTRIBUTING THE DINO MATERIALS AND ASSUME ANY RISKS ASSOCIATED WITH YOUR USE OF THE DINO MATERIALS AND ANY OUTPUT AND RESULTS.

## 4. Limitation of Liability.

IN NO EVENT WILL META OR ITS AFFILIATES BE LIABLE UNDER ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, TORT, NEGLIGENCE, PRODUCTS LIABILITY, OR OTHERWISE, ARISING OUT OF THIS AGREEMENT, FOR ANY LOST PROFITS OR ANY DIRECT OR INDIRECT, SPECIAL, CONSEQUENTIAL, INCIDENTAL, EXEMPLARY OR PUNITIVE DAMAGES, EVEN IF META OR ITS AFFILIATES HAVE BEEN ADVISED OF THE POSSIBILITY OF ANY OF THE FOREGOING.

## 5. Intellectual Property.

a. Subject to Meta’s ownership of DINO Materials and derivatives made by or for Meta, with respect to any derivative works and modifications of the DINO Materials that are made by you, as between you and Meta, you are and will be the owner of such derivative works and modifications.

b. If you institute litigation or other proceedings against Meta or any entity (including a cross-claim or counterclaim in a lawsuit) alleging that the DINO Materials, outputs or results, or any portion of any of the foregoing, constitutes infringement of intellectual property or other rights owned or licensable by you, then any licenses granted to you under this Agreement shall terminate as of the date such litigation or claim is filed or instituted. You will indemnify and hold harmless Meta from and against any claim by any third party arising out of or related to your use or distribution of the DINO Materials.

## 6. Term and Termination.

The term of this Agreement will commence upon your acceptance of this Agreement or access to the DINO Materials and will continue in full force and effect until terminated in accordance with the terms and conditions herein. Meta may terminate this Agreement if you are in breach of any term or condition of this Agreement. Upon termination of this Agreement, you shall delete and cease use of the DINO Materials. Sections 3, 4 and 7 shall survive the termination of this Agreement.

## 7. Governing Law and Jurisdiction.

This Agreement will be governed and construed under the laws of the State of California without regard to choice of law principles, and the UN Convention on Contracts for the International Sale of Goods does not apply to this Agreement. The courts of California shall have exclusive jurisdiction of any dispute arising out of this Agreement.

## 8. Modifications and Amendments.

Meta may modify this Agreement from time to time; provided that they are similar in spirit to the current version of the Agreement, but may differ in detail to address new problems or concerns. All such changes will be effective immediately. Your continued use of the DINO Materials after any modification to this Agreement constitutes your agreement to such modification. Except as provided in this Agreement, no modification or addition to any provision of this Agreement will be binding unless it is in writing and signed by an authorized representative of both you and Meta.

```

### `NOTICE` (verbatim)
Source: https://huggingface.co/allenai/RobotDLSS/blob/main/NOTICE

```text
RobotDLSS
Copyright (c) the RobotDLSS authors.

Third-party components

* FLUX.2 [klein] 4B (Black Forest Labs), Apache License 2.0.  The rendering head is a LoRA fine-tune of its transformer;
  the frozen transformer and VAE weights are downloaded from the model's own repository
  (https://huggingface.co/black-forest-labs/FLUX.2-klein-4B) and are not redistributed here.
* DINOv3 ViT-L/16 (Meta Platforms, Inc.), DINOv3 License.  The released RobotDLSS weights contain a fine-tuned copy of
  this backbone; that part of the weights is a derivative work and is subject to the DINOv3 License
  (https://github.com/facebookresearch/dinov3/blob/main/LICENSE.md).
* PyTorch, diffusers, transformers, peft, safetensors, huggingface_hub, NumPy, OpenCV: see their own licenses.

Example data (examples/*.tar)

The example clips keep the licences of their sources; each example's README.md and the `licence` / `source` fields of
its refs/refs.json give the details.
* examples/duobench.tar: DuoBench (Juelg et al. 2026), dataset RobotControlStack/duobench_raw and
  github.com/RobotControlStack/duobench, Apache License 2.0; Franka FR3 and Robotiq 2F-85 models from MuJoCo
  Menagerie, Apache License 2.0.
* examples/g1.tar: unitreerobotics/G1_Dex3_ToastedBread_Dataset (Unitree Robotics), Apache License 2.0; Unitree G1
  model from MuJoCo Menagerie, BSD 3-Clause License; "Unitree G1.jpg" by Sayanesy, CC0 1.0, via Wikimedia Commons.
* examples/aloha_rope.tar: lerobot/aloha_static_thread_velcro, Apache License 2.0; ALOHA model from MuJoCo
  Menagerie, Apache License 2.0; "Rope 20221203 102029.jpg" by Ka23 13, CC BY 4.0
  (https://creativecommons.org/licenses/by/4.0), via Wikimedia Commons, cropped, resized and masked.

Trademark

DLSS is a trademark of NVIDIA Corporation.  This project is not affiliated with or endorsed by NVIDIA.

```

## Family `webbrain-one/webbrain-lingloop-2`

- Representative repo: https://huggingface.co/webbrain-one/WebBrain-LingLoop-2-8B-A1.3B (555 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

### Model card: License section (verbatim)

```text
`inclusionAI/Ling-3.0-tiny` and `inclusionAI/Ling-3.0-flash-VL` are MIT. `antdigital-ai/LingDT-Decision-Fast-1.0` publishes no license file, so this merged release is marked `license: other`. Questions and benchmark requests: [github.com/webbrain-one](https://github.com/webbrain-one) and [webbrain.one](https://webbrain.one/).

ʼʼʼbibtex
@misc{lingloop2_2026,
      title        = {WebBrain-LingLoop-2-8B-A1.3B},
      author       = {WebBrain Team},
      year         = {2026},
      publisher    = {Hugging Face},
      howpublished = {\url{https://huggingface.co/webbrain-one/WebBrain-LingLoop-2-8B-A1.3B}}
}
ʼʼʼ
```

## Family `oyildirim/cyberstrike-offsec`

- Representative repo: https://huggingface.co/oyildirim/CyberStrike-OffSec-35B (551 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `spotlab/yolov8detection`

- Representative repo: https://huggingface.co/SpotLab/YOLOv8Detection (548 downloads)
- Other repos: none
- HF license tags in family: openrail
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `jslin09/bloom`

- Representative repo: https://huggingface.co/jslin09/bloom-560m-finetuned-fraud (546 downloads)
- Other repos: none
- HF license tags in family: bigscience-bloom-rail-1.0
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `erayyapagci/balbal-v2-manas`

- Representative repo: https://huggingface.co/erayyapagci/balbal-v2-manas (540 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: LICENSE
- Gated: no

### `LICENSE` (verbatim)
Source: https://huggingface.co/erayyapagci/balbal-v2-manas/blob/main/LICENSE

```text
balbal Community License 1.1

Copyright (c) 2026 Eray Yapağcı

This license covers the balbal-v2-manas model: its weights, tokenizer, language
model and configuration files (together, the "Model"). The inference and
training code at https://github.com/erayyap/balbal is licensed separately
under the Apache License 2.0 and is not covered by this license.

In short: anyone may use the Model for research and other non-commercial
purposes. Small businesses may also use it commercially, including to build
and sell speech products, as long as those products show "Powered by
balbal". Commercial use by larger or investor-funded companies needs a
separate license. This summary is for convenience; the terms below govern.


1. Definitions

"You" means the individual or organization using the Model, together with
its Affiliates.

"Affiliate" means any entity that controls, is controlled by, or is under
common control with You.

"Derivative" means any modified version of the Model, including fine-tuned,
quantized, pruned, merged or converted versions, and any model trained or
distilled from the Model's weights.

"Commercial Use" means any use intended for, or directed toward, commercial
advantage or monetary compensation.

"Speech Product" means any product, service, API, platform, software or
device, offered or provided to others, of which speech recognition,
transcription, captioning, voice agents or other voice AI is a substantial
part.


2. Non-commercial use

You may use, copy, modify and run the Model and Derivatives for any
non-commercial purpose, including research, evaluation, education and
personal projects, and you may share the Model and Derivatives under
Section 5.


3. Small business commercial use

You may also make Commercial Use of the Model and Derivatives, free of
charge, if all of the following are true:

  (a) Revenue: Your total gross revenue in the previous 12 months was less
      than US$1,000,000 (or the equivalent in other currencies);

  (b) Size: fewer than 25 people work for You, counting employees and
      contractors; and

  (c) Funding: You have raised less than US$250,000 in total from outside
      investors, including equity, SAFEs, convertible notes and similar
      instruments. Government grants and ordinary bank loans do not count.

This includes using the Model to run Your own business, for example to
transcribe, answer or talk with Your own customers, and building, offering
and selling a Speech Product to others, such as a transcription app, a
speech recognition API or a voice assistant, subject to Section 6.


4. Uses outside this license

This license grants rights only for the uses in Sections 2 and 3; any other
use of the Model or a Derivative is outside its scope. In particular,
Commercial Use by anyone who does not meet all the conditions in Section 3,
including offering a Speech Product, requires a separate license from the
copyright holder.

If You stop meeting the conditions in Section 3, You have 60 days to end
the Commercial Use or obtain a separate license.


5. Sharing

You may redistribute the Model and Derivatives only under this license. You
must:

  (a) include a copy of this license;

  (b) keep this notice: "balbal-v2-manas by Eray Yapağcı, licensed under the
      balbal Community License 1.1"; and

  (c) state that You modified the Model, if You did.

The encoder was initialized from NVIDIA's stt_en_fastconformer_ctc_large
(CC BY 4.0, https://huggingface.co/nvidia/stt_en_fastconformer_ctc_large).
Keep this notice as well.


6. Attribution

If You use the Model or a Derivative in a product, service or publication,
give reasonable credit, for example "Speech recognition by balbal-v2-manas
(Eray Yapağcı)", in Your documentation, about page or credits.

If You offer a Speech Product that uses the Model or a Derivative, You must
also show the notice "Powered by balbal", linked to
https://github.com/erayyap/balbal where links are possible:

  (a) in a visible place on the product's website or app, such as its main
      page, footer, pricing page or about page; and

  (b) in its API or developer documentation, if it has any.


7. Termination

Your rights under this license end automatically if You break it. They are
reinstated if You fix the breach within 30 days after You become aware of
it, unless the copyright holder has notified You in writing that this is
not the first time.


8. No warranty and limitation of liability

THE MODEL IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR
PURPOSE AND NON-INFRINGEMENT. IN NO EVENT SHALL THE COPYRIGHT HOLDER BE
LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY ARISING FROM, OUT OF OR IN
CONNECTION WITH THE MODEL OR ITS USE.


9. Earlier versions

Copies of the Model obtained under the Creative Commons
Attribution-NonCommercial 4.0 International license before the balbal
Community License was published may continue to be used under those terms.
Copies obtained under the balbal Community License 1.0 may be used under
that version or, at Your option, under this one.

```

### Model card: License section (verbatim)

```text
The weights, tokenizer and language model in this repository are released under the **balbal Community License 1.1** (see `LICENSE`):

- **Free for research and any non-commercial use**, including fine-tuning and sharing adapted versions.
- **Free for small businesses' commercial use**: under US$1M revenue in the last 12 months, fewer than 25 people and under US$250k
  raised from outside investors. This includes running your own business (for example on your own customer calls) and building and
  selling speech products on balbal-v2-manas, such as a transcription app, a speech recognition API or a voice assistant, as long
  as the product shows **"Powered by balbal"** (linked to [github.com/erayyap/balbal](https://github.com/erayyap/balbal)) on its
  website or app and in its API docs.
- **Larger companies:** commercial use above these limits needs a separate license.

The code in [github.com/erayyap/balbal](https://github.com/erayyap/balbal) is licensed separately under Apache 2.0.

The encoder was initialized from NVIDIA's [stt_en_fastconformer_ctc_large](https://huggingface.co/nvidia/stt_en_fastconformer_ctc_large)
(CC BY 4.0).
```

