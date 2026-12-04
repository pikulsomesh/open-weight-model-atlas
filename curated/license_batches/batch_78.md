# License batch 78 (2026-12-04)

> For each model family below, classify into tiers A-E per 03_license_tiers.md (strict policy: debatable cases take the more conservative tier with a treatment_note). For each, output YAML: family, license_name, tier, conditions (list: mau_cap, attribution, naming_restriction, aup, maas_restriction, region_exclusion, output_use_restriction, copyleft_scope, non_commercial), the verbatim clause (<= 2 sentences) driving each condition, effective use-case verdicts (internal_tool, saas, on_device, finetune_redistribute, api_resale: allowed / conditional / prohibited / unclear), treatment_note, and confidence. Mark anything ambiguous E.

## Family `nvidia/nv-reason-cxr`

- Representative repo: https://huggingface.co/nvidia/NV-Reason-CXR-3B (2,568 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: LICENSE
- Gated: no

### `LICENSE` (verbatim)
Source: https://huggingface.co/nvidia/NV-Reason-CXR-3B/blob/main/LICENSE

```text
NVIDIA OneWay Noncommercial License Release Date: [Mar 22, 2022]


1. Definitions

“Licensor” means any person or entity that distributes its Work.
“Work” means (a) the original work of authorship made available under this license, which may include software, documentation, or other files, and (b) any additions to or derivative works  thereof  that are made available under this license.
The terms “reproduce,” “reproduction,” “derivative works,” and “distribution” have the meaning as provided under U.S. copyright law; provided, however, that for the purposes of this license, derivative works shall not include works that remain separable from, or merely link (or bind by name) to the interfaces of, the Work.
Works are “made available” under this license by including in or with the Work either (a) a copyright notice referencing the applicability of this license to the Work, or (b) a copy of this license.

2. License Grant

2.1 Copyright Grant. Subject to the terms and conditions of this license, each Licensor grants to you a perpetual, worldwide, non-exclusive, royalty-free, copyright license to use, reproduce, prepare derivative works of, publicly display, publicly perform, sublicense and distribute its Work and any resulting derivative works in any form.

3. Limitations

3.1 Redistribution. You may reproduce or distribute the Work only if (a) you do so under this license, (b) you include a complete copy of this license with your distribution, and (c) you retain without modification any copyright, patent, trademark, or attribution notices that are present in the Work.

3.2 Derivative Works. You may specify that additional or different terms apply to the use, reproduction, and distribution of your derivative works of the Work (“Your Terms”) only if (a) Your Terms provide that the use limitation in Section 3.3 applies to your derivative works, and (b) you identify the specific derivative works that are subject to Your Terms. Notwithstanding Your Terms, this license (including the redistribution requirements in Section 3.1) will continue to apply to the Work itself.

3.3 Use Limitation. The Work and any derivative works thereof only may be used or intended for use non-commercially. Notwithstanding the foregoing, NVIDIA Corporation and its affiliates may use the Work and any derivative works commercially. As used herein, “non-commercially” means for research or educational evaluation purposes only.

3.4 Patent Claims. If you bring or threaten to bring a patent claim against any Licensor (including any claim, cross-claim or counterclaim in a lawsuit) to enforce any patents that you allege are infringed by any Work, then your rights under this license from such Licensor (including the grant in Section 2.1) will terminate immediately.

3.5 Trademarks. This license does not grant any rights to use any Licensor’s or its affiliates’ names, logos, or trademarks, except as necessary to reproduce the notices described in this license.

3.6 Termination. If you violate any term of this license, then your rights under this license (including the grant in Section 2.1) will terminate immediately.

4. Disclaimer of Warranty.

THE WORK IS PROVIDED “AS IS” WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, EITHER EXPRESS OR IMPLIED, INCLUDING WARRANTIES OR CONDITIONS OF 
MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE, TITLE OR NON-INFRINGEMENT. YOU BEAR THE RISK OF UNDERTAKING ANY ACTIVITIES UNDER THIS LICENSE. 

5. Limitation of Liability.

EXCEPT AS PROHIBITED BY APPLICABLE LAW, IN NO EVENT AND UNDER NO LEGAL THEORY, WHETHER IN TORT (INCLUDING NEGLIGENCE), CONTRACT, OR OTHERWISE SHALL ANY LICENSOR BE LIABLE TO YOU FOR DAMAGES, INCLUDING ANY DIRECT, INDIRECT, SPECIAL, INCIDENTAL, OR CONSEQUENTIAL DAMAGES ARISING OUT OF OR RELATED TO THIS LICENSE, THE USE OR INABILITY TO USE THE WORK (INCLUDING BUT NOT LIMITED TO LOSS OF GOODWILL, BUSINESS INTERRUPTION, LOST PROFITS OR DATA, COMPUTER FAILURE OR MALFUNCTION, OR ANY OTHER DAMAGES OR LOSSES), EVEN IF THE LICENSOR HAS BEEN ADVISED OF THE POSSIBILITY OF SUCH DAMAGES.


6. Additional Information:

“Built with Qwen”. Notice: Qwen is licensed under the Qwen RESEARCH LICENSE AGREEMENT, Copyright (c) Alibaba Cloud. All Rights Reserved. https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct/blob/main/LICENSE
```

### Model card: License section (verbatim)

```text
NVIDIA OneWay Non-Commercial License for academic research purposes
```

## Family `ai-sage/gigachat4`

- Representative repo: https://huggingface.co/ai-sage/GigaChat4-37B-A4B-bf16 (1,621 downloads)
- Other repos: ai-sage/GigaChat4-708B-A41B-bf16
- HF license tags in family: mit, other
- Current atlas tier (pre-audit): A, E
- Card license_link: https://huggingface.co/ai-sage/GigaChat4-37B-A4B-bf16/blob/main/LICENSE.txt
- Gated: no

### `LICENSE.txt` (verbatim)
Source: https://huggingface.co/ai-sage/GigaChat4-37B-A4B-bf16/blob/main/LICENSE.txt

```text
# Noncommercial License 1.0

Copyright (c) 2026 Giga

## Acceptance

In order to get any license under these terms, you must agree
to them as both strict obligations and conditions to all
your licenses.

## Copyright License

The licensor grants you a copyright license to use, reproduce,
modify, and distribute the software, in whole or in part, and
to create, use, reproduce, modify, and distribute changes and
new works based on the software, solely for permitted purposes
and subject to these terms.

## Modifications and Distribution

For purposes of these terms, "model" means any machine learning
model provided by the licensor as part of the software, including
its weights and checkpoints. "Derivatives" means modified versions
of the model, adapters and other model components derived from it,
and models trained to reproduce or transfer its capabilities using
it as a teacher or its outputs as training data. In the definition
of Derivatives, references to the model also include its Derivatives.
Outputs are not Derivatives merely because the model or a Derivative
generated them.

The permissions above apply to the model and Derivatives.
You agree to use the software, changes and new works based on
the software, and all Derivatives solely for noncommercial
purposes. Using the model or Derivatives to generate outputs
for commercial purposes is prohibited.

When distributing any part of the software, any changes or
new works based on it, or any Derivatives, you must include
a copy of these terms and retain existing copyright and
license notices. Each recipient receives an offer directly
from the licensor to exercise the rights granted under these
terms. You must make the same offer under these terms for
the copyright you hold in your contributions to distributed
changes, new works, and Derivatives, and must not grant
permissions for those materials that conflict with these
terms. All other terms remain applicable.

## Patent License

Subject to these terms, the licensor also licenses you, for
permitted purposes, under any patent claims it is authorized
to license, now or in the future, that would be infringed by
your use of the software. This patent license is subject to
the Patent Defense section below.

## Noncommercial Purposes

A noncommercial purpose is one that is not primarily intended
for or directed toward commercial advantage or monetary
compensation. Any noncommercial purpose is a permitted purpose.

Whether a use is noncommercial depends on its purpose, not
solely on whether access is free or on the legal form of the
user. Individuals and organizations may exercise the rights
granted under these terms only for noncommercial purposes.
Research, experimentation, and testing must also satisfy this
definition.

## Personal Uses

Personal use for research, experiment, and testing for
the benefit of public knowledge, personal study, private
entertainment, hobby projects, amateur pursuits, or religious
observance, without any anticipated commercial application,
is use for a permitted purpose.

## Fair Use

You may have "fair use" rights for the software under the
law. These terms do not limit them.

## No Other Rights

These terms do not allow you to sublicense or transfer any of
your licenses to anyone else, or prevent the licensor from
granting licenses to anyone else. These terms do not imply
any other licenses.

## Patent Defense

If you make any written claim that the software infringes or
contributes to infringement of any patent, your patent license
for the software granted under these terms ends immediately. If
your company makes such a claim, your patent license ends
immediately for work on behalf of your company.

## Violations

The first time you are notified in writing that you have
violated any of these terms, or done anything with the software
not covered by your licenses, your licenses can nonetheless
continue if you come into full compliance with these terms,
and take practical steps to correct past violations, within
10 days of receiving notice.  Otherwise, all your licenses
end immediately.

## No Liability

***As far as the law allows, the software comes as is, without
any warranty or condition, and the licensor will not be liable
to you for any damages arising out of these terms or the use
or nature of the software, under any kind of legal claim.***

## Definitions

The **licensor** is the individual or entity offering these
terms.

The **software** means the materials the licensor makes
available under these terms, including the model, weights,
checkpoints, source code, tokenizers, configuration files,
chat templates, and accompanying documentation. Materials
expressly identified as governed by separate license terms
remain subject to those separate terms.

**You** refers to the individual or legal entity agreeing to
these terms.

**Your company** means any legal entity, sole proprietorship,
or other organization on whose behalf you exercise rights
under these terms, including you if you are an entity, and
any organization that controls, is controlled by, or is under
common control with it. **Control** means the direct or indirect
power to direct an organization's management or policies,
through ownership, voting rights, contract, or otherwise.

**Your licenses** are all the licenses granted to you for the
software under these terms.

**Use** means anything you do with the software requiring one
of your licenses.

```

### Model card: License section (verbatim)

```text
GigaChat 4 37B-A4B is released under the [Noncommercial License 1.0](LICENSE.txt).
```

## Family `stabilityai/japanese-stablelm`

- Representative repo: https://huggingface.co/stabilityai/japanese-stablelm-base-beta-7b (848 downloads)
- Other repos: stabilityai/japanese-stablelm-instruct-beta-7b, stabilityai/japanese-stablelm-instruct-ja_vocab-beta-7b
- HF license tags in family: llama2
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `yellow-ai-nlp/komodo`

- Representative repo: https://huggingface.co/Yellow-AI-NLP/komodo-7b-base (2,472 downloads)
- Other repos: none
- HF license tags in family: llama2
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: yes

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `bodhan-ai/indic-speak`

- Representative repo: https://huggingface.co/bodhan-ai/indic-speak (2,464 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: yes

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `facebook/kernelllm`

- Representative repo: https://huggingface.co/facebook/KernelLLM (2,447 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

### `LICENSE.pdf` (verbatim, truncated)
Source: https://huggingface.co/facebook/KernelLLM/blob/main/LICENSE.pdf

```text
%PDF-1.4
%����
1 0 obj
<</Title (KernelLLM License )
/Producer (Skia/PDF m136 Google Docs Renderer)>>
endobj
3 0 obj
<</ca 1
/BM /Normal>>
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
/Rect [171.48747 583.03711 173.97252 596.46484]
/A <</Type /Action
/S /URI
/URI (https://llama.meta.com/get-started/)>>
/StructParent 100000>>
endobj
10 0 obj
<</Type /Annot
/Subtype /Link
/F 4
/Border [0 0 0]
/Rect [452.1796 444.06006 454.66467 457.48779]
/A <</Type /Action
/S /URI
/URI (https://llama.meta.com/llama-downloads)>>
/StructParent 100001>>
endobj
11 0 obj
<</Filter /FlateDecode
/Length 11237>> stream
x��}�,7r����'EF�
h4:��0����{a{��>�~��]��dT�LV��hh�]]�{���b��g��L/��o����������/���?����?��_>��7��/��|�lx�Ƈ����O����(Dz��K�����O���O��o�o�W�����69e��K �B����X./d��|2��a�9��J9�%x�!>������]������X�x�,&3���������F�ۈ�K�]��������ۆ1�K����1ې�#k���=ù�p�����<��Y|�g<��O���GH�.)\��wq��{�~�G�j���pp���"-ѹpFxagY�S�������'�B�6^%�0^�v��f���uD���#1��-�=��۷�y��p68����<��ъ]˛��Z/�p�b7�l$�xv���1xj�r׀N6X����A�L|<�,�#��]"&�X��B�m�E�KXl`�'�x��!τW���'ƻ���=��Eo1�_��������R��@ֶ������?r����T3[�%ͬ�<�l#���q�=}<�*vr��̓y&hn���~%a�,]��j}<�p��D,��bG΁͵��r:��׸��BǇ�XgN��~!i� v�~��Ot"��EbZ�]����l��LޓI��,A�29����z��0�<z�}#%!��y�	5��xao�� ڊI�B�0u�$nw����1�p2<ޅ���2m���[Ly97H�A2�փ�)�XO����|��B�R^/^;�8$�Ib48��_�{�.�������8���q�����ɾ���∱
Ʊ���_~�7�6T�����O��/?����>E�,�h�>p��hYd�ٽ����<�Q��������S>'�_?����n�Y? S�v^�v��߇v$@&d���K#E6��w���U����o0㒵l�v!�[���aOip����ۚ�sЃ`ۛP�t+ɴ�d���>�/o;��)6ђ�������h��[�s�R�f3�_���{�� �k�]�6).��(1�'`4���3�e.A��љ��4R�h������YCK�Y�ͫ�-�#�`7N_%��3�xh||Rq�,v���I�$�rf|�bʻ#c� ��mx�_��O"�/���+�s�b?xͽ�=ѥ-c�����X������~�o�o��B?���\d�O!�N۶��&X��WV�c���������ޘ��{��\�N�/Wfm)�ݤ���e��@����%�f#��_-�i !`�6��K7Bb���@��%��K�W~[���vs¿ҥ�"�"'.�i���I�B������per�����&ylZ��yh�<�E�@��*X�$�%k�k^_��7�ۜ����*�]qַ���,����@"/I�?��`\ӽS(�O��&+3�Lp���{����^�j	�=ދ�te��,���������m��|����4ʢue�k]vڪ��n�Vլ��_�'�N�B�<U�턵���٧���{i]�4����Ҽe1tؐCܞ���a0ZH�韙:ꂏ�ʞ�hF�ټ����Јf�R\�^qK����6�ش�p�rY�!�yw�<_�ē#Ѭ��y��Kss����<A� ���mW��d�`�[�X�ߚ�'V���Lٞ���Gp�pf	����t�n���Y��$�'CIN��y��9.6�T<�~f�~�=4x�w����[�N�2�[��bG�0؀�=l�Y��L^$9�5)m���1�0T�7�����v�tݩ�%�w�]�����(^~�;H4��3�T������<� Jc�P������ᗄ3�{�3t�\\:]l,��ۛ��A�t�a�S�|��g��l3�Q�`�Y�_C�a�r�n��=R���k��^� q���7�z�����9�P
�"C������$���~���~�9^�9���m�O9�Q�^8��G���0H��}�y�ٰ�o�(a��7S!<lc/ʙ�g�>7+[�go L�B��?� ����)�*�5ޙ��$����?����f|�N�ۊ��T��R&o׭�T4�v�~�� -qJ1T�XI
k��Z�O�Ry�5��S�ɚ�aX��7�5[A�f1�Kߩ΍g��t�E��.@�L	r<R~��l%Ʀ��+�$Z�7pv���=d���5�}$�:6�wڙ:����Ҧ"�BSETw�z��������f��������ޯ{ț�����(�ֲ}�o��Zɡ�n���֭}���u���A"���ty�`Y�F�Vۆ�[�c��)��ϛ�T�)tϔ�-�ޱz܍�bE������"c�<�vz�;���]�.e`K-.�"!I��jLA����p~�8��JtnD~����R7����n�{�I ��}p��|�P�	O�UP�@�	��H([��>������S6&���n���G~�δ/�y��xW-��=a�}��}�����czC�*|�%Z)%��6�n�x�.�7$�"�yWw�tQ
R�J�+�ĥ��h��%�mC�q����Y2k�ɻ���?��"mˋ�L�BM��2
���!�W�&��6V\����sC�3h�W�w�jx�dC��/�?�}!�N%�U���!��԰K�>���%�f�ǫ����S����x/�j ���Ϳ�R-��Sb�M�p��2TQ�[��]�r����R�*�z��e$��j�X]�)��Z���G����Z��<|���jID���!sQ�:���q|�w�J	��>�yR�鲭z���:�k��!���p�

��3�nSOo����T�q�� ��x�)�|���\Ʀ�~RKv	�Ӗ�7 
&r�G��ͤ$���P�	.�I�%ɡ1I�uR���r��<��u\�L~�R��]J��Xd���=�,��A���5SʘSYB��f��[U��mU��ڊ��{&_3�w���-��d&�(g(x�ϻ�,pM�:!�k��������ݱ'����/�dD�,�}�G}╺��ӓ�z����떠z.[m���*4#ClvJ�-ώbI ��8��"�x*����X���!7���c�x����AK�![�#�@���3v�.�w]�sQr�rQl����s���USk~;I��%d��g��9VҶ���v�ݹp�fzA���XE*��m�(��N�،�JP(����"��.���zR���f�+����e�5}jY�F����]v��}=��g�f���t��ig{���� +�x���ՙJn|�jp��E��$��I^x+A���"c5��[ߟ>`:�_�J�J��sgp����y~+=a[>����jKk"���J��.(P�FQ��l�7.��m>�C��M�O;(�H�>K�R�ԟyڏ87�6$�w�����Ii�,a���<ꔱ�c�7�f�⽱��\e�^�)F����+�IX�G˫w�.IL�A�_����rS+�jz)Eڥ&C�3vo�V�d���%܍A��}0����u���t}�c�x����4��V�bxNК�,��rOc��̉m�x���w�(ƈO���8)@�ǽ�R���H�ᘚ����ӳ�5���

�ގ�Ks�_�8��o*���7�6i����zΕK0�	>K+����c޴��
���
,E��v>�����ea�	x�l���Qrh3���ehZ殙Ʒ4��I�H�Y�I3�ȫ[~�.xI*X�e�vt�l�i�aQhŭR_�V��ެMzpR��!�W�}�X��Ӽ��'`��}
�{BeȚ�-T������N�N��̮ɋ�j7��`� Eԟ��z͝�3sX��
�Ie�-�kL��/�Ц�)�g}���G�W�L���l�D�H�Ŝ��R5���H�	��|�l��N�T�i�qk�x�6H�MT�8,�q���$,Dk*�}#��s�W�S��T�"}@��%9��U�[��T��t��pM}���Y�����r��}4���͂�j�Ik�$p.:�h[���h.�JU����*i��2�x	lk�B��Z�$%�����+5�DUH��T��0ې���]�I��[���U�	
�⭷�>���v�kRO���K~�<��5��;g�ҍ5�P�7��1+i���&Γ�N��I�VM{���Y�6�NIC1���N�B����Y\�n�P'���v:�҆�`�V�n4����C�\.���!=��aM+��A/Xn�n�E6e��ҭ�ƙ|[%��6���wғ������f���Í�,�z��A����5��߰�������Ɔ�~����A�L�YۓD7�\9�ԯ^G�	�Jf�]`:�ŋ�P�&���Ń��y�b�����@Q�x����!�Ob֢�9@HT(^x�O1n�.�˪�,�:iG��f��<[S�H�Oi��[L���S��*�~���O��䍔���M�(Lɰ�b�sGkY�/��HԖ;�S=1��R�=k�ٮew5V<Y�b'��&��x�ݺ��Vő��tg�H�Y��T8J���Ж(W\�'l����;�8�-0I#��A;�Jj������!RhOS!�ED��#��`Â �.,��:
��F�C�0�=�M�!�a�V��=����~��h*>�����uo�T(	�=Cږ΍�,ļ`3��^�'�*���7��@��f%��:�����\��0�m��B	�1Zߐ
�
R=1�7~�4��Yb � �%J����,Q��lr���S9�բLZq�L��� �_�JԻ�F���05�]�z�d/n!�2����L^u�q���q�b�E~�%�����d�z���l�ê�y��l$-��
�{��v����Ͻ�C��o08&{�Ï>Nh��\X|4�	�|v�:�%��i��½պR��_��~c`9���H��5��G�7���Tť��}.�=9��0+��
��U����(��V���-�.�h���0�݂�u��J~[��&8�~�k?@i���pa��at�Ҟ�yp���ay�
�����55�O�r*���Y�ִ2uhy�B�?9�FA���lwV5:LVL�V�s���dR
�Pu4�1��|f�%�+�"6:oj��ߐ��\����Zy��64��T鯪��R�U���|�pu5u�92Y�p�J��IYc�T��?�`�RR�R�w���U��K����0�Hr��Zn�8\,N�ҿ�� a/��4��58��R��m{�c�I���DUG��b�\aOׄ[iv�÷���GL�}γ)��QfR�[L<���(��L'��j�G3�jT���1�E-~�R�@ޓ��j���I�!t�i>�6��5ܸ�N=�뷄�3�Z�@mܣئ���m^��!|ݡh�1�w� 5ߌ�N����n���q@��!��U��J	[x}ɮ�����O±��v�qJ�B�pzd�"�B��v�=lR5ݺ-T��<!���5a����S��A;�Q��e�_��9������5�M��;�h�d��X݁��Y����O��6l�~�&�-�҃�H��κx��;	�Q*BiE��@w�9�"����G뜴�7��M�����G'��X���b�v�YH!��B�ЙZ�!�7��`G;��,Y�:&q���G��?�|�I�?�|����<ĥb_{O�G�z�{:�}4��d`�Ŕg�r��&��4|͒��1���:L|�}��x����q��5�j�#[�k�9&�k�mp(��t~L��R.��7[�.	�C���%�(�)H}`�Qk�D�UH4����:�/�S�Uor?ࢦT��S��-]o킘~3�V�?>Ϗ|�3��(��)ί����7ك�+�|�g>����_�	*��%���6�z�g���q�l#SE�4,T��Ӹ�,ōy0
('?�z1�Q�{��IG/o���c)�g:��!x�9X�8�uч�,��DP�.�+�j��U�Hd,�x@Y�(fA]�僿�Y��Z���Me?#�#�7����_:��Hv���J�	H�/Hn�qZ/({�.0X��i~�եJ�/&�Gϻ�F�vS��(L�9H;�5Qi֪>���묿<�y�9'����d\�I�^좞D�~��~���:@鑕7�ߚd�04{�q�N>A-	*�/檨�4R^k=Ѯ�_�rϕd��jn�EV��oS��E��E�O륣my^�
�:y�銹�&��&O�7����m���)[qVe~8ڙ6I��,�x��2�Uεb��w��#%��Y읃���Y%��dYdC�
���<4rv����f�'��~!c\� ���cLGc��aaP��Iwn���..	FC�G�9�b
�/9�)(��A�#o����.� 3�PҋQ% (8o�|�YlY�tݫ�%t�cA���b-D��$�䉨 �C�M����;)���D��6z(�x�����i��m{|�k57�IZq��]Ʋ��jh��!���Be��0d
�7Q��u�Q�@{�4$�Œ��|����7&�^���v�yn�*����|]�2	0|.���1�^�=�v�0�<������E�z�e� ��5�̵:K�׿	S����V	qr���8[�<c���c�1���U0�T�;}��
���,q/��Pf�$���ɀ�N������d=K;Rn+��o�H.�����#�HnG�M�cn��1��c	�̄�&����X�7�
�7	��1N�i����}��$!�l�_i8_��4����<N�'�<x��� �P���zǧ�&���Nqó�����	Hu�W3r�"������X�Ŝ�7E��S}�ڬ���?��2Np+ y�`[?��Ⳣ�^g�D���i]��ͮ��\P�Rj��i(z��\��@����m��6Ġ[��V�x!� �ŀ�����=V���4�.�0[S��s�r+�]���4ؿ�P��B�����Uʏ�{j1G����X�L��^��'�ڷ���s�T߾} Ŵ)�&Oٔ��α	�b�^���AJ���H�P�Kc��2�;	∭1���n=�!=�Ư}�}�2�EDG�o�҅u��Ԃ��+���2p�+:6�>��mLaR(����Q���~�7�#rz�)���19��(��Q��[��Q&�f
�U�-7�6U((�ha���*e�,�Ŋ;b���F�I��_B���k����Aj�V��h4J�R-�DͶn��u��z��=����hY�b���휃�drb� W��"����1�߶s
����^/Ah.7/ȱ-�<g���p]�*�]H��<8ּ;����v�96P34��l̀�^/�>�0�o�2na�����=$�ܙ�j�bg,��u��;�a�_�ܷ�MY0�s���f��MT��FU�������)��2�Z&�U�U�e\�h�_Lv`"�C�bn�X<�Ma�֊�����d�V�b^�d*�{�7��s����<���2�{OA��u$��=L��"�y�",��+��}'��	�([��ח[���D	6��m�`�2��^����_�uC$�4��C��Sۡ�	hA�hXƖR~7zޓ�o�p�9�0��!���U�nQ#w�8gw�<���0�t�R�� 2��8�A086�P�jk�ޔ�z�$B��}�Cӕ���y.u��J����戏�N=2˚	�֞u��-P� ��	*����kHBL۩~D(v�=3T	7A��?�E�>�2tg(��:/��S<�$���!n�ڟ�Mva��/Up��_��!l����ĚbK�����\(��~� �Dj��V_������qg��8�ė��,-��`�m�m%fj�dLT���H� ��I�`��j�z�����fk)C�@ɀs�($!�7���Le,:wHiTG��ְo���Ǆ2�=oc��m����v�������O�A�W��{�������j�pu�H&S�C�z(��]��Τ�*�Ц"��>��6�������ʴ h�A#]㆟�9�$����e���=2���p��CR�s%E��ɾ�7'_=(gx�X�	�2%T�d�����A���z��8�A�Sv�ŵv�[�
��Sꐂ�dR<�uSvy���|X#m���Ќy�Y���1����F'{'����������*\���Z�>bkxJҫ+�)���6�K�Y���}�, C��mʿ�����u߁�������1���%BIR�����o�'�vxP�܃0���wB�Tqӧd�?�9u��'�VG���,�*E�퍉A����o��M�8֚,Q�[�v�Q�d�6km��W��L^k�f�,X��.�z�qI�DXJqEԝ�,��z15��c70�=WB�����ޔ۳��x�?~�Btw��S�7�>Vmpu��ʊkm�?0�N�Hm�<�?���J/70�_��������������O_~����?��"|��/�uX)Ή����dK�b���_�s���l��~M=�d�kiȍ2o�-kĴ#7�ߓrx��2_�����v�pM�L�Q��P��F�;g�@*�v�����}�3��s�M^��b��T ���ՈGS���P����T�3"a�I8Q*��{
�{��'�8$[=����
��6.�WW݅��0]�n�K%�ܭ5qwZAE�o��<�UIB�)U�<��g����uf�1��[�t,(�|�Q�򐣱#�P:I���� �R�~'���7򗷃t��+��~�����y�MT)�i�ߜ����a�1d��I�k���S�N0*��J�txv��=?��Rl5�h������1��Ӻl'�qB'����Vϒ*`�
�͛�S��=?,��
�å3g%��A���6�9�
���#��:�͕��?���/����4���օ2C��!_���0����75=��bA-�y�1r�7�0��FR�.�� ��=-̫*iA�����NR�����J�6����L����	�G��D����c�ݼr��R��s��}�)�8�NY�$�e��PWu��3���u.��1$5N��*���]q�ªj*aj��O�PI{���P�X9O�n�~����c���mv��}��ɋa�k�����۟�y�o�gK!7Ww�vf!ɞ�P*��<�&���2Z.�|荒SY���r�5D�(E�9xL-9��S�`(��1��<�c>fc�@�6�H���xg��5GGw��E]�"޵Mn��F��l؊2r5�N1a߲s��*e�1U�U=ռI��kq��fi(Ϳ���D������io��M��5W�p3	�"��6�'�?r��M�PmU{����Έ+��̮��s!�'�-���|�ء���ɣ�@����E�m����ʁ�ʐ.a>*{���i7��fzZ���%��=3�'"���I'�p��G��o��~8l�����c25�E�F�k��]*	��F��j��c��
I��K˟,,`��%'�*Н#?�WU�X�}���K[�L?�`в5�?�C3۽_�5��\Wmj�@��5�*��JA}�ޣ�J�"Z��/-���q?ؙ�G����q/�$����yq^�0�?����=��8�C� |8�f؈�k�D�/%פ�੢%�5�/[}���a���K�S�6O��@yX�n>�cX�l��(�%��#�D���[�Pd	��^�M��UV����."
h�*�[,�U�R������x���yI81�ב�p�c��]�Z�5�V��Z�;���E�?�Wfm�^�s�����I(+����u���&
Õ�4��<?�n[�����Z>�����l�A��'J�A��R��G�"'�	�%ιߡ��<��v�F�kc�`�����M��J�5�<-�Ooy���!�����$xQW�n)��ތ��	��9|��L(}��b��;�}��݌]��k;�H1���a�����q<V�C�;��%Z�b^=X�������m?6�Ń�I\ޓ���$/��F��(Ф�Yz����lqʗm�_�� &T�
��8؍�:��z�s�G���ls� 8���%D����	@%��@��S�L(�<�{�����(p��ڍ��kőI�?��&�2���Z��y�.���c��	Ʀ�G������t�CF��[1�6�&����ν����|I�R�B�
[Rm�B�ot�����qCe�{J+<J��P��"�/�ɞ�+��V�����M�����n�ζ��e�x���}��h76{l`�=��� "�gM�Z��tg����7���Π}�.l����W�!�1�v�KWѡ@��Yd�����n+��s������@uh��z_�6�P���uu���&oMǹr�� ���N�J��H{d��{YZ�&���י�t=��l�*�)�~��n�XLȳg�ݝ�j�(}B�H?�%�p���2��M�dK-�~5��/��y�b��e�N���a+�m���(��qM:��Y��J1Ц'��d��Z���	k��	[�i	A0�w��6Wit��6�M|䝽�2��u��\���&�;����߅��}�5���O���I
�v%s����d�;r��K��w���� ��2z�|��R=���AJ�WSvVg��wr,h��J���3��(�˖�V���'w�rkO
�M�R=u*�V�m^Sk���5�NcQR�KP8zXԘ[�"M���7���Z'�eۺmL�!GK�3�����m�~8_��K}�'��C���h�cÐT�^-�9�M�������=��h��v�	��vҥc��O�����m�Χy����U������&�c��a����x'�A�;_��Z�C�M�x�	y�b���&�������o��;�LVQdk Y������z�[|A���E��S���!���	u{[��qA��:oӒ|�Y|����yb��ifW���9�V�f6��1��{i�W5�G�=�6ι�0W���F�:Κz�9��m�����c�u�r�
��ѭtH���w�{_�s��AwN�ES#8 �|f^�f1J>r�P���f��^��(;]�Xl���}�-�B��_s��;N�P2-n~�Pj4メ8�T��WV�O���a��ӳ�C��.FZ�|��*j��&�
�=Ͳ�*
>*+��y��U)�L �i�{�٪)ղU�-[�>W�e�P+��yu������ͬ���ǽ�'��6�dzy�3��h���	��'Mp
endstream
endobj
14 0 obj
<</Filter /FlateDecode
/Length 13645>> stream
x��}َ,7�廾���eq1�
(-՘�f��ހ�az��c���pZ8Ig������{3"͝��v;�Y����R����?��?���O?�?t�����o����O������A>�.~s���������D!y���?��o������3~�/���6���7�M��Qi�d�\.�����O�c��1��⊏��y�z�sH��<��hS!��}��&x��N⻡@�(�^�!��^S6��0ޠ�0�-VF�(T��A%��D2�]�i��8��)�X��5�O��yJ.��R.l8�;�l�+��n��Κ���&�� ,t?�G3|-c}-9s�?O��hO/�q���9�s��N�.����O�$�xF��"0�_8g�1�k���1ʱ���#l0�gzM��DSu�
aս�s��d�y\��pOd�y��ar�؆bqh�t!��S�6��:�r�lB9�>9Z(�
� �v���u��woC�"����&�`n'9g^�\�%7��S�b���d�DP"{	�b���Ty\"��R���5��S��#[ߢ;0}�S0�w�"*�\�\+���
E�Rq	�C7a����aH��Đ`�ЩJ��	zyց97�ϴ�x?���+���%�s��xɂc�%?�h������zt��< �.�VY��ץ~��%��?S	�y0���ܻm�y���Dan7�;����E��̲�^��M']
&�R���c�jӀ�!��e�qs�*,�H,\j�C8զ���� 4S/�\L��F�{����8�N������q,�A��>qc*�v�(\��>� �=�P�O���_�������ۯ���{8�C,^�����B(��/��l������˯��}������J�~�x�F(�B9�6�.n�0���?���?�1۳�N_#������2�����v��p}�� t��%�Y.T�
e#aj�f������lԜ3�������E�;N�\^FȰ$��Q�n�Ģ�){�᧷�2�����6q��u�b6��ru}I܂D;J1m��@"�b��r[�w�ӻ-��Ch���n�`��랳-O��b�{�Z���-V�s��^�;\ �y[����I�פ�]/�2����7��2�A��#E�),,��`C]X�r��|pt�=_��u����Ŏ˰|�OU]5�2��B&[��w-��U��O�P���*Ao�#�)�N����8�l�;;����
�8��5�&��^�	~�?H�t��˲�4���k�"�s�V�njC2D�\�1�!������q����|�^�[��C˰��B{%��<W��g�����S�8vdNP�kD������)`�x���6=��I�Y; ^_<�䂭{
�w��mI�3"�
K��������X�sJ��jgCFn\9n����;q��CM���ɭ�*�,RbE-���/�	���WB�=��)0��b]N�B������T l���]�3����')X��!t�M���L�@)t����ە�I���&n�B1;�;�g2W�b��r�k��ҋ|�x�tT�铷�U 6!�u7����߃�(c	g�+��}�;2���Ώ߸&2��?0C�㲮n�aHR���'n�,��pk�
fW��`��;&	���xG�790M9aBLox�da��x��ic����/�
�/K���C.�9��U�:K��m�Ȍ����1��ë(�'�IHMG
�*�۶H]3?���;b3��u��}.�r�#�!B	!�o��3��;n�&D=.^����>�Qy�����o�c�Ax��A�#$��O����yU�X)�Ҡ��S;]��9�b������5��]TF.����7�s�J�5(�a]�`4ֿ()I �0�a�$Ѷ�$�v�Q/F~�g/U��2�.�C�:�Z��,_KxUʨ�3�%9՗��P���8%$Aݢ�{Hk�>_�3����{q#9�ע\^��w� j1�˒S�0��0�WgjRjf�QI�>�g7$zS��*�w�첃-�uW�RjU���c����3[�$�4���r�K�A�ct�����<<��˦a{�$�i�pE#(̔wq(UE�W���$�,؀��&jT�>l(;�kWF�^�4Ql������A��r]�>65�8.�kR�������t�A_�W�!I��-������h��Cq0�b	��H5��jqrR"I���g!wpD���F@��D�b�i�J�la%I��H����ux�8�>�P��=Md����ۍ��$Q郰�H�"��$BԦ+!W��/Ť"��@����F9o�`��:O�$���^��U*���.��	�%ك�a�_>C$k;.�SXp���:�E�s���t<e��/�nUs��0���P�E��l�4(�Ͻ���|HJ�:k��wn�fA�^~�F�HM�r$Kh[ԓ��d�}�|-�f���2�����/��,�;w�Z��p�6B뗼�����b���.���"}�2\ h��n؅��O��q�ҧ�FItTG�Ju�n�R�cY�{|pM��,E!pv^�)�Coۋw=m//ZB:�^�+ц�^vxݫ�W7����	��2ҾRlx�A�K)A�}/�tL�/I3/�����*J�K)�
H�_~��(����Mi�1\\D���;J�Y��Gd����!�^J�0�������,� ��t�q��&%������$���2�!��0K�#�t9��%�N�M�PNGco����bz��:w�X���/���.\��F�ޗ�YP4�u5�b�f+Z��~��^숚�Ԣ�i�r�A_�EoB7�,��\���#Gߊ����L��V��ۭ�������u_�uZ��n�[�M����"Y) �,�v��]��i4�x�B��!�YU+8%$)H8!p;�;D�p�K�a�����������`w2��.1x�2�T���#��Ƴ�s�J��w襤_UX�{ȁ�ˋl^7%�05�΋��m�D�go�����e����˘��>k����һU�W��:+:)}o��
Q��l�1��`���G���U�\+�5��,����K���C]Ւ���:��ie��]s@e���^WB1��\��U��Y�8}����N)O�	~D��<��K1Z�'b�b�6�E�/iӋ)���� �_�K
V����0�,���E�"F�Y�==o�����V�_w+TM~mSˆTV�u�d��:eg�,�z�A�-�C{������!�ޙB�j?��pi�e����q�����oZ�6��;�w_��[��,���^n6���(��>��_@�!�]}hÖ�d$	�wl��5�sK}�&)�%N�[k*�X�^`����!�ު�2�f�彘ȧ�CGJP�s�吷P*�����yJ�3�)�e0��c8�@?zOwy��̅b9{#�z�d6�\�6V]�d|���I��!F#,�<;d-5�H#�A]�J�<����1C�,��j&e\0)%�"8��2�Z�vJ�Jㄔ�Y�E�t^�$g�������g��9nCY��4��0J�9ߢx~�`YP�V��O�R�֟
��_�*ل\(��jo%���2s��rD񷪟Ϲ[�K���Uk�0��t����L&�ٚ�
�U�� u0M�����1���ꇩ���ᷔ�"�S�����;�W�A��JO���	�x�h���4�������n<D>Gì�D��|v�_i��IK���9�rןw��?�@ug��J�����R"��Qg����֍�w�*˼����~E�~��q�m�Cpej����^T���D<OyO�n;Bt��0*+��3��]z�r�t�d�+bwcW�L����u��pWo��>�p�݋��~Zє�ҎV���h��*�Ww�[�B���N����E��dܤܐ�1.�2�l�Yq�w=Zc����������3x��hl,�+��nJ�ncM����^���LU�3� .�aW���0��q�<�N�(E9yW]��i�=���^���[CN{�{��Y	9�du�0��Ћ!/����Z�(�&$[��!��\f_�F�a��pN��&:��l�P{>���������*� j�~�����[�G|����KY8*/8����o�17r�ZjNEUWC�u�c���5����m����gJ ��h�G�����˞�I��-��Q����0^c�)�]]Ϗ�I�J^�����5W�-��й՝t��
)��y�@��
;���`����1��4]5����}�8��t�����MZ�20�O���>_��D���ɷ���<�g�Vt�:�٤;��O-�P�I%�E�xWuu#��.n�a���EL�����)E�5t���6ζAϿ��7�]�5w��B9�� �&��$f#L�p1ֽz8n��b��cr;hի���ZxB�X?�� s���=��B-4�?f[/�[wdg�}�Qa6�{�����H +mUe�r�@0�H��v�߅G�ǀ(���!A�B��뾛 �#v�QE��	/�?|a�z����91�q�$՚�qpQ���dhJ�o��MM�����B�,М��9N`7A�nt/,x�qB̍��+Nh�ևc1ŰP]�����.��s�;UN�`h���a��Xf�+�Q+�����ͥn�*��'����p�`8�"�k��i3N2نs�-�ELvx��x�����kh��R��C%ܵ vd__���Ql�V1_Ax,8~z�;:�R5�j��Zr޼�ls����*9\K_E�s)a�=����J,g�&2���� �;F��I!� �6Rtѻ��`��V)�e��놧�hU0��Ңx�omh����@q�yiw��͚��rG[ljT�!���&��O�ꍒ��@���	dܲ����[��i�y6�����������)4���T��8J12Wy���� �Pr�գp��1�|�夅�c^�Zi�K�7���K�b�va�N�*�߳�4�2Χ �u��b��$gp�a��U��
�5iWh�ep^/#a`���]c3�d[�j1�]�}�O��&J`�'�s��^�_�e�Y�#���c>�y�Ua.��4���v�9Ν�ԇ*F�e���	�.n�M&��p�� �C�r�\.-(��ͦ]�w�L�t �D�G[e��حH���s͢�_y�r��y̹��,�4��uӚ=("c7$�gz�D�,�@RD	}�ys�n�ŝ�]O|2����غhQ��Jl\���m �LFH�s1�(��O��b��L�V���`:P�(1�>���<0���~�Z���Z:
��Q��R5�|�8):�Hz��WQ` SZv2��r�����t1�҉��]�y|.�6���2�
�H�\�-~�4��[v�RzuN�������P�m`2��2�$\Ov��**�zNs�Nۄ�eK�ɕ�$�}��PUO�}��a/[E��zd��7(ZDMTs��oR*nWa���gz�б����$
�A�%?w�&�VU���S�r��Sj��0>wD������QGo�n6��w�.rX�c��K'����5k�2r�kZ�8G?:!�����_�˺�\6��EK�,�H-�`'p]q�۴/��H��ݾM����~���g���Q���ͧ�[��b{~��D��[�pc�n�9>��Ww�b�D�@�I�MpS��5�7�̙�	��`�˙�2�r��׽Eq�~�h��d\EFz�x��$2!@u	.nAp9I����/z�bqK�m<?��JÓ���&�dB�i�,�
LB� ��g?d����Uke����%�
"ƼW؁�U!u�rl�(�@�W�Rw�Ld�봱��[����k�x�.��U"ǥ�ӶM��������x�F'iy��{-�՞��[�5ي"� "�L7��4X���=��ȤL�KP2�W�Z����sw���<E�o�E���rk���vy|#�}��9�:���Kæ��l�~l�C؞��4/8a�!����U�R�-�'�t�Bv�5:(@jy�5�u*I�r��%(F�6�\�n�'�g�Ά�x�,
%$SE@��>A8̮�+���Sȅ�0�π�O���g2�ʫ��ݔD�����i�'�����|�*8���ȉS�a�����,{��t�L1��V ����,��p+{p&R���:����"���1��}�QZq����Ƅ��?��,\u�� T��������pʵ�z[��tL�V����T��r�ĩ{����=[�C�J`����73��@	v
o��J���ZJ=:x.&!��(���_���*;��*��+��OH��px���ӰL�!c�q��3��UӐ:�뾵LPe�G���FI��410�@)�g��NEట���X�����R��/���d���f����41��?~Xl0W���M@<J���!I�K�q�Ip^<� m�8i!U�6U��K�$:��9~o�&)x�"�߆#̖����f�]����r/w�VC����*�jiDU4C��)�yj".�u��I�v2^�G���ɕl�ӭ��D�\e=���S�ؤ�;,�B6l��"������}�+�|R%�N5� �^R����(��G0�S�&��#��[8��C-����{/��ܢxn�v;��9���f�G��I����n��3�:(=���\�x֬y1�	��pQ��>I������v�)fOVF@�e[�d��y'�6\��m+)-�4�P�P�����g	�;�:eq?@�TJ�Y�m{�n8܊5;�3:h]�3U�$��6Y�24�%�������O=��N�ra,��`'!�x�� �B�r���'����l��K���������)N�NЕ���ٰ�+7֤Ƅ>�^!窊���xk<o�닖$��bq-��3Z�}޾�{L�%؎�Y�pU�\�Z,ѯ;�H�J(��o1� �+��J[���2�f�E{��>
��2���Z8ȏ�TE��s�R#�]�b,Ǎ�8�\ٔ�i�����h9��eG`�;���a+WF����ػ"Ȝ�p�"ϙ$rJM��Y��e��&-O\�l�rC";�
�uHQ�C�7	~�,��BZ��𭄓mQԋ#Uc�1t��)�����l��3��l>$2=L��ڬ�=���Dդ���T9H}�z8�	M��%�.�i��%_����m��2	<��.���3̩��I`����������@ �KK�����]l|�L�Zv!���+:3�\�n��UA'gJ���_Ji\�7��
�y	�������)u���FH28�NVɥ5�aS�[�����D�*�=��>r���+4�OG�}2�Rp4v���l���M�~��G��r�FzI��l���}%-u��~F����N��3&Q�2�\h�w³���s�re_�����q{X-�H�<>	��k'���c��+N$9�Ҡ��	�-HK�g�Z�<���ү\��^�9�Мl��l���G{���ʑ�'Q�s.�u��^:��Q��W�o�,+n �z_�^i�����ʅ:���}�6n��v捴@]������EpD^p�Bh�r���^/�aK�o݁{F�I/�Qm�&�,MХ��ɐ�ɶ���"�a�X>��d(��aV{,���+�snÕ��F�^ˢ�����r�:��I[>*c�����H3�y��!;����5��N�#)՝W�k�
R%�M3l�Rյ;����,��&�riQ�%���`ٲ�`�V!�dp ��S�j�q�pZ���%�#��ú#�2+-����	.^����΅��ׁ����/^΃0�Zx!�I��҂3���TdVG;�.#|����T�}V{�8˘��6�˝[��aYz�|K�W�~�Z&�^!�Iտsݠ!B�
zĲ���9� nz�$�j�Y�d�K�ܺ51��%�Y_Fp�;�	�u�^ڜ�7I����z�/��d�)��X��,��ۼIȭ�F�=6��/��5�:.Tn�Ա6��&�~嘆�2����#(Bl�̝��+ЪŖ
'�Fk��������x ��.o���x��pW7�'��ђ�?"�l�筜++p$bjR���\y�-[�sRk�x�j\���������`��H֠'��z�:]� �X�>8p���š_O��hc^��,��ŝa�I�(�Y�_#�s��敛ƞ�	�q�'}.�ͱ�.�+Bيˏ/?�Y2Q�����{��]oB�"%�"���I1��[��mP��ŭ[�L���GO�er�������3Xk����Wa\���Μ_��eX��w>��i'�sʵ��ڼ�b&�!׏���N$KS;N�u&�\l2��a`HUfj���Vز&8�S��Ğ�8K�_co����743�ئ�E�&���;IE,ZT�&Qq-��9f����_���j{�8���|�.8��[�Iq�֧�~�7٣U��r�םA���-v���@q����L#����l��X��P�5��!�[ q�r#�V� ��Uu���C���d}ժ�g?����sq�4��^0���`���UN�L-Q�b�ZI�cimS턄��S�f����n A=1��o����gY>���UN��
eJ�%�;�zO�xoW?��\�M��։ ��A���N'D��!��:���ч��o��{�z�6r��d��7�.� D�M�*��Nђ��ER�	��@&7H�J9u���Q{xԜ�z�3��]?�P�T��3&bя�X�ˑ2\��.���47F�agc7'xdq��<���o�-�,����b�"��p�#����M��1�Oĸυ	�U�C�p?
Ҫ^[]���60��ڭa��D�����pK;R��[x#�&n���
x��q6Q�UЧ��#e���G9c�e�/(�}XI'_d~�̿����ޤ����L��#��~Ȅ��o���
q~�4\@�z�-+��>�皒^󤢆t�ه4�)���~ZK��?\��#�0���?f��LtY�:}����V6��`4�u����^]���Q��ϙ�ÒN9u���!�r#k(�Xv����w�Wt��]��=7L�X��P*���bQ̿r]�4�3\����I7Y��z�F��Q��6���dv�hm5EQn2���~�@� ^Õy]�uɓE��-��a�C"��S�e�51_a�_7���/���+W��r��|L�J�ރ8	Fxe�O�G!x��sy?
�-qءo��QvW��p�m�}����Ŭ�2O{���C���i=<�b��Q���uهe8���� ƺ�����f�Ҳ)&f*� ����3�8	s;�y����#R�1.�tDmNb�$�aݠ!;�I��S�$c��栗Fi`^�DR�њ�0�fU�,7���Cg$1��Tn*V��<�	ԓa(��`8>�2zw٬k��-��\
u�\-m�lb5����2ɹ�m�jɤ�]� ���A�4a϶�׼߷Z擫��΢!.24��	���Q��Zŷ�1��6Q��a]s�դ�YA86.�C��;-�#@���֝��I��*q�L�~�(/f�qi+���t�DZkE�Q^uh��V&�.#��l�@(_���#�wي����ї���3A�X��Z����x ��Yw�a+uT`�R!(�ϡIPq!t�q|*c(^*�)b���<�e��@&����ů�Ē���"�e���@��������e��;8Q�B��(;�����<�B~'׍b��L�Q;���f�b�����͈-�JN�X��8DP��G��Ǽ!C+=ύ�
���`\�W���� )5g�L�u2�%��NL���?ц�x��Sϕ��i��yv�I�f��JL�j���۠��a��:vg���E���fGo�4��u�a����%�.�|���%�`T���F*��lۅ��S��vi��y���S�c���2yk�9�c�$�@ȋO$	\�6i�D�l���'�5�ȇ?E������ �M�;1Ql���OT�9��՞M���Iʲw�$����	 �Q0��'u�õ���lns�-F�+;�Z?G/A��4���g���Q�m8�])c5V��'�(�e(�R��k�PY_�<�%�yB[�l�be�P�������"I��� �Y�����И���W+���ƅ��Bo���v�/5�X���.	�j�,��0��KCv�D�4�K����fB �S�̄�9b<^�A�lT�����F;��G�/�b^v�e�c�ַ$~�|�Bn�2bx��n)�Ek�Y:�[�ޫ��C�W���.�϶t�O����Z�!tѐ�D�-`�I|%�p^���e�������EP�2�J��Ź]x^��_Vu<�Ͻ-.�[�mRu�Eq�UيdcX���Q$��kQ��\ \hp�ݺ9F��Nl���H&���l��ҥ���U�F��Ic/�*[	Ȳ�R��$�~�4��.-0�>b�C]p�K���h�mp`�io��1�Dd�H,2�l`q�^�7v�����Y��R���(nR/d��@�/�*�q�w)�+8B�@%E�i�`]�aT�����g�
����f��8�ल;�w��6[<�����٧��W58u�����;�}��E ܺ;o�#������N6�	���YJZ=����|�✾�X�ߕ
u�eg!��e<���L�p]�L�a4+��RO��O �<S����a�İ��+��nd�s�P6�à�)���N��n<�d!)(�>C�~ڐ�,����"�bMi�FZ�P������Vz�Z�wP�H���Q)�z�J)Nm��i�0�&z��I	�Q̷IC}| �����
�s��aB�4��L)yI\��}�62�H����+v?n��J�(}���x����mp�.U6���-s�3%:_S�7�P��2'έ�a�G��%� �����2���!����F'學�����SVZ���Ő�ͥ�<C?�Ъ��g�T��}�Q�+�aPU�%d`�4����e��G���U���V���O���(�xȖ����'��^�ki8I1W�64��z�s�TA�!�ޞ���VQ�@OO�LS���6>��.݊�L�(>����I�ѷ*n��_7�	L%q�K`��T#�Q�����hŰ;�	d*��+��E�uY>Vc��HGM������\�Z!zSQ�s����{�]2�R՜�1�s�9�����O���۩EPM �.��Վ�{��Z�Qr�)z�E�ՠx�ƭ�X�g:���TX�ZKe�/-�����9�S��A���4�Ւ���A�g;���7(�,��@_��7���R�9��N�ə���2�#��S�z�3{�QL�y���oI1�q��M�������z�^=�ɐ�댆�N�n>M	�`�Ɣ���E��4��A��8V.�K�&��uY�m[7��{0	�bCz�!�M1V6�X	RkH�/��!9�ĖXY{�`�B�l@��^='�[��+�Z��ΊEQf��&ԶޤmJ�&%��x���������@�n̚ ��"9�����h�g�ٛRZ�~_��[i�����6�4�����X�@/��i�j��/�}�m�!.ʲ]�q�Ѿ_2��Ù��=�ˆl���sc�8��X�)^'�Y�cln�.��Z���$a:g�:>�����5�)�6͹��y�vj��|�ꀇ���J��`~>�+@�W�����'Tp�z�z8��2L6��Ю��O�`<��$7������dCո��m��m����_8�l�!1Z�!#�(^ �y&��[	G�)���$���!��6����Z���YHz�Ϩ�(� ~��
��孞xՖF�*�E�.{\�Iؓ�S�V�#�n��� 8~R'����u�ec��&�g�P[��(�A��]��iqMRާd`IKUʢ%e���*9\5�| ��زiR���� �Su�����=4�aW��������˸'H_%j�c����(�܍1����C��EVF)����
)C�60�d��9��Y_�Y]����z�����<���:�~�"��&�K���D)��lmou�@�FT�:S�۔�[��}*zW����<��*��`��M#��=C�C]��"��9�?���<�a#ΒRl��N�Ѱm\���_���e��{�aW�S�Lԓt�rv��5x6q���TyO�ꕹ��2Yj5�1���ا]1�2�n�����2�.���h��$��؂�.�p����*�x���+���!�k��:�܎�j��@&T]�[Y���lc��'rR�;Q�Ƃ]y�����w�v.Z�g2��+���7�̽�T�'h��ZX>����)�]���g�6	ᒫ:�g�鶞Yv��;h�Tv�v�5D��ڊ����Ĺ�*ʯ��ƛY�P�q�����ުಠ:�XZ{�&��m\.o�^T˱���5/!��䂏�g�� ��Z.HΧN}�qayǸ��;�'��h���	�\ߋ�
H�V��.�k%��m���`�
&];��y���ƹ���<�xF�T�,Ӌ9撦�oPb:si��n�D\�� �K�Ď�3��]Sb�햷+.�k9��|>.�Z�ګ'1�8�FŃ77 ��Z0�v-�_�3d�����M	��JοGWuξ��U�K'��!����]7�d�!����u��=dga��V1+���)6Q#�X�Q�~���ݰw�K�ʙ	���_i.qyY�[3�e�R�)��3��en�'
˺8�\1N�Ao�a �YI��v#ɖ���K�U�9$��V�Ň�ds��egJNE����-s�r�DZ,�t�E��qI`[7~U)�-�.�t2�б��4������>?=\ҹ�U�cm�Ǎ�GԸ�Y���I@���5���ښ{�8"%=[���L�1b�O-S�#BT&Z��?�V�Lu��Ӂ]s1�6���1���T�->���i����f��I5��ĐX�=(�F)O}6�v��gm�M"�]K����N�Z����̊�b��˚���UL'୒�ͱ
�n�psU6�,-�b=��>�o�b�L�j$���ʒzj5���^��|L�0E�Rǿ�գL��VG���y�I�:jc���d�EZ1�_ذ%��[�w�E������m���Ԋ�Әٳ�,H6�$~�@]�hYR,���q��I��cg�2�ZS����5�bJ"�"�E���	$@9yYq�g�ۆ�}����r�9�����К�>� �	�E���AXX�~ݪb��0З�N7g}�-i���A��3��L�[�+�]�R����	l�v�W*��,�e�%(dx��V��:ܕ%QƼ�%�%0�Zo�U���2�9�����Z}:U�X��$�Z:�p��kK�/Vf�������GY���bj���e]�t����W�ɼ�;�]Ҏ��c���>��k+K���5�wRN3\�"���
2�]�[��V��r�/Qq����(
�F��P��0:��}k�Z!��ۈ�EK*2��c�dߕ'����y"���RXU���},�}]R��|��]�����d�K��hI��K1����r�����i8�
endstream
endobj
18 0 obj
<</Filter /FlateDecode
/Length 12063>> stream
x��}�e�n�?E��uEJ� \p�]A�Ѓ_ �=��@��7��>g���K���U��I���Tqi�8�#|���?�#W�������˴����������Oo��o��ß�&|�������@��ҧ���������Q���?��O��������姟>��e!�0~Bti��v�.F(�N����R�b�����+%�RO(;�X#��R��R*�t�1D�1�V�!��2�_8Ys�όW�H8V��wN��|5��%��AH�l�1���F��;_��t��/k������闚��������]��+4�'�w5g���Or�̈́1��E�j��`W�?e{�(��Rf~�ތ>��������a�м�Rx������kb,���n�^��%,��{�Ι�R�|����|�N��wpO� �Qei�C�|i�tY���N���m��ȅ�%hu��r���*|K�se��^�_1B~�C�'��/?������|����~��W6��6����x�<�Sp����oB�G�O���?{�O�����ɳHB�o��~�ů�u���Ԍ�U��>�P�/��Պԅ�563Xz�/6�:�	2K�py���0/��n'��c�����2K��]��#ߎ��.��.��^�%�ۉ���8�v��}޳��(�
```

## Family `mbzuai-paris/nile`

- Representative repo: https://huggingface.co/MBZUAI-Paris/Nile-Chat-4B (2,435 downloads)
- Other repos: none
- HF license tags in family: gemma
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

### `notice.txt` (verbatim)
Source: https://huggingface.co/MBZUAI-Paris/Nile-Chat-4B/blob/main/notice.txt

```text
Gemma is provided under and subject to the Gemma Terms of Use found at ai.google.dev/gemma/terms
```

## Family `shrijanagain/speed2`

- Representative repo: https://huggingface.co/Shrijanagain/SPEED2-V0-0B7-CPT-SFT-fp8cpt (2,403 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `apple/openelm`

- Representative repo: https://huggingface.co/apple/OpenELM-270M (2,397 downloads)
- Other repos: none
- HF license tags in family: apple-amlr
- Current atlas tier (pre-audit): E
- Card license_link: LICENSE
- Gated: no

### `LICENSE` (verbatim)
Source: https://huggingface.co/apple/OpenELM-270M/blob/main/LICENSE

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

## Family `slplab/wav2vec2-large-robust-l2-english-phoneme-recognition`

- Representative repo: https://huggingface.co/slplab/wav2vec2-large-robust-L2-english-phoneme-recognition (2,395 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

