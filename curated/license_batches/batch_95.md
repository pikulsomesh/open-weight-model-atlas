# License batch 95 (2026-12-01)

> For each model family below, classify into tiers A-E per 03_license_tiers.md (strict policy: debatable cases take the more conservative tier with a treatment_note). For each, output YAML: family, license_name, tier, conditions (list: mau_cap, attribution, naming_restriction, aup, maas_restriction, region_exclusion, output_use_restriction, copyleft_scope, non_commercial), the verbatim clause (<= 2 sentences) driving each condition, effective use-case verdicts (internal_tool, saas, on_device, finetune_redistribute, api_resale: allowed / conditional / prohibited / unclear), treatment_note, and confidence. Mark anything ambiguous E.

## Family `openintelligencenet/lfm3-omni`

- Representative repo: https://huggingface.co/OpenIntelligenceNet/LFM3-Omni-2B-Uncensored (1,001 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

### `LICENSE` (verbatim)
Source: https://huggingface.co/OpenIntelligenceNet/LFM3-Omni-2B-Uncensored/blob/main/LICENSE

```text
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

## Family `manprot/mp-01`

- Representative repo: https://huggingface.co/Manprot/MP-01-100M-Preview (1,000 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `abinayam/gpt-2-tamil`

- Representative repo: https://huggingface.co/abinayam/gpt-2-tamil (998 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

### `LICENSE` (verbatim)
Source: https://huggingface.co/abinayam/gpt-2-tamil/blob/main/LICENSE

```text
MIT License

Copyright (c) 2021 Abinaya Mahendiran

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

## Family `ninedaywang/polycoder`

- Representative repo: https://huggingface.co/NinedayWang/PolyCoder-160M (997 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `bingsu/llama`

- Representative repo: https://huggingface.co/Bingsu/llama-190m-arch (996 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `nickmalhotra/projectindus`

- Representative repo: https://huggingface.co/nickmalhotra/ProjectIndus (988 downloads)
- Other repos: none
- HF license tags in family: osl-3.0
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

### `LICENSE_AGREEMENT_ PROJECT_INDUS.docx` (verbatim, truncated)
Source: https://huggingface.co/nickmalhotra/ProjectIndus/blob/main/LICENSE_AGREEMENT_ PROJECT_INDUS.docx

```text
PK     ! �ŷ��  �   [Content_Types].xml �(�                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 ��MO�@��&��f��.x0�P8�qT5��Na�~ew ��N)4FѢ�	���>��N��wk�Ĥ�+� ���J�i�^��z�,K(��;(�
�NO�ϫ )�n�
6CW�'9+R�8:)}��k�� 䛘?��/���a+o�s���;�\�D0�e�ua�U0��R ��S_Rz���:�5i�C:��w&T'?l�h4Q+�E�{a��/}T\y9�ԙ������RKh�+Z�^BJ4sk���
����<�<����p�`�ip�N�xQC3�g��v��?��*�pe ߠ��"5t!�!�*,a�ԙ�'x�H�=:�]܍�*Nu�%�*�@(���'����C'�5x�|�]lЭH+	���'���I��1��������z7��>���Z�
�_��q��#���6F   �� PK     ! �U~�   �   _rels/.rels �(�                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 ��MK1���!̽;�*"��^D�Md�C2��������(�.Ե�3y��3C֛��+�4xW��(A������yX܂JB���Wp����b��#InJ����*�E�b�=[J���M�%���a �B�,o0�f@=a��� n�����o�A��;�N�<��v��"��e�Ө�b�R���1�REF7Z�n���hYȐjy��#1'�<犦��7�����9m�.�����3󭄓�Y�  �� PK     ! ��4��0  ��    word/document.xml�}ks�ʖ��[u�C�k�=I�l��@ʙ�)�#ь-�H�ޓ��,&t Y����q��?�ɬ���N���]�c��Y�޽��o_gy�a��o'�Y�P�	Ʈ�����:m��(����>��dE�������_�Ɓ��Q?&0�}XΝ�N�q<�p~9S:�����AL�3'�������e��Ŧ�d�����Q��m���N�霯�f���	�sgj�1���Cx�$���y��D�&�/��SIϞJ9�U=�H~�D��G3�^6ӎ�S^6��x&�e3I�gj�l�G�4{�����ps�3;�?���~Y�Oa��w���+�����خ��+���3̤�gP�g��z�8�%��d���O����?���'�W���9�{Q�>���H��yH=�c�GSw�����7��$E x�y��\(Ij�X���a3a��'{7��ʋg�%v�X?Qf	�w�+�o^�"�d�+�d>��	����d�sgC�8�[���y���<��BI�����8O�5������c{jGkD����ZO��e`4��>B���f6��f�mX���g̕T�ȣ�[�pjρSΜ�{?�;V�A �	���_�Wv�� �9� ��.������vh� )eC5,I�O�U�I1^U������ƃ�N�MIm�4q}�&�qѠ{��x�#�Z�J���%Q�v��f~��r�����NJÓs���q��qaG�е=�p��Q�o'J�`����~�'���_���Wz��C|q�����$�ǁi�Wf��c>(�"\OK�;��+Z$��hn;�Z�F4|�'ĺ������������\]�en���xՒ�nK�4�x�H�N�P�^�����;�*�ƫ����w�'W�g"
�Z.�3�ЖLQS�;#���1���X� �ڥw&?��Lr)�3��ʠ�$i܄�Q'&=��HA[��49^wIW���]J����[�d@=j��2�~ W��VE"�G��B*��Ei
$��*�n�BUY��E�����Zi
�缓_�P�w�`�|?�Վ��[!*� v����q�H�YD�
+@^m{�Հf[^E�)%������}H)�>�JK���}�@C���EX�- T�� *�Ӛ ��� �-�u0��J���1qa�+P�� �&�p�����?>�?���=��6P�%c$�1�2�(���c���H����$� �\$f,G8�?v�7�,样�8|�������au\ϣu�9C����J�)����ǡM�E�B�~#>���EV�Y0v'+��DL;�+0Q�t�i���<t�Y?�A|���x{F�@B|:v�������W^�V���`���d�*"8�5�Z��̨�<0���7o8s������)p��7��v0I�f���<���Yքݻ�^,6�S:*�bb�̇��2�ҥ�7���О'��������{�qzMH��~���v^*ôz�ިw���UM-U�}��(k]�����o"��������������q�c�@����>�>ޡx��$;���v#(��JG�%���ͪ�*��4����>�~8񶶉�;ON�ovj~,~��q»�9u܉��#��������iD���c�RR}��т|�:dA^���C�n����*�x���G����V�S�D��M��?�)?z��yu�����uC@��`�-���PI;r�Cr�ĿIO��,b RWhf6�j+��o�@���o�,XgՋ:�%+�����:�{������8�p�����r��}G��7�OH�6��]�IO7ڸ�`��8g�,�D��=t>B��C3Z ���+��:BW��-:=r�򜮩�d�0���eUh�r��6,r|�����#�{6���JL#���$X�c��9ad�i��h���AL&�n���"��������f��$mo�cHб�-0��|�t7�S/�
�u�����I'��F�v<j㼰N`?��5��\���{���&ڼӁ�2�������ϧûw�o&^�t�p��<Ɛ��2���d�,;�?��2��%:�(K-I��m�]�H�E�(OG��o�	B����'���T�qG��:�+JO�NR�w�����%B���.��pU�����<��'�}�6T~�U���_g���(�`�4DU9����8���u�a�� I�A�.$B�=�� }���0r���$������4y�+t�R��GM~���M�2���v!���g�P�qAN�4���)�ҝ���O��˪,lm��4%�%o��ɂ_�4[zװ��GuK�D}#;9��N��r ��ͶfB�+(b�u����Mrm��8�����h���(��z`�^Z�|h�Bq���7���=�m�:�T-Ah�e\omI�(��L~��9jGn�um���eZr�ʳ�g���=YE?��HoRb�&���Y]�q{����� 6����n��/|��AL��$^��- ����8�ث���`QfQ�?�jI�춐X�ϼu��S�����@d��x��W�ø�*�P��1V��N'��q�
~�y��EC
�>^8��F�$�.�u�Y�z{V�i�=7� �=���K+�N�Kafa��M�HIR�KSYf]�C��5�|���'׷0����:�0h�hu��j�T��&�7���b�ܽ�c���ǰ���i�����!������v1���xh>?s�F��GG�=��d���en���!Ӛ�0^�K{��9&���T�i�����[k�qP���'��to"���T�� �Eޮg��x��bS-�n����O�izL$K\Q�)o�����|��v̖���Ѳ�4CL�'Dz<zmc���5��7G[�R��e�7���eV��4@��F���>�'���u(Nm%�%� 	�+�Hf�SY�`��=��튮4��=�U�CT��ѵ���.��gQ���49�x}-��T1�F(uUw9�C��nh)��k3�3�jYbǐ��Tz&��R���%>/X��c�tL�y�7����,o�=���5[��Z��ί�c�_$uc�&Hy����z0@�S����w�0�8�H)�����C�|\�s����Ռ|� ƀp���t��\���iU!��	8 �!`F��#��o0�������__:�,�1���s�,ܳ�x@�iH�7�=����d�Or�$���1������fn�����;#�`����*���"�Ť`w)�Ύ}a(^_��ԅ/�)��R������>s��ӋBf*��8��~���Ɵ`�!�C7%�e�1e��K�E��S�⠘���b�k�3�O������G5�.����VzhWͪΧ����|�eNDM�Z"ÿ�����Wp��=�k�bWAoI6NX�4A�7���(�b\�z�����n�ȯ����a�����*IqZ��fLL�j�2��jF tҔg@E����"��]_�m�V_4��Ot� :>U"��Ŝ*eto&�����J�Qm���ǜ����y��f �=������]����4
���.ZcQ}�
���Ƣ�TA�V�i/)��T4ׁ�<*4mG�{�-�2E���^aG�e�@{���������ɟ�����K,��Ύ@F������-�q�v�;�FQچP*��H*�3����7��)��$��V��
̽e��$�s(��TLf�,"J� ���t�f�D�������Zu�A�<f'6�?_�,k���v���=ZػV$*j����<Z����;�!��.;,%�:#�a�X~h���;�f��X�y���<��gU�h�rx�r^ep���o�`D�>v�O�[�MK��y��"W�~F���m7�<�(���6I|�������\�k���b�S�ȦK챺c갖$d9�,����g��J�zbw�_bZbK�V�'2Ъ�Օf����d3S՛���Q�=+��T��]d��/�X��L�����Ƙ�3^�����Y�'"���U���!���gF�<�\�eA-cP�0�Ρ,Qw������Xt���}@22�`��q�<Sx��o.���Y�����\�o�_���L 
s��Y?c	n+<c����c�dB}���2��U�ӳ�7��e��
[A?e��u�R��1���ҵ:�V�R��zGʗX�-���{�Ï^��k�P�gui�Xjh����\�Sh���L�$��w��hi	��V.3P�/bՕ�KVժ�1�H1�"
<^q;1F=���ĉ����hua�iWC�q�;p�5A�c����8/3;`�bG��mjF�݂�K-E�JOI/MS:��Ǥ3�8?�mH/L��``��dU��f;_����u�^?�R�5��Uyf��"�E��Ve�p�9K�,Z�/�_��w�(@7��$i�Ԓh]0�Qx��脷�*USG�-�m����U���evEy˄���Ҧ�S�h��j��lu�gA�h�[3+(��+U�	ե���aĻb$%�0qn�?vcX&UAaP�bD{��y�8���t�E�|�$��O�"Wf:�\�դ�j��흖�A�&�8�R�f�´�՟z�Xm�"v�UI��Yn�;Ռ��s_-S ������P��
���[��>AI��Z[�C��룢�j����ѫb4�ΞfP��Қ˃��^�`����@�eE��W�M�^p��D����k������Q��`j����>���N�7��iH�H6e��@�����^ExD�P,'D��~�{Ŷ����f�&�{���XT|Y|&o�}W\;�ޥ����<�v
�"k�j=
�?*l�6��1�J#M�*�N��*�$��@�}����R>���)�U��D��K��R�hIE���:�|��T�5�5H&��3��qu�)v5�p�%۬=�v��j/X������1�3�g��B��>�K�-����y��
H}z���Џh���~^삢K������o%�3׳�弹Ww>5�xmd$ؒjG��C�[��a8@�s�/~����>����2'u b�GCđ�9!E�(׍��Z���r��ST�.����:��)�j�[��I�,�u990�:�R����`�
��<1�	�y�	,�^�x<Ԩ-p���BuaB��x|ν�{x�֩��d^@��yMKoK
��٥��|�C�ϖiȪ�q�Y�+7�f�VF�����녲�y_�Q��@����M�贩�T\���X^��c`G�^-���� ��'��U��k�v}!�ᵶ�̘5�`A���9��rP��ܘ���?p  V�aVG-�\s ��)ҍ��Y7u�P��E��E���b�d�c��u���FG�[E�I:5!��ȫ1G�I����X+S�Ւ���p{�h������3����[�J�l���fu6.J�M؍|3�g�	��G;�Ք��2�C�3{���w1�?�=`��`�NV,2X��/x_&C��2�/��Y�/ٶp���i��Բ~T�(�+�Ȉ�.�bQ;^�IV� ��zT!+����?e����p1�3Ix|�0���^=��-&9��!Ǻ_9��{Ѫ2����L�U;j�y?��㌕���*X�u���v��ج����+�?QW%�iŐԭpŰ4�-`��Q���*���2�E�5�١ޣB�yL�ڶ�k�Z^q��E�Ό�oۉ���*���9.[n�M�I:�&���s]���l�)u����}A���U���J�B/RWh>�tI~�ۍ�Q�mKn�4��ahGUT�����ճ��JrN���Ze~�ލl��T��3���a��_x6�lC���ΐ�۰Px�ùL�TI������q������3s��i��W�E����V{���V\+�R궭vG����X]��A���Z0HKn˺�%A�h�e-�t���U������W��w�_=���~�~C{��{��e�rUC�ۂ�S�24�l+��9���oC@�s>���!~�̵*J�F�Z<���1Eb�2+^��(>ٕ��%T��<(�<��M\��N�1۵��� t�a�hR>��T� ������h�����R�ݵ_\�r=4֚����.vpƌ�����{���;<|9o	���e�P[�~��S"�xX�K���0_u����V���އ`�՘�V�T�w��S��Ca�cT����ty�޻��R������㱛䅲�l.���U�t�bw���G���T��t���̞譖*�y[�!w���*8�^������9�*��o��?�i����2�-kBGS�e��S�=�������M�4]�OC�Y�=+�]Ò7��1 |����6����oi����?����c�����6��?���̨�cq��]Zݑz����w���-݈�_�q�Mn��8y/2�Dgv�u�Kڟ��3c�1^nh����"fI��;c�i4�L�'F��6�5Py�<�1�6�����i�l$y�p	D���6�ǙG53��<�������^v
��ӎ�K�W������$��x=��-�6����v���'����7h�X�h,�1J�uϧ/�A�NW��)�Px$���Gc�<)}����@���7�&8�6��%"�Дד��2��^LW`��;ϽO*%����~h�<Zl�ww��ؔ+��
 ��d��e��ſ��4���ogx��;�=��� =�t�­	K<�j ߽�9�&�����_�^�ĺ��YGI7*���M4t�+��}�Q�	]��m1�/�/ݎd�@������"�9�G+U��$���j}��v�L5�5���y���� #L�b΂�+,����������u����QA�	r5���N��]�&��b�������G��%֌�@f�10i�R�����?IY4L{��t>嘅�g�6/_�%@��F�U�^��%`�H.�	�z�"�o�U��x��z`��E1fn����z�|��ҹ���"�
��`ݵ�0#ކ�߱�Ѩ|% ���dQ��>]ĶZ�Wܣw	�2M�i��D�O0��QT0�i@Ί�~U��������n�6�V�P+�}����1c�<'�M#ml��28k�dA6X�F�΁��֑~�k6�r
�v��vC�آ��zf	�&Si����9�8`	|ٮהSp$M2��2E�DK�=��Ōt��
N���}+ORP��|D��7;�=��v��2C^{�_]�y���7�/�ޕ9 ��C���s	Q���1X���k]Mb�]������Ç=��c�o���pH��n{� ��D�����Z��$��ťb��5�d��p3��wS�^߸�8���0/k�"Q����K��鍆uѤ���9�i�C���������v�����KX+ ����WD�����{݇Q�D����t�ao� �F�`�����!2_��? ����l��ϛr���]0�V��_�����,����H���6G~�QotisK����JXh�~;������z|��?����Ӽ2��A��i�6�Vo��}��w��h�QO�����vps=4�KHk����6�1�Q�C��M��0�Kvc@F�0��P����*��3��������Ҽ��tws��P&��&�U��_�BD����vd�̓���=��<�Rh��{c��nH�/Le�/@����A�{;J�^Z���+h�����KeYMȈlɲ����d���µ�4c0�D�r�b�3�$���͐���R�O�!� ��ͳ�g��6T�0�x8�צbj]sSK��%��Uz��7l84��1˽���M'w�qWL���d.X�6����b6�MAw�]�ah��7�Ĳ��įX_Np��	�r�/YLɷ���_�A�7��'J��,�:(C
�� 5�&FfPg�$`��0�	 f�����E@�<�;w�I��U3b�������rb�@B@�F}I7�aP̥�\H���>$�1,k5duu��;�=e�uA�u�;�&����-,��E���¡V�}�u&�e?x��
A,0� ���� �h��5R*�Vo�n���U�;r��Ndi���F�$��N���RQ��=
=�bT�J�����R�b���
h�e�Q!��URg�Ȝ,]�R���c�Ie��X�����F"���ȨK�㈂,���,+Y͖��n>�����c��߲ǐumM�2x��zl�d�|6��8`I�)u�w&�녥�'��'��߳2v��F��x���������@I"�of�hG�T��(�C�~����xWWTV��08� ݷ���º�$��}��!����!wᣓ��,�:XHb���e������1J^�h&_�����G��4��K���mR�v�>-X�����R6�NSf1���d��R�,3a�w²#|1�!�/Jވ���jŌ�1�4�h�A"�AٴGz�$E�t���M)>���q0'��y������U~:�!S�@�a�ԕMKފ�T��$��M����ch�z-n�&��/{IHR��d]���*̊*5���v�d����^��������?z��dd�ȕ���7���fY�U�����v.	R�@�">f5�8�o��0�h��-SchW�G�6q�Ɇ��3�5����{�e�������[^c�m��#������ͥ6ࡅ7��ި��I����c���z8��4�(8�1$E<�𕲐����!Bҷ�,Y���q`�8���2"�-�*Z�5�ѧ�C�M$#� �i�:d�z"n�?>�,?0��@C>?���}��e�����q�c,~6p���7�ȇH�"��;�mp�`��S=�^ނ6������45���b}�l�_�2䖕/#`j�il�R���=E/��1U�=ڡ�%�� ���*�Z!H� �a�����O �صGqߜ<q,�í$E$��`Y��.KGa(Z(�۪ޭ�&&K&��P�p��y�B�����ɘ۽�=�(�
��R�t��ب3�4�=X\ꔧ���������� ��}����57��o�-�?   ���\Ys�8�+(��l�+�}�6���ڎ�Ifja��P�
�x�v��A�R��V�������� N�2?K�w'���������5�G<���čP�)>�:��g�7�݉���mƉ�i�BVЊV)狑�}������I�u��US��w'S�*&f����:N��/Q����5�����}�d�[gS*�E��Dwc#���D�J�Ub�aBw`i3-��c�f-�:3]�lH�\>l~�EF�[������s
�3��;�+帙�qlo���0>���		�*"K�M
>�?�he9L�*�0�H��I�ly��8�ؐ�.t%E�/�g-�EF�e���,�+:�
��9|/yΩ����䬪�P�Հ�(/*Ih����*V��u�
�+�:�~�2-+	E�H�:�ňF���w9#T�R��2�H��MYKRI)�uN%��iqO&��+�c���0ѴX{|�큫@��M��=��%��7#�{���T�i�7���RI.����9��X~(���~�(��Jy_�� �[(讖xG@���^�/Q��BE�9X��V��V�}ڷQ�{n�4j�t��T��C`�yN�2�|4��в����Q��ɷ�z�a,/@Ƭy����\w��#���9�(\��SK�e�o~�Aރ�Z���W��qں�E=iZ�|�/�i˺�lQ���_v�!6����$��\@w������%�3�̻ivE�F^<����c'����vk^s��²n�P�	S�~^��mJ��-?ٰd���-A�6���'�~�n�ݻ$#RЌM���9��}�0��3�ߓ;����1S��y�2���ؽ�.�BE��p]�ܛ�3*x	,��dy�5ͱŔ	y�0h�QY4�fy��!�R��zO�Ru�.g�U��������J6ß\�1��&����pB�B6����x�S�*45�6Þ�k�u��[�p��U���҂f�j��H]G�BӰ�ά�h��Lb��>Z��,{N+yˊ�	����_TK0<��	�c�?.�U�v�;��Q��\O��vh�J����_��_��@M�����S����_����P��>�U*g�v�U�Z��45��z0\�?v��.*�n����9�(ɋ��mc�!
����@�	/�2R]ۅVqY��
>Dt�;���%6E���2��q0��o�'��b$�8U]�1&�SF+eu� e�R�3�K���E�Ǭ�ws�e�᣶Z�����,�R���ʥ،�U�o~\)T=�딋�M)=��i��PC-R]��w9��� eLg�����5::}�WOV3C}�����*�=�j(�Zf�RtH3TD�a�Bh��z��Ȫ$U-fIu>����h��V�~XC�iSժ~pҴ�r0�i���vva�!π^�	��j�sج������9�;-_a�9�w��6ڝWiN���j����@]yv/dؖ;�{q;7&���Wr{}q�;��V����n/>�ю��E���(�5Aێ��q�t�iNy;��NW�n�����jtt�J��Bhv���E9�%n������Pڢ���ɍ&�4��h�<8�npcQ~[�բ,PM�d�RP���?[���Q9c�d�LZ�T1�$��Z�}��{����-b�sf<m�u�$�	����e��su�sg���`#*2�Fhr@�-1US�����v'�~>|V��2(�� �ӲRA��g �Y:3T��]S��@&�h�=���F�$��<.���&�_&4[g	�d`��3���v��
T��f y`Yu~(-'S��`��`9|�|�1ՔW�
�0�ZM1�l��G3D��՗V�m��6���8%7�2�����Tѧc�\�n���ls� ��F�7�.vA�X�h�%|N��s��5x�B� ��|̔F�*ǭ��)���U��T��`]�mp��]�>Zv��?�#��w��	�C��嚥�,�՗e�e�Y���ِ�Jޖst�H��ķUeT���X�_�&E�G�^��ռ-��u�T�9�'���j���/v�7#/�;���4�v��N��k������6���J[���,��}�:ۆ]?��Ž\��kn���3�O��͕�F�?.e��g���׾D=�*�[6jC�n�.�hM�?����K[!d7i;~EI�{4����0������_�������h=͡�i�F���Q��'ϿЭ�,H|4-��=I�[ @7��{�{�����oF=m`/t���?������\��3���_7l?p��׏�Y�5���أ R��e�z�� �ȳ�0~n��
�<�8U��W�����(������;|9�Nq[�ӗ3Zl�[]�ۿ��p`G=غ���=�h8vCHP��ч�i���I��Ѻg:nh��U*kԕ4ߋb��A���5�[�f걿ڴ:"|�?�bD����>?�����]oU�2�l��£��{����R�[Vߏ5C�0F��ݨ��JzѐkY^�X���K�:%5���T�i0u��P�������˫t�W�0�羌Ў�A�h�Q�O��e�C���[C\Ӵ~�>��o�����f��F�j�m�����R��Y�˲�z	����}�F��:�>N!�w��f<���!sg�l�=0՚ݻM֍�z���鮈?�u[p�&��Y�3�P��#[O�X�������-ԣ�D_�^�������2��H��u����7�hۛ�1�A���K�Ν�����i��Q�1���u�J���l��M������ ՟�UL��C<�тf�����-�b_yZ��?��`V���ytX��}�浚�;j��fs�R|9�~�HS=X�/�,7r�P7z�2mݷ��&ۓ�]`���Bx\}n �����i��{�������nw�ݻ�4�����23�0p���u>�Y��Zfm�k[f��((��x0��K�gs�������n �+g۶��I�ϭȵzǤLm�����9��I"~�pFh�4�{ ��s���s���G~�9?�d����f⣹^Ӈ�1�� ź�$���_Ëє�I`���1=}�Ol�	z�檫@;ͺm�6�}LG�-�����0׊�-R�D֧���m��l�����6�p��EfX�T�tT�6ұǘь�[6�F��]�f:'D�q`��ȼf��R���o:LG�K������3�߶g��`:��H�,��q�2����֭,'����j�I����~�"q�:��:���FH���Sl���2ŋo86/��)Pi:��킳��]�ݫХƋ���  �� PK     ! -���J  N   word/_rels/document.xml.rels �(�                                                                                                                                                                                                                                                                 ��KO�0��&�ҽF��1��b���iKڋʿ�f�0�N]�CzΗӛ��~�.�c[��@�lU�������*E�$l˶����:�t�6morQ6ab�ȹ-��E_*m�@M�{Q|��*���,=Xz��ʄ�]I�����uU�<�b���Lo@�`�Q��<�s����}�[;*pΟfW���xP�Ҹ8(.��O5�mבa�\�O�b���;��axTy� �K��ISi���e���x��,	��$:������+ �*,�X��6"�w�0y�hd�\7^_�?]��\>��<o?��?   �� PK     ! �����  �     word/footnotes.xmlԖ�n�0��'����JP�Jk֩wպ=�kL���MH�~6Ǭd�W�E���?�g��?��9`�g׿�\3�S������E�:JC�3�qOX��ۯ_�$�\3��r���h��Z� �rL���I�x�o��gAT\� �|���#��9��Tn�C�i�T��([�
�J��ÿ�5�Ǡ`�x�c��jT�U#�j�X5"��H��摂1�vi9&��H�r���3��qI�6�r(�o�X�������azQ����Ͱ�h��L�&��S\,ӎ�7n)Y��/z}kz�跗^ӎ5ǭ>�B�NWN�]��㨤��:j@��đ3��O:�f�r�( Zt�*�Ol���]��8��6w�h,���{�i���>����
������OF��/������2��:N��!C`��3�1g ��4��tqVj�C��%��
{܉��H�?�?$/�@#��=#��_'W�چ:or�9c^r(̤�(y�3.�ka,2��
w��S(�R��c-��v�q�g�UN��0��Ps��-Ѕ_oFy�ص'#�]�Q���Zj^Z���?�j��ҟ���e���p�B�W��(���9�Yڋw�&�ilƺg
b���������`{z�����,�fC���1�3MXY�^��Ż���=���a���G!:{P�?   �� PK     ! �d�*�  �     word/endnotes.xmlԖ�r�0��;�w`t��񁉝i⦓�N�>�"d�	:�$����8���`rU_Xi?�~�.��Y���T�5n|��EB�~~�z�,���	�'kp"�m�~�-b�.ўEp�Aj��!�8%�F�Z���ݎb���_�I%0�ڮ���iP��q-Q���8�8Eʐc���Dp�}P8dw}��j���z��(���G�Ƒ.ln>��I�q�i��G��'������P����!��ˉKd�+ͨ9Y�?o0��Y�����Մd"!�4i(br��������ʿ��$��]n��d�4�j�v��V��nJՠ"��Qp�R�v6�f�r�H�˚y��ڿZ۶:�8$���XVE�11���C�CB�{�&f3�[x�4g��O{�9&_cY3 ��q���j8թ8������tb��*J��
�/2(E�MtG$���;�H�?W?��eG���=u-�p'W��:/r��`^R$m�d8~�s��kf#������p�6Qܥ�%�����s=l��*���IZ�&)d����s�����n����|���Ai��,㬋��\�^�������iKv(�L�3��p=T�T�%�v�v�b���2��g��sr# ���ֽb4{��T5����I	,��</_/�U�/�2�o����?D�������   �� PK     ! �X���  �
     word/header1.xml���R�0��;�w��d;	�h��S�Y�5X���8y��|LkJsc�+�߮Wڵ�o�"v�X��E�!
��*�r�@�^�f(��Ȕ�J�:0�n�_�\I�� ��&���9��-͘ �\pj�UkwN��j���B��a�w�(ʬW+"wĢG��h�!�=�ӌ��#:r��x��#@��q�GMNFM������z��q�w>n:��IW�H�>i6���N����f&�����l� �m�� ���<�� �p�`�o#"UK��d�*e�$m(j��F&�����ГJ_����܂�9f{�[�h͐�U�;E��IWf�C���mwci0�5��G	؉�y����R�Wk����	�^;�W�L�����bH�l"��;ǣRs��h`�i q0�l�Ϣa�j�]u{XV�Z��]b��=��`� 6uiv%n򊽖8��ntOd�u���(Gz�B�f�Vw4�9�c�.9�U�q�����R��q#�!�9D����W�(~(oپ���|�AK8Pi�]$���qr;������¿ȕև�l���SY���-��@a8����Ckz2��ؚlsw4S�|2���9����� �gL�/��k+n��]������O�&ҥ���Z�0�?H�%�����*U岼��s�  �� PK     ! ��]ߑ  !     word/footer1.xml��Ko�8���;:�$��G�v���Э�����m�I��_�~�zYY9���&���4��k83�?9��ґCǻv��a$�C����j� m�I,:G��/�|�+�X�:t6�$ƚn'��GTI-W�J��jQ��R��w=7%JR�5���#��q�Ќ*�c�b�!ʰÉ�]��[<��� xC߫�:��ت����@��F�#�y�~;�_'ݴ#u�A;R-�x=�e��\Iŉ��ZcNԯmr���hő9���_-�UI���b��2dq',(r�l�r����J2��RZ���[pw�������I�2�[΄I���!�R�M��݁����Mٽ������װ�^jm�lN�&���q��u��6�M�(-�Hx�P�!�O�[��\�a�) ~Ч��Ǣ`r��궜�aY�lW,':�k��-�С	7Q�"���C6D��n��2Q�w�%�½���D��F{8�Ľ=�\���Z��mb�oH����a-�"�Ay �p����b/��u����g*�旅��|�#�x�|�s���z��BI�����Y�ݓ8f�X-Ț���|	�;��N#9�+d�?=����-����+b`0a6V�e.����h�~�UD ��`3�:����^�\()W����9*�0� :��%�n�E�F�i����N�
�h��z��|�[op����v����[.-ԙ�)[�ml*wR����9Ƭ��\J�T�
?i�JAe����Tb��Wg��g���8�r�tL s�l]>�]�DB�{i+2�	� #QL3�c�-��3������������������վ6�l���;WC���|;��Cq��aa"<E�&wQ�e�g�z�����t0�=/����RoU�E����   �� PK     ! ��g��  �      word/theme/theme1.xml�YK�G�����z��a�5�H�k�6޵���Rk���i��ڵ0�`�r	��C��B1��c�I���I3-�ď]�	��U?�������4s����:G��[=Wq��ؘ$aǽ}0,�\GH��e	�,܋;�v�����8�:n$��|�,F0��96�	�M���.�c��AoL˵J�Q�I\'A1��1��v�Jwg�|@�_"�Q��TcCBc�Ӫ�P�!�qa�1;>����P$$Lt܊�s�;�k!*dsrC���[
��5-��õ���^��֯Tn��Ac�X�� 4�NS.��f-��(mZt���z����׷�]_}��Mo?�s���o��^��7�kP�llᛕn�kx�(I�[�ߨ�ݮ!F/[�m�6kKx�*�+�OdQ����C h�"IG.fx�F�%��8�$� �f(a�+�ʰR������(:�QN:��!��#Nf��^�n��ŋ����|���Ǐ_>�u����e��y�7?}���/����͓o�x�ǿ�����_�A�g��?{�������rt����:>vn�6hY ���8��Kt�P�)z #}}�(��zش����4�gޏ�\�Z�=�h�q랮���V�'�}q>��n!td[;���`>��'6�A��7)��8��Qsl��E�.!�]�Ȉ3�&ҹK�"V��C#�2��$�,l�߆m��8=Fm����D��@ԦSÌ��\����4��E2���_�ap!��!����6�|aнi���=��M$�djC�"���>��gV�$���+b
!���LZI0�>�%��C���ې���f��v$03��N�)���H�]N��ћ�Fh�bL�1c�ܾbó�a�����el��Udƪ�'X@����c�0Bv�����b#�,P#^�����\u�5^�hj�R�ա���!bc�ZoF�+��x]p��r�@���������ζ9@�X �U�-݂���LD'-6��M�C����Q��$yk�Q�����
��O-�өw���T:E�d��)�mV5�c��5}4Onb�G,г�欦���4E����9�d�*��G�d��E?Z=��Z�§>B�\P�+t�#�쏇0�;Zh��iAs���9�m�3���~�f�LU����P83&�p��V�j���=6NG���sM@2��k5e�LG���Z���A늀�}��Lu��j�-$��N�E�¢����_K���� �H��RFn�c�T~��S�t�1�m�,�k+���i�D.�L�0����>e_�3���)�i4[��*�l���=��\�5#4����x���T��I�ɥ�?$�̸�}$������Db�PC���@��[��T{�Dɵ+����W��x2�#Y0�ua.Ub�=!Xu�H�G�c���-��Ue�1rm�1��ά����G�xߒQDgZ�(�d��u{M'��tsWf���P9�ķ�ۅ�D.i\ �ִ珏w��Xey�`����\�^庢[��B�Z��AM1�P�FMj�X�[�f�qڷ�fԪbUW��֋mvx"���J��¯���+�4��Uv�/�9'�A��zA�J��?(yu�Rj��z�������V���C0��⪟�=��t�|o�Ƿ��ǫR�܈�e������w��<hԆ�z��(���a���Z�v���������>t�#����kZ�F5J^���ڥ�W�u�f�5�������W�ռv�  �� PK     ! ލk}�  �     word/settings.xml�YYo�~/p�����1I��dL��ڙbr[�)�LKt,DJ��-����'��"�b^b�|<��%��R��{m���WK��,��L^ԷW��oҕ�\���sU�Z_-Ϻ]���??�?mZ�u0�]����T����u�f�n���T��4�pol�:����Jٻc��Lը��eѝ׌��Ę���֛IĪ*2kZ��z����LO?3�}�ޑ%6ٱ�u7h\[]��nE��Ҫo��ar�O����yމ�W,�dl����z�ƚL�-�*g����%�A�;�=-q��ǖ��	`_	����6�$c�������9�űT~�1��y��$��~]���S�>dQ/Q��(� �\]|Ԗ�ɚ�\쬲cMN)Se�O���jW�9�:��b���N����2�{?,?@��Әjq�4�fP(�`Y�{ ��췝�@ĦmtY'+���ͭU�2��z��ew�v��40�^��\6��ʪ��vۨ�E��)�y����"�;�b�8�v{P��G���f���IS����/`�΋�`S䕂�eD:ט��foLW�N�j�}����y���W��W��<��b�0���2ڎ�XjUAD�4�k��> G[�>�z���TL�@�hl��>��ݹ�)�h[���:���vHZ����u�����s�S��#d�wR6$\Z�ua����J�)+�{mAA%u�XXs��Q�������?`2����.4]g���� ��w��s���pJɇ
��A�<L%Q�C�-��B��E��D)� @�	7B��8	��RE"�%.-f�D���C�Tf�I]�H�Į�"�t#�4uB'�&]/EW��=�6Q�{�E�	\O�b�z�%LƸ���� ԝ����Cy��q�y��I=��+D�P�cĝ��� F�vBJ4�#R�F�sĨG�KQ��>^?��	AW*\�Bt=§��zb�I4
"�@�+	�����|���Y%��Ĩ)h�+���)$�pi�t�:�!�)Z�2&��v
���_@$����T��k�	"Е���q��8�2'A��hJQ�ݐCu�H,	���čS<�z<����x��j��򀡑�|�'(�S��F�Q_��>�@����h-���������GP$v${2D-�1�'pH���F=��WqDxI�"��H�!�G��&�1�ك">��Ї�B�C�q��K�
c�$hՇ	p���xͅ�����(��3Rą���$~
�<�K�N_>�E)�P$�ˠ��\4
qH%C�'MPi	u`��ApG��@<CNR|�� �K 4�I �ZI��͐$��B㓤�1��IᰌWpJ\�~K)�j[
g�� �< �w I�w�gH m�?ĭ�e���4)��!��T��ݯ�g���B��F�HU;[��u�2��g��]X�3��{c�cd{���j5m��2����6y�6����Z�ۋ�i�E����� ����'k�͈��jƋ�<"5qu���fz{�mg�Z��#�X����O��6\���g5\ ���^�����v�_��j�񎹻�W˲�=t��v�+{7|�nل�c#6|��_̞�i��93͹��L���i�B�3M��ùѶ,�;���Þ�7eiN:�x��"�N����=j�]��9vO��X?�y*�q�!TO��fK� ����s�����/����FY�;c�0�7��>A%�h�;AS>�*����� ���އ����ͬbd�Kġ��CV~�$+�zb��$�O�7�
I���t�Ň�  �� PK     ! ��� �   !   ( customXml/item1.xml �$ (�                                  ��A�0E�Bz �.X���VM��rS� M�Ҏoo��	\N����S�V�;�h	���E�8hG�@���+E�` f��X�����J�hf�:� ��H�kNc�$��5�'s�,�EQ������2?�G���aP�p��kw�]y>�S��[pBg�5�x�G��X�]�/(E[�_��	  �� PK     ! �;�Q�   U   ( customXml/itemProps1.xml �$ (�                                  ��MK�0���!�=���m�4]�_�WQ�M�6�$%IE��)�֣��a�y����g�.�W�0x�%���Wfd���a
�nz>[#���������`���Ql�X/���������Ïi��3����h�TOu~��߀���3���r$ċIj�wv�&�4�H�0(!+V-M i��X�^���-�����-n�V��k������2})�G���+�   �� PK     ! ��Rǖ  �5     word/numbering.xml�Zmo�6�>i�!�c��q��m�ZZ�NwӴu?�$��I�h��l�B J\T��/���O��s�`���;G�� ����V�H��~-�����n��(�p��0���������?��m;��tN�8�Q:�&��x�e�D�RoE(Noi�8�٭S-^,�hۘ�ԁ.�%,�H�r�)�68p�{74��-, ��0����15Ws�@P���&���҄W �Ľj �jHG&g�!�&���d4�5�F8�f��	��q3�3~˖��m��p�g�<��c�V	���M�#>�B�����h���K��n�fѤS��O��ťA�n��s5�iV�e]�ˇ?�ޚ�(��i����8JWARU��ƍ�d�F���e�m:�ک���/�������0���VS@T#��Pf�	��{�5{䂎ŧ� �#7��)04o��'�V%N�*'�:��Cg� R?�W�P`ɫ&���pZ�@$��2+���Q��\"���u�C>���+�[�Nz`	������{�^)�7yYF1��{��c�#|$W@|�@����v��#Qc��\V�y�1�e��v��c��3�6a�k2&s���{d��.%J�s&�6D6�h6ք���,�A6$|�HH�g�1g�������h�=̩z��p#��NM�$代�?��g�Y� },��|�3Z5��(.Ʊ^��Q�~�U�o^��E�7'2�"g���}�3�GI��D���:� F��V~���R
^�*{謸��(KE� ʄ�̙�����T^ו\.XD�9��ӑ��|۔-|��{ކ�ݨ�-a?H��8��tX1t�Oin!�8	�A��gH�+�8:΁q�,W�Hp�V�y�Puo!�8$A�)�КT�Q m�� i���R�<	�m$Hso�/K�,��@k}��}:���5�`�#
��Z��w�_�
�Y6Y�� Jso�/K�,�`�EQ��I8�
ZM�	�VA(DoAh��|��|z��Ѐ�V�UK�'�>C�v��"��}��d5q�����VmJN�̨OiPz��~L��p꧖F��w҅h�ڔ܃�pyʤ�3,��08�q�����j ���h Q�{k g�>u��Y�C!s:�=����Z���u�X:��pΣ]�1�U2��U2\%C9��d�J���d���d�̩�,��;�*��3E.|���bP��V)���H�$Z@�R�����<l`���A� dt+��)V��JY��U�}��P�?�{� Q;�뀙;�m���*S�4��,�qIG���������<�zp=���H����k�]ԉ��o��F���W�r~5�P��&q���CP�&�l����1LyP�p�� T肣��/��R�4@�]�1�4�|����UMP�""`��A�}������  �� PK     ! �5'��  k�     word/styles.xml�Ks�8��[������!���ƙ�#^�6N<�39C$daMZ������ �	�">�%�H��_@����/I��Y�xz6���4y��ǳ����w'� /H����l�J������ߞO��5�y  i~��g�eQ�N��<\҄�����b�g	)���q���i�z�dE
6g1+^��{{ӑ�d}(|�`!���:�i�����������܇�̳h���t������L(aa�s�(ދ��)��쩿�x8��`��D3�B��Ǚ����<*�%��_�u,eIA�$_�D���Q�{M������1��ǂ$��
,����?��.�0�(b!��]�u\��gv�����E<��<d�AtP��0���y����CI^�猴�\�?Z��yal�`�e�O4K��$>헛����K٩ƶ����6���>3;gl����F${7;W���Ә=�b��� )B�?��R���k˃�Z1����VۿT/W$d�SdQP�&&�=ك�ɬ�����m-�G�׍(@�����!rɬLib/]|���f��q6Rm���o�3�3���FT�b�&�EM��%��%M��4�l��Z��!��T�}p<U^�ѧ���d"{S"m�E
���5�4���[�&�lm�KJd6&��}b_J��hۙ뭱��P�UC�o���[54}���ߪ���jHa~eC,��ġ��� �.�%�K��9�XBs,���X"ͱ8:�c�c4��N�C��~`��n��9�{Jp��ܸ��ww~w��N�n���ۍ�;Y��R+�a���l�y��r�;�FR�R%����h�e�0ef��`ZH������}>/d��E�`����q���1_рD��yfTe���tF4�iH}:�?���t��=��<zc�4򬾊�%)�-�����f|x�8�>�|��$$�X�1������kxm�0�K�^(������/i�'Mi�'�i�'����Ko��Io��Io�6\o��U�7W����.c./J�ǌ=���`�>gܓ�<fd��Y�v�9fl;<z|�i5�׺^��<����p�6h����y
���)�j����d�@��S����5h�W��H�.�ã��=l �,˽�A;փ��YiN�o���۰���vV��=���˘�O~����f�,{L��q̟i�8+2^�����$�B�S�Z���Z���?�W�3wd5x@�1a��}z��V7w����e�T��/
�xc�3���A�����sQ���F{�����]2�LI�'�Xf��y�C���u�I���g�������3���E���y�Y��!���dL��T^`�i�|=����/<�rf��P��RWI��_&4p×ʚbz���a����6p�{�<g�K��<_íx��;���<�l���)�z�`��B��4�9b��8`��=^�.�xN�)޿2y3�������2������y5��;t���t��{uJ��%���g^�OWy�/?S0_~�`��L�|���U@��7�H_>g �M4iA��H��	�)����	Ғv��|����M���u�q�]�|��{�d�엇3�$�9�tnm3�(��k��ԓ ��p��.y��2&����g�c��W��u��3{\�lY��71ӽ��U����`�Χ��/mbw4b��(|�bz�_XytC�p��f%ѐ<�)	ۜ�ܬ���=%a�'=%U�6$���dO��p��?u�gq��./��[��r�Z������*�yʫ�:�b�.�/x��(�S0�d��+;�+��џL�오�ګ� y_-�{e�?ּ<o߸�����[�pJs�r�_�jd�{�;�wޱ#z' ;�W&���R���;7������VpF�e+(��VP�%[A�K��
�#z/�t�B:P��T�q�@�t�B:P!�p�T(�T(�������T�@*D�"Ё
�@u\�[ŝRЁ
�@�t����@��@��.�
).�
)�@�t�B:P!��T�@*w
THA*D�"ЁZ>j��P�P�%P!�%P!��T�@*D�"Ё
�@�N�
)�@�t�B:P����
�q�
�]R\RЁ
�@�t�B:P!��
T ����T�@*Dt���Di��~�?�i�c���+ݩo��&�?�ꕝ��Y�Ο��T����1���岺�U�D�.|~��~�Ǥ|�~B]3�þ����a�˛���;��tS�:���)	��î��Ⲻ)ELG@�+���xW�6ġ��r�!5ܕ�A��|l29oK��Ӵ����� �	]n	mU�c}�f'�����׌vʞVްv��v���a�aM��v�Ԑ�dj�q75D9���L#�Ԑ�5�{r��L0(gSC����T�55$`M	XS���wSC
```

## Family `bytedance/dolphin-v2`

- Representative repo: https://huggingface.co/ByteDance/Dolphin-v2 (976 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

### `LICENSE` (verbatim)
Source: https://huggingface.co/ByteDance/Dolphin-v2/blob/main/LICENSE

```text
Qwen RESEARCH LICENSE AGREEMENT

Qwen RESEARCH LICENSE AGREEMENT Release Date: September 19, 2024

By clicking to agree or by using or distributing any portion or element of the Qwen Materials, you will be deemed to have recognized and accepted the content of this Agreement, which is effective immediately.

1. Definitions
    a. This Qwen RESEARCH LICENSE AGREEMENT (this "Agreement") shall mean the terms and conditions for use, reproduction, distribution and modification of the Materials as defined by this Agreement.
    b. "We" (or "Us") shall mean Alibaba Cloud.
    c. "You" (or "Your") shall mean a natural person or legal entity exercising the rights granted by this Agreement and/or using the Materials for any purpose and in any field of use.
    d. "Third Parties" shall mean individuals or legal entities that are not under common control with us or you.
    e. "Qwen" shall mean the large language models, and software and algorithms, consisting of trained model weights, parameters (including optimizer states), machine-learning model code, inference-enabling code, training-enabling code, fine-tuning enabling code and other elements of the foregoing distributed by us.
    f. "Materials" shall mean, collectively, Alibaba Cloud's proprietary Qwen and Documentation (and any portion thereof) made available under this Agreement.
    g. "Source" form shall mean the preferred form for making modifications, including but not limited to model source code, documentation source, and configuration files.
    h. "Object" form shall mean any form resulting from mechanical transformation or translation of a Source form, including but not limited to compiled object code, generated documentation, and conversions to other media types.
    i. "Non-Commercial" shall mean for research or evaluation purposes only.

2. Grant of Rights
    a. You are granted a non-exclusive, worldwide, non-transferable and royalty-free limited license under Alibaba Cloud's intellectual property or other rights owned by us embodied in the Materials to use, reproduce, distribute, copy, create derivative works of, and make modifications to the Materials FOR NON-COMMERCIAL PURPOSES ONLY. 
    b. If you are commercially using the Materials, you shall request a license from us.

3. Redistribution
You may distribute copies or make the Materials, or derivative works thereof, available as part of a product or service that contains any of them, with or without modifications, and in Source or Object form, provided that you meet the following conditions:
    a. You shall give any other recipients of the Materials or derivative works a copy of this Agreement;
    b. You shall cause any modified files to carry prominent notices stating that you changed the files;
    c. You shall retain in all copies of the Materials that you distribute the following attribution notices within a "Notice" text file distributed as a part of such copies: "Qwen is licensed under the Qwen RESEARCH LICENSE AGREEMENT, Copyright (c) Alibaba Cloud. All Rights Reserved."; and
    d. You may add your own copyright statement to your modifications and may provide additional or different license terms and conditions for use, reproduction, or distribution of your modifications, or for any such derivative works as a whole, provided your use, reproduction, and distribution of the work otherwise complies with the terms and conditions of this Agreement.

4. Rules of use
    a. The Materials may be subject to export controls or restrictions in China, the United States or other countries or regions. You shall comply with applicable laws and regulations in your use of the Materials.
    b. If you use the Materials or any outputs or results therefrom to create, train, fine-tune, or improve an AI model that is distributed or made available, you shall prominently display “Built with Qwen” or “Improved using Qwen” in the related product documentation.

5. Intellectual Property
    a. We retain ownership of all intellectual property rights in and to the Materials and derivatives made by or for us. Conditioned upon compliance with the terms and conditions of this Agreement, with respect to any derivative works and modifications of the Materials that are made by you, you are and will be the owner of such derivative works and modifications.
    b. No trademark license is granted to use the trade names, trademarks, service marks, or product names of us, except as required to fulfill notice requirements under this Agreement or as required for reasonable and customary use in describing and redistributing the Materials.
    c. If you commence a lawsuit or other proceedings (including a cross-claim or counterclaim in a lawsuit) against us or any entity alleging that the Materials or any output therefrom, or any part of the foregoing, infringe any intellectual property or other right owned or licensable by you, then all licenses granted to you under this Agreement shall terminate as of the date such lawsuit or other proceeding is commenced or brought.

6. Disclaimer of Warranty and Limitation of Liability
    a. We are not obligated to support, update, provide training for, or develop any further version of the Qwen Materials or to grant any license thereto.
    b. THE MATERIALS ARE PROVIDED "AS IS" WITHOUT ANY EXPRESS OR IMPLIED WARRANTY OF ANY KIND INCLUDING WARRANTIES OF MERCHANTABILITY, NONINFRINGEMENT, OR FITNESS FOR A PARTICULAR PURPOSE. WE MAKE NO WARRANTY AND ASSUME NO RESPONSIBILITY FOR THE SAFETY OR STABILITY OF THE MATERIALS AND ANY OUTPUT THEREFROM.
    c. IN NO EVENT SHALL WE BE LIABLE TO YOU FOR ANY DAMAGES, INCLUDING, BUT NOT LIMITED TO ANY DIRECT, OR INDIRECT, SPECIAL OR CONSEQUENTIAL DAMAGES ARISING FROM YOUR USE OR INABILITY TO USE THE MATERIALS OR ANY OUTPUT OF IT, NO MATTER HOW IT’S CAUSED.
    d. You will defend, indemnify and hold harmless us from and against any claim by any third party arising out of or related to your use or distribution of the Materials.

7. Survival and Termination.
    a. The term of this Agreement shall commence upon your acceptance of this Agreement or access to the Materials and will continue in full force and effect until terminated in accordance with the terms and conditions herein.
    b. We may terminate this Agreement if you breach any of the terms or conditions of this Agreement. Upon termination of this Agreement, you must delete and cease use of the Materials. Sections 6 and 8 shall survive the termination of this Agreement.

8. Governing Law and Jurisdiction.
    a. This Agreement and any dispute arising out of or relating to it will be governed by the laws of China, without regard to conflict of law principles, and the UN Convention on Contracts for the International Sale of Goods does not apply to this Agreement.
    b. The People's Courts in Hangzhou City shall have exclusive jurisdiction over any dispute arising out of this Agreement.

9. Other Terms and Conditions.
    a. Any arrangements, understandings, or agreements regarding the Material not stated herein are separate from and independent of the terms and conditions of this Agreement. You shall request a separate license from us, if you use the Materials in ways not expressly agreed to in this Agreement. 
    b. We shall not be bound by any additional or different terms or conditions communicated by you unless expressly agreed.
```

## Family `reza2kn/bina-0.1-koochik`

- Representative repo: https://huggingface.co/Reza2kn/Bina-0.1-Koochik (975 downloads)
- Other repos: none
- HF license tags in family: openrail
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

### Model card: License section (verbatim)

```text
This release follows the upstream Surya OCR 2 OpenRAIL license. Review the
upstream license before redistribution or deployment.
```

## Family `akhooli/gpt2-small-arabic`

- Representative repo: https://huggingface.co/akhooli/gpt2-small-arabic (967 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `nvidia/nemotron-3-super`

- Representative repo: https://huggingface.co/nvidia/Nemotron-3-Super-120B-A12B-BF16-MTPv2 (953 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-nemotron-open-model-license/
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

### Model card: License section (verbatim)

```text
**Governing Download Terms:** Use of this model/checkpoint is governed by the [NVIDIA Nemotron Open Model License](https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-nemotron-open-model-license/).
```

