# License batch 128 (2026-12-16)

> For each model family below, classify into tiers A-E per 03_license_tiers.md (strict policy: debatable cases take the more conservative tier with a treatment_note). For each, output YAML: family, license_name, tier, conditions (list: mau_cap, attribution, naming_restriction, aup, maas_restriction, region_exclusion, output_use_restriction, copyleft_scope, non_commercial), the verbatim clause (<= 2 sentences) driving each condition, effective use-case verdicts (internal_tool, saas, on_device, finetune_redistribute, api_resale: allowed / conditional / prohibited / unclear), treatment_note, and confidence. Mark anything ambiguous E.

## Family `ace-music/ace-music-v1-flash`

- Representative repo: https://huggingface.co/ACE-Music/ACE-Music-V1-Flash (35 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: LICENSE
- Gated: no

### `LICENSE` (verbatim)
Source: https://huggingface.co/ACE-Music/ACE-Music-V1-Flash/blob/main/LICENSE

```text
ACE Music v1 Flash Community License Agreement
==============================================

This ACE Music v1 Flash Community License Agreement (the "Agreement") is between
TimeDomain, Inc. ("we", "us", "Licensor") and you. By clicking to accept this
Agreement, or by using, reproducing, modifying, distributing, running or
displaying any part of the Licensed Works, including through a Hosted Service
operated by anyone other than us, you agree to this Agreement, effective from
that moment. If you do not agree, do not use the Licensed Works. If you accept
on behalf of an organization, you confirm that you may bind it, and "you" means
that organization.

1. Definitions
--------------

1. "Acceptable Use Policy" means the policy in Exhibit A.
2. "ACE Music v1 Flash" or the "Model" means the ACE Music v1 Flash music
   generation model that we release with this Agreement: the language model, the
   loop weights, the diffusion transformer (DiT), the audio decoder, the drafter
   and any quantized or converted versions of them that we publish, together
   with their parameters and configuration files.
3. "Documentation" means the specifications, model cards, guides and other
   material we publish for the Model.
4. "Materials" means the Model and the Documentation.
5. "Model Derivative" means (a) any modification of the Materials, including
   fine-tuned, merged, pruned, quantized or converted weights; (b) any work
   based on the Materials; and (c) any other machine learning model created by
   transferring patterns, weights, parameters, intermediate representations or
   Outputs of the Materials to that model, including by distillation or by
   training on Outputs, so that it performs like the Materials. Outputs are not
   Model Derivatives.
6. "Licensed Works" means the Materials and Model Derivatives.
7. "Output" means any audio, music tokens, scores, lyrics, text, images or other
   content produced by running the Licensed Works.
8. "Hosted Service" means making the Licensed Works available to others through
   an API, a website, an application or any other remote means.
9. "Third Party" means any person or entity other than you, us, and entities
   under common control with you or us.
10. "Including" means "including but not limited to".

The source code in the ACE Music v1 Flash repository is licensed separately
under the Apache License 2.0, as stated in that repository. This Agreement
covers the Materials and Model Derivatives only.

Scope. This Agreement applies only to the Materials we release with it and to
Model Derivatives of them. It does not apply to services we operate ourselves,
such as acemusic.ai, or to their Outputs, or to any model we have not released
under this Agreement; those are governed by their own terms.

2. Grant of Rights
------------------

Subject to this Agreement and the Acceptable Use Policy, we grant you a
worldwide, non-exclusive, non-transferable, non-sublicensable, royalty-free,
limited license under our intellectual property rights in the Materials to use,
reproduce, modify, create Model Derivatives of, distribute, publicly perform and
display the Materials.

3. Distribution and Attribution
-------------------------------

If you distribute the Licensed Works or a product that contains them to a Third
Party, other than solely through a Hosted Service, you must:

1. give each recipient a copy of this Agreement;
2. mark any file you modified with a prominent notice that you changed it;
3. include a NOTICE file with the following text: "ACE Music v1 Flash is
   licensed under the ACE Music v1 Flash Community License Agreement, Copyright
   © 2026 TimeDomain, Inc. All Rights Reserved."; and
4. not impose terms on the Licensed Works that add to or conflict with Sections
   3, 5 and 6 or the Acceptable Use Policy. You may add your own copyright
   notice to your modifications.

A person who receives the Licensed Works only as part of an integrated end-user
product from a licensee does not have to meet this Section 3, but must still
follow Section 5 and the Acceptable Use Policy.

Attribution link. Any product or service that uses the Licensed Works and that
you make available to anyone other than you and your employees, whether
commercial or not, and whether you distribute it or offer it as a Hosted Service
(for example a client application, website, plugin or integration), must show
the text "ACE Music" linked to https://acemusic.ai, as follows:

1. In a graphical user interface, show it on the screen where users create or
   play music, or in a header, footer or sidebar that stays visible on that
   screen, and also on the product's about or credits page if it has one.
2. Make it legible: no smaller than the product's ordinary secondary text, in a
   color that contrasts with its background, not covered by other elements, and
   not shown only on hover, at the end of a long page or for a limited time.
3. Make the link clickable wherever the medium supports links. Where it does
   not, show the address "acemusic.ai" in full.
4. A product without a graphical user interface, such as a command-line tool,
   API, SDK, library or plugin without its own interface, must show the text and
   the address in its help or version output and in its documentation.
5. In every case, also show them on the product's main download, listing or
   project page, such as its app store listing, plugin marketplace entry or
   repository README.
6. If you distribute a Model Derivative, its model card or README must state
   that it is based on ACE Music v1 Flash and link to https://acemusic.ai.

You do not have to add the link to individual Outputs such as audio files.

4. Commercial Use
-----------------

1. Commercial use is permitted under this Agreement, subject to this Section 4.
2. Revenue threshold. "Annual Revenue" means the total gross revenue of you and
   your affiliates (entities that control, are controlled by or are under common
   control with you, control meaning more than 50% of the voting interests) from
   all sources over the preceding twelve months. If you deploy or host the
   Licensed Works for another business, or give it a copy, that business's
   revenue counts as yours; delivering only Outputs to a client, or letting end
   users use your own product without receiving a copy, does not. When Annual
   Revenue first exceeds USD 500,000 (or the equivalent in other currencies),
   you must tell us in writing at support@acemusic.ai within 30 days. Uses
   already running may continue for 90 days from that date; after that you need
   a separate written license from us. Crossing the threshold is not a breach of
   this Agreement, and if Annual Revenue falls below the threshold again, this
   Section 4 applies to you again.
3. Music generation services. Offering the Licensed Works to others as a service
   whose main purpose is generating music or audio from prompts, lyrics or audio
   they supply (an API, SDK, inference or hosting service, or a website or
   application built mainly for music generation) needs a separate written
   license from us, whatever your revenue. No license is needed for: (a) music
   your own product generates as part of a product whose main purpose is
   something else, such as a game, a video editor or an assistant; (b) a
   production service in which you run the Licensed Works, direct each
   generation and deliver only finished Outputs to a client, without self-serve
   or automated access; and (c) a free, non-monetized research or demonstration
   service that is not presented as a production service or API.

We encourage, but do not require, you to (a) label generated audio files as
AI-generated, for example in their metadata, and (b) share what you build with
the community.

5. Restrictions
---------------

1. You must comply with applicable laws, including export control and sanctions
   laws, and with the Acceptable Use Policy, which is part of this Agreement. We
   may update the Acceptable Use Policy and will publish each update with a
   revision date.
2. Before you let anyone use the Licensed Works, including through a Hosted
   Service, you must bind them to terms at least as protective of us as this
   Section 5 and the Acceptable Use Policy.
3. You must not use the Licensed Works or their Outputs to train, distill or
   otherwise improve any other artificial intelligence model, other than the
   Model and its Model Derivatives. Training a model solely to detect
   AI-generated audio, verify watermarks or provenance signals, or prevent
   spoofing is allowed.
4. If you offer a Hosted Service that produces Outputs for others, you must keep
   reasonable safeguards in place, including a way for people to report
   infringing or abusive Outputs and a prompt response to such reports, and you
   must not knowingly disable them.

6. Intellectual Property and Outputs
------------------------------------

1. We and our licensors own the Materials. Subject to our rights and your
   compliance with this Agreement, you own the modifications and Model
   Derivatives you create.
2. We claim no rights in Outputs. You are responsible for your Outputs and how
   you and your users use them, including making sure that they and their use do
   not infringe the rights of others, such as copyright in compositions, lyrics
   and recordings and the rights of performers in their voice and likeness.
   Whether an Output can be protected by copyright depends on the law where you
   use it; we make no statement about it.
3. This Agreement grants no trademark license, except a limited license to use
   the names "ACE Music" and "ACE Music v1 Flash" as required by Section 3. You
   must not use our names, logos or trademarks except as reasonably and
   customarily necessary to describe and distribute the Licensed Works. Any
   goodwill from your use of our trademarks belongs to us.
4. If you or your affiliates start litigation, including a counterclaim,
   alleging that the Materials or Outputs infringe your intellectual property,
   all licenses granted to you under this Agreement end on the date the
   litigation is filed.
5. You will defend, indemnify and hold us and our affiliates harmless from
   third-party claims arising from your use or distribution of the Licensed
   Works or their Outputs, or from your breach of this Agreement.

7. Disclaimer and Limitation of Liability
-----------------------------------------

1. We have no obligation to support, update or further develop the Model, or to
   grant any other license.
2. THE LICENSED WORKS AND OUTPUTS ARE PROVIDED "AS IS", WITHOUT WARRANTIES OF
   ANY KIND, EXPRESS OR IMPLIED, INCLUDING WARRANTIES OF TITLE,
   NON-INFRINGEMENT, MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE,
   EXCEPT AS REQUIRED BY LAW. YOU BEAR ALL RISK OF USING THEM.
3. TO THE FULLEST EXTENT PERMITTED BY LAW, WE AND OUR AFFILIATES WILL NOT BE
   LIABLE UNDER ANY THEORY OF LIABILITY FOR ANY DIRECT, INDIRECT, SPECIAL,
   INCIDENTAL, CONSEQUENTIAL, EXEMPLARY OR PUNITIVE DAMAGES, OR LOST PROFITS,
   ARISING FROM THIS AGREEMENT OR THE LICENSED WORKS OR OUTPUTS, EVEN IF ADVISED
   OF THEIR POSSIBILITY.

8. Term and Termination
-----------------------

This Agreement applies from your acceptance or first use until it ends. If you
breach any of its terms, we may end it. When it ends, you must stop using and
distributing the Licensed Works, delete your copies, and tell those to whom you
distributed them. Sections 6.1, 6.4, 6.5, 7, 8 and 9 survive.

9. Governing Law
----------------

This Agreement is governed by the laws of the United States and the State of
California, without regard to conflict-of-laws rules. The United Nations
Convention on Contracts for the International Sale of Goods does not apply.

10. Third-Party Components
--------------------------

The Model's language model is derived from Qwen3.5-2B-Base, licensed under the
Apache License 2.0, as described in Exhibit B. That license applies to that part
to the extent it requires, and this Agreement does not limit any right you have
under it in the original Qwen3.5-2B-Base.

11. Versions
------------

We may publish revised versions of this Agreement. Each release of the Materials
stays under the version it was released with, but you may choose to use it under
a later version that we designate for it.

Exhibit A: Acceptable Use Policy
--------------------------------

Last revised: 2026-12-08

You must not use the Licensed Works or their Outputs, and must not let others
use them, to:

1. break any applicable law or regulation, or infringe the intellectual property
   or other rights of others;
2. imitate the voice, name or likeness of a real, identifiable singer or artist
   without their prior consent (for a minor, a parent's or guardian's; for a
   deceased person, the consent of whoever holds the rights), or present an
   Output as the work or performance of a real person who did not make it;
3. create content that sexually exploits or harms minors;
4. create content that promotes terrorism or violent extremism, incites violence
   or hatred, or harasses, threatens or defames others;
5. create content intended to deceive in elections or public health matters;
6. collect or process personal data unlawfully;
7. develop weapons or for military purposes; or
8. help anyone else do any of the above.

Exhibit B: Third-Party Notices
------------------------------

This exhibit is for information. The work below is licensed under its own terms,
not under this Agreement.

The language model of ACE Music v1 Flash is derived from Qwen3.5-2B-Base
(https://huggingface.co/Qwen/Qwen3.5-2B-Base) by the Qwen team, licensed under
the Apache License 2.0. We turned it into a looped transformer (the middle 8 of
its 24 layers run twice for every token, with added loop weights), trained it
further to write plans, scores and music tokens, and extended its vocabulary
with music tokens. Its copyright notices are those stated in its upstream
repository and are retained in the files we distribute. A copy of the Apache
License 2.0 is provided in LICENSE-APACHE-2.0.txt.

```

### `LICENSE-APACHE-2.0.txt` (verbatim)
Source: https://huggingface.co/ACE-Music/ACE-Music-V1-Flash/blob/main/LICENSE-APACHE-2.0.txt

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

### Model card: License section (verbatim)

```text
The weights are released under the [ACE Music v1 Flash Community License Agreement](https://huggingface.co/ACE-Music/ACE-Music-V1-Flash/blob/main/LICENSE). The language model is derived from Qwen3.5-2B-Base, licensed under the [Apache License 2.0](LICENSE-APACHE-2.0.txt); see Exhibit B of the license. The code in the [code repository](https://github.com/ACE-Music/ACE-Music-V1-Flash) is licensed under the Apache License 2.0.
```

## Family `realrebelai/rebels-w6a8s`

- Representative repo: https://huggingface.co/realrebelai/Rebels_w6a8s (32 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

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

## Family `facebook/surround`

- Representative repo: https://huggingface.co/facebook/surround (4 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: https://huggingface.co/facebook/surround/blob/main/LICENSE
- Gated: yes

### `LICENSE` (verbatim)
Source: https://huggingface.co/facebook/surround/blob/main/LICENSE

```text
FAIR Noncommercial Research License
v1 Last Updated: October 16, 2024

“Acceptable Use Policy” means the FAIR Acceptable Use Policy, applicable to Research Materials, that is incorporated into this Agreement.

“Agreement” means the terms and conditions for use, reproduction, distribution and modification of the Research Materials set forth herein.


“Documentation” means the specifications, manuals and documentation accompanying
Research Materials distributed by Meta.


“Licensee” or “you” means you, or your employer or any other person or entity (if you are entering into this Agreement on such person or entity’s behalf), of the age required under applicable laws, rules or regulations to provide legal consent and that has legal authority to bind your employer or such other person or entity if you are entering in this Agreement on their behalf.


“Meta” or “we” means Meta Platforms Ireland Limited (if you are located in or, if you are an entity, your principal place of business is in the EEA or Switzerland) and Meta Platforms, Inc. (if you are located outside of the EEA or Switzerland).

“Noncommercial Research Uses” means noncommercial research use cases related to research, development, education, processing, or analysis and in each case, is not primarily intended for commercial advantage or monetary compensation to you or others.

“Research Materials” means, collectively, Documentation and the models, software and algorithms, including machine-learning model code, trained model weights, inference-enabling code, training-enabling code, fine-tuning enabling code, demonstration materials and other elements of the foregoing distributed by Meta and made available under this Agreement.

By clicking “I Accept” below or by using or distributing any portion or element of the Research Materials, you agree to be bound by this Agreement.


1. License Rights and Redistribution.

    a. Grant of Rights. You are granted a non-exclusive, worldwide, non-transferable and royalty-free limited license under Meta’s intellectual property or other rights owned by Meta embodied in the Research Materials to use, reproduce, distribute, copy, create derivative works of, and make modifications to the Research Materials.

    b. Redistribution and Use.
        i. You will not use the Research Materials or any outputs or results of the Research Materials in connection with any commercial uses or for any uses other than Noncommercial Research Uses;

        ii. Distribution of Research Materials, and any derivative works thereof, are subject to the terms of this Agreement. If you distribute or make the Research Materials, or any derivative works thereof, available to a third party, you may only do so under the terms of this Agreement. You shall also provide a copy of this Agreement to such third party.

        iii.  If you submit for publication the results of research you perform on, using, or otherwise in connection with Research Materials, you must acknowledge the use of Research Materials in your publication.

        iv. Your use of the Research Materials must comply with applicable laws and regulations (including Trade Control Laws) and adhere to the FAIR Acceptable Use Policy, which is hereby incorporated by reference into this Agreement.

2. User Support. Your Noncommercial Research Use of the Research Materials is done at your own discretion; Meta does not process any information nor provide any service in relation to such use.  Meta is under no obligation to provide any support services for the Research Materials. Any support provided is “as is”, “with all faults”, and without warranty of any kind.

3. Disclaimer of Warranty. UNLESS REQUIRED BY APPLICABLE LAW, THE RESEARCH MATERIALS AND ANY OUTPUT AND RESULTS THEREFROM ARE PROVIDED ON AN “AS IS” BASIS, WITHOUT WARRANTIES OF ANY KIND, AND META DISCLAIMS ALL WARRANTIES OF ANY KIND, BOTH EXPRESS AND IMPLIED, INCLUDING, WITHOUT LIMITATION, ANY WARRANTIES OF TITLE, NON-INFRINGEMENT, MERCHANTABILITY, OR FITNESS FOR A PARTICULAR PURPOSE. YOU ARE SOLELY RESPONSIBLE FOR DETERMINING THE APPROPRIATENESS OF USING OR REDISTRIBUTING THE RESEARCH MATERIALS AND ASSUME ANY RISKS ASSOCIATED WITH YOUR USE OF THE RESEARCH MATERIALS AND ANY OUTPUT AND RESULTS.

4. Limitation of Liability. IN NO EVENT WILL META OR ITS AFFILIATES BE LIABLE UNDER ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, TORT, NEGLIGENCE, PRODUCTS LIABILITY, OR OTHERWISE, ARISING OUT OF THIS AGREEMENT, FOR ANY LOST PROFITS OR ANY DIRECT OR INDIRECT, SPECIAL, CONSEQUENTIAL, INCIDENTAL, EXEMPLARY OR PUNITIVE DAMAGES, EVEN IF META OR ITS AFFILIATES HAVE BEEN ADVISED OF THE POSSIBILITY OF ANY OF THE FOREGOING.

5. Intellectual Property.

    a. Subject to Meta’s ownership of Research Materials and derivatives made by or for Meta, with respect to any derivative works and modifications of the Research Materials that are made by you, as between you and Meta, you are and will be the owner of such derivative works and modifications.

    b. If you institute litigation or other proceedings against Meta or any entity (including a cross-claim or counterclaim in a lawsuit) alleging that the Research Materials, outputs or results, or any portion of any of the foregoing, constitutes infringement of intellectual property or other rights owned or licensable by you, then any licenses granted to you under this Agreement shall terminate as of the date such litigation or claim is filed or instituted. You will indemnify and hold harmless Meta from and against any claim by any third party arising out of or related to your use or distribution of the Research Materials.

6. Term and Termination. The term of this Agreement will commence upon your acceptance of this Agreement or access to the Research Materials and will continue in full force and effect until terminated in accordance with the terms and conditions herein. Meta may terminate this Agreement if you are in breach of any term or condition of this Agreement. Upon termination of this Agreement, you shall delete and cease use of the Research Materials. Sections 5, 6 and 9 shall survive the termination of this Agreement.

7. Governing Law and Jurisdiction. This Agreement will be governed and construed under the laws of the State of California without regard to choice of law principles, and the UN Convention on Contracts for the International Sale of Goods does not apply to this Agreement. The courts of California shall have exclusive jurisdiction of any dispute arising out of this Agreement.

8. Modifications and Amendments. Meta may modify this Agreement from time to time; provided that they are similar in spirit to the current version of the Agreement, but may differ in detail to address new problems or concerns. All such changes will be effective immediately. Your continued use of the Research Materials after any modification to this Agreement constitutes your agreement to such modification. Except as provided in this Agreement, no modification or addition to any provision of this Agreement will be binding unless it is in writing and signed by an authorized representative of both you and Meta.


FAIR Acceptable Use Policy

The Fundamental AI Research (FAIR) team at Meta seeks to further understanding of new and existing research domains with the mission of advancing the state-of-the-art in artificial intelligence through open research for the benefit of all.

As part of this mission, Meta makes certain research materials available for noncommercial research use. Meta is committed to promoting the safe and responsible use of such research materials.

Prohibited Uses

You agree you will not use, or allow others to use, Research Materials to:

1. Violate the law or others’ rights, including to:
    a. Engage in, promote, generate, contribute to, encourage, plan, incite, or further illegal or unlawful activity or content, such as:
        i. Violence or terrorism

        ii. Exploitation or harm to children, including the solicitation, creation, acquisition, or dissemination of child exploitative content or failure to report Child Sexual Abuse Material

        iii. Human trafficking, exploitation, and sexual violence

        iv. The illegal distribution of information or materials to minors, including obscene materials, or failure to employ legally required age-gating in connection with such information or materials.

        v. Sexual solicitation

        vi.Any other criminal activity

    b. Engage in, promote, incite, or facilitate the harassment, abuse, threatening, or bullying of individuals or groups of individuals

    c. Engage in, promote, incite, or facilitate discrimination or other unlawful or harmful conduct in the provision of employment, employment benefits, credit, housing, other economic benefits, or other essential goods and services

    d. Engage in the unauthorized or unlicensed practice of any profession including, but not limited to, financial, legal, medical/health, or related professional practices

    e. Collect, process, disclose, generate, or infer health, demographic, or other sensitive personal or private information about individuals without rights and consents required by applicable laws

    f. Engage in or facilitate any action or generate any content that infringes, misappropriates, or otherwise violates any third-party rights, including the outputs or results of any technology using FAIR research materials

    g. Create, generate, or facilitate the creation of malicious code, malware, computer viruses or do anything else that could disable, overburden, interfere with or impair the proper working, integrity, operation or appearance of a website or computer system

2. Engage in, promote, incite, facilitate, or assist in the planning or development of activities that present a risk of death or bodily harm to individuals, including use of research artifacts related to the following:

    a. Military, warfare, nuclear industries or applications, espionage, use for materials or activities that are subject to the International Traffic Arms Regulations (ITAR) maintained by the United States Department of State

    b. Guns and illegal weapons (including weapon development)

    c. Illegal drugs and regulated/controlled substances

    d. Operation of critical infrastructure, transportation technologies, or heavy machinery

    e. Self-harm or harm to others, including suicide, cutting, and eating disorders

    f. Any content intended to incite or promote violence, abuse, or any infliction of bodily harm to an individual

3. Intentionally deceive or mislead others, including use of FAIR Research Materials related to the following:

    a. Generating, promoting, or furthering fraud or the creation or promotion of disinformation

    b. Generating, promoting, or furthering defamatory content, including the creation of defamatory statements, images, or other content

    c. Generating, promoting, or further distributing spam

    d. Impersonating another individual without consent, authorization, or legal right

    e. Representing that outputs of FAIR research materials or outputs from technology using FAIR research materials are human-generated

    f. Generating or facilitating false online engagement, including fake reviews and other means of fake online engagement

4. Fail to appropriately disclose to end users any known dangers of your Research Materials.

Please report any violation of this Policy or other problems that could lead to a violation of this Policy by submitting a report here [https://docs.google.com/forms/d/e/1FAIpQLSeb11cryAopJ7LNrC4nxEUXrHY26hfkXQMf_uH-oFgA3WlYZQ/viewform].

```

## Family `jcorners/ingot`

- Representative repo: https://huggingface.co/JCorners/Ingot-8B-R3 (0 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: https://voxell.ai/forge
- Gated: yes

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `apple/fastframes-l`

- Representative repo: https://huggingface.co/apple/FastFrames-L (0 downloads)
- Other repos: none
- HF license tags in family: apple-amlr
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

### `LICENSE` (verbatim)
Source: https://huggingface.co/apple/FastFrames-L/blob/main/LICENSE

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

Copyright (C) 2026 Apple Inc. All Rights Reserved.

```

### Model card: License section (verbatim)

```text
LingBot-World v2 code and weights follow their upstream [CC BY-NC-SA 4.0 license](https://github.com/apple-aiml-research/ml-fastframes/blob/main/LICENSE_LINGBOT).
All other FastFrames code is licensed under the [Apple Sample Code License](https://github.com/apple-aiml-research/ml-fastframes/blob/main/LICENSE).
Also see [ACKNOWLEDGEMENTS](https://github.com/apple-aiml-research/ml-fastframes/blob/main/ACKNOWLEDGEMENTS) for third-party code.

We thank the authors of [Wan2.1](https://github.com/Wan-Video/Wan2.1),
[Self-Forcing](https://github.com/guandeh17/Self-Forcing), and
[Causal Forcing++](https://github.com/thu-ml/Causal-Forcing) for releasing their code, on which the
FastFrames code and models build.
```

## Family `apple/fastframes-s`

- Representative repo: https://huggingface.co/apple/FastFrames-S (0 downloads)
- Other repos: none
- HF license tags in family: apple-amlr
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

### `LICENSE` (verbatim)
Source: https://huggingface.co/apple/FastFrames-S/blob/main/LICENSE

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

Copyright (C) 2026 Apple Inc. All Rights Reserved.

```

### Model card: License section (verbatim)

```text
LingBot-World v2 code and weights follow their upstream [CC BY-NC-SA 4.0 license](https://github.com/apple-aiml-research/ml-fastframes/blob/main/LICENSE_LINGBOT).
All other FastFrames code is licensed under the [Apple Sample Code License](https://github.com/apple-aiml-research/ml-fastframes/blob/main/LICENSE).
Also see [ACKNOWLEDGEMENTS](https://github.com/apple-aiml-research/ml-fastframes/blob/main/ACKNOWLEDGEMENTS) for third-party code.

We thank the authors of [Wan2.1](https://github.com/Wan-Video/Wan2.1),
[Self-Forcing](https://github.com/guandeh17/Self-Forcing), and
[Causal Forcing++](https://github.com/thu-ml/Causal-Forcing) for releasing their code, on which the
FastFrames code and models build.
```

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

## Family `rain1011/pyramid-flow-sd3`

- Representative repo: https://huggingface.co/rain1011/pyramid-flow-sd3 (0 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: LICENSE.md
- Gated: no

### `LICENSE.md` (verbatim)
Source: https://huggingface.co/rain1011/pyramid-flow-sd3/blob/main/LICENSE.md

```text
STABILITY AI COMMUNITY LICENSE AGREEMENT

Copyright (c) 2024 Yang Jin

Last Updated: Oct 10, 2024

I. INTRODUCTION

This Agreement applies to any individual person or entity ("You", "Your" or "Licensee") that uses or distributes any portion or element of the Stability AI Materials  or Derivative Works thereof for any Research & Non-Commercial or Commercial purpose. Capitalized terms not otherwise defined herein are defined in Section V below.


This Agreement is intended to allow research, non-commercial, and limited commercial uses of the Models free of charge. In order to ensure that certain limited commercial uses of the Models continue to be allowed, this Agreement  preserves free access to the Models for people or organizations  generating annual revenue of less than US $1,000,000 (or local currency equivalent).  


By clicking "I Accept"  or by using or distributing or using any portion or element of the Stability Materials or Derivative Works, You agree that You have read, understood and are bound by the terms of this Agreement. If You are acting on behalf of a company, organization or other entity, then "You" includes you and that entity, and You agree that You: (i) are an authorized representative of such entity with the authority to bind such entity to this Agreement, and (ii) You agree to the terms of this Agreement on that entity's behalf. 

II. RESEARCH & NON-COMMERCIAL USE LICENSE

Subject to the terms of this Agreement, Stability AI grants You a non-exclusive, worldwide, non-transferable, non-sublicensable, revocable and royalty-free limited license under Stability AI's intellectual property or other rights owned by Stability AI embodied in the Stability AI Materials to use, reproduce, distribute, and create Derivative Works of, and make modifications to, the Stability AI Materials for any Research or Non-Commercial Purpose. "Research Purpose" means academic or scientific advancement, and in each case, is not primarily intended for commercial advantage or monetary compensation to You or others. "Non-Commercial Purpose" means any purpose other than a Research Purpose that is not primarily intended for commercial advantage or monetary compensation to You or others, such as personal use (i.e., hobbyist) or evaluation and testing.  

III. COMMERCIAL USE LICENSE

Subject to the terms of this Agreement (including the remainder of this Section III), Stability AI grants You a non-exclusive, worldwide, non-transferable, non-sublicensable, revocable and royalty-free limited license under Stability AI's intellectual property or other rights owned by Stability AI embodied in the Stability AI Materials to use, reproduce, distribute, and create Derivative Works of, and make modifications to, the Stability AI Materials for any Commercial Purpose. "Commercial Purpose" means any purpose other than a Research Purpose or Non-Commercial Purpose that is primarily intended for commercial advantage or monetary compensation to You or others, including but not limited to, (i) creating, modifying, or distributing Your product or service, including via a hosted service or application programming interface, and (ii) for Your business's or organization's internal operations. 
If You are using or distributing the Stability AI Materials for a Commercial Purpose, You must register with Stability AI at (https://stability.ai/community-license). If at any time You or Your Affiliate(s), either individually or in aggregate, generate more than USD $1,000,000 in annual revenue (or the equivalent thereof in Your local currency), regardless of whether that revenue is generated directly or indirectly from the Stability AI Materials or Derivative Works, any licenses granted to You under this Agreement shall terminate as of such date. You must request a license from Stability AI at (https://stability.ai/enterprise) , which Stability AI may grant to You in its sole discretion. If you receive Stability AI Materials, or any Derivative Works thereof, from a Licensee as part of an integrated end user product, then Section III of this Agreement will not apply to you.

IV. GENERAL TERMS

Your Research, Non-Commercial, and Commercial License(s) under this Agreement are subject to the following terms.
a.  Distribution & Attribution. If You distribute or make available the Stability AI Materials or a Derivative Work to a third party, or a product or service that uses any portion of them, You shall: (i) provide a copy of this Agreement to that third party, (ii) retain the following attribution notice within a "Notice" text file distributed as a part of such copies: "This Stability AI Model is licensed under the Stability AI Community License, Copyright ©  Stability AI Ltd. All Rights Reserved", and (iii) prominently display "Powered by Stability AI" on a related website, user interface, blogpost, about page, or product documentation.  If You create a Derivative Work, You may add your own attribution notice(s) to the "Notice" text file included with that Derivative Work, provided that You clearly indicate which attributions apply to the Stability AI Materials and state in the "Notice" text file that You changed the Stability AI Materials and how it was modified.
b.  Use Restrictions. Your use of the Stability AI Materials and Derivative Works, including any output or results of the Stability AI Materials or Derivative Works, must comply with applicable laws and regulations (including Trade Control Laws and equivalent regulations) and adhere to the Documentation and Stability AI's AUP, which is hereby incorporated by reference. Furthermore, You will not use the Stability AI Materials or Derivative Works, or any output or results of the Stability AI Materials or Derivative Works, to create or improve any foundational generative AI model (excluding the Models or Derivative Works). 
c.  Intellectual Property. 
(i) Trademark License.  No trademark licenses are granted under this Agreement, and in connection with the Stability AI Materials or Derivative Works, You may not use any name or mark owned by or associated with Stability AI or any of its Affiliates, except as required under Section IV(a) herein.
(ii)  Ownership of Derivative Works.  As between You and Stability AI, You are the owner of Derivative Works You create, subject to Stability AI's ownership of the Stability AI Materials and any Derivative Works made by or for Stability AI.
(iii)  Ownership of Outputs. As between You and Stability AI, You own any outputs generated from the Models or Derivative Works to the extent permitted by applicable law. 
(iv)  Disputes.  If You or Your Affiliate(s) institute litigation or other proceedings against Stability AI (including a cross-claim or counterclaim in a lawsuit) alleging that the Stability AI Materials, Derivative Works or associated outputs or results, or any portion of any of the foregoing, constitutes infringement of intellectual property or other rights owned or licensable by You, then any licenses granted to You under this Agreement shall terminate as of the date such litigation or claim is filed or instituted. You will indemnify and hold harmless Stability AI from and against any claim by any third party arising out of or related to Your use or distribution of the Stability AI Materials or Derivative Works in violation of this Agreement.
(v)  Feedback.  From time to time, You may provide Stability AI with verbal and/or written suggestions, comments or other feedback related to Stability AI's existing or prospective technology, products or services (collectively, "Feedback"). You are not obligated to provide Stability AI with Feedback, but to the extent that You do, You hereby grant Stability AI a perpetual, irrevocable, royalty-free, fully-paid, sub-licensable, transferable, non-exclusive, worldwide right and license to exploit the Feedback in any manner without restriction. Your Feedback is provided "AS IS" and You make no warranties whatsoever about any Feedback.
d.  Disclaimer Of Warranty. UNLESS REQUIRED BY APPLICABLE LAW, THE STABILITY AI MATERIALS AND ANY OUTPUT AND RESULTS THEREFROM ARE PROVIDED ON AN "AS IS" BASIS, WITHOUT WARRANTIES OF ANY KIND, EITHER EXPRESS OR IMPLIED, INCLUDING, WITHOUT LIMITATION, ANY WARRANTIES OF TITLE, NON-INFRINGEMENT, MERCHANTABILITY, OR FITNESS FOR A PARTICULAR PURPOSE. YOU ARE SOLELY RESPONSIBLE FOR DETERMINING THE APPROPRIATENESS OR LAWFULNESS OF USING OR REDISTRIBUTING THE STABILITY AI MATERIALS, DERIVATIVE WORKS OR ANY OUTPUT OR RESULTS AND ASSUME ANY RISKS ASSOCIATED WITH YOUR USE OF THE STABILITY AI MATERIALS, DERIVATIVE WORKS AND ANY OUTPUT AND RESULTS.
e.  Limitation Of Liability. IN NO EVENT WILL STABILITY AI OR ITS AFFILIATES BE LIABLE UNDER ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, TORT, NEGLIGENCE, PRODUCTS LIABILITY, OR OTHERWISE, ARISING OUT OF THIS AGREEMENT, FOR ANY LOST PROFITS OR ANY DIRECT, INDIRECT, SPECIAL, CONSEQUENTIAL, INCIDENTAL, EXEMPLARY OR PUNITIVE DAMAGES, EVEN IF STABILITY AI OR ITS AFFILIATES HAVE BEEN ADVISED OF THE POSSIBILITY OF ANY OF THE FOREGOING.
f.  Term And Termination. The term of this Agreement will commence upon Your acceptance of this Agreement or access to the Stability AI Materials and will continue in full force and effect until terminated in accordance with the terms and conditions herein. Stability AI may terminate this Agreement if You are in breach of any term or condition of this Agreement. Upon termination of this Agreement, You shall delete and cease use of any Stability AI Materials or Derivative Works. Section IV(d), (e), and (g) shall survive the termination of this Agreement.
g.  Governing Law.  This Agreement will be governed by and constructed in accordance with the laws of the United States and the State of California without regard to choice of law principles, and the UN Convention on Contracts for International Sale of Goods does not apply to this Agreement.

V. DEFINITIONS 

"Affiliate(s)" means any entity that directly or indirectly controls, is controlled by, or is under common control with the subject entity; for purposes of this definition, "control" means direct or indirect ownership or control of more than 50% of the voting interests of the subject entity.
"Agreement" means this Stability AI Community License Agreement.
"AUP" means the Stability AI Acceptable Use Policy available at https://stability.ai/use-policy, as may be updated from time to time.
"Derivative Work(s)" means (a) any derivative work of the Stability AI Materials as recognized by U.S. copyright laws and (b) any modifications to a Model, and any other model created which is based on or derived from the Model or the Model's output, including"fine tune" and "low-rank adaptation" models derived from a Model or a Model's output, but do not include the output of any Model.
"Documentation" means any specifications, manuals, documentation, and other written information provided by Stability AI related to the Software or Models.
"Model(s)" means, collectively, Stability AI's proprietary models and algorithms, including machine-learning models, trained model weights and other elements of the foregoing listed on Stability's Core Models Webpage available at, https://stability.ai/core-models, as may be updated from time to time.
"Stability AI" or "we" means Stability AI Ltd. and its Affiliates.
"Software" means Stability AI's proprietary software made available under this Agreement now or in the future.
"Stability AI Materials" means, collectively, Stability's proprietary Models, Software and Documentation (and any portion or combination thereof) made available under this Agreement. 
"Trade Control Laws" means any applicable U.S. and non-U.S. export control and trade sanctions laws and regulations.
```

## Family `mehdi-hf/chatterbox-farsi`

- Representative repo: https://huggingface.co/mehdi-hf/chatterbox-farsi (0 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: LICENSE
- Gated: yes

### `LICENSE` (verbatim)
Source: https://huggingface.co/mehdi-hf/chatterbox-farsi/blob/main/LICENSE

```text
OncillaAI Chatterbox Farsi Non-Commercial License
Version 1.0

Licensor: OncillaAI (contact: mehdi@oncillaai.com)

By downloading, accessing or using the Model, you agree to this License. If you do not agree, do not
download, access or use the Model.

1. Definitions

"Model" means the model weights, voice prompts, sample audio, code and documentation in this repository,
and any copy or part of them.

"Outputs" means audio or any other content generated with the Model.

"Derivative" means any modification of the Model, including a fine-tuned, merged, quantised, pruned or
converted version of the weights.

"Non-Commercial" means not primarily intended for or directed toward commercial advantage or monetary
compensation. Research, education, evaluation and personal projects are Non-Commercial. Use in or for a
product or service that is sold, licensed, advertised against or otherwise monetised, paid content, and
internal use by a business for its operations are commercial.

2. Licence grant

Subject to this License, the Licensor grants you a worldwide, royalty-free, non-exclusive,
non-transferable licence to:
  (a) use the Model, and create Derivatives for your own use, for Non-Commercial purposes; and
  (b) generate Outputs and use, publish and share them for Non-Commercial purposes.

3. Restrictions

You may not, and may not allow or help anyone else to:
  (a) use the Model, any Derivative or any Outputs for a commercial purpose without a separate written
      commercial licence from the Licensor;
  (b) use the Model, any Derivative or any Outputs, in whole or in part, to train, distil, fine-tune or
      otherwise develop or improve any other machine-learning model, including by using Outputs as
      training data or the Model as a teacher;
  (c) distribute, sublicense, sell, rent or make available the Model or any Derivative (including through
      a hosted service or API that gives third parties access to the Model), except as the Licensor
      permits in writing;
  (d) remove, disable or circumvent the audio watermark applied to Outputs, or any notice in the Model;
  (e) use the Model or Outputs to impersonate any person, to clone a person's voice without their consent,
      to deceive, defraud, harass or threaten anyone, to make speech appear to come from a person who did
      not say it, or for any purpose that is unlawful where you are; or
  (f) present Outputs as real recordings of a person where a listener could be misled.

4. Attribution

Any public use of the Model or its Outputs (a demo, an app, a publication, a video or other published
work) must show, in a reasonably visible place:

    Powered by OncillaAI Chatterbox Farsi

together with a link to https://huggingface.co/mehdi-hf/chatterbox-farsi.

5. Commercial licences

Commercial use, distribution and other uses not permitted above are available under a separate licence.
Contact mehdi@oncillaai.com.

6. Third-party components

The Model is a fine-tune of Chatterbox by Resemble AI, which is licensed under the MIT License; its notice
is reproduced in the NOTICE file. Components of Chatterbox that the Model uses unchanged and that are
obtained from Resemble AI remain under the MIT License. This License applies to the fine-tuned weights
and the other contents of this repository.

7. Termination

This License ends automatically if you breach it. On termination you must stop using the Model and any
Derivatives and delete your copies. Sections 3, 7, 8 and 9 survive termination.

8. No warranty

THE MODEL AND OUTPUTS ARE PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING
WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE, ACCURACY AND NON-INFRINGEMENT. YOU ARE
RESPONSIBLE FOR HOW YOU USE THE MODEL AND ITS OUTPUTS.

9. Limitation of liability

TO THE EXTENT PERMITTED BY LAW, THE LICENSOR IS NOT LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY
ARISING FROM OR IN CONNECTION WITH THE MODEL, ITS OUTPUTS OR THEIR USE.

10. General

The Licensor may publish new versions of this License; a new version applies to copies obtained after it is
published. If any part of this License is unenforceable, the rest remains in effect.

```

### `NOTICE`: NOT FETCHED (gated or missing; set HF_TOKEN and accept the terms)
Link: https://huggingface.co/mehdi-hf/chatterbox-farsi/blob/main/NOTICE

