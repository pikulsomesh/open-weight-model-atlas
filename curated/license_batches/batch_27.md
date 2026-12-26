# License batch 27 (2026-12-26)

> For each model family below, classify into tiers A-E per 03_license_tiers.md (strict policy: debatable cases take the more conservative tier with a treatment_note). For each, output YAML: family, license_name, tier, conditions (list: mau_cap, attribution, naming_restriction, aup, maas_restriction, region_exclusion, output_use_restriction, copyleft_scope, non_commercial), the verbatim clause (<= 2 sentences) driving each condition, effective use-case verdicts (internal_tool, saas, on_device, finetune_redistribute, api_resale: allowed / conditional / prohibited / unclear), treatment_note, and confidence. Mark anything ambiguous E.

## Family `upskyy/bge-m3-korean`

- Representative repo: https://huggingface.co/upskyy/bge-m3-korean (29,915 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `obadx/muaalem-model-v3-2`

- Representative repo: https://huggingface.co/obadx/muaalem-model-v3_2 (29,180 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: LICENSE
- Gated: no

### `LICENSE` (verbatim, truncated)
Source: https://huggingface.co/obadx/muaalem-model-v3_2/blob/main/LICENSE

```text
                     QURAN MUAALEM LICENSE (QML)
                          Version 1.0

   Copyright (c) 2025 obadx

   This License is the Apache License, Version 2.0 (the "Base License"),
   modified by the Additional Conditions in Section 2 of this file. The
   complete text of the Base License is reproduced in Appendix A and
   forms part of this single License. Where an Additional Condition
   conflicts with the Base License, the Additional Condition prevails.
   Sections 7, 8, and 9 of the Base License apply unchanged.

--------------------------------------------------------------------------

PREAMBLE

The Quran is received through oral transmission (mushafahah) at the hands
of proficient, authorized teachers. Software may assist a learner, but it
must never be presented as a substitute for a proficient, authorized Quran
teacher.

This License therefore takes the permissive Apache License, Version 2.0
as its base, and adds the Additional Conditions set out in Section 2: a
mandatory AI advisory notice, adherence to the rulings of Islamic Sharia,
an absolute prohibition on advertisements, and a guaranteed free-access
path for those who cannot pay.

This Preamble is for interpretation only. The binding obligations are in
the numbered Sections.

--------------------------------------------------------------------------

SECTION 1 - BASE LICENSE AND DEFINITIONS

1.1  "Base License" means the Apache License, Version 2.0, January 2004,
     whose complete text is reproduced in Appendix A and incorporated in
     this License. Within Appendix A, "License" and "this License" have
     the meanings given by the Base License itself; elsewhere in this
     file, "this License" means the Base License as modified by the
     Additional Conditions in Section 2.

1.2  Except as expressly modified by the Additional Conditions, all
     definitions, grants, conditions, disclaimers, and limitations of
     the Base License apply unchanged.

1.3  Capitalized terms not defined in this License have the meanings
     given in the Base License.

1.4  Additional definitions used in this License:

     "Model" means any trained machine-learning model, including its
     weights, parameters, configuration, and tokenizer or processor
     files, that is distributed by the Licensor as part of the Work.

     "Model Derivative" means any model that is trained, fine-tuned,
     distilled, pruned, quantized, merged, converted, or otherwise
     derived from the Model or from another Model Derivative. For the
     purposes of this License, a Model Derivative is a Derivative Work.

     "Outputs" means the results that the Work or a Model Derivative
     produces when run. Outputs are not restricted by this License, but
     Sections 2.1 and 2.2 continue to govern how You present them to
     End Users.

     "End User" means a natural person who uses the Work, a Derivative
     Work, or a Covered Product through an Interface.

     "Interface" means any screen, web page, command line, voice or
     other means through which an End User interacts with the Work, a
     Derivative Work, or a Covered Product.

     "Interface Provider" means the person or entity that presents an
     Interface to End Users, whether or not it is the same person or
     entity that distributes the Work.

     "Hosted Service" means any offering of the Work, a Derivative Work,
     or a Covered Product to others over a network or as a service,
     without distributing copies of it.

     "Covered Product" means any application, website, or service, taken
     as a whole, that includes, runs, or is built upon the Work or a
     Derivative Work, including as a Hosted Service. A separate product
     that does not include or run the Work or a Derivative Work, and only
     sends or receives data through a public interface, is not a Covered
     Product by that fact alone.

     "Advertisement" means any content presented to End Users in return
     for payment or other consideration from a third party, or to promote
     the products, services, or interests of a third party, in any form
     (display, video, audio, in-stream, sponsored or promoted content,
     affiliate or referral links, or "rewarded" advertising).


--------------------------------------------------------------------------

SECTION 2 - ADDITIONAL CONDITIONS

The Licensor, as copyright holder, grants the rights in this License
subject to the Additional Conditions below, imposed pursuant to Section 4
of the Base License. They apply to every use, reproduction, modification,
distribution, and making available (including offering the Work or any
Derivative Work as a Hosted Service) of the Work and of Derivative Works,
by You and by anyone who receives the Work or a Derivative Work from You.

2.1  AI ADVISORY NOTICE

     (a) Duty. You must ensure that every End User of every Covered
         Product is shown the notice in paragraph (b), clearly and
         conspicuously:

           (i)  before first use; and
          (ii)  at all times afterwards, reachable from the main menu or
                an About or Help screen.

     (b) Text and languages. The notice must be shown in each language
         in which the Interface is offered, and always also in Arabic.
         It must be substantially equivalent to the text below and must
         keep all four of its elements: (1) it is an AI model that may
         make mistakes; (2) it is for assistance only and must not be
         relied upon; (3) it is not a replacement for a proficient,
         authorized teacher; and (4) the Quran is received only through
         oral transmission (mushafahah). If versions differ, the Arabic
         text controls. Where the product is not a teacher (for example,
         a search-only tool), "This tool" may replace "This Quranic
         Teacher". Using the official translations that the Licensor
         publishes in the project repository, word for word, satisfies
         the language requirement for those languages.

       EN: "This Quranic Teacher is an artificial-intelligence model that
            may make mistakes. It is intended for assistance only and must
            not be relied upon. It is not a replacement for a proficient,
            authorized teacher, because the Quran is only received
            through oral transmission (mushafahah)."

       AR: "هذا المعلّم القرآني نموذج ذكاء اصطناعي قد يخطئ؛ فهو للإعانة
            فقط ولا يُعتمد عليه، وليس بديلاً عن معلّمٍ مُتقِنٍ مُجاز؛ لأنّ
            القرآن لا يُؤخذ إلا بالمشافهة."

     (c) Who must comply. The duty in paragraph (a) falls on the
         Interface Provider. If You distribute the Work or a Derivative
         Work as a library, API, or other component without presenting
         an Interface to End Users, You must include this requirement
         in Your documentation and require those who build Interfaces
         on it to comply.

     (d) Prominence. The notice must be at least as prominent as the
         product's other legal or "About" information and no smaller
         than ordinary body text. Removing, obscuring, bypassing, or
         making the notice materially less prominent is a material
         breach of this License.

     (e) Source distributions. Source distributions must carry an
         equivalent notice in the NOTICE file, the README, and a
         prominent place in the program.

     (f) No substitution claims. You must not present the Work, a
         Derivative Work, or their Outputs as a substitute for a
         proficient, authorized teacher.

2.2  ISLAMIC SHARIA COMPLIANCE

     Islamic Sharia is the source of law for the Work and its Derivative
     Works. Every use, modification, distribution, and deployment must
     adhere to the rulings of Islamic Sharia. Any use not adhering to
     those rulings is unlicensed and a material breach of this License.
     This Section is incorporated as a contractual condition within
     applicable law.

2.3  COMMERCIAL USE CONDITIONS

     Commercial use, commercial distribution, and charging fees for the
     Work or Derivative Works are permitted, subject to paragraphs (a)
     and (b):

     (a) NO ADVERTISEMENTS. This paragraph applies to everyone, whether
         or not the use is commercial. The Work, Derivative Works, and
         every Covered Product must never include Advertisements, and
         must never include or run advertisement-serving code,
         advertisement attribution or conversion-measurement code for
         advertising campaigns, cross-app or cross-site tracking for
         advertising purposes, or code that sells or shares End User
         data for advertising purposes. General analytics and crash
         reporting are not prohibited, provided they are not used for
         any of these purposes. This paragraph does not prohibit:

           (i)   informing End Users of Your own products and services;
          (ii)   accepting donations, and acknowledging donors or
                 sponsors by name without promotional content;
         (iii)   charging the fees contemplated by paragraph (b);
          (iv)   offering, for a fee or commission, human teaching
                 services that You or the teacher provide, provided there
                 is no paid placement or paid ranking; or
           (v)   Advertisements shown by a third-party hosting or
                 distribution platform (such as a download site or
                 package mirror) outside the Interface and not under
                 Your control.

     (b) FREE ACCESS FOR THOSE WHO CANNOT PAY. If You charge any fee to
         End Users for access to the Work, a Derivative Work, or a
         Covered Product (including subscriptions, one-time purchases,
         or paywalls), You must also provide a clear, easy-to-access,
         no-cost method of using the featues offered by this work:

           (i) automatically, with no request by the End User and no
               verification of the End User's circumstances, for End
               Users located in economies classified by the World Bank
               as "Low income" or "Lower-middle income" in the
               classification in effect on the date of access. You may
               determine location by commercially reasonable methods
               (such as IP address, app-store region, or device locale)
               and may rely on them in good faith. If location cannot
               be determined, path (ii) must be offered; and

          (ii) for individuals anywhere who cannot afford the fee,
               through a simple path reachable inside the application
               interface (for example, self-declaration or a community
               code, meaning a code issued by You, a community, or an
               institution that unlocks free access), without intrusive
               verification, means-testing, or the need to contact
               support.

         The free path must be visible to the End User before any
         payment is requested. An End User is not "charged" if a school,
         employer, or other institution pays on their behalf and they
         pay nothing themselves.

2.4  NO REMOVAL OF THE ADDITIONAL CONDITIONS

     You may add Your own license terms for Your modifications, or for
     Derivative Works as a whole, provided the resulting terms preserve
     the Additional Conditions in Section 2 in full force. Every
     distribution of the Work or Derivative Works must reproduce this
     License in full, including Appendix A.

2.5  TERMINATION

     Notwithstanding the word "irrevocable" in Sections 2 and 3 of the
     Base License, if You breach this License and do not cure the
     breach within thirty (30) days after the earlier of (i) written
     notice from the Licensor, or (ii) the time You
     become aware of it, all licenses granted to You under this License
     terminate automatically. If You cure the breach within that
     period, Your licenses remain in force. Each person who receives
     the Work or a Derivative Work from You receives a license directly
     from the Licensor on the terms of this License;
     termination of Your licenses does not terminate the licenses of
     recipients who comply with this License.

2.6  SEVERABILITY

     If any provision of this License is held invalid or unenforceable,
     it shall be reformed to the minimum extent necessary to make it
     enforceable, and the remaining provisions shall remain in full
     force.

2.7  ACCEPTANCE

     By using, reproducing, modifying, distributing, or making
     available the Work, a Model, or a Derivative Work (including by
     downloading or running a Model), You accept this License. The
     Licensor may require an explicit acceptance step, such as a gated
     download, for the Model.

--------------------------------------------------------------------------

SECTION 3 - GENERAL TERMS

3.1  Compliance with law. Nothing in this License requires You to
     violate applicable law, including sanctions and export-control
     laws. If a legal restriction prevents You from meeting a
     requirement of Section 2.3(b) in a particular country, You must
     still meet it everywhere else.

3.2  Languages. The English text of this License controls. Any
     translation is provided for convenience only. (The Arabic text of
     the notice in Section 2.1 controls as stated in Section 2.1(b).)

3.3  Versions. The Licensor may publish revised versions of this
     License. Work released under Version 1.0 remains under Version 1.0
     unless the Licensor states otherwise in a later release, and the
     Licensor may license new releases of the Work under a later
     version.

--------------------------------------------------------------------------

APPENDIX A - THE BASE LICENSE: APACHE LICENSE, VERSION 2.0

The following is the official text of the Apache License, Version 2.0,
January 2004, reproduced without modification, except that the Apache
License's own informational appendix ("How to apply the Apache License
to your work") is replaced by Appendix B of this License.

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
      editorial revisions, annotations, elaborations, or other
      modifications represent, as a whole, an original work of
      authorship. For the purposes of this License, Derivative Works shall
      not include works that remain separable from, or merely link (or
      bind by name) to the interfaces of, the Work and Derivative Works
      thereof.

      "Contribution" shall mean any work of authorship, including
      the original version of the Work and any modifications or additions
      to that Work or Derivative Works thereof, that is intentionally
      submitted to Licensor for inclusion in the Work by the copyright
      owner or by an individual or Legal Entity authorized to submit on
      behalf of the copyright owner. For the purposes of this definition,
      "submitted" means any form of electronic, verbal, or written
      communication sent to the Licensor or its representatives, including
      but not limited to communication on electronic mailing lists, source
      code control systems, and issue tracking systems that are managed by,
      or on behalf of, the Licensor for the purpose of discussing and
      improving the Work, but excluding communication that is conspicuously
      marked or otherwise designated in writing by the copyright owner as
      "Not a Contribution."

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
          distribution, then any Derivative Works that You distribute
          must include a readable copy of the attribution notices
          contained within such NOTICE file, excluding those notices
          that do not pertain to any part of the Derivative Works, in
          at least one of the following places: within a NOTICE text
          file distributed as part of the Derivative Works; within the
          Source form or documentation, if provided along with the
          Derivative Works; or, within a display generated by the
          Derivative Works, if and wherever such third-party notices
          normally appear. The contents of the NOTICE file are for
          informational purposes only and do not modify the License.
          You may add Your own attribution notices within Derivative
          Works that You distribute, alongside or as an addendum to the
          NOTICE text from the Work, provided that such additional
          attribution notices cannot be construed as modifying the
          License.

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
      except as required for reasonable and customary use in describing
      the origin of the Work and reproducing the content of the NOTICE
      file.

   7. Disclaimer of Warranty. Unless required by applicable law or
      agreed to in writing, Licensor provides the Work (and each
      Contributor provides its Contributions) on an "AS IS" BASIS,
      WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or
      implied, including, without limitation, any warranties or conditions
      of TITLE, NON-INFRINGEMENT, MERCHANTABILITY, or FITNESS FOR A
      PARTICULAR PURPOSE. You are solely responsible for determining the
      appropriateness of using or redistributing the Work and assume any
      risks associated with Your exercise of permissions under this
      License.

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

--------------------------------------------------------------------------

APPENDIX B - HOW TO APPLY THIS LICENSE TO YOUR WORK

For source files, attach the following notice, replacing the fields in
brackets:

   Copyright [yyyy] [name of copyright owner]

   Licensed under the Quran Muaalem License (QML), Version 1.0 (the
   "License"); you may not use this file except in compliance with the
   License. You may obtain a copy of the License at

       [URL OF THE LICENSE IN THE PROJECT REPOSITORY]

   Unless required by applicable law or agreed to in writing, software
   distributed under t
```

### `NOTICE` (verbatim)
Source: https://huggingface.co/obadx/muaalem-model-v3_2/blob/main/NOTICE

```text
Quran Muaalem
Copyright (c) 2025 obadx and contributors

This project is licensed under the Quran Muaalem License (QML), Version 1.0.
See the LICENSE file for the full license text.

AI Advisory Notice

English:
This Quranic Teacher is an artificial-intelligence model that may make mistakes.
It is intended for assistance only and must not be relied upon. It is not a
replacement for a proficient, authorized teacher, because the Quran is only
received through oral transmission (mushafahah).

العربية:
هذا المعلّم القرآني نموذج ذكاء اصطناعي قد يخطئ؛ فهو للإعانة فقط ولا يُعتمد عليه، وليس بديلاً عن معلّمٍ مُتقِنٍ مُجاز؛ لأنّ القرآن لا يُؤخذ إلا بالمشافهة.

বাংলা:
এই কুরআন শিক্ষক একটি কৃত্রিম বুদ্ধিমত্তা (AI) মডেল, যা ভুল করতে পারে। এটি কেবল সহায়তার জন্য, এবং এর উপর নির্ভর করা যাবে না। এটি একজন দক্ষ ও অনুমোদিত শিক্ষকের বিকল্প নয়, কারণ কুরআন কেবল মুখে মুখে (মুশাফাহা) গ্রহণ করা হয়।

Nederlands:
Deze Koranleraar is een model van kunstmatige intelligentie dat fouten kan
maken. Het is uitsluitend bedoeld als hulpmiddel en mag niet worden vertrouwd.
Het vervangt geen bekwame, bevoegde leraar, omdat de Koran alleen via
mondelinge overlevering (mushafahah) wordt doorgegeven.

Français:
Cet Enseignant du Coran est un modèle d'intelligence artificielle qui peut
commettre des erreurs. Il n'est destiné qu'à l'assistance et ne doit pas être
considéré comme fiable. Il ne remplace pas un enseignant compétent et dûment
autorisé, car le Coran n'est reçu que par transmission orale (mushafahah).

Deutsch:
Dieser Koranlehrer ist ein Modell künstlicher Intelligenz, das Fehler machen
kann. Er dient ausschließlich als Unterstützung und darf nicht als verlässlich
angesehen werden. Er ersetzt keinen fachkundigen, autorisierten Lehrer, denn
der Koran wird ausschließlich durch mündliche Überlieferung (Mushafahah)
weitergegeben.

Hausa:
Wannan Malamin Alkur'ani model ne na basirar wucin gadi wanda zai iya yin
kuskure. An yi shi ne don taimako kawai kuma ba za a dogara da shi ba. Ba ya
maye gurbin ƙwararren malami da aka ba da izini, domin Alkur'ani ana karɓarsa
ne kawai ta hanyar baka (mushafahah).

हिन्दी:
यह क़ुरआन शिक्षक एक कृत्रिम बुद्धिमत्ता (AI) मॉडल है जो ग़लतियाँ कर सकता है। यह केवल सहायता के लिए है और इस पर भरोसा नहीं किया जाना चाहिए। यह किसी कुशल और अधिकृत शिक्षक का विकल्प नहीं है, क्योंकि क़ुरआन केवल मौखिक परंपरा (मुशाफ़हा) से प्राप्त होता है।

Bahasa Indonesia:
Guru Al-Qur'an ini adalah model kecerdasan buatan yang dapat membuat
kesalahan. Ia hanya dimaksudkan untuk membantu dan tidak boleh diandalkan. Ia
bukan pengganti guru yang mahir dan berwenang, karena Al-Qur'an hanya diterima
melalui transmisi lisan (musyafahah).

Italiano:
Questo Insegnante del Corano è un modello di intelligenza artificiale che può
commettere errori. È destinato solo all'assistenza e non deve essere considerato
affidabile. Non sostituisce un insegnante competente e debitamente autorizzato,
poiché il Corano si riceve solo attraverso la trasmissione orale (mushafahah).

日本語:
このクルアーン教師は、誤りを犯す可能性がある人工知能モデルです。これはあくまで補助を目的とするものであり、依拠してはなりません。クルアーンは口頭伝承（ムシャーファハ）によってのみ受け継がれるため、これは熟練した正式な資格を持つ教師の代わりにはなりません。

한국어:
이 꾸란 교사는 오류를 범할 수 있는 인공지능 모델입니다. 이는 오직 보조용이며 의존해서는 안 됩니다. 꾸란은 오직 구전(무샤파하)을 통해서만 전수되므로, 숙련되고 정식으로 인가된 교사를 대체할 수 없습니다.

Bahasa Melayu:
Guru Al-Quran ini ialah model kecerdasan buatan yang mungkin melakukan
kesilapan. Ia hanya bertujuan untuk membantu dan tidak boleh dijadikan
sandaran. Ia bukan pengganti guru yang mahir dan bertauliah, kerana Al-Quran
hanya diterima melalui penyampaian lisan (musyafahah).

فارسی:
این معلم قرآن یک مدل هوش مصنوعی است که ممکن است اشتباه کند. این مدل تنها برای کمک است و نباید به آن اتکا کرد. جایگزین معلمی ماهر و مجاز نیست، زیرا قرآن تنها از طریق انتقال شفاهی (مشافهه) دریافت می‌شود.

Português:
Este Professor do Alcorão é um modelo de inteligência artificial que pode
cometer erros. Destina-se apenas a auxiliar e não deve ser considerado
confiável. Não substitui um professor competente e devidamente autorizado,
pois o Alcorão só é recebido por transmissão oral (mushafahah).

Русский:
Этот учитель Корана — модель искусственного интеллекта, которая может
ошибаться. Она предназначена только для помощи, и на неё нельзя полагаться.
Она не заменяет опытного, уполномоченного учителя, поскольку Коран
передаётся только устно (мушафаха).

中文（简体）:
这位《古兰经》教师是一个人工智能模型，可能会出错。它仅供辅助使用，不应被依赖。它不能替代一位精通且获得正式授权的教师，因为《古兰经》只能通过口传（mushafahah，即口耳相传）传承。

Español:
Este Maestro del Corán es un modelo de inteligencia artificial que puede
cometer errores. Está destinado únicamente a servir de apoyo y no se debe
confiar en él. No sustituye a un maestro competente y debidamente autorizado,
porque el Corán solo se recibe mediante transmisión oral (mushafahah).

Kiswahili:
Mwalimu huyu wa Qur'ani ni modeli ya akili bandia inayoweza kufanya makosa.
Ni kwa ajili ya msaada tu na haipaswi kutegemewa. Si mbadala wa mwalimu mahiri
na mwenye idhini, kwa sababu Qur'ani hupokelewa tu kwa njia ya mdomo
(mushafahah).

Türkçe:
Bu Kur'an Öğretmeni, hata yapabilecek bir yapay zekâ modelidir. Yalnızca
yardım amaçlıdır ve ona güvenilmemelidir. Kur'an yalnızca sözlü aktarım
(müşafehe) yoluyla alındığından, ehil ve icazetli bir öğretmenin yerini tutmaz.

اردو:
یہ قرآنی معلّم ایک مصنوعی ذہانت (AI) کا ماڈل ہے جو غلطیاں کر سکتا ہے۔ یہ صرف مدد کے لیے ہے اور اس پر بھروسا نہیں کیا جانا چاہیے۔ یہ کسی ماہر اور مجاز معلّم کا متبادل نہیں ہے، کیونکہ قرآن صرف مشافہہ (زبانی روایت) سے حاصل کیا جاتا ہے۔

Tiếng Việt:
Giáo viên Kinh Qur'an này là một mô hình trí tuệ nhân tạo có thể mắc lỗi. Nó
chỉ nhằm mục đích hỗ trợ và không được coi là đáng tin cậy. Nó không thay thế
một người thầy thành thạo và được ủy quyền, vì Kinh Qur'an chỉ được tiếp nhận
qua truyền khẩu (mushafahah).

Note: In case of any discrepancy, the Arabic text controls.
ملاحظة: في حال وجود أي اختلاف، يُعتمد النص العربي.

```

### Model card: License section (verbatim)

```text
This model is released under the **Quran Muaalem License (QML), Version 1.0** — the Apache License 2.0 plus additional conditions. Commercial use is permitted under those conditions. The additional conditions cannot be removed.

See [`LICENSE`](LICENSE) for the full text and [`NOTICE`](NOTICE) for the attribution and AI advisory notice. QML v1 requires an AI advisory notice for end users, Sharia-compliant use, no advertisements or tracking, and a free-access path where applicable.

### AI advisory notice

**English:** This Quranic Teacher is an artificial-intelligence model that may make mistakes. It is intended for assistance only and must not be relied upon. It is not a replacement for a proficient, authorized teacher, because the Quran is only received through oral transmission (mushafahah).

**العربية:** هذا المعلّم القرآني نموذج ذكاء اصطناعي قد يخطئ؛ فهو للإعانة فقط ولا يُعتمد عليه، وليس بديلاً عن معلّمٍ مُتقِنٍ مُجاز؛ لأنّ القرآن لا يُؤخذ إلا بالمشافهة.
```

## Family `ckpt/anything-v3.0`

- Representative repo: https://huggingface.co/ckpt/anything-v3.0 (29,168 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `docling-project/smoldocling`

- Representative repo: https://huggingface.co/docling-project/SmolDocling-256M-preview (29,048 downloads)
- Other repos: none
- HF license tags in family: cdla-permissive-2.0
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `fancyfeast/bigaspv2-5`

- Representative repo: https://huggingface.co/fancyfeast/bigaspv2-5 (28,863 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `facebook/mask2former-swin-large-coco-panoptic`

- Representative repo: https://huggingface.co/facebook/mask2former-swin-large-coco-panoptic (28,239 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `zai-org/glm-5.4`

- Representative repo: https://huggingface.co/zai-org/GLM-5.4-BF16 (15,294 downloads)
- Other repos: zai-org/GLM-5.4
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

### `LICENSE` (verbatim)
Source: https://huggingface.co/zai-org/GLM-5.4-BF16/blob/main/LICENSE

```text
GLM-5.4 License

Copyright (c) 2026 Z.AI

Permission is hereby granted, free of charge, to any person or entity (the "Licensee") obtaining a copy of this software — including the model weights, parameters, configuration files, inference and training code, and associated documentation (collectively, the "Software") — to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software; to run, deploy, fine-tune, or otherwise modify the Software and create derivative works from it; and to permit persons to whom the Software is furnished to do so, subject to the following conditions:

1. The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software. The Licensee's use of the Software must comply with applicable laws and regulations.

2. "Model as a Service" means giving a third party access to language model inference or fine-tuning (e.g., via API) in a manner that allows such third party to exercise meaningful control over the inputs, parameters, or training data. This does not include (a) end-user products with model capabilities solely embedded within specific features or harnesses, or (b) mere relaying of requests to models hosted by others.
If the Licensee or any of its affiliates operates a Model as a Service business, and the aggregate revenue of the Licensee and its affiliates exceeds 1 billion US dollars (or the equivalent in other currencies) in total over any consecutive 12 months, the Licensee must pass Z.AI's security review before using the Software or its derivative works for any commercial purpose. The scope and method of the security review shall be reasonably determined by Z.AI.

3. THE SOFTWARE AND ANY OUTPUT AND RESULTS THEREFROM ARE PROVIDED ON AN "AS IS" BASIS, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL Z.AI OR ITS AFFILIATES OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.

For any questions regarding this license, please contact glmlicense@z.ai.

-----

版权所有 (c) 2026 Z.AI

特此免费授予任何获得本软件副本的个人或实体（"被许可方"）——包括模型权重、参数、配置文件、推理和训练代码及相关文档（统称"软件"）——不受限制地处理本软件的权利，包括但不限于：使用、复制、修改、合并、发布、分发、再许可和/或销售软件副本；运行、部署、微调或以其他方式修改软件并创建衍生作品；以及允许获得软件的其他人行使上述权利，但须遵守以下条件：

1. 上述版权声明和本许可声明应包含在软件的所有副本或实质性部分中。被许可方对软件的使用必须符合适用法律法规。

2. "模型即服务"指以允许第三方对输入、参数或训练数据行使实质性控制的方式，向第三方提供语言模型推理或微调服务（如通过API）。不包括：(a) 模型能力仅嵌入特定功能或框架中的终端用户产品，或(b) 单纯转发请求至他人托管的模型。
若被许可方或其关联方运营"模型即服务"业务，且被许可方及关联方在任意连续12个月内累计总收入超过10亿美元（或等值其他货币），则被许可方在使用软件或其衍生作品进行任何商业用途之前，须通过Z.AI的安全审查。安全审查的范围和方式由Z.AI合理确定。

3. 软件及其任何输出和结果均按"现状"提供，不附带任何形式的保证，无论是明示还是暗示，包括但不限于适销性、特定用途适用性和不侵权的保证。在任何情况下，Z.AI或其关联方或版权持有人均不对任何索赔、损害或其他责任承担责任，无论该责任是基于合同、侵权或其他方式，因软件或使用软件而产生或与之相关。

如对本许可有任何疑问，请联系 glmlicense@z.ai。

```

## Family `lgai-exaone/exaone-4.5`

- Representative repo: https://huggingface.co/LGAI-EXAONE/EXAONE-4.5-33B (27,003 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: LICENSE
- Gated: no

### `LICENSE` (verbatim)
Source: https://huggingface.co/LGAI-EXAONE/EXAONE-4.5-33B/blob/main/LICENSE

```text
EXAONE AI Model License Agreement 1.2 - NC

This License Agreement (“Agreement”) is entered into between you (“Licensee”) and LG Management Development
Institute Co., Ltd. (“Licensor”), governing the use of the EXAONE AI Model (“Model”). By downloading,
installing, copying, or using the Model, you agree to comply with and be bound by the terms of this Agreement.
If you do not agree to all the terms, you must not download, install, copy, or use the Model. This Agreement
constitutes a binding legal agreement between the Licensee and Licensor.

1. Definitions
    1.1 Model: The artificial intelligence model provided by Licensor, which includes any software,
    algorithms, machine learning models, or related components supplied by Licensor. This definition extends
    to encompass all updates, enhancements, improvements, bug fixes, patches, or other modifications that may
    be provided by Licensor from time to time, whether automatically or manually implemented.
    1.2 Derivatives: Any modifications, alterations, enhancements, improvements, adaptations, or derivative
    works of the Model created by Licensee or any third party. This includes changes made to the Model's
    architecture, parameters, data processing methods, or any other aspect of the Model that results in a
    modification of its functionality or output.
    1.3 Output: Any data, results, content, predictions, analyses, insights, or other materials generated by
    the Model or Derivatives, regardless of whether they are in their original form or have been further
    processed or modified by the Licensee. This includes, but is not limited to, textual or numerical produced
    directly or indirectly through the use of the Model.
    1.4 Licensor: LG Management Development Institute Co., Ltd., the owner, developer, and provider of the
    EXAONE AI Model. The Licensor holds all rights, title, and interest in the Model and is responsible for
    granting licenses to use the Model under the terms specified in this Agreement.
    1.5 Licensee: The individual, organization, corporation, academic institution, government agency, or other
    entity using or intending to use the Model under the terms and conditions of this Agreement. The Licensee
    is responsible for ensuring compliance with the Agreement by all authorized users who access or utilize
    the Model on behalf of the Licensee.

2. License Grant
    2.1 Grant of License: Subject to the terms and conditions outlined in this Agreement, the Licensor hereby
    grants the Licensee a limited, non-exclusive, non-transferable, worldwide, and revocable license to:
        a. Access, download, install, and use the Model solely for research and educational purposes. This 
        includes evaluation, testing, academic research, experimentation, learning, teaching, training and 
        participation in competitions, provided that such participation is in a non-commercial context. 
        Notwithstanding Section 3.1, the Licensee may only provide the Model or Derivatives for a competition 
        if no commercial license is granted to the competition organizer or any third party. 
        b. Publicly disclose research results and findings derived from the use of the Model or Derivatives,
        including publishing papers or presentations.
        c. Modify the Model and create Derivatives based on the Model, provided that such modifications and
        Derivatives are used exclusively for research and educational purposes. The Licensee may conduct 
        experiments, perform analyses, and apply custom modifications to the Model to explore its capabilities
        and performance under various scenarios. If the Model is modified, the modified Model must include 
        "EXAONE" at the beginning of its name.
        d. Distribute the Model and Derivatives in each case with a copy of this Agreement.
    2.2 Scope of License: The license granted herein does not authorize the Licensee to use the Model for any
    purpose not explicitly permitted under this Agreement. Any use beyond the scope of this license, including
    any commercial application or external distribution, is strictly prohibited unless explicitly agreed upon
    in writing by the Licensor.

3. Restrictions
    3.1 Commercial Use: The Licensee is expressly prohibited from using the Model, Derivatives, or Output for
    any commercial purposes, including but not limited to, developing or deploying products, services, or
    applications that generate revenue, whether directly or indirectly. Any commercial exploitation of the
    Model or its derivatives requires a separate commercial license agreement with the Licensor. Furthermore,
    the Licensee shall not use the Model, Derivatives or Output to develop or improve any models that compete
    with the Licensor’s models.
    3.2 Reverse Engineering: The Licensee shall not decompile, disassemble, reverse engineer, or attempt to
    derive the source code, underlying ideas, algorithms, or structure of the Model, except to the extent that
    such activities are expressly permitted by applicable law. Any attempt to bypass or circumvent
    technological protection measures applied to the Model is strictly prohibited.
    3.3 Unlawful Use: The Licensee shall not use the Model and Derivatives for any illegal, fraudulent, or
    unauthorized activities, nor for any purpose that violates applicable laws or regulations. This includes
    but is not limited to the creation, distribution, or dissemination of malicious, deceptive, or unlawful
    content.
    3.4 Ethical Use: The Licensee shall ensure that the Model or Derivatives is used in an ethical and
    responsible manner, adhering to the following guidelines:
        a. The Model and Derivatives shall not be used to generate, propagate, or amplify false, misleading,
        or harmful information, including fake news, misinformation, or disinformation.
        b. The Model and Derivatives shall not be employed to create, distribute, or promote content that is
        discriminatory, harassing, defamatory, abusive, or otherwise offensive to individuals or groups based
        on race, gender, sexual orientation, religion, nationality, or other protected characteristics.
        c. The Model and Derivatives shall not infringe on the rights of others, including intellectual property
        rights, privacy rights, or any other rights recognized by law. The Licensee shall obtain all necessary
        permissions and consents before using the Model and Derivatives in a manner that may impact the rights
        of third parties.
        d. The Model and Derivatives shall not be used in a way that causes harm, whether physical, mental,
        emotional, or financial, to individuals, organizations, or communities. The Licensee shall take all
        reasonable measures to prevent misuse or abuse of the Model and Derivatives that could result in harm
        or injury.

4. Ownership
    4.1 Intellectual Property: All rights, title, and interest in and to the Model, including any
    modifications, Derivatives, and associated documentation, are and shall remain the exclusive property of
    the Licensor. The Licensee acknowledges that this Agreement does not transfer any ownership rights to the
    Licensee. All trademarks, service marks, and logos associated with the Model are the property of the
    Licensor.
    4.2 Output: Licensor claims no rights in Output. Licensee is solely responsible for the Output and its use.
    4.3 Attribution: In any publication or presentation of results obtained using the Model, the Licensee
    shall provide appropriate attribution to the Licensor, citing the Model's name and version, along with any
    relevant documentation or references specified by the Licensor.

5. No Warranty
    5.1 “As-Is” Basis: The Model, Derivatives, and Output are provided on an “as-is” and “as-available” basis,
    without any warranties or representations of any kind, whether express, implied, or statutory. The Licensor
    disclaims all warranties, including but not limited to, implied warranties of merchantability, fitness for
    a particular purpose, accuracy, reliability, non-infringement, or any warranty arising from the course of 
    dealing or usage of trade.
    5.2 Performance and Reliability: The Licensor does not warrant or guarantee that the Model, Derivatives or
    Output will meet the Licensee’s requirements, that the operation of the Model, Derivatives or Output will
    be uninterrupted or error-free, or that defects in the Model will be corrected. The Licensee acknowledges
    that the use of the Model, Derivatives or Output is at its own risk and that the Model, Derivatives or
    Output may contain bugs, errors, or other limitations.
    5.3 No Endorsement: The Licensor does not endorse, approve, or certify any results, conclusions, or
    recommendations derived from the use of the Model. The Licensee is solely responsible for evaluating the
    accuracy, reliability, and suitability of the Model for its intended purposes.

6. Limitation of Liability
    6.1 No Liability for Damages: To the fullest extent permitted by applicable law, in no event shall the
    Licensor be liable for any special, incidental, indirect, consequential, exemplary, or punitive damages,
    including but not limited to, damages for loss of business profits, business interruption, loss of business
    information, loss of data, or any other pecuniary or non-pecuniary loss arising out of or in connection with
    the use or inability to use the Model, Derivatives or any Output, even if the Licensor has been advised of
    the possibility of such damages.
    6.2 Indemnification: The Licensee agrees to indemnify, defend, and hold harmless the Licensor, its
    affiliates, officers, directors, employees, and agents from and against any claims, liabilities, damages,
    losses, costs, or expenses (including reasonable attorneys' fees) arising out of or related to the
    Licensee's use of the Model, any Derivatives, or any Output, including any violation of this Agreement or
    applicable laws.

7. Termination
    7.1 Termination by Licensor: The Licensor reserves the right to terminate this Agreement and revoke the
    Licensee’s rights to use the Model at any time, with or without cause, and without prior notice if the
    Licensee breaches any of the terms or conditions of this Agreement. Termination shall be effective
    immediately upon notice.
    7.2 Effect of Termination: Upon termination of this Agreement, the Licensee must immediately cease all use
    of the Model and Derivatives and destroy all copies of the Model and Derivatives in its possession or
    control, including any backup or archival copies. The Licensee shall certify in writing to the Licensor that
    such destruction has been completed.
    7.3 Survival: The provisions of this Agreement that by their nature should survive termination, including
    but not limited to, Sections 4 (Ownership), 5 (No Warranty), 6 (Limitation of Liability), and this Section 7
    (Termination), shall continue to apply after termination.

8. Governing Law
    8.1 Governing Law: This Agreement shall be governed by and construed in accordance with the laws of the
    Republic of Korea, without regard to its conflict of laws principles.
    8.2 Arbitration: Any disputes, controversies, or claims arising out of or relating to this Agreement,
    including its existence, validity, interpretation, performance, breach, or termination, shall be referred
    to and finally resolved by arbitration administered by the Korean Commercial Arbitration Board (KCAB) in
    accordance with the International Arbitration Rules of the Korean Commercial Arbitration Board in force at
    the time of the commencement of the arbitration. The seat of arbitration shall be Seoul, Republic of Korea.
    The tribunal shall consist of one arbitrator. The language of the arbitration shall be English.

9. Alterations
    9.1 Modifications: The Licensor reserves the right to modify or amend this Agreement at any time, in its
    sole discretion. Any modifications will be effective upon posting the updated Agreement on the Licensor’s
    website or through other means of communication. The Licensee is responsible for reviewing the Agreement
    periodically for changes. Continued use of the Model after any modifications have been made constitutes
    acceptance of the revised Agreement.
    9.2 Entire Agreement: This Agreement constitutes the entire agreement between the Licensee and Licensor
    concerning the subject matter hereof and supersedes all prior or contemporaneous oral or written agreements,
    representations, or understandings. Any terms or conditions of any purchase order or other document
    submitted by the Licensee in connection with the Model that are in addition to, different from, or
    inconsistent with the terms and conditions of this Agreement are not binding on the Licensor and are void.

By downloading, installing, or using the EXAONE AI Model, the Licensee acknowledges that it has read,
understood, and agrees to be bound by the terms and conditions of this Agreement.
```

### Model card: License section (verbatim)

```text
The model is licensed under [EXAONE AI Model License Agreement 1.2 - NC](./LICENSE)
```

## Family `moondream/moondream3`

- Representative repo: https://huggingface.co/moondream/moondream3-preview (26,984 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

### `LICENSE.md` (verbatim)
Source: https://huggingface.co/moondream/moondream3-preview/blob/main/LICENSE.md

```text
| License | Business Source License (BSL 1.1) |
| --- | --- |
| Licensor | M87 Labs, Inc. |
| Licensed Work | “Moondream 3 (Preview)” including Model Weights and any Derivatives (“Derivatives” include fine-tunes, merges, quantizations, weight deltas, and other weight-level modifications or conversions.) |
| Additional Use Grant | You may make production use of the Licensed Work, provided Your use does not include offering the Licensed Work to third parties on a hosted or embedded basis in order to compete with M87 Labs’s paid version(s) of the Licensed Work. For purposes of this license:<br><br>A “competitive offering” is a Product that is offered to third parties on a paid basis, including through paid support arrangements, that significantly overlaps with the capabilities of M87 Labs’s paid version(s) of the Licensed Work. If Your Product is not a competitive offering when You first make it generally available, it will not become a competitive offering later due to M87 Labs releasing a new version of the Licensed Work with additional capabilities. In addition, Products that are not provided on a paid basis are not competitive.<br><br>“Product” means software that is offered to end users to manage in their own environments or offered as a service on a hosted basis.<br><br>“Embedded” means including the source code or executable code from the Licensed Work in a competitive offering. “Embedded” also means packaging the competitive offering in such a way that the Licensed Work must be accessed or downloaded for the competitive offering to operate.<br><br>Hosting or using the Licensed Work(s) for internal purposes within an organization is not considered a competitive offering. M87 Labs considers your organization to include all of your affiliates under common control. |
| Change Date | Two years after the first public release of this version of the Licensed Work |
| Change License | Apache License, Version 2.0 |

For information about alternative licensing arrangements for the Licensed Work, please contact [contact@m87.ai](mailto:contact@m87.ai).

The text of the Business Source License 1.1 follows. License text copyright (c) 2020 MariaDB Corporation Ab, All Rights Reserved. “Business Source License” is a trademark of MariaDB Corporation Ab.

## Terms

The Licensor hereby grants you the right to copy, modify, create derivative works, redistribute, and make non-production use of the Licensed Work. The Licensor may make an Additional Use Grant, above, permitting limited production use.

Effective on the Change Date, or the fourth anniversary of the first publicly available distribution of a specific version of the Licensed Work under this License, whichever comes first, the Licensor hereby grants you rights under the terms of the Change License, and the rights granted in the paragraph above terminate.

If your use of the Licensed Work does not comply with the requirements currently in effect as described in this License, you must purchase a commercial license from the Licensor, its affiliated entities, or authorized resellers, or you must refrain from using the Licensed Work.

All copies of the original and modified Licensed Work, and derivative works of the Licensed Work, are subject to this License. This License applies separately for each version of the Licensed Work and the Change Date may vary for each version of the Licensed Work released by Licensor.

You must conspicuously display this License on each original or modified copy of the Licensed Work. If you receive the Licensed Work in original or modified form from a third party, the terms and conditions set forth in this License apply to your use of that work.

Any use of the Licensed Work in violation of this License will automatically terminate your rights under this License for the current and all other versions of the Licensed Work.

This License does not grant you any right in any trademark or logo of Licensor or its affiliates (provided that you may use a trademark or logo of Licensor as expressly required by this License).TO THE EXTENT PERMITTED BY APPLICABLE LAW, THE LICENSED WORK IS PROVIDED ON AN “AS IS” BASIS. LICENSOR HEREBY DISCLAIMS ALL WARRANTIES AND CONDITIONS, EXPRESS OR IMPLIED, INCLUDING (WITHOUT LIMITATION) WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE, NON-INFRINGEMENT, AND TITLE.

```

## Family `goldhub/ruach-studio-models-v2`

- Representative repo: https://huggingface.co/goldhub/Ruach_Studio_Models_v2 (26,879 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: LICENSE.md
- Gated: no

### `LICENSE` (verbatim)
Source: https://huggingface.co/goldhub/Ruach_Studio_Models_v2/blob/main/LICENSE

```text
YuE2 model-weight license

The YuE2-3B, YuE2-Vae and YuE2-Vae-legacy checkpoint weights are
licensed under Creative Commons Attribution-NonCommercial 4.0 International
(CC BY-NC 4.0): https://creativecommons.org/licenses/by-nc/4.0/

Scope: the YuE2 checkpoint weights in model.safetensors, or the corresponding
models/<model-name>/model.safetensors files in the inference kit.
For attribution, identify YuE2, the model name and its source repository:
https://huggingface.co/m-a-p/YuE2-3B
https://huggingface.co/m-a-p/YuE2-Vae
https://huggingface.co/m-a-p/YuE2-Vae-legacy

This weight license does not replace separately applicable licenses for code,
text tokenization files, evaluation assets or other bundled material.
Third-party source notices and their original license texts are preserved in
THIRD_PARTY_NOTICES.md and licenses/.

The official license text follows without modification.
Source: https://creativecommons.org/licenses/by-nc/4.0/legalcode.txt

Attribution-NonCommercial 4.0 International

=======================================================================

Creative Commons Corporation ("Creative Commons") is not a law firm and
does not provide legal services or legal advice. Distribution of
Creative Commons public licenses does not create a lawyer-client or
other relationship. Creative Commons makes its licenses and related
information available on an "as-is" basis. Creative Commons gives no
warranties regarding its licenses, any material licensed under their
terms and conditions, or any related information. Creative Commons
disclaims all liability for damages resulting from their use to the
fullest extent possible.

Using Creative Commons Public Licenses

Creative Commons public licenses provide a standard set of terms and
conditions that creators and other rights holders may use to share
original works of authorship and other material subject to copyright
and certain other rights specified in the public license below. The
following considerations are for informational purposes only, are not
exhaustive, and do not form part of our licenses.

     Considerations for licensors: Our public licenses are
     intended for use by those authorized to give the public
     permission to use material in ways otherwise restricted by
     copyright and certain other rights. Our licenses are
     irrevocable. Licensors should read and understand the terms
     and conditions of the license they choose before applying it.
     Licensors should also secure all rights necessary before
     applying our licenses so that the public can reuse the
     material as expected. Licensors should clearly mark any
     material not subject to the license. This includes other CC-
     licensed material, or material used under an exception or
     limitation to copyright. More considerations for licensors:
    wiki.creativecommons.org/Considerations_for_licensors

     Considerations for the public: By using one of our public
     licenses, a licensor grants the public permission to use the
     licensed material under specified terms and conditions. If
     the licensor's permission is not necessary for any reason--for
     example, because of any applicable exception or limitation to
     copyright--then that use is not regulated by the license. Our
     licenses grant only permissions under copyright and certain
     other rights that a licensor has authority to grant. Use of
     the licensed material may still be restricted for other
     reasons, including because others have copyright or other
     rights in the material. A licensor may make special requests,
     such as asking that all changes be marked or described.
     Although not required by our licenses, you are encouraged to
     respect those requests where reasonable. More considerations
     for the public:
    wiki.creativecommons.org/Considerations_for_licensees

=======================================================================

Creative Commons Attribution-NonCommercial 4.0 International Public
License

By exercising the Licensed Rights (defined below), You accept and agree
to be bound by the terms and conditions of this Creative Commons
Attribution-NonCommercial 4.0 International Public License ("Public
License"). To the extent this Public License may be interpreted as a
contract, You are granted the Licensed Rights in consideration of Your
acceptance of these terms and conditions, and the Licensor grants You
such rights in consideration of benefits the Licensor receives from
making the Licensed Material available under these terms and
conditions.


Section 1 -- Definitions.

  a. Adapted Material means material subject to Copyright and Similar
     Rights that is derived from or based upon the Licensed Material
     and in which the Licensed Material is translated, altered,
     arranged, transformed, or otherwise modified in a manner requiring
     permission under the Copyright and Similar Rights held by the
     Licensor. For purposes of this Public License, where the Licensed
     Material is a musical work, performance, or sound recording,
     Adapted Material is always produced where the Licensed Material is
     synched in timed relation with a moving image.

  b. Adapter's License means the license You apply to Your Copyright
     and Similar Rights in Your contributions to Adapted Material in
     accordance with the terms and conditions of this Public License.

  c. Copyright and Similar Rights means copyright and/or similar rights
     closely related to copyright including, without limitation,
     performance, broadcast, sound recording, and Sui Generis Database
     Rights, without regard to how the rights are labeled or
     categorized. For purposes of this Public License, the rights
     specified in Section 2(b)(1)-(2) are not Copyright and Similar
     Rights.
  d. Effective Technological Measures means those measures that, in the
     absence of proper authority, may not be circumvented under laws
     fulfilling obligations under Article 11 of the WIPO Copyright
     Treaty adopted on December 20, 1996, and/or similar international
     agreements.

  e. Exceptions and Limitations means fair use, fair dealing, and/or
     any other exception or limitation to Copyright and Similar Rights
     that applies to Your use of the Licensed Material.

  f. Licensed Material means the artistic or literary work, database,
     or other material to which the Licensor applied this Public
     License.

  g. Licensed Rights means the rights granted to You subject to the
     terms and conditions of this Public License, which are limited to
     all Copyright and Similar Rights that apply to Your use of the
     Licensed Material and that the Licensor has authority to license.

  h. Licensor means the individual(s) or entity(ies) granting rights
     under this Public License.

  i. NonCommercial means not primarily intended for or directed towards
     commercial advantage or monetary compensation. For purposes of
     this Public License, the exchange of the Licensed Material for
     other material subject to Copyright and Similar Rights by digital
     file-sharing or similar means is NonCommercial provided there is
     no payment of monetary compensation in connection with the
     exchange.

  j. Share means to provide material to the public by any means or
     process that requires permission under the Licensed Rights, such
     as reproduction, public display, public performance, distribution,
     dissemination, communication, or importation, and to make material
     available to the public including in ways that members of the
     public may access the material from a place and at a time
     individually chosen by them.

  k. Sui Generis Database Rights means rights other than copyright
     resulting from Directive 96/9/EC of the European Parliament and of
     the Council of 11 March 1996 on the legal protection of databases,
     as amended and/or succeeded, as well as other essentially
     equivalent rights anywhere in the world.

  l. You means the individual or entity exercising the Licensed Rights
     under this Public License. Your has a corresponding meaning.


Section 2 -- Scope.

  a. License grant.

       1. Subject to the terms and conditions of this Public License,
          the Licensor hereby grants You a worldwide, royalty-free,
          non-sublicensable, non-exclusive, irrevocable license to
          exercise the Licensed Rights in the Licensed Material to:

            a. reproduce and Share the Licensed Material, in whole or
               in part, for NonCommercial purposes only; and

            b. produce, reproduce, and Share Adapted Material for
               NonCommercial purposes only.

       2. Exceptions and Limitations. For the avoidance of doubt, where
          Exceptions and Limitations apply to Your use, this Public
          License does not apply, and You do not need to comply with
          its terms and conditions.

       3. Term. The term of this Public License is specified in Section
          6(a).

       4. Media and formats; technical modifications allowed. The
          Licensor authorizes You to exercise the Licensed Rights in
          all media and formats whether now known or hereafter created,
          and to make technical modifications necessary to do so. The
          Licensor waives and/or agrees not to assert any right or
          authority to forbid You from making technical modifications
          necessary to exercise the Licensed Rights, including
          technical modifications necessary to circumvent Effective
          Technological Measures. For purposes of this Public License,
          simply making modifications authorized by this Section 2(a)
          (4) never produces Adapted Material.

       5. Downstream recipients.

            a. Offer from the Licensor -- Licensed Material. Every
               recipient of the Licensed Material automatically
               receives an offer from the Licensor to exercise the
               Licensed Rights under the terms and conditions of this
               Public License.

            b. No downstream restrictions. You may not offer or impose
               any additional or different terms or conditions on, or
               apply any Effective Technological Measures to, the
               Licensed Material if doing so restricts exercise of the
               Licensed Rights by any recipient of the Licensed
               Material.

       6. No endorsement. Nothing in this Public License constitutes or
          may be construed as permission to assert or imply that You
          are, or that Your use of the Licensed Material is, connected
          with, or sponsored, endorsed, or granted official status by,
          the Licensor or others designated to receive attribution as
          provided in Section 3(a)(1)(A)(i).

  b. Other rights.

       1. Moral rights, such as the right of integrity, are not
          licensed under this Public License, nor are publicity,
          privacy, and/or other similar personality rights; however, to
          the extent possible, the Licensor waives and/or agrees not to
          assert any such rights held by the Licensor to the limited
          extent necessary to allow You to exercise the Licensed
          Rights, but not otherwise.

       2. Patent and trademark rights are not licensed under this
          Public License.

       3. To the extent possible, the Licensor waives any right to
          collect royalties from You for the exercise of the Licensed
          Rights, whether directly or through a collecting society
          under any voluntary or waivable statutory or compulsory
          licensing scheme. In all other cases the Licensor expressly
          reserves any right to collect such royalties, including when
          the Licensed Material is used other than for NonCommercial
          purposes.


Section 3 -- License Conditions.

Your exercise of the Licensed Rights is expressly made subject to the
following conditions.

  a. Attribution.

       1. If You Share the Licensed Material (including in modified
          form), You must:

            a. retain the following if it is supplied by the Licensor
               with the Licensed Material:

                 i. identification of the creator(s) of the Licensed
                    Material and any others designated to receive
                    attribution, in any reasonable manner requested by
                    the Licensor (including by pseudonym if
                    designated);

                ii. a copyright notice;

               iii. a notice that refers to this Public License;

                iv. a notice that refers to the disclaimer of
                    warranties;

                 v. a URI or hyperlink to the Licensed Material to the
                    extent reasonably practicable;

            b. indicate if You modified the Licensed Material and
               retain an indication of any previous modifications; and

            c. indicate the Licensed Material is licensed under this
               Public License, and include the text of, or the URI or
               hyperlink to, this Public License.

       2. You may satisfy the conditions in Section 3(a)(1) in any
          reasonable manner based on the medium, means, and context in
          which You Share the Licensed Material. For example, it may be
          reasonable to satisfy the conditions by providing a URI or
          hyperlink to a resource that includes the required
          information.

       3. If requested by the Licensor, You must remove any of the
          information required by Section 3(a)(1)(A) to the extent
          reasonably practicable.

       4. If You Share Adapted Material You produce, the Adapter's
          License You apply must not prevent recipients of the Adapted
          Material from complying with this Public License.


Section 4 -- Sui Generis Database Rights.

Where the Licensed Rights include Sui Generis Database Rights that
apply to Your use of the Licensed Material:

  a. for the avoidance of doubt, Section 2(a)(1) grants You the right
     to extract, reuse, reproduce, and Share all or a substantial
     portion of the contents of the database for NonCommercial purposes
     only;

  b. if You include all or a substantial portion of the database
     contents in a database in which You have Sui Generis Database
     Rights, then the database in which You have Sui Generis Database
     Rights (but not its individual contents) is Adapted Material; and

  c. You must comply with the conditions in Section 3(a) if You Share
     all or a substantial portion of the contents of the database.

For the avoidance of doubt, this Section 4 supplements and does not
replace Your obligations under this Public License where the Licensed
Rights include other Copyright and Similar Rights.


Section 5 -- Disclaimer of Warranties and Limitation of Liability.

  a. UNLESS OTHERWISE SEPARATELY UNDERTAKEN BY THE LICENSOR, TO THE
     EXTENT POSSIBLE, THE LICENSOR OFFERS THE LICENSED MATERIAL AS-IS
     AND AS-AVAILABLE, AND MAKES NO REPRESENTATIONS OR WARRANTIES OF
     ANY KIND CONCERNING THE LICENSED MATERIAL, WHETHER EXPRESS,
     IMPLIED, STATUTORY, OR OTHER. THIS INCLUDES, WITHOUT LIMITATION,
     WARRANTIES OF TITLE, MERCHANTABILITY, FITNESS FOR A PARTICULAR
     PURPOSE, NON-INFRINGEMENT, ABSENCE OF LATENT OR OTHER DEFECTS,
     ACCURACY, OR THE PRESENCE OR ABSENCE OF ERRORS, WHETHER OR NOT
     KNOWN OR DISCOVERABLE. WHERE DISCLAIMERS OF WARRANTIES ARE NOT
     ALLOWED IN FULL OR IN PART, THIS DISCLAIMER MAY NOT APPLY TO YOU.

  b. TO THE EXTENT POSSIBLE, IN NO EVENT WILL THE LICENSOR BE LIABLE
     TO YOU ON ANY LEGAL THEORY (INCLUDING, WITHOUT LIMITATION,
     NEGLIGENCE) OR OTHERWISE FOR ANY DIRECT, SPECIAL, INDIRECT,
     INCIDENTAL, CONSEQUENTIAL, PUNITIVE, EXEMPLARY, OR OTHER LOSSES,
     COSTS, EXPENSES, OR DAMAGES ARISING OUT OF THIS PUBLIC LICENSE OR
     USE OF THE LICENSED MATERIAL, EVEN IF THE LICENSOR HAS BEEN
     ADVISED OF THE POSSIBILITY OF SUCH LOSSES, COSTS, EXPENSES, OR
     DAMAGES. WHERE A LIMITATION OF LIABILITY IS NOT ALLOWED IN FULL OR
     IN PART, THIS LIMITATION MAY NOT APPLY TO YOU.

  c. The disclaimer of warranties and limitation of liability provided
     above shall be interpreted in a manner that, to the extent
     possible, most closely approximates an absolute disclaimer and
     waiver of all liability.


Section 6 -- Term and Termination.

  a. This Public License applies for the term of the Copyright and
     Similar Rights licensed here. However, if You fail to comply with
     this Public License, then Your rights under this Public License
     terminate automatically.

  b. Where Your right to use the Licensed Material has terminated under
     Section 6(a), it reinstates:

       1. automatically as of the date the violation is cured, provided
          it is cured within 30 days of Your discovery of the
          violation; or

       2. upon express reinstatement by the Licensor.

     For the avoidance of doubt, this Section 6(b) does not affect any
     right the Licensor may have to seek remedies for Your violations
     of this Public License.

  c. For the avoidance of doubt, the Licensor may also offer the
     Licensed Material under separate terms or conditions or stop
     distributing the Licensed Material at any time; however, doing so
     will not terminate this Public License.

  d. Sections 1, 5, 6, 7, and 8 survive termination of this Public
     License.


Section 7 -- Other Terms and Conditions.

  a. The Licensor shall not be bound by any additional or different
     terms or conditions communicated by You unless expressly agreed.

  b. Any arrangements, understandings, or agreements regarding the
     Licensed Material not stated herein are separate from and
     independent of the terms and conditions of this Public License.


Section 8 -- Interpretation.

  a. For the avoidance of doubt, this Public License does not, and
     shall not be interpreted to, reduce, limit, restrict, or impose
     conditions on any use of the Licensed Material that could lawfully
     be made without permission under this Public License.

  b. To the extent possible, if any provision of this Public License is
     deemed unenforceable, it shall be automatically reformed to the
     minimum extent necessary to make it enforceable. If the provision
     cannot be reformed, it shall be severed from this Public License
     without affecting the enforceability of the remaining terms and
     conditions.

  c. No term or condition of this Public License will be waived and no
     failure to comply consented to unless expressly agreed to by the
     Licensor.

  d. Nothing in this Public License constitutes or may be interpreted
     as a limitation upon, or waiver of, any privileges and immunities
     that apply to the Licensor or You, including from the legal
     processes of any jurisdiction or authority.

=======================================================================

Creative Commons is not a party to its public
licenses. Notwithstanding, Creative Commons may elect to apply one of
its public licenses to material it publishes and in those instances
will be considered the “Licensor.” The text of the Creative Commons
public licenses is dedicated to the public domain under the CC0 Public
Domain Dedication. Except for the limited purpose of indicating that
material is shared under a Creative Commons public license or as
otherwise permitted by the Creative Commons policies published at
creativecommons.org/policies, Creative Commons does not authorize the
use of the trademark "Creative Commons" or any other trademark or logo
of Creative Commons without its prior written consent including,
without limitation, in connection with any unauthorized modifications
to any of its public licenses or any other arrangements,
understandings, or agreements concerning use of licensed material. For
the avoidance of doubt, this paragraph does not form part of the
public licenses.

Creative Commons may be contacted at creativecommons.org.


```

### `LICENSE.md` (verbatim)
Source: https://huggingface.co/goldhub/Ruach_Studio_Models_v2/blob/main/LICENSE.md

```text
# Licences in goldhub/Ruach_Studio_Models_v2

Every file keeps the licence of its source; taking a file, you accept its licence. Most of this repository is non-commercial; the strictest terms of what you take bind it. Each file's origin and licence: `MANIFEST.tsv`.

| folder | licence | its text |
|---|---|---|
| `models/` | CC BY-NC 4.0: non-commercial, with attribution | [`LICENSE`](LICENSE), as M-A-P publishes it; the code the decoders name: [`THIRD_PARTY_NOTICES.md`](THIRD_PARTY_NOTICES.md) and `licenses/` |
| `loras/` | CC BY-NC 4.0 | [`LICENSE`](LICENSE); sv-billie's own `LICENSE` beside it |
| `checkpoints/comfy/`, `checkpoints/MERT-v2-FullSong/`, `checkpoints/yue2-mothersuperior-realaudio-tokenizer-v4/` (the LoRA Trainer's base) | CC BY-NC 4.0 | `checkpoints/MERT-v2-FullSong/LICENSE`, as m-a-p publishes it; Comfy Org and Mothersuperior publish theirs under the same |
| `whisper/`, `separation/demucs/` | MIT | as their authors publish it (Systran, OpenAI; Meta AI) |
| `universr/` | CC BY 4.0 | as woongzip1 publishes it |
| `checkpoints/Qwen2.5-Omni-7B-GGUF/` | Apache-2.0, as Qwen publishes Qwen2.5-Omni-7B | `checkpoints/Qwen2.5-Omni-7B-GGUF/LICENSE` |
| `artwork/Qwen-Image-2512/` (its parts, the GGUFs, Lightning, the BASE fp8) | Apache-2.0 | as the Qwen team, Unsloth and lightx2v publish it |
| `artwork/Qwen-Image-2512/checkpoints/` (the fine-tunes) | their authors' on Civitai: share and sell | the links in [`README.md`](README.md) |
| `artwork/Qwen-Image-2.1/` | Qwen Research Licence: research and evaluation only (non-commercial) | `artwork/Qwen-Image-2.1/LICENSE` and the `NOTICE` it asks for |
| `artwork/Qwen3-4B-Instruct-2507/`, `artwork/nsfw-filter/` | Apache-2.0 | `artwork/Qwen3-4B-Instruct-2507/LICENSE`; as Falconsai publishes it |
| `artwork/loras/` | each its author's on Civitai: share and sell; Sketch Smudge (prithivMLmods) and Lightning Apache-2.0 | the links in [`README.md`](README.md) |
| `artwork/upscalers/` | each its author's: CC BY 4.0 (Helaman), CC BY-NC-SA 4.0 (Kim2091, Foolhardy), WTFPL (NMKD, Mutin Choler), BSD-3-Clause (Real-ESRGAN), Apache-2.0 (OmniSR), CC0 (Brigadeiro) | `licenses/upscalers/` and each file's line in `MANIFEST.tsv` |
| `models/seedvr2/` | Apache-2.0, as ByteDance Seed publishes SeedVR2 | `models/seedvr2/LICENSE` |
| `models/muscriptor/`, `models/SheetSage2-Refined*`, `models/eagle3/`, `checkpoints/YuE2-Vae*/`, `checkpoints/MERT-v2-30s/`, `checkpoints/SheetSage2/`, `checkpoints/YuE2-hum-to-song/`, `checkpoints/particle-sliders/`, `checkpoints/YuE2-3B/` | CC BY-NC 4.0 (the sliders' loader code MIT) | the `LICENSE` in each folder, as its author publishes it |
| `checkpoints/Qwen2.5-Omni-7B/`, `checkpoints/Qwen2.5-Omni-7B-AWQ/` | Apache-2.0 | the `LICENSE` in each folder |
| `checkpoints/audiobox-aesthetics/` | CC BY 4.0 (Meta) | `licenses/upscalers/CC-BY-4.0.txt` |
| `models/reader/resemble-enhance/` | MIT (Resemble AI) | as Resemble AI publishes it |
| `models/reader/drama-3-gguf/` | Fish Audio Community License 1.0: **Built with Fish Audio** | `models/reader/drama-3-gguf/LICENSE` and `NOTICE` |

The licences speak of the weights, not of what is made with them.

```

