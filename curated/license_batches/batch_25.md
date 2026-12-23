# License batch 25 (2026-12-23)

> For each model family below, classify into tiers A-E per 03_license_tiers.md (strict policy: debatable cases take the more conservative tier with a treatment_note). For each, output YAML: family, license_name, tier, conditions (list: mau_cap, attribution, naming_restriction, aup, maas_restriction, region_exclusion, output_use_restriction, copyleft_scope, non_commercial), the verbatim clause (<= 2 sentences) driving each condition, effective use-case verdicts (internal_tool, saas, on_device, finetune_redistribute, api_resale: allowed / conditional / prohibited / unclear), treatment_note, and confidence. Mark anything ambiguous E.

## Family `digiplay/majicmix-realistic-v7`

- Representative repo: https://huggingface.co/digiplay/majicMIX_realistic_v7 (41,474 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `nvidia/nemotron-h`

- Representative repo: https://huggingface.co/nvidia/Nemotron-H-8B-Base-8K (39,192 downloads)
- Other repos: nvidia/Nemotron-H-4B-Instruct-128K
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-internal-scientific-research-and-development-model-license/
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

### Model card: License section (verbatim)

```text
GOVERNING TERMS: Use of this model is governed by the [NVIDIA Internal Scientific Research and Development Model License](https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-internal-scientific-research-and-development-model-license/).

**Model Developer:** NVIDIA

**Model Dates:**

October 2024 - March 2025

**Data Freshness:**

September 2024

The pretraining data has a cutoff date of September 2024.
```

## Family `facebook/contriever-msmarco`

- Representative repo: https://huggingface.co/facebook/contriever-msmarco (40,196 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `embaas/sentence-transformers-e5-large-v2`

- Representative repo: https://huggingface.co/embaas/sentence-transformers-e5-large-v2 (39,036 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `alperkts/krea2`

- Representative repo: https://huggingface.co/AlperKTS/Krea2_FP8 (38,732 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: https://www.krea.ai/krea-2-licensing
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `guoyww/animatediff-motion-adapter-v1-5-2`

- Representative repo: https://huggingface.co/guoyww/animatediff-motion-adapter-v1-5-2 (38,422 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `deepseek-ai/deepseek-v2`

- Representative repo: https://huggingface.co/deepseek-ai/DeepSeek-V2-Chat (30,028 downloads)
- Other repos: deepseek-ai/DeepSeek-V2, deepseek-ai/DeepSeek-V2-Chat-0628
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: https://github.com/deepseek-ai/DeepSeek-V2/blob/main/LICENSE-MODEL
- Gated: no

### `LICENSE` (verbatim)
Source: https://huggingface.co/deepseek-ai/DeepSeek-V2-Chat/blob/main/LICENSE

```text
DEEPSEEK LICENSE AGREEMENT

Version 1.0, 23 October 2023

Copyright (c) 2023 DeepSeek

Section I: PREAMBLE 

Large generative models are being widely adopted and used, and have the potential to transform the way individuals conceive and benefit from AI or ML technologies. 

Notwithstanding the current and potential benefits that these artifacts can bring to society at large, there are also concerns about potential misuses of them, either due to their technical limitations or ethical considerations. 

In short, this license strives for both the open and responsible downstream use of the accompanying model. When it comes to the open character, we took inspiration from open source permissive licenses regarding the grant of IP rights. Referring to the downstream responsible use, we added use-based restrictions not permitting the use of the model in very specific scenarios, in order for the licensor to be able to enforce the license in case potential misuses of the Model may occur. At the same time, we strive to promote open and responsible research on generative models for content generation. 

Even though downstream derivative versions of the model could be released under different licensing terms, the latter will always have to include - at minimum - the same use-based restrictions as the ones in the original license (this license). We believe in the intersection between open and responsible AI development; thus, this agreement aims to strike a balance between both in order to enable responsible open-science in the field of AI. 

This License governs the use of the model (and its derivatives) and is informed by the model card associated with the model. 

NOW THEREFORE, You and DeepSeek agree as follows: 

1. Definitions 
"License" means the terms and conditions for use, reproduction, and Distribution as defined in this document. 
"Data" means a collection of information and/or content extracted from the dataset used with the Model, including to train, pretrain, or otherwise evaluate the Model. The Data is not licensed under this License.
"Output" means the results of operating a Model as embodied in informational content resulting therefrom. 
"Model" means any accompanying machine-learning based assemblies (including checkpoints), consisting of learnt weights, parameters (including optimizer states), corresponding to the model architecture as embodied in the Complementary Material, that have been trained or tuned, in whole or in part on the Data, using the Complementary Material. 
"Derivatives of the Model" means all modifications to the Model, works based on the Model, or any other model which is created or initialized by transfer of patterns of the weights, parameters, activations or output of the Model, to the other model, in order to cause the other model to perform similarly to the Model, including - but not limited to - distillation methods entailing the use of intermediate data representations or methods based on the generation of synthetic data by the Model for training the other model. 
"Complementary Material" means the accompanying source code and scripts used to define, run, load, benchmark or evaluate the Model, and used to prepare data for training or evaluation, if any. This includes any accompanying documentation, tutorials, examples, etc, if any. 
"Distribution" means any transmission, reproduction, publication or other sharing of the Model or Derivatives of the Model to a third party, including providing the Model as a hosted service made available by electronic or other remote means - e.g. API-based or web access. 
"DeepSeek" (or "we") means Beijing DeepSeek Artificial Intelligence Fundamental Technology Research Co., Ltd., Hangzhou DeepSeek Artificial Intelligence Fundamental Technology Research Co., Ltd. and/or any of their affiliates.
"You" (or "Your") means an individual or Legal Entity exercising permissions granted by this License and/or making use of the Model for whichever purpose and in any field of use, including usage of the Model in an end-use application - e.g. chatbot, translator, etc. 
"Third Parties" means individuals or legal entities that are not under common control with DeepSeek or You. 

Section II: INTELLECTUAL PROPERTY RIGHTS 

Both copyright and patent grants apply to the Model, Derivatives of the Model and Complementary Material. The Model and Derivatives of the Model are subject to additional terms as described in Section III. 

2. Grant of Copyright License. Subject to the terms and conditions of this License, DeepSeek hereby grants to You a perpetual, worldwide, non-exclusive, no-charge, royalty-free, irrevocable copyright license to reproduce, prepare, publicly display, publicly perform, sublicense, and distribute the Complementary Material, the Model, and Derivatives of the Model. 

3. Grant of Patent License. Subject to the terms and conditions of this License and where and as applicable, DeepSeek hereby grants to You a perpetual, worldwide, non-exclusive, no-charge, royalty-free, irrevocable (except as stated in this paragraph) patent license to make, have made, use, offer to sell, sell, import, and otherwise transfer the Model and the Complementary Material, where such license applies only to those patent claims licensable by DeepSeek that are necessarily infringed by its contribution(s). If You institute patent litigation against any entity (including a cross-claim or counterclaim in a lawsuit) alleging that the Model and/or Complementary Material constitutes direct or contributory patent infringement, then any patent licenses granted to You under this License for the Model and/or works shall terminate as of the date such litigation is asserted or filed. 


Section III: CONDITIONS OF USAGE, DISTRIBUTION AND REDISTRIBUTION

4. Distribution and Redistribution. You may host for Third Party remote access purposes (e.g. software-as-a-service), reproduce and distribute copies of the Model or Derivatives of the Model thereof in any medium, with or without modifications, provided that You meet the following conditions: 
a. Use-based restrictions as referenced in paragraph 5 MUST be included as an enforceable provision by You in any type of legal agreement (e.g. a license) governing the use and/or distribution of the Model or Derivatives of the Model, and You shall give notice to subsequent users You Distribute to, that the Model or Derivatives of the Model are subject to paragraph 5. This provision does not apply to the use of Complementary Material. 
b. You must give any Third Party recipients of the Model or Derivatives of the Model a copy of this License; 
c. You must cause any modified files to carry prominent notices stating that You changed the files; 
d. You must retain all copyright, patent, trademark, and attribution notices excluding those notices that do not pertain to any part of the Model, Derivatives of the Model. 
e. You may add Your own copyright statement to Your modifications and may provide additional or different license terms and conditions - respecting paragraph 4.a. – for use, reproduction, or Distribution of Your modifications, or for any such Derivatives of the Model as a whole, provided Your use, reproduction, and Distribution of the Model otherwise complies with the conditions stated in this License. 

5. Use-based restrictions. The restrictions set forth in Attachment A are considered Use-based restrictions. Therefore You cannot use the Model and the Derivatives of the Model for the specified restricted uses. You may use the Model subject to this License, including only for lawful purposes and in accordance with the License. Use may include creating any content with, finetuning, updating, running, training, evaluating and/or reparametrizing the Model. You shall require all of Your users who use the Model or a Derivative of the Model to comply with the terms of this paragraph (paragraph 5). 

6. The Output You Generate. Except as set forth herein, DeepSeek claims no rights in the Output You generate using the Model. You are accountable for the Output you generate and its subsequent uses. No use of the output can contravene any provision as stated in the License.

Section IV: OTHER PROVISIONS 

7. Updates and Runtime Restrictions. To the maximum extent permitted by law, DeepSeek reserves the right to restrict (remotely or otherwise) usage of the Model in violation of this License. 

8. Trademarks and related. Nothing in this License permits You to make use of DeepSeek’ trademarks, trade names, logos or to otherwise suggest endorsement or misrepresent the relationship between the parties; and any rights not expressly granted herein are reserved by DeepSeek. 

9. Personal information, IP rights and related. This Model may contain personal information and works with IP rights. You commit to complying with applicable laws and regulations in the handling of personal information and the use of such works. Please note that DeepSeek's license granted to you to use the Model does not imply that you have obtained a legitimate basis for processing the related information or works. As an independent personal information processor and IP rights user, you need to ensure full compliance with relevant legal and regulatory requirements when handling personal information and works with IP rights that may be contained in the Model, and are willing to assume solely any risks and consequences that may arise from that.

10. Disclaimer of Warranty. Unless required by applicable law or agreed to in writing, DeepSeek provides the Model and the Complementary Material on an "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied, including, without limitation, any warranties or conditions of TITLE, NON-INFRINGEMENT, MERCHANTABILITY, or FITNESS FOR A PARTICULAR PURPOSE. You are solely responsible for determining the appropriateness of using or redistributing the Model, Derivatives of the Model, and the Complementary Material and assume any risks associated with Your exercise of permissions under this License. 

11. Limitation of Liability. In no event and under no legal theory, whether in tort (including negligence), contract, or otherwise, unless required by applicable law (such as deliberate and grossly negligent acts) or agreed to in writing, shall DeepSeek be liable to You for damages, including any direct, indirect, special, incidental, or consequential damages of any character arising as a result of this License or out of the use or inability to use the Model and the Complementary Material (including but not limited to damages for loss of goodwill, work stoppage, computer failure or malfunction, or any and all other commercial damages or losses), even if DeepSeek has been advised of the possibility of such damages. 

12. Accepting Warranty or Additional Liability. While redistributing the Model, Derivatives of the Model and the Complementary Material thereof, You may choose to offer, and charge a fee for, acceptance of support, warranty, indemnity, or other liability obligations and/or rights consistent with this License. However, in accepting such obligations, You may act only on Your own behalf and on Your sole responsibility, not on behalf of DeepSeek, and only if You agree to indemnify, defend, and hold DeepSeek harmless for any liability incurred by, or claims asserted against, DeepSeek by reason of your accepting any such warranty or additional liability. 

13. If any provision of this License is held to be invalid, illegal or unenforceable, the remaining provisions shall be unaffected thereby and remain valid as if such provision had not been set forth herein.

14. Governing Law and Jurisdiction. This agreement will be governed and construed under PRC laws without regard to choice of law principles, and the UN Convention on Contracts for the International Sale of Goods does not apply to this agreement. The courts located in the domicile of Hangzhou DeepSeek Artificial Intelligence Fundamental Technology Research Co., Ltd. shall have exclusive jurisdiction of any dispute arising out of this agreement.

END OF TERMS AND CONDITIONS

Attachment A 

Use Restrictions

You agree not to use the Model or Derivatives of the Model:

-	In any way that violates any applicable national or international law or regulation or infringes upon the lawful rights and interests of any third party; 
-	For military use in any way;
-	For the purpose of exploiting, harming or attempting to exploit or harm minors in any way; 
-	To generate or disseminate verifiably false information and/or content with the purpose of harming others; 
-	To generate or disseminate inappropriate content subject to applicable regulatory requirements;
-	To generate or disseminate personal identifiable information without due authorization or for unreasonable use; 
-	To defame, disparage or otherwise harass others; 
-	For fully automated decision making that adversely impacts an individual’s legal rights or otherwise creates or modifies a binding, enforceable obligation; 
-	For any use intended to or which has the effect of discriminating against or harming individuals or groups based on online or offline social behavior or known or predicted personal or personality characteristics; 
-	To exploit any of the vulnerabilities of a specific group of persons based on their age, social, physical or mental characteristics, in order to materially distort the behavior of a person pertaining to that group in a manner that causes or is likely to cause that person or another person physical or psychological harm; 
-	For any use intended to or which has the effect of discriminating against individuals or groups based on legally protected characteristics or categories.
```

## Family `baichuan-inc/baichuan`

- Representative repo: https://huggingface.co/baichuan-inc/Baichuan-7B (30,539 downloads)
- Other repos: baichuan-inc/Baichuan-13B-Chat
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

### `License Agreement for Baichuan-7B Model.pdf` (verbatim, truncated)
Source: https://huggingface.co/baichuan-inc/Baichuan-7B/blob/main/License Agreement for Baichuan-7B Model.pdf

```text
%PDF-1.3
%���������
3 0 obj
<< /Filter /FlateDecode /Length 3273 >>
stream
x�[M�ܸ��W0�d��vv7��M���[zOr����H���H���^̡�E���X��f~1���>[�������kݠ������vu��'���4]�u}o�?�i��cm;-n4�:Vϟ���gg�y���������4������N?���7��d��Է���W���ؙk����!�E:o�̯��������*�!����e�=p�^�����db��L��nǩ�,"i����n5~�_�/bI��ٮ�Cج���Ne�U�ՇN?�f&��#�L��ҵb%%�u�Xyc{�^����Ʋ�؉���IW���m�����d����Y{�>bK7�v�Ֆ��$Fu(�p��.�h�&NE׸x���Zd>_���&�y�?�7�/��jq��EU%4�l�e�&'ZJ����_�w��ɉG~=��έ[Fg�)�V� �مO�M0�I����3�K�O����p��%y���]�W���:l,��A/�#�s�f�����z�aȂ��O��H��V��P|1 �q�$RŃ`Z��W��dP�4h�l�W7�`����E�p�1nW%?�@;G�L��飄�AҾ[�v��X��D�~q�T<6�)��]��V_��Ì�ZT�ih��}���9�ɶ}?I*v�����Q�6_'���T����5O���0���R�h�/\[k�i�q�۪�#ߎ��0	X�h_BD��Ō�xj|�l��
�S"�$���������7�G�f�~lgq����w'�{�;���璜�D��^�6˃�z����d�֮�����3l��(Jr��%���P��SȌ�1���r��1���5�5��
��3���0d���x'V(2�0#U
����隨1F�U��-p4�a-&	���C��3� LЎX�D~BB��ʗ|�+׆�G���|��s-�=���I��B��+C�N8ya��{����?Ġ�Ab+p����ą��ZJ� &���e�"�LCߺu�� �	��jڂ jڦw{zg]A�EmF0�:����'�W���ɇ~5�;��uK+G%��ź5N���0j2�8	|B7��_��!L������}v���?+QL��R���0+� ��V5����b�����"$`�e�0�7�Oߦq�`���浕,��4�䧀�!�]I�栠m���T�4`����$���<��(��"�ݛ���b����WV�jAU�q'��8Q��6uζ�lG`/�f��q�3�'0��
������&�����AJM>X�����#��s�T���,�{�NpS$�N��c��f�p� ޯo�6�]��s��ٝ�2(�N�p'uސNd`)�d�~��/I��L��9�]��ڸ�_q���;%�-5�)]�څ:-]�q�"����@wAN���(/�C����xHE���«��L�,���e�l�Ђ��	�R1'��J`;���Xf-�OwSl_�E�� ��{%=�S�p�e�'G9�)�J����8�S��&=���.����|X�۱��] [x$|h����nG��G��vm�i��`*�`
�h�$ؾ�=���vG8��96�,���}�><C�/��A����ᇏ��4��i�mI-����HZ��Gה�R���M�c�M m�D�j#�Y����؝B/�e��Y��C�W�<��;�b��,h¶��ǜ|���b�:q3��>E,�~؜uD1Hͬ�^���` PϽuk;y�c�3�p9_���D>_0���fJ-��y��=��'�+���e��S׎��1n�=T<�&� <�����+��ΛJ��N��^ʦ>�/}����uz���DﮐqԓJ%�<~Dd���aW��Cȁ� ��
�@�!�-�vj��y�dx�T=��:r��>y#������T�0/vl'7ϟ�\Z�i!S�S���#�\�j>h&|K�N�����ٵk�I&�����T7��7�I��i}/f?�����?h�n�WG�񓑄��`M{�J�|3A��'qMኖ��㱵�0+�{/��3j�J�`��,|a�����u�*!H�6>r��HKH���.R8�V���T�( %���`�G�3jL,��]�R���3�*��_vȱԳ�M��������,OF�(��*8�N�=��	奔e��w+���I�x�������V�NE+�K�S�#������*�J�z�����J�r��K%��j���)�^�EX:�h�Xp!J�JQ� Ϸ�nO����ُ��4��ߚE�mC0%*�LB��}� ��ظ
d>��2<�E/RU���%Tp�;�Hf ��w� yg�����*/M�������������D1E�(��F
*�s����h:!]!!��K�w "'�G,v�����dv��(ӄIp/Va*�V CҲa�p�E{�;`YJ�<��H	��J� �埰	�2��X������V���=��$��J�$��,W��O@ H9� s4�h3��i#&9�`-��kU3�;URl��~���E�8�ě-A��=<�J���{�l�s�I�)�GZ�٬(��5Y�- �#hgy+1�� �?)YE��(��QF̕4M�� <ߏ�4܌�b�ZR����%�����弔�t��7�}n����[J�&�A����X~��X�M��J�Ю�7Kt��2 �}@1"F��BS'�������a��W/�8Q�,��:�ٱ+��\Q�Kܖ[u�)�y&���
�/�X(J���D���٪>b6u48F\��#F�X�HW�@�!~���zuԙ��u��y��\���c�[�핷��j���J�ci�{��7�I��.U�@�'����&�����qy�kT��Av�V�Y!�:�
�~#�S�D��ȋ����бs�����y4U��؃`
"<�rڮ����v5�ɾ!�()��P��*D`5����ص�d��p��oJ:Մ)�p�J0���E�߀�`>\�b^�P7�pnsu�$�o��,�'~A	����q�yf�Г�V���C�&(,���/��m��:[��Y
�$�23��
�J�F�eJ5�~?�F�N	+R'�	"��i)2���.#�K�)"��H�#-iKs�����c:u�����A�;E^j���ڧpG�]�ae/��r��������w��Ȑ�ץ��0�E<��Lj_dg�/��X�k�Z(o~�?��"[
endstream
endobj
1 0 obj
<< /Type /Page /Parent 2 0 R /Resources 4 0 R /Contents 3 0 R /MediaBox [0 0 595 842]
>>
endobj
4 0 obj
<< /ProcSet [ /PDF /Text ] /ColorSpace << /Cs1 5 0 R >> /Font << /TT2 7 0 R
/TT4 9 0 R /TT6 11 0 R >> >>
endobj
12 0 obj
<< /N 3 /Alternate /DeviceRGB /Length 2612 /Filter /FlateDecode >>
stream
x��wTS��Ͻ7��" %�z	 �;HQ�I�P��&vDF)VdT�G�"cE��b�	�P��QDE�݌k	�5�ޚ��Y�����g�}׺ P���tX�4�X���\���X��ffG�D���=���HƳ��.�d��,�P&s���"7C$ 
E�6<~&��S��2����)2�12�	��"�įl���+�ɘ�&�Y��4���Pޚ%ᣌ�\�%�g�|e�TI� ��(����L 0�_��&�l�2E�� ��9�r��9h� x�g��Ib�טi���f��S�b1+��M�xL����0��o�E%Ym�h�����Y��h����~S�=�z�U�&�ϞA��Y�l�/� �$Z����U �m@��O�  � �ޜ��l^���'���ls�k.+�7���oʿ�9�����V;�?�#I3eE妧�KD����d�����9i���,�����UQ�	��h��<�X�.d
���6'~�khu_ }�9P�I�o= C#$n?z}�[1
Ⱦ�h���s�2z���\�n�LA"S���dr%�,�߄l��t�
4�.0,`�3p�  ��H�.Hi@�A>� 
A1�v�jp ԁz�N�6p\W�p�G@
��K0ށi���A����B�ZyCAP8�C���@��&�*���CP=�#t�]���� 4�}���a� ��ٰ;G���Dx����J�>���� ,�_@��FX�DB�X$!k�"��E�����H�q���a���Y��bVa�bJ0՘c�VL�6f3����bձ�X'�?v	6��-�V`�`[����a�;���p~�\2n5��׌�����&�x�*���s�b|!�
ߏƿ'�	Zk�!� $l$T����4Q��Ot"�y�\b)���A�I&N�I�$R$)���TIj"]&=&�!��:dGrY@^O�$� _%�?P�(&OJEB�N9J�@y@yC�R�n�X����ZO�D}J}/G�3���ɭ���k��{%O�חw�_.�'_!J����Q�@�S���V�F��=�IE���b�b�b�b��5�Q%�����O�@��%�!BӥyҸ�M�:�e�0G7��ӓ�����	e%e[�(����R�0`�3R��������4�����6�i^��)��*n*|�"�f����LUo�՝�m�O�0j&jaj�j��.��ϧ�w�ϝ_4����갺�z��j���=���U�4�5�n�ɚ��4ǴhZ�Z�Z�^0����Tf%��9�����-�>�ݫ=�c��Xg�N��]�.[7A�\�SwBOK/X/_�Q�>Q�����G�[��� �`�A�������a�a��c#����*�Z�;�8c�q��>�[&���I�I��MS���T`�ϴ�k�h&4�5�Ǣ��YY�F֠9�<�|�y��+=�X���_,�,S-�,Y)YXm�����Ěk]c}ǆj�c�Φ�浭�-�v��};�]���N����"�&�1=�x����tv(��}�������'{'��I�ߝY�)�Σ��-r�q�r�.d.�_xp��Uە�Z���M׍�v�m���=����+K�G�ǔ����^���W�W����b�j�>:>�>�>�v��}/�a��v���������O8�	�
�FV>2	u�����/�_$\�B�Cv�<	5]�s.,4�&�y�Ux~xw-bEDCĻH����G��KwF�G�E�GME{E�EK�X,Y��F�Z� �={$vr����K����
��.3\����r���Ϯ�_�Yq*���©�L��_�w�ד������+��]�e�������D��]�cI�II�OA��u�_�䩔���)3�ѩ�i�����B%a��+]3='�/�4�0C��i��U�@ёL(sYf����L�H�$�%�Y�j��gGe��Q�����n�����~5f5wug�v����5�k��֮\۹Nw]������m mH���Fˍe�n���Q�Q��`h����B�BQ�-�[l�ll��f��jۗ"^��b���O%ܒ��Y}W�����������w�vw����X�bY^�Ю�]�����W�Va[q`i�d��2���J�jGէ������{�����׿�m���>���Pk�Am�a�����꺿g_D�H��G�G��u�;��7�7�6�Ʊ�q�o���C{��P3���8!9�����<�y�}��'�����Z�Z���։��6i{L{��ӝ�-?��|������gKϑ���9�w~�Bƅ��:Wt>���ҝ����ˁ��^�r�۽��U��g�9];}�}��������_�~i��m��p���㭎�}��]�/���}������.�{�^�=�}����^?�z8�h�c��'
O*��?�����f�����`ϳ�g���C/����O�ϩ�+F�F�G�Gό���z����ˌ��ㅿ)����ѫ�~w��gb���k��?Jި�9���m�d���wi獵�ޫ�?�����c�Ǒ��O�O���?w|	��x&mf������
endstream
endobj
5 0 obj
[ /ICCBased 12 0 R ]
endobj
14 0 obj
<< /Filter /FlateDecode /Length 4371 >>
stream
x�\I����W������FԮxI챓x��sr�4@|0���|��W�DʹZ����k�,־���Z�X�Z�z��+��V6�����QS���-_�\�����|�K��C9�J|��X��PCS<�R�zx����?e��}�����Qp���v�ި�~*���+ �Ջ{�������*<ᛏ�f�/Eu�������|�湸�\�=���
�@��v�/]��C���M~��j� �i����U|8'O�����1�p_�5�D��7��jH�:Ť�Fwi�.l��޲k�'��Z���=ɹ��a��d����x���e��a��~��TU�T�LT��?V� 4x�/w�{���}�}Au��ěl� �R�m(�|��0�צ����6���0
.��'����\_~M�������z)U��Lb�Xu����.a8��5_��y�W�!��}��tð�eP�L>�J>�,O�X-�
{%���׋-3�Q�����黢r�wE�4z"dJ��Ms�e
�{͞�c&@��v�M$�F?sH@�6ָn�ѹZYp	}�)3+�/��i�w7����Js�q9�	�Ƹ�oȯ������9/]�N;tV<TsxK� v���O�xmW���+����B��q���i��|x��.��n�y-�ꛯ�<�{7-���S�C<������ÃNNԉ��U{��j�
y6�W����;.���:�/9<ofK/4��&�D;�'i0R�ߴ7ߒ`�緌",��좺ܙAF\n֌�����u�TO�֍�2�ʮ���T9�BK�#��* ��jS��ԁ�&:W���Q��dj24]݉��LMV�����4,~۫_�T> ��͛���g˓��mIV^Lw|q���B8F�����2P�=���Ű������%�ST�b���6jt��<?�����)=#ߘmJ;x��s�u�TF֘��/g��"�L1<M�n	�`Eh��s�����7
��an��+	�7쫠����QW����@��|����H�9��}O�׬%`�]{��q$�ks�)n�J�69z�=�6+A�E��B���ǵ�y�v��u�2?�^��~�C\�$�W�ǎ+V}�~깙����9�Y�����c�x���s�z,B��A��.�za[B��ߒ����[�RT��s\���Ґ�b�J�aO��/� {�sz~��^7�$�pO�Z�QXy�WZ��O�o�plrsQ��q�7H�!N�m�ʨL8#Ɖ�D&��+����8��ܲ� x�o<	 �xc�no�M`�!KcRԎ��u�۫��6�q�������E_99���څ�4v.�+��|�]���Ks3�Zm�z�$����/*��1�L�[� ����BH�E��n������V9���p_���][O(���� ��*�OVAY���n��E��)R�%��2*��JQH��ʷ�	
}GɁ
��v���f��%
�vD�v��	�XY��:-P�6DČY�
F^Y�+�#�^v.�$�{t�!�Ɯ���(�Gq{��+��i�OI��/F�c%��f�?�eb'�lY�g�j!i�)8k����Z��H���P��:}�A���v����ó'+�O�6��\�B�����Q;�h�o1��gD�̸����X�Z����f�2�h@�l�cy+U� TSN*�y�2vkM���YJ����4�g�g&G��g\3;����ݜ]�hY�oK��g���oQ�߲��#�yf���Z����cP�.�"�h,d�6��m���/�-�n�D�RHPO�
ElzD_�/�Ji����$!�;�_���C���[%&��C~���07��� ���Y��vk=l�b���
�V �aEֈ,������HN�� 3G�����p[J����8 >��HH=��6Jn��p�ݞ�%�0�=��M�8�+��{�VR���{�k[�I��ϩ7s.�XwӞXp�]�X�
�]X�oqު�D�ލ�Ng_�D"��Ys^���%�oo(x�J�dw|ND���z���U���1t�ڍ��	��'���Ԏ	�uZM�^�*T;�KZ�\�"V3;n� �;"�K<.��rO�?��I@9���:ۏm�wÊ�a��r���^Z�7������(�9_���Sx���������BR�.>/�5|�EW��������4�cy�H�)�K��}��{.��'���?v�;0�ή�����jX8���<z'^���kLҜA�5��SE� ���rƧ�:`���S�>u��h��P��`��Ӄ�0���_�QQh�U�/��W�rIb�
N>���t�����Q�{"�|e�H+3�����Z 6]��L<�Y2O1-ok�Z6d	ko��f�7y����/q���D�pRV?��;MH�q�X��h6;$�������u�7̫�:�;���(	I].����⡣���h�J<Y����/���[L����Y!ؔ��Q�q���D���K8YԵEI����J����3Y���Tv-�D}(������$FK��2����V7=�b'���zvQh}Hw�$�; �)�Nw�z�eڸ='T7����劐�ZI�3�pC��\%�9M�h��>:�D1Lf~8�R��3yc�ԫ ��3����5�4Lֲ�$u5:Jz2�ӡ'�k�g�;�i2Fd (�x�hǦ�i�Q��@1����Q�!���\��˧Bq��'e;A4��+���E��kͷ�q���ɀ� &�*c
U��@T'S�Du\�i�Ȥ��3���ؠ��%�"R+`j���7D�(�����ӈ ���:Ac��.ZP���ځ�hb�n��ٯ��?C�k0��0RHV'v(UȸfU�k�-��	,�T�b��ȳ�q���S {$�@�@�Q�FL��[�&�Ye,M���9$��!L{��b��t����OF=yk_��"�B��,�L&�/4�����Pﻤ�[qU���52�����O�{�ۗ��/�t)2d�f0�K���ܘhPkt"n<z���+�S��;]�e�)��QzVל��3���䇛�
UR���[w��	��&�?�l��/y�:_z� L*�Q��C18��,Hn�p�Ѕ��nDy�"�+q�8(M�sC>���m�5��m�΋�֞�"m~�0J-�:Ξ̙�f��~�̤r�=9D��v!�C�ab���;��^&�K#�~���_�x����l1ֽ�Fm��?9V���u�2�����i�S��u�g
(	:L��bg7��R���슦#����8����һa�t~�,�e摤�T��\�jzr?��P��G[#?�P2�ң��v��߁��)񐨂'��P�6 7Cnj������$�{2$����mA�	�]�+�|s���6ֱ�܎�e�1��QF1�D�7|L�]DQb�ͼ_��#ƚ�@��S򙩅�	�B`:����}|6�_���C��X��Tz�:M4��b��̮ᷖG ��p8�/���ڙ�����^��ƧK��Ie�@&˸3���L���l1\��2(c=#yN�Q*�r"N!��V���x(��'����g-���89�PC�镈���J������ڲ�ؖU�[���#�Eoo{5��[�/DNW�1P�n*�s-�	�Oq�e�/[�Q��G�`�a�ꭤ�?�>�$\�Ԗ������>i1�CO,f�\�=Y�1�^_�^~�LB�x�����M���z D{�k�Ĕ���[��C�� 5
3����J�;*5$�iϝÏy0y�[[v��W2��d�$�h��"�ޣ��2 �z"�jƹ\���A���FXv�H�I/�ԠF�Ƨ��P��5��teI��L�J�f��2�h;��ZzO�EՓ;��;��n�o���y �������p1cTR���}��-�Χ_��	��E�ڎ3r���N1Ǳ�p1�HR�� v��o�۶������Lf<K�7�~;���]]���S3�!Ʈfr��s 3�i]tD�s}sV���~1�j��֬g���ul�bw.w������W����G����7�.�)v��f�İ�-1f� ���17��i���K� 5�6��Y���L�QElD0���[�;fy8�i�g-�I��5�XC�K��z'�5!r+nXwƧcwF��;����d�n0������ST==%�}4P��p�%�kOax?-2�ҿ���,J�mHSL�9���Se��*Y�r]k��G�Q�ĠZ���DMD+�J�oSb�\J:̦�n���w�O]񝴍e���P�a��� ��������Q
endstream
endobj
13 0 obj
<< /Type /Page /Parent 2 0 R /Resources 15 0 R /Contents 14 0 R /MediaBox
[0 0 595 842] >>
endobj
15 0 obj
<< /ProcSet [ /PDF /Text ] /ColorSpace << /Cs1 5 0 R >> /Font << /TT4 9 0 R
/TT6 11 0 R /TT8 17 0 R >> >>
endobj
19 0 obj
<< /Filter /FlateDecode /Length 3862 >>
stream
x�\I����W��I[��4�v�=	�q��p&i8[�4@|0��y����U�*u�P-�||�Fj~�?�?�o�2��Oy��}�(Cu�t�l�0S>4�������Oy�3姭M��u��}�=���}z�������o����{r����Uߛ��~q\׍�XO1<��������Ԙ���b*��ix�`����=����C�ޖ�`��F��D/e��;E/ȟ�$�ɬ��g����2(_r||�n��<v��2a���#߂�o��C�ɸ&�l�8�4"g�m��rހ��6�	�6��אR٨(���f�&z�N�h(@�Ѭ�a;�݀��	��7@��w���yj��T��X��]��軲���/�ԁ�V�e�0��Vm^<�Zb(�%����8�Ty�A����������='B�	f��A�Q �p��5�#0��YyA4bK�q<�
@X�v.H�j�
�s�D[�#H`G狔���DI�*1��`�rz6V- ؎�N%A���H��RƠ�(j�2��%��;ey�<⋅�+ҙz��ͅ-K�+��K���� ���l�x�̿�~H#��w|@�}�[�]X������`��x�d��3��`���4��p�K/F�.Q
����b��+�E�D۹����*��\��Y1�����#F�xs0�5M]u���Xo�lO��0Ӭ]<~�'K!�<, �%K�1�B��!��j΋�S�=ԕ��M�,�H�/���:
I�T���
d�i�s����($Q0��s�~>d�ٝ�3�U?�|�������'!ݘ�^��\��y��V���]R��c�[;4� ��V^�n^Iʵ����GH��h�Q/��KD�2���Z碯(�����]e�B��_�09�?�C3[�p!P�	��npKEa86C�L�$���e������^*�-p;4+v��]�� �n�GD�Y{4״UW7���B��	!�O[�%�;���1�!�n��Z/��"U�׫<�ܒЩ9��N�=�N*R��ܣ�	�i5�a\&���2�יV+�����`��s՘9�]W��G+�ꧾ���K���:W�~󝸐#�ljr];b�"�ͩ!Rҩ�����"4ܹ8<��b�	��t�ܑ~5GH�87B�9o	���JB/�)\c�c{��c /�!�!�e����N�.Қ����Dr����n�yy��EW�7�vk����< [�W.
������
~��y���$�<��./�Q��B�F�p_�����RZ��-1�L!���x�Ǭ��,0S��"�2%i�&1��N�3(�S�Vr�B#��3L������DX�ܼn��=99=pc��;��LW��Xh(�i��$���HHl�Q��	>!�T�'NZ�qE���n�����QC	)�mٿC�I4	ޠV��x�,L�)��O�Gc��c���'�N���u�t�� ��'� &;^y�x����f��T�r��_�TL!�7�����7�9L+s0�U��YI1;����N���Uq����qa�6e��BT'�2��E�S��GM�eJ����H�r٬pn�ԳU��3��50�4��k���v�.�Q��J�*���'PC+RQեT�'�K/�DE�ڔڡV:@gE+�p9L[�rt�ā�A�ez�o�[�0��X� >462�H3p�Tx�����$������I�t!1�u���,$Ho��dÁ�R�H�v�,#�a�M��0�>�sO�0黆�[چ	<�#��}C��M3Yg����a��9+������p�y�����H>6�^N��Aa	C1����� �	p��_K�"��`ҏ��X��*�i&4�s��M7H�`�'�����h�Șn. ���g�?�gF���DW����V�J`e�{����Tͭrf	P��*���Q$^�ǝ*�#H
��q� tC9Ni���sk/[l��T(��D|U����8r��H2:50D�~ۏbFi�')<�R`Or$@ˡ��T�JNG���à��N`pn���P�����P��M�cao�	�
OV�:����r&�F`�b�����E��pjy��U%��ݘx��nL ~V��~�l������ T�t��wf=	簾��G�)aݮ�'��S��t��'�Ia"�@ޒ�$ C�Ay����[��kk�G���s�{�in;$AO�u�����\��Sg.B��&2ϣ\��.G�k����\W�2g	Q�Ħ�N W�ź��Ԥ�!��[�.�h��`��wev��������\{l�q�u��
+d��B!��4�Hλ���_�0d>��UV���d0*X$�n��I���ph��9��I1�J'Py��l�6/���CY�#&:��B���:e�܄V"1;�~�σ�r�Xt4�n������8J�'Wi)KK= �(�X?oB�/�b�GedM͒R3Y����P���e�����Eh�B����WL����}d7T`����0|I˲�]���]�i�Q'!�X.0�SUi<n@��@�R�,w0)�S��Le�z�`R]"&7�ɜ���L����E��dcsҐ�p��nEѣ�1r3�� ѿ	���N��ҴuZ^bGـ�@cA��Ȝ[4R�K�(�^X"� a��F�RFj�
�mT��]���^D4i�Z1U��r�HO%Ol�Rz�p�.ny��侨�'نua�p�����~�V���'�`�py��X}����tu�|z8��)^�k���u+��I���9�� ᦗ�hD�ָ7�-�;���Q��զ����r1�ѓ;\F%�u�v�N8�c)��!�j�D�;C��śc�`�WC+��y��>�:J|\#��d[��oW�[|/X�ў9�+��T�	�m7U�0HO2�QT��UAg�%�q�ЫTV�gc���,�����諦v�)��yYAK$��°></�xaS!��Et	�QS!@Mm@>6�5r/[�Ío(\.��Q��=f�.����ҠZ:��PE��E(�d���r��'g��J�(	�M����ע�@(�/��ʕ�G3\�"�;%��&�Xy��8 {��}�ٵ�t�v���6����2p���pb[�?鱅�;�K�}�;�M�<U�ޱBu�/�.A}�6���O�&I�ƺoEu���(T'�XʗL��B��-]�P�	D�Ϧ+~�Wv�Ӵj���8Q���� ��n��.����Ь^>K��.�ڧ��3@��כ4�ЗYft�%U��w�)�A�B[0#P0��0���3�@7*,4_iU��[&�JX�.�a���O���<���$Q&j���dy* j��a��K6��P�[!:�t�>`,����e�r�Sn�Drr��C�� J����P����/Z"��W�>���=�kT,�O�W'�~���R�Ґd����d񪗳(�C��4yW�zɭ�{�?�
v�Ⱥ��I.���L?����L���g��_S����$��&�8�"��:�/ݥN?�K$^��`�6Т���V�<�G�w���{j0s��A`+~% ���.�P�$��Xa3_2�� �(�8�>�%#i4CKp<�/�~N��u,`���Wd����\r_���k���V�m������,���p�S݌�D��ێQ���!Cu���2���0�/����_2xM�M�X7
Q)�oaߺ���P#�q��FPN���h�I�N�� ?�$��?G��A>�ǀT�� �ީ[)�ŭA�B��o�����p��	��WV) _��'-)H�@s���q�%]a��^��Z�1��1+����8�}�::
endstream
endobj
18 0 obj
<< /Type /Page /Parent 2 0 R /Resources 20 0 R /Contents 19 0 R /MediaBox
[0 0 595 842] >>
endobj
20 0 obj
<< /ProcSet [ /PDF /Text ] /ColorSpace << /Cs1 5 0 R >> /Font << /TT4 9 0 R
/TT8 17 0 R >> >>
endobj
22 0 obj
<< /Filter /FlateDecode /Length 3903 >>
stream
x�\K����W��d�i�������� 8@L#���!���?�"��W���U�8�è�b�^��������|��W~��l¿_>�PS����n.���K[~����R�t�\OCӖ���?��|�O�cY��>zDe�|�|,/a��1��:>pDa���R'�w][euv�B_�F���:���8�"yH~����E�����B9Hi`3G�RG���������,�]>����sP�Q=���j'
��D�.���s��J���:	�Q��ć���ǫ���R��(K4�~�ʭi�{(.�P/�i�B�"�zNv>��d6Q#��hty:ۼ3��]�8b�V���\�\�i�8Y.��qH�������$�d�Ώ��{�[Wi`k�>y�F����j!UL*#�[�6g�Cn�Q���!cɲ7��#�vt�I^6�ʦ��� ��R��QL{��L�����
�)���o�)F1u�/�ċ��s:����%�9�ݭ����,L�#�
�]Y	�z�KfV	P.�_��ͺdvb*�;�v����( ׆�/�1�&��n�G�DA;����Pn���& (+���	E��9`�HI�ĺ<�D�*���?)l�VE�+�%m6Z��)
��v�-�g5w��h4��0W�}��<�u@P�k�M�����nW�d]&j��_a�[gqc�fhsc�qd��,��O4[Jl�8�P��g�	P��`)�����+������8MeƗ�Y���DV���'ڒ�ۈ�z���w!�z�߬�j��=��~��fN�Y���ǲ�_V�1�.�Fբ�e^<���.���w�
��y4�"i �4�׽��rX$�W���� 9�O㧨�H�L3BмB�=��~�'7�B�*q�ۛ�~�3����^��d�Ц�j(7uM��!a�%T��L���z�"�bU����fV��U�[h�h�t�ʨ�������B��D�[�1I`���*�!V	�o��aJ���t�l�
I����c�,>�ՂAa�@�Z_� T���a1L����g���;�
�nM0-�/�A �F˴�#�O���̉��9N����`���	R�I�9f4�~W���<�!|#�$�/�� �k�s�^T�P��^������F����ed�";�=uf1w����&�l��t8c�K�^*�qȲc��ã�}jWz�1�
����Oϝ�hn�����8��c[w��:ow��"Ns�K�l,���.
���[#|S���R���C�D'Z3l�{��$��* �-A��)�O�t��:f�08	����ݹF�é�6���0���S���\'�A�'�7f�������go�G�o2f�	B�I�"E��nl;�ӗPXʳ��P��s�a.�/� E�:`�Ǎ��#t�P?�T�+�4�(��M�H��D��^s	z\��_O�6E�}��N������ic̕@j�^Zl��J~5��x�u������	��KH�R?Ԗ�IصSyQ
�g ���.�Bh�I��I'����ɢ�4�����{��:�o���۪fk8���>�@sB_(�%�x��X�2���%�I�@�����E��'��-VĎ��e3]�́�er�%��K�(����I�0�1�o��o�͖�wŊ%5�2�,dV�{@�6"N����'��������n��ւz�)�A��Hdr�알�Ck&�e�^Cx�f�Y���[�f�#���Hպ���=ݲ�PѺU��%��2՛BiG]���V��]���ejh��ao)�VLDm��H�M�w|�ۙ�X���7���p�nT?�iDH�;|ߩ�erIAO|����㫈|�������{��悺�7N�	���QE�{cAv��e�ͳ�����1����=+�zP��l��۟u� ��ۑ�[s�ߘC�����Ć�Wʉ���<͠�$~��8
����z0�E�0%;��3�R×�Ѣ�~t��z��)Egi�\�(�:��6���,��A�u��[F�C���gJv^/��%2�:��+AǴ0�Co�� ��ł��y|��z@ВB��*%7>��v��h��ֶ]��E���P� �Ь���@�C�0L"(!_˘f���G(�%4.'�;����I��^���U^H3/.����i]��s��<y�+)>9%�
�r��x��,�Q�����1�}�ۈ�����kg���5�/S�E"���%�H��I�_���:�`?z@�_�>��d`57,�(b첛n0����ԜRB������o:�L�BL)d�GĠyc-Iͣ^6�s?�	��H��PFh��#q��Rڑ�#�_�� ����{��K����0��'�)e�6ơ&
|�(��P���Q�:��� ���"�^�
�*}^�Fi����pR�(��t��vl��iݯQL f�	x���ݔ5 @��kp��>ѯQ:S�.�]j���C�F1}�̈́�f(G�;`�*�����(��܀0 �ք`]�_E���M��G��X!U�F��+o
AS� A7�#v^���ZZ/6��y���|-���j��so��eO����x�&���l�c����i�&+VMZ�����7K_�ĘY=e|��d��q�8Nr�5�I�=Td�|\�W1~�P�8�w�D6�)X�K)�5��ء G�o�.>+�1j����n���28�'�!�p��{��g��� ������ײ.�� ���顋7�R����B;
ˉ�����TM�q�ٟ�p���z��G���=2��$�M%s��(�\)~�=��|�QN�ՏE3Iă|╏���4@x��L�(;!=�#r27n�XF�:{%���6��@/~�)V$b"���F���*]����Uu���uD����>�1iK�����9��cf�'�S:�t,�Ӱ�	����\�Z]�a�j�y1�Q��䐡1��
ɍ�Ml�����j�7A8�;�P2g���c�2��I�������Raۓ�/�^�O���� "��I��b"�J�&U��w��q�ӎ9{5c���%���I@�9s���+�t��fTv5����D�a��b�H0�@U��c/�2�䤫��۫�ڧ+�����4l��bV�Xh�i*<��b�O�-�%X�"D+�sx�s�@��8��~�,h4��D~�L������ �z�˫�=�2�_~�izk�X���VV���h�p+�r¨Ŝg���t���T�o4�y�,���o�$��˵R��A���s������/��\����=[�CZ���.� ��/��qL.F��:�W������/צ����	I��%��AfXb')2fd)U��Z0Z�v]���x��A-�^���A����g�R�?L�0d��$���@�1�@px*��+��>���)��1i�r���UE��E�m"�0�\�`��G���O��u('��d��_ GЉ���A�?�����K��*E��Ư�F�2��0�!�;���q�/�[!�|8IV���7M���i��$��7�[����[�O?9�Ϸ<���T�'�T>��
��~�����Cҋ���n1����2A�=�s����P8�ê�?#h���;Y��N`|�\l���RJA�^-����OQ�E?i��&`XK&���۷y+_n���uKux�'�wr���/���inn
����&̘VT}��$���$�L�.�] LƘ0�!C���`�;��CUO��]'߀��ڊ6>�ȇt9ƾ�^Øԫ�5� �҉ｗ8��j�t�<+�����}�|w1
+z3QU{��R�Z<(���as��b�oꦑ�b�?&��[�|�"٥������7���W1��<`��
endstream
endobj
21 0 obj
<< /Type /Page /Parent 2 0 R /Resources 23 0 R /Contents 22 0 R /MediaBox
[0 0 595 842] >>
endobj
23 0 obj
<< /ProcSet [ /PDF /Text ] /ColorSpace << /Cs1 5 0 R >> /Font << /TT4 9 0 R
/TT8 17 0 R /TT6 11 0 R >> >>
endobj
25 0 obj
<< /Filter /FlateDecode /Length 3930 >>
stream
x�\K����Wh=�m;��V��c�g�ر����!���?�"Y�ǒ��U���Cw��zW�X��o�O�o��������e���A�����o����غzi���_>�C���n��ih�r��������X�����e�ޔgATV_�˄/͛��뮬��!�7�f�W��8���\�U�����0\���UE������ˊԾ4�pꟘ�I�^�+�3��z��9փ3"�31�Ȁ�"ȷ���+Of��n�$I���^����N�D�K�D��/�÷���1.��~�JzA!^P����]���]=�\F��ʭh�{���Xx�G��/h�V�	&fܺ���+�_��I��N��o���8so��r�
���R�-*.͡�W�>
�듁PT���"�vÐw
!��S�CSBJ�H$Z7�Z�.�T��<X�֍�
e�Y�I��K�*�h��������"�!���@�`b"��h�FӘK��W�^O/2b;���P��R$QT��EF��O^1��Ī���v�H�!C�YuST�&VK�eЕ5���q�!�ӯ(*�|q��x���*-+
�pyEQ�"��TB`�`̑�`1������r�}��؍Mʽ��9r��|O������G"��{��H]����~o���@*<������zh�2�����&��o��$Q�ᳵ����`����NJ�3EIRr̅��W��|�
�;�&BB31���$R���R����4�:�P�Z�0���4�͵\��K�*rri�s��Ff�s� �Gmд�L�!JB���H���!Y��T_@��Mu�wjq#���9�v Ҟ��ϒ3��+P�ϔ-'L!e� �,$�Ȯw�4�y�`��3���W� տl6Y�
�'y��h)�`GP:H�oJ�y�XT1E�Z���6]��N,E:D�e*��X"g	Q\[ޟ]���Y
ɔ
�'E�:ܙU�DT�NtgR���}U(z�W��s,����*����\չy�]�	Q*ENʚ�>�n榞�J�9��/7�bqꭎ��N�1�C�~sr8C8��'`���0|o�����9�ui��M.vw�����Á��LBj;�����c�z���z�2O;Z�����#� ���@AD��$���Uiߺ��c0��h_i��'J�6��f�Eq
�Qd´�x	��,S�1���[�C`c�b���6��I��j�J�DW4������BIS0!D�F�=f�CΙoZ�R�n	d5;B���#�7�<.�B����o�O-�ù�>9$B_�T����v�q��~p�)���m0E?x���	�|���^�rX�%$,
F���}��^]���zj�RdS�Hq��}���H�����@B�l<Nm=t]��s��G�G�=V��	�P�
�a�v�oxȌ�H��k��F�0�UV_Ʀ^�q�AhP��������12!EM�4R�.�4�<�kq�d��ڛ��'9(J�Go�]�^��L%�kIOL��%�M���.>7LM�wO���|���ǩ�y��Ց���p�v�t{sG�	/E������G�{C(���4c���Д#��Y����e�>�ܓ�qC��^��^p`)��{�.�걺=9T T�Eb�$ԝ�j��t�1��A���0E���NT���J2"�i�`p�m`���H2Q��E�LX��a�`
�dOE/��(� �	�4��d�u���[�w�$jhc?aQy��3����f)}���v"��琱�s+��
�����QfV�篥Fw���<�:~�!!�Rxĥ&Db���	���I�)!��H.coDhB �F�s�3ā2�,�j	�v�K�%%&ͻ���uBJ�B�ǋ��OL.�w�����d�I�i)�՟\���t+f^�����H6:�T��ֳ!)ԟ����������ٳ�]4��"�;g��[f,�/������뎚�Ph3H�����!
�*(`�q�zpiU�%P�-��-�l�mV�-�0��]���97ʶ5O���J`�BB�a�c»�W�Ts��i �nSJ�w"��}�7�=�7tfR������|�wu�xf�A�C/�,����ug�A�Q9:Hy�!�l��.�B�s|�N��E�k䛛A��^N�F����Bk�Bsv��1������Y�[��=��˳��	�HY�!tR�KY���N���_"��@�Ny	huRJ�ɐP	@E%O"B�ZC`��Ȱ����>�xxҤ�4
:�e#=P�Dؔ��k\1�ZK��\���1c�=dKs���D�R��(�{�d8�N�M(��(ߥ�&��F0��NP�-r �q $�@�`��z+����?�{f��F��&���M���Q�/��9ƻ��*�~]	��
����Ri+���VId/���M�ьmԤ�?�'o�u����2�7���](&��d�2V�JM#C�ǋ��c[��P9�Fz�����b�cG����bY�M!�*S��T"�E����^�0Ǐ.�P
K�|��E\c�Bic��W�~w�>���]�e�������<�����{�) �����xgd�b�ZJ uf��Nv�2͚��$,)�/�.\�m����R����c\{h�2�
B%	ʗ�.r��;��H�'�P%o���u�gm�,�����j�|�����}w�ҿ����&��H=:b��K)m�+��:�)��~Y���us�j��R<�-R�����g.Qv|ԑ%(#��8W%�4���: iS^G��';]���T@�>1C��V��z����U���ˠވg[�*0��L4Zb�ևB2�Ŝ;�>[+���\�$�����N��U��{�~�9D��as�=�ה���ZU�q���ϯ��q��i}����~�z|۷���~�o8j~�\q�3�	���G�
7H�p��P����Mm_7��I��|��
�C���{l˕c4��c�j�F�����j.�z�Ǟ�fʼ���<� &��H�:��0B���]ho�� K@����������Əx��Y��.�U��r�r#[đ�2���X^���Y.�{���ef����Ci_n[}�ˑ���ीAy�S�az*`0��s}��ڨX�u|�ĹU#������b��%q��v��n�t>P"έW����&�dˏt��!^	By�HZ-J.SOђ)	�˙P�:��n�����'�U"�qf�VA}ML��4��.����I�TG��X�DB#��d�N�Io"���votݖ�)���DȈ��ؐ~��Ý[!}�T������D1W��NJ�T���{{x��aǪUY�Q`�5м!�!��t�f��۵�]*�<���S�5n;,�ׁC'�i�e!�y>ze�e�Q��E�� 6�h��V�yrR����U� �S]"��]��CGL2�eq��v(��^��e_����=ɏ]V)Z�3���,0�����]�`�KI�8�m��d@�eE	�i�e�T&�-;���E�&H'wb�P��A^ޙ��X�����qmd{ 0��ޱw���r?��c龎L�+25�W����QB�.�c�z���ǻ(��5�Ľ$�����N��1VG%�b���pu����c�E�3�zi~G�tyJ>9_��F�)���������P�|b��a(*���И?	�!�rЪ���9�B�R5�n���/Z�.Ic���f40���n��Ch�Z�Hb�4�i3E�^;
���҆j��]<)B:�5�9h.x�Z�Z���Ͻ��P��8����ו<PR};�-��'<�O��f@��ؔ�}D�x�L�o\'��i�Ǯq�n6�1hkͻ�7#7��4�'�0r��5Z��&|���;sw�1�Θg�Ft�)hU�u}H�&��;���O�|d���0��@Ν<i�����
k俾8�����s
endstream
endobj
24 0 obj
<< /Type /Page /Parent 2 0 R /Resources 26 0 R /Contents 25 0 R /MediaBox
[0 0 595 842] >>
endobj
26 0 obj
<< /ProcSet [ /PDF /Text ] /ColorSpace << /Cs1 5 0 R >> /Font << /TT6 11 0 R
/TT4 9 0 R /TT8 17 0 R /TT10 28 0 R >> >>
endobj
30 0 obj
<< /Filter /FlateDecode /Length 1975 >>
stream
x�Z[��4~ϯpw��ޔ�q�81�"�	*J[�SxX�B�}���%�c��ef�ڇ����\�ss��x'>��/�hq�E��ߗ;zT�Ƅ{�a�\#�>�{х���8���]W�O��~O������_܈�?����V~mkT;�7D~��bg�Xk���!�Q�\B^�x}�|�m|p��~�M1$V���ߋ���*l�^�Úwg)\k�tu#L3w���ggq��:�1�O1�W}=��"b�#�G;W0+٠j\���?�wp��G�<$��:�������W�����	a4�p�cZ!˫���Ѣf8�V��!m�eh��<p��A_d�u"���-���w���K���ˆv{_<��0���mZ�g��p ߒ2c�^NDsN0}�&�`�
4+�m,�ް�Rp�{�`����̯��"��Neb��&A�Sl������<g�x2)hTH���`��,����	�B�o�^s/lșż�0v���`Gv�Ag�^q&S��o���邔8G����L'��P��.E6w3=���[���aL���!�|��s9��'��++�UI�?�uJ��%�
P�m�b-�C�a���&'.Z�k5F��Z�->\��u�����P"�D��4��6� :����+��h�1gװU1!EЗ�w�|H���)
��ׅqFo�q^5SO��Ih����z!IR�-�b(�t���k��#/�#U.bR(����J�&��:Ј���3���^��+Ǽ�R�!�-1l�A���掐�����ζ���Pu��rS\/�EԠmH�iѐ_oPb�]�)cWؽ=����ٽ>��kוݒĖ���UV�ۑ�x�* �B& *�B�Wey�ٹ�\H��%۩oI>�d/�ĭS�z��iU'$7���>�K�;u���<��j��ن=���
�JNt�2G��-B�oVM�؇A��������<���A�߰�푩�VYӃp��<f���:\�@����Ӵ�o�
yK�3���_'�5ږ�#�b�1!���QP��x9 s�\$�f傩	��f��-d{rh����v4�5��ef�|l���C� �(��$'���?�9c��cQ�U]����Τt�[�k;
9m�ժrCB]�,�X�
S�1�X74}�u!�mP�Z��c�V: ��0'�l��Ϻ[�!Ʃ�AP͋�;��PL���� \�����+P�A�;: �`��'��Q�����ӡ���*��[��_��Y�8ge2i-��1L��+��A��7���䢗��'T��sLBo���O����1Ƭ_[�Z8RSS=z�W��]$���� ���;tb¯�3��A��z���b��1��t3�t�-u��l@��F首x�����:�{��8�nk��ҽ���E5���~KS�d7P�H���0}�:��D�H+6�ca��vͬ�'�1�W��`>ږ��^ȼO�̅�An�|_�W�ƺ4�b�WS��T">h�f��s%�u:�	
�l��GW�׷��2}�����X���Ĵ�j"��H4�z�O��5e���ޖ ��^���� �l�R��w��U����K��������9�C�74���3��x$pB�"��1��Ӄ�.ۂ�$���7��]�=)��DJ\���=���lΠڰu�Y�)�f�ނ�b�g������s�?r�u�g��%N9l��O1L�~G���<��.�w����08���m�yc"������z��/K?T�����|��s[@��4�-rǬ�'�]ӧc-�{6}k�,��VQ���F:�0�����)��|������O�Ǝk駥��jh\�O7��sÎI@H �k:��o* u|41?2�euf&+a�b����ӑ����yQ�x{}
=��*{�$R����*�����;Z�x�?$	u��j��mX��E�����q��N�g;3�}�ٻ"i7�
endstream
endobj
29 0 obj
<< /Type /Page /Parent 2 0 R /Resources 31 0 R /Contents 30 0 R /MediaBox
[0 0 595 842] >>
endobj
31 0 obj
<< /ProcSet [ /PDF /Text ] /ColorSpace << /Cs1 5 0 R >> /Font << /TT4 9 0 R
/TT8 17 0 R /TT12 33 0 R >> >>
endobj
35 0 obj
<< /Filter /FlateDecode /Length 3498 >>
stream
x�[m��F��_�쑋g���~wA��K����`"�ND�CJ��%�ꪧ�m������]]]�/m�O��O囷����/e���������0�c�-�}(�~,��O���2�]9�x�P�y|z��C�ϲ��P�@����Ӄ�,�s�~f��?�ߗ�ߔ|�L<�c�;�c�?�2�ah&ٱ�C�[V�����F0��5�n��-��1�&B��'������]"8�}?�S3�����������j>��աP�S�����1d�_�����j��
�= ���7��Qy�F�#��
<�ǜ�������#Y3t��ۋ֜�e��2=88U@�PE��>��7y�.�B��S��:��/ncOo���� �_����k����
```

## Family `mesolitica/wav2vec2-xls-r`

- Representative repo: https://huggingface.co/mesolitica/wav2vec2-xls-r-300m-mixed (36,878 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `zai-org/chatglm3`

- Representative repo: https://huggingface.co/zai-org/chatglm3-6b (35,003 downloads)
- Other repos: zai-org/chatglm3-6b-128k, zai-org/chatglm3-6b-32k
- HF license tags in family: (none)
- Current atlas tier (pre-audit): B, E
- Card license_link: https://huggingface.co/zai-org/chatglm3-6b/blob/main/MODEL_LICENSE
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

