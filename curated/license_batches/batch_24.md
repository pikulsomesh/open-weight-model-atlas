# License batch 24 (2026-12-07)

> For each model family below, classify into tiers A-E per 03_license_tiers.md (strict policy: debatable cases take the more conservative tier with a treatment_note). For each, output YAML: family, license_name, tier, conditions (list: mau_cap, attribution, naming_restriction, aup, maas_restriction, region_exclusion, output_use_restriction, copyleft_scope, non_commercial), the verbatim clause (<= 2 sentences) driving each condition, effective use-case verdicts (internal_tool, saas, on_device, finetune_redistribute, api_resale: allowed / conditional / prohibited / unclear), treatment_note, and confidence. Mark anything ambiguous E.

<<<<<<< HEAD
## Family `imvladikon/wav2vec2-xls-r`

- Representative repo: https://huggingface.co/imvladikon/wav2vec2-xls-r-300m-hebrew (142,874 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `deepseek-ai/deepseek-coder`

- Representative repo: https://huggingface.co/deepseek-ai/deepseek-coder-6.7b-instruct (55,469 downloads)
- Other repos: deepseek-ai/deepseek-coder-1.3b-instruct, deepseek-ai/deepseek-coder-6.7b-base, deepseek-ai/deepseek-coder-7b-instruct-v1.5, deepseek-ai/deepseek-coder-7b-base-v1.5
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: LICENSE
- Gated: no

### `LICENSE` (verbatim)
Source: https://huggingface.co/deepseek-ai/deepseek-coder-6.7b-instruct/blob/main/LICENSE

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

## Family `nvidia/segformer-b3-finetuned-ade-512-512`

- Representative repo: https://huggingface.co/nvidia/segformer-b3-finetuned-ade-512-512 (137,765 downloads)
=======
## Family `nvidia/segformer-b3-finetuned-ade-512-512`

- Representative repo: https://huggingface.co/nvidia/segformer-b3-finetuned-ade-512-512 (137,238 downloads)
>>>>>>> origin/main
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

<<<<<<< HEAD
## Family `jonathandinu/face-parsing`

- Representative repo: https://huggingface.co/jonathandinu/face-parsing (137,536 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

### Model card: License section (verbatim)

```text
This model is licensed under terms compatible with **BOTH** the original [SegFormer research code](https://github.com/NVlabs/SegFormer) **AND** the source [CelebAMask-HQ training data](https://github.com/switchablenorms/CelebAMask-HQ) used to create it:

> The use of this software is RESTRICTED to **non-commercial research and educational purposes**.

---

If you use this model in academic work, please cite as:

ʼʼʼ
@article{dinu2022face,
  title={Face parsing model},
  author={Dinu, Jonathan},
  journal={https://huggingface.co/jonathandinu/face-parsing},
  year={2022}
}
ʼʼʼ
```

## Family `nvidia/gpt-oss`

- Representative repo: https://huggingface.co/nvidia/gpt-oss-120b-Eagle3-short-context (128,599 downloads)
- Other repos: nvidia/gpt-oss-120b-Eagle3-v3, nvidia/gpt-oss-120b-Eagle3-long-context, nvidia/gpt-oss-120b-Eagle3-throughput
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license
- Gated: no

### `LICENSE.pdf` (verbatim, truncated)
Source: https://huggingface.co/nvidia/gpt-oss-120b-Eagle3-short-context/blob/main/LICENSE.pdf

```text
%PDF-1.3
%���������
3 0 obj
<< /Filter /FlateDecode /Length 14817 >>
stream
x��ے�Ƒ���)R$G��t��L�IR�HV��;;�w5+q�Ffckk�Ř�i�s����@UY�1+�8x��=������������_���쿿���n��Y�����=^��Kw<o�����o��ݮ�����{��υ:���=��o�����o��~��l�����g�����s~ۻ/����������m��5�^dS� % }�?��� �N��ww>�w����w�ţ����~���k��s�c6���Es)�z�j.���]z�A�?�g
��ݽ�،@���V ���P��S�ϰ���F�_�H����FK���~�:�Cwi��{��ߌ���i)[�/��ܝZF���HݔT�w����=�� C���Q�<*,\��9��}���1�L�'��e%��~S���v�����gDg0���x���������e���,d�RO��}��~7@�9D�T,	c�%�1&�+���=����"	���T���'щ*!"�"�"�ؓ:�cQ'���W�B���I\y�߭ts'��GNu~����'x���YJd�Eӗ&a>&$������ms��A/��}�zN��
E���_�`���� _�X��!���\H�2@���"��2b��������)j���=y��/�m�@�X^��n�.P��^���(r�g(*��|�=#���	�n@1��9���C�Ź#��&�a,B���V_/� c�I��,�ѩ1�A:�@���]f��{�п�`��O������)�����D�.�cx!Oԁ[�p����-�����9�O�������r�p�e�����[ʢ�Fm���l�c�w5����d��}M���,��PLO���k��#Q�͚� ,���h���QWv�8۬��&��p8��\�����~�=�e�,Ǯ�����~k����Y�=v��u��������î��_�T`+�w�@8�����P�_%n}���L$�v�i��ޠ圎���;*�Ĕ
ά���7�Tw"s�n�xr�
r�`lw>&r�X��O|0󮘀��	[>�����Tc���;�gMy�*,����ɵ5 4AW��2����>0u��ն&sow���m�o�_w{y�&v5�Ǭ6���`	״6��]��l���R/�����];<�0G�D
�^<te�&�z��w���W�	��yDމ
�xDVv�5+N�7L�)F2y��s�JN�TS���1Z�ӡ;��p؜�a7\�H�},�۶(C�Nf�R[�e�5J����d��TJd]|f�v-]
y8�w��r�2�D���<�ϻ������}���Y<D&c}B���Y�+�cḘ3
����q���{���1τ�����vh���D���qw��!�n9�KI6o�P����r=���O�a��q�0|���&�Z��+8^s��@
�u�+��{�_���P�ѲA�!�5>zA@�_���'�N��z$�')��M��g#i���8�)��#�Iw:��s�ܐ��x+FI�~�r��wW�9����	!;�G_LA��Q��p�7� �l��|��#_:x\qvWS٩�"��d3=����3!S�)�8\N����oY���@*�[Y��o���l�2V9N1�� }�Z�~����L|g���G���R��=\��xC+E�[Hw4��%5A���OFa�:v��Q�3:�^��ϼ���h�&vn�M��&�*t6F�"=����@f�.-(Bb�ON)�S5q0��ө �I*�����ۤ�6�N�L����؅y��Ƃc?ke>��e��W�6�M����,�s�K�-�8���z��K*/cDU�&����^_B�4)k�6 ����\����L�Y�?�Jp�1o��FVl2.�+�Hψ]ʔH��V>�B!ɗYL�*Dځ׹��˥h(�����(��R'Xq�BI3R�� ~"!<�q,���1�X�dZˠ�&�?��z`N�\`6��	�a	�����0�[\��[�/� �dS����lؤR��we����r�C�Ü�����6R��΁y��dkq�9�|���ׁ�l� 1�ʔ�^����˥CD�>G�׍�����p=�t���:�r�ϻ�xm��̙;sv�w
�"`��5��;AD�����:Lyb�ӛ���%�)9���ŜX�;���c������`�]��ED��L|�d�u���`�r��0�V(�rJ�":�
���:u��W���z$~�A]9�%�o�jA��J�f{:)���ۣ���Sk	�l8�.�(KMs�\v2��� ��_�6��4�'��4�l ���[T�����p�/��NE����Gk{5�a��bҙ�GK�
��F�Iˎ��,gh�H�69��|w(�빜i�~�#�x���l�!�#��G=7��sQ��r�6w�!��A8@��''(K��ÇxK۵�����=�\�0��lG�+a�0��j{-t+y!>��e�ʒ�ZE����E?���紏�-%/��:ɛn��'�c�F�Xb���U�Q���_���$W�@f@o�$��iS��4��ܩ��!�D?�4s�l
���B�����_�7��^ʟ�N���V_�r�M���ZTX(9%�������,�R4��a�#��'�����W8���!�%3md}��v�d�y��I4��<�)]����ܻ���n�{���섪&4urJ�~ ;�y*e�o�d��=�7���P]Z�y#��IOc���P����݅M��h�O�%MHSFN�!��x�A�A�.Q%��QE"����/��3I�H|x�@����h���,�d���w�cKh �F7Q�E�{��:����y�Yֳ%F/01�k8pc��3����c��:f��zb�v��x�
	���lCj�c�ʩܳ�G�W�:4��*'�p�đP�@�t:��Z�5�s���ubY�{--_��|��bL��gi�ں�+$���)kLɋt=��uڛ�j�JAW�K��b/�ԗlv�޼zru7�lI���b#�ZO�g%kw`����rˉ�a��*bOȯb����V[șAڒ���Y5�u9���/�f�j,)ؒ��\��za�Ö2��;
�.Ȯ�@.��(<��z�p#G[j������sS����D&:}xԚ��uR/<ĐI����6kb�5(��	 ��{Ȑ��;-UX#�3��Ŷ�͎�x������ӊR���d��0y����B�J�}'��<�	@��]���i;^L��grO�0+�/5��}y{%�:<���hx U�;�\�_�nݦ�1����5��t����6���\�Hʫ�a��k���B�m]X�ĹB��>e�^r����V�}�
K��ǒ�t��-����bm�αs�AbIP�V7y�k�z��c�Rt���%���+9{�8�7��B�����B����f-~bOĞU�7�ռD%)��{Λ����nwg��f�����i@���bK-T\�#-��
��)�f1B>���T��<v�FD�e�!{���K��ų��`6�Ñ�/�f���V'N��2#����c�`p��Y{nG����0�ғk�Nf������p�H�yxrH��m�v��nW똇�f%y3��J�^���:�/�In�Tg%�B��Rb��oS��!�g=��ő�ғ�qS�cY�Pr,|ް�55�"r&������_�,"��� 7W9�p�?i���W�u2�s�|�c��[6l�F�0"��P�Kwi��B�+��6�rE���D��.��+��;�]��-BQ�Ś�q���c%���F�1=
yD���� �Y��u{&�	-�b��`C�����E��ˮ;���v��.��=��y0m����s\�m*�(9��3 X��]X�����qc!����C�-,����o���uz�4:���(��I�Y=v��,�a_��p�1�U���[�����1:�:�G�Td�F�O8�2b�X<�=�Ξ��=��%m�)Z���)j���g���g��t�+�q[T*d)h�dVb�p��Xb�DS�(�Ix�l���v������~�q,�[]�k�߶eS�9m-u2�Ŗ�d��e��Q��|�b�Թh��.	�V^o���;{�R�sX�����:�q�&��n'���R[HP����,u<[���}"�h��oڞx'��u�uˌ����f�c�n��4)B���nY�>\I�����)�[� �wa�ܺ����e�V���pvx���j�9��>e8�/��Z�c�4;\�+��J=Y@���=	Ř8p����F�����a^0=��t��s)*|�nNZzBy5|�a�\�� ^�ߧ�Uf7:P���􆜚��(�A���c�C�
?�~a@��F�1 ��������a�w��rR���^�{t�/Qk�����}R�ܚ��!�ހ��SO=��$AR>GI�MEC/'��p4:܄s��2=�z{<�2�U�meT�� �46�E2*��
�S.��)G��nİ�G{��&�j�(���)M�9<#%ۈ�/���c�ez����*O�o����
�NM���HS4�j�2j�K(/��}�IS�d�I�ϐ��)~)�>4�X<ɛ��t��.$#��g�>m�ؕm_'�T�݊��M��uN;6����iK�30�Wsfs~�V��uXk͘���!5+��'������m�"Ą��޴�2�N���hY�1��s���Le9S�!	5��h"�6�.�?���I�����<ƛ��t[��3EӋt������W����+3��i�,\}�U:&L{v]V(�.OÅ�j6��+(F��� 8dY�����ڠ� ����rcQ����"�Л�g]�;���DS��۔�bب��7/h�B��I��VSq �I���,�>�W�#�_�(�g�P��KܑhYR��]��X�l}8��<Y�����E��d@�$�w�]{�M5g�[Ώ�d�5�0:��P�h}�]2�'���Dٖ��$��OQ4��$�Wz?���ַܻ�!�zQ4і+�P*�.{?á��9�0a������e��d�e,�|��Yj� |�3x3���SG����0��}��?��wr�h�o�!U��c�6�o�T�5���e��TӲ��=#����A���`����7��Q����-�\>�Ze��N(�x"Mb9�N4&�s�<����鶹n!�B��,^&���S�~=M0oyW1�i,�B$�[���I� މ��e ��	�y~���������6�H�1!䅷]�������E왹��u��t�=GB�SMBM���za*� ^��7��:���R�y�7�rl�;M������0��n4*'g���ɴ39�{��⢚˅ ��+m�P:����l3hU�O�mǲyÐ~�F'�O6x�u��.*C.���n�4O_"�i7m���w���EG�X��ݣs�Mgz���a�p����0n���Ot�R_���v�ۍڙ�����6H�jž��O1�4�o�Q���t��DS�rS��<�s���[���.3�u�F��
TҿG��u�lEG�p/�/�5�R*��b=�\��A�~9p-D�:��"��!�� M���v)c���d��h	���C��z˲{�^�{����_,_��u�?M�M ϪJ���q�7�Iwx¦	�G�-�<p��#$�+6�;���r^Z��$����݊@�g��1Y�.ό�w�S5�ь'.�E0n��
��gӬ�?�:-đ�W���;���LM��8a��}I��X��6$	 ]H3�XX�f�R��h<��R�d���$A��I��D�h��3�omē�~4�|`֔I��VR�R�"�����V/ٽIJ�58�(�� TAT�,Cl�aS
�+�R�D�VQ�/y��V�m�J9��5�r�-��qɓ1BN��jȐ�?w���-_�,ec�'���@N����9.z۳ǈ��Sj��DG����<|�ۂa��� �n�خw�}�F7��9YR���ݐ�9��Œx��h0�:hUe��(8��S4I�H��@O�:I�EMB����q�k�h̦��H�	��̢u����Ig鱸�<�Ǫ��
� �r�	��Jp"(��*�._�=3�5]�L��t��ׇ��#G7>1��ܻ́��u|t;�Lׁ�=2hL���ߏ�.��|�޷��ɵ~ߣ����O4��l�8)��}<�!}�}x�aF��H�E�F��.�.�g�h>JJ�������t�f�x���Q4��+����[��S�ؐ,��&���H
v)rc�o���=r%���%e��[d���d��T�T��rj��YA�0"8�^i��u�+hu��t9�.g��f �.#΂vg@�������$��>$F棔c<q�U5�L~�oB�J�Sz;�8�.K4�=|���,�^�2�M�g�Է8+��zN!��#{N\Sw^��S.��ϛyN�C{)yN��F�c��S��u����Q��sjGXsW#����#Q|�v��\큝�\�D��v���w����3�3ڱ���(BƐ��vdKgv��Cئ���ppOϴp�ͥ����T%�]���C��v�
z&=/'kۭ6��g�]N�%S��x��g::^#��u���_��ﹸ�I�y!��:�́�k�T��4�,�c!��������Z1j�t��J��Jů�����x%H�BX���?�f�8��U��FgEUN���v���!�7鴴�$�8jQ^}~�xQ'Z�����&�wZPtH�4D��#��d�-��k���i�Q4/8�f��Ce�s8�8짛��5�~�W���o��b��c��8�y��[q��=�zb?_Y9βaY  ���h�����SL�{�ʢ=���E��6��g���g{.����c�?�~�H�gI�ǁT����@j�g�Y��P�T���t��=���.J��!�qB���NP=����
D�z�W��5������r�V��k�ѐxu���嘐-"��w�|����p�E 󚀝�^�]�7�7/l���z�����fi�x�ʴ��/ot�D���&�axD�������'���-lx�؄8xo|e����:�m�uX���+��(��w �YDx
�W��wu�Y��4�x=c����Z�}-Ι.��j����<�ͩ\�E������]~���ڒ��P�W�����/B�w��5�
�|/�P���՛��a�	�}:(		����S�^ɩ~�4=}b�M���5ZC�&=m3%G�r�"�����2O�|�{�t��I`��U��i���M����)��)�D���Aʵ��
W���BC���R�^�/
WJl�~�q��)��l�aې#����/k�{}�e��ˑ]Qץ곓��g�]��2�k���~����r���7!�F�f�v��CD��=�&�`!k>L�Χ$_�88"�n�p���r�����H㜌��V�&���z�=��:��nt\�R"`,�i^jAM.�v��m�-�ώ3psۇ�\%<{���D�/�vD�I�l�L�93��%���[ۋ���V��a�o�h���b��R�#�C�x���,T�%姇R��`7�j����m�(��V��=�����\�����&y��.��{� xWЯ�Ն���9~2�u�D3�%OLh�ǎ˿lY�%_�`��R_�A(<�9R㝿�/|��x�̡�����4j�[�Z���\W�akdZ�Opݬ��]QW\�8+n���D;!���>�F���ww�3�]l���+&�>ڿMx#Տ�D[�
�¿٭��x���m��`���=��3A2���΃�Xbe��|��;I�}A�+�2�\��!w���#������&^h̴])����&Q�F�pQ7q��^=a;���[�WW��p�z4�!STԲ/�ST��� D����u���v��8��'G�2���^+ nh��(l{�b���4^!�L����kj�̍̄r:��?���=�ϐ����E_R�j��������|ok�Y�Q9��_���]��ؾ�!\��?��Iy�DݤboO���*�ԩ��ܐ�w����C8��O_�ր��]"N��J��R��\;;�"��	�SK�q������gZ��FӘ��K����!=�^��_J��d��}X��ތ}��f�_�Z�S��!�!���l]H�fȵ���؀QD�o�)S0���P���Vw�8��Q��{�����F>���_t̡�t6́K�p�&q���J�3�YE��0�:�~��$��䚗�Z�n� j����r���L�L��ӫ�#�/��T���5ƚ���o�������������P�zH�=:<� ۛ{���\�瘭�|��w��p�w���R��O(؈Q 	�7����0�}J�8��g���&M955��ɢ���,��ʂ�ք���F�a��]���*��>�>ރ`z�p���κ4���&_�B)�r�����:���p�_��>��|	73���-��K�8�R�K�7!����<�U��@��y��0���mz'u�����'~@��27G(�.F�^$Fg5`T)xx9�&�=,u.V�S_ �L����_��4fޟ��yįkl@�R�!ʡl�}C��^��o�e?����P�|�w�ͫ�ĒGv	�|H��Ǧ#��I=M�+?�N���Q�����[�Pc�dJ�j�q[	WEFG���"� H���1Cd��S�/�Gn�H%��uqU���Zh���LN�c��a��%V/���C���P%^�^K8ã�=��¼{��6{��3n���r�ȵ�8}�x�>�S��q�ibX��cF�<��cJ��1��bm@���b^(��)/2��jb˔a�it�Ç-8-�v`]ʼ??]�UM���@`1]���������N�
�U*�` ��k�Қ�ד��E���h0^�\�}z"dM~������x,끮��ގ�i4���O�<8+�1�$��Pp�w���$#�GGr�5K�=�uٌP�[`#�^�n�(�z�����͊'m�Mh?����L%��K�&rұQו��KЯn"�V�jt��I^P��{�!~tpe�T� �T��D�=�����S���ǄC�2[`w?'O�.<��[]Ǉ�YԘ���7�J�����Y����C�=텧�ba���r�luO���aRi�Z��4��e>�]����Zv͗�
�x������vEQ�j��K��Al�,�FU1{pS��v�A�����џR�/�L�qu��{�䬴�!�:O�������b1!�(��v�ۆ�����Mj�t��p��UxY��cp`�����v��G�-��Џe��g,���r�Nn���k�W,��`I�6j����"'#��vYe
;��KsR����6c�̐�)Z�ϸ|n]��>>L����^N4�]�#ȉ�a�22�.u��-�O�f��qC�G���^I�J[�j�jC��:�/�A'ٽ��N"@�^;eo[��I3o�(��A.č���6pR��џ����mԕ*��!sM�8�CћB)���H�5�a'/�&��E���xu��l6 N��� O�d���g�0ʃ��F�FZ�WiG\,�t���0�����'v"h�q�җ�ǯ�D�D$q˲�C2N���"[`)��B���koW�iU��5��Z�t���H��VZo�*nL��8n�D��7����b�x4�)�i��u�c������ʛ�����Grt�"�Z�Ñ�=ǅg�@�$�1X��#�n��`�P��ĩ�v�y��PqGV4�
�IД�;�v�Y�k�籓��P�V�NNZ�e�RVHg� ����^*7�$q��Bvh$~�m=��`�$�^&�*�8�v����9178lߤ����OD�(Vn�^�$ �lI�0�Eܧ�V��3ʱ�b.i����RwJ�B�Z�*��P.�\��E�Эo�p��3,7�H���/:�ʗAxU���Ό�˓a�Z)\$}��cjz\��,>V7)U%J�X3�#����f� +���^W�,�b�i��?e�Zm������=#N�3����/% ��:����v���z����۵�1����Z$�F�R��f��`
X�sA;�X��ڊDC�r�/����}�~�S�`��3;U�.~��C�t�"}�ƫ���� �;P1͜��9E~H�ї�P��]�/P��ٮ�Ё���'^�N���F!�U*�����}��B��T$����Z���d�����X����i����&h�I�	ј|n<p�L�8O�U�aÃ���Z�� �����1��T6���m��*�#���FJ�&�2�������)~Ô��W�N2^�+�.�>jwE�zf����� ���W�b'W��}�	<������K���F����IǱg�*��j~Ĭ����,��ef��_�,��2���L�!-��Po���v+�Rql�l7�PDVs �X��cŃD�^�C�3��H�]#0�\��0�om�~��LrV|���2_�e2Lz|cR�e'g�Ū������r��\��7ư�̉}�R����1?atp�Tߏ8z�Q����Ɛ��U�?6ΡI��l�~���чXJ�x�s�=�j�C1z�;+2|�O��ؓw��� F���e�K��|+��"$��}�S�p�� ��8%�lS#x`u1g7����~Cq0�<	)n�;Kb��H��a��iC4s�'g��$����z�����D�p�j���8_UA�b4̸�{��:�%4�0��B\j�i�j�?�?�Zb3��{'g�Do�x8n�J�����tf��8�[����^��,�N��M�:]�$�5�d����� �0���'���(�!1��é�u����uM��bh��	�/j7���!R���o����I��ʌ�,r���%7O(C����۩�Vsᵺm�!�E!� �z�>����Syl�}�[�T��.����E�l�¦����b���C��Y�.p^H�R�mCl�_�yg���)�?�Ո�
��(�����
侇��:@8������ⷃ���u�R�Iyr{��o�rd�y���s��lRQ�3�C��D=E�w������ڇ�U�ɸϥ�nbکM�|B�����qϨNlBD�H|y#-WI�+�q�ڞE�N�i�e��óN5���:�<_F�M�k�CA6���i��Qk�j;���u0c8,N(N�ջ�)��'8#�UIݠ�Ɨ~�v������4��z@�P���i�����"��hU�A�.��c �W`��ԒC��vrs6��w5A��?
�3d�n��0��3�+֣��"U$L�ˀ7���LK�q.%	ʚfV4�7����gp`|6� 0���
�l�)xxц༐�N�ۊd���k��c�>��`N��:@#��V�ڈ�="鬶g0~�S�����������b?�@�Np��,����|"���IW��e�ɹ$
��Ԗ�����_��=�Y�%���]�G]Q��U���N/�.���m�e3��s�.�{f���tاVE�!���nS]ۈ���Y����~o��r�'�F<��O_H|uN>��d�E���#�����A��6��
��?$�lI��$e�	P�O��/?J�y��<��ON���3J\)~�؉V�>�*yp���嵛!P+���0Yqf*��L�����8�d�)��nl`���T��Rƍ.c��'E:�]�G�*w)��S�%lT�����k�K�Dk2�x��d�r�k@e �I��Ea0C\v=G�����)�{�e��s�1��ci?�2��Uz,|��c�F5����NggY~��i��Is�[A�4���yM��`�hPq���xw���F�T0s��`�'��0K�B��Z�����(�`��r%�0sB�j����p�w����/|_��5����Ԙ�V���H�럸~}���vY��y/j����?�[��R�W
Nx/�[Ý�B[Wt� ��������ZY�d[6өɻ"�Y��[E�|����9���7�;~L�09���lf��fGTD�$�V��(M1i64���$��x#1��M��C���y4�4��玦p6q*$#*Ow�wU$��[�O���@��e����j��_�;y�3�MPT�6WNq��a���O���CǵKU_��e�q��uʼ�s����ԷêK��v6kX��Aj1C����[}��g���+=�ɶ�µ�Cd�nž�>�/kS���V������u{9��������Q��m�~��qS�1�h�dy�r��&��=�D�F��bV�;k��7A�NX���&
ÛK?�1��q_�F�&!��^���w^'F8cf	�x{�fn���g�1P��GS@h
�����`�� A�ٯtt��p����%���j���7�_c��M���Ҭ�Wdt����.�lV+O��$�'�`��ʠ S�����&�� �U�+�#=
~�^�,����n$ N*�Z&�^|��V��03�AR��w�4�7V�ay�ߊ��{�u���c���;��������k!� +�]�1Q%n�L�b&�n�t�K�t�QlcQ'5Iy�'=��|x����2H3�u_�h���r��zU�3�'3��ٛ�����<L3��lj�5*!T�IM_;?J��n�AT�Rd�h!�ȕ�m�;�1����$Ox+u��K���H���MpF���LԸ��bEʠ�Z롙2�i�H���P���xL��ֹ����ǌ�m{�+y �~v�h�X�-u�=&8�}��b3��J:g�8��������6�*Z|��L(�nƙ�T� g�7����z�N���ș���ю]��8"��04|���?�y?�I%�"?�z�b��N-�V�SZ���f�:Ҁ����W֯�#e��*�x�ס�ˣ��S�1�ǒiz�4�q�,捊)�1\e��4�fM�M�\���ݙ�B�ҹ�xt�����+��R \��B�d�l��6��u O�K�Fqt/�SA�ԡ7�`.x��m��G�|�������)�l*����ǋ���7�H��-G_�67��� X���&�Q4H)�����#��3"𓸲�VE�`�LF��9+���]ᩤK:^Su8��}���]x*�v���WR�X�g��һ�T�� C^)/��rP!.MEH���p��\ ]x|'�g����(�+��f�6��4���t|�g�e��уV#���DҜ/����`����Ǎ���$�3�}� 9O���QF���`bg��c&M%�pG2p�j�����K�jK�M>7C5ɗ������~�z��`E1���z�0A�(�n8��>0�4�3��y��|����0ؙf�wU���.�Q��1׽��^��z��G&����r7~P���u_T���&ޜ�����塧1e����\|�8�,�_Gq�}����1Q#?�P]�N}-�҂���*��i5���^�\v��KV���v����Lg�oD���T=�2&��
�w�IJ�7��)Nq0Z;��eaj1���c���&\����U�������o��3�Jn�Ma6`�>��uB��ʬ��rtY�,�_ؘ \!'�Qn����<84��[<��Q�I�/��n�7C�ci�����b8���N����x/�����Kѓ3��3瀃���<1-���"褌$b��E���y�,:x�j�:����Q/�pix�I���HӜ�*�5H*�63͟�
��$ա�����a�LHu<y�x
e���$�E�H�J����'Ɖ���ج�i�H�G/1:��B��h�E��"�V�>,���?U������8�U��}����l؉�(L�/s����p��` F��/�ӶU�����Z�v`��]�Ç�&KS7�7�#J��Y�g�mʚ��$ҿշ���w�u�_w�p)��J��E��=��$p R��W����Q�+#����E �/Xh��y�0^ٍ���)��"��}p�+��c[��x��+�I����A�d�AJ�����2v,GO��/����-��Z��@��B$�'��2A� �B\�$���0ڼ�D�,Iv���;��e�y��~�ޠ���j짩趘TmB�;�v']�R�E0�
�.���
7����3C`y��=#�n���h)�����%h�L���7>U8Pƀ���9��`l�ò�F`ف3��)ص`���=U,�p���ވ&�r�?���좉_�aT1|��O�g#�aO���ۏ��
���C2Y�\>dɑ�SM�lp��ũ��Mk�e��خ/��1ˡ��5�g]w1�۟��D7��Hފ�l����1�B�����Y����^<[�n�lsHS�����x*��� ���ϒ2�ҁzY5j��YR�L���+��1=sǲ?�*����-ş�]��*O�bã�
J����zZGP���(�M�
^(e͂���ꎊ��Hh�m.��k�+��ʎ3�GM|tMï6�P�vX�u� ChH�p��t�q�~��ٲ�ˇ���\~o !�?�;^�1��(�����^y	�%�h��,<�MKe�?L�'Vf��P�M��ȪU�ȿ�yyTt���oT�X��ݙ?�q�R/��7�:����jM��=w���� �%7���5p(KD1�b�.o����O�Lo�ߘg&�J��ۻO��)�1E`O���$׀*Q�h�	������Z�:9\x��`h]�'�{�_���c�������G9/
endstream
endobj
1 0 obj
<< /Type /Page /Parent 2 0 R /Resources 4 0 R /Contents 3 0 R /MediaBox [0 0 612 792]
>>
endobj
4 0 obj
<< /ProcSet [ /PDF /Text ] /ColorSpace << /Cs1 5 0 R >> /Font << /TT2 7 0 R
/TT4 9 0 R /TT5 10 0 R /TT7 12 0 R /TT9 14 0 R >> >>
endobj
15 0 obj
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
[ /ICCBased 15 0 R ]
endobj
17 0 obj
<< /Filter /FlateDecode /Length 11541 >>
stream
x��m�Ǒ��ϧ�i�N��HZ��rQ�O�u���ٴ���B�?¿濪��g��΁�v=�SefeeUW�����̿��{7����e����-�M>��b�ݬ���jqXn�������v�X.7��������t]�8���n}���i�ջw�y7�����W���z~��_��߿���v��.8۬A��.V��N(�b�(�>�����gA�%=�ծ'�PM�՗�BɌ��w�Mw\7T��y�z �m��_�����W�������\(���a84��~�>�'��{�C�Ș_�g�?����ŷE���v�-v�m;|)���nUp��v��.LTpi�Bܻ���z�B�}K�]J��ޙ�U������L�۲~������ۜ2��a�1�J��a}C%���
w�j���+xC���wgz|9�ě�5"U�.�ɉ�u�n��vSK���Y�6V�n�\.��f� ),�j�70��Il�[7�}��Aի�qc�\v�[X�Tװ��u�`$��֪���1Gו�M0<��/���6V|�*w��vqL'<���rw؁`s89�w�"��֢ʥt=�VGC����w�<�[��ɼ�L~W{�sc��%��v3u��8��Q�������b���q=���s�Q��\��-U�n����Q��m;��Ƕ�Z������qՕ�3g���jh�=03�4�&�˺Pf3����w��b�mW��ӄ@�Hf�q����d�H�@>�(D�l<��V��bu8�P�������?��I~�K���y.���4)'f��*ri�iis�-���X�'��( �����?7��v� �˟ۜ�q�g3��D��p@wKf�e��5�����2�M�����%��H���ٴ�&?V�}w\l6��I1��\�~~�aA�DǏL	��@_�=;c��X���-֫�%�δ�vX�q<��a#QL�e����qC��Lκ��M��
�c$%�P�q���;�LZ�%b���N�����G&o3���Z���󀍄R�YZ�P����\2=�M��⷏Z枘����Q����n���3��awګ����c�y�5�9�|z�[��U.�P��&f��	�;a�1���Q���[j���'�ղ;,���T_?тd�܆�O�d��\��O��^鯺��UH��p���MX%%��y��(�
�,���cV������6����!�WL�2e�����L�B�ePӈ4��*�=���ׄ�,�f�{g���7�����j�%�8�Š~~���5:��>���$q}�+�u]�D��)�<��^��4Luy� �\���o�j&�Xw��<ڵ�.�:I�[ti��ш<\�-�����?EXE
������_�g1�D��	k��/��.��������ڄy����O�k�%!�چ:��`�"�2�m�`�<,:��S��������	38��_8�N<��p�e�| T�<.�,N���Y�V'���%�q渵��xy���bw��,�1F&I���X*�VZ��8tC]���*�.[~m_ �v����t.�u�#�K�������K��!�����m������C�&�#��D(�+�����˯�a�tB9/������W�i�	*�e#��nxS���(�����e�$�m�!+[� �Z�͊l�
Ru��J��(Z$��Ev��M2�^E3�ʗY�F�oز�è����J�F�Φu�q%�ٴ���l&k���m*�g�eD0Z����A�����P�� �^�EO�HMzcҺf���N{y��d�(��s��ev���m��v���OK��BG	�UP�tc��T�MA����T���Z�x��)�H^�M?��]Yj�M^��}ʍ�	fկ�2��I�-�VΫ�H�p�6�%����@��64���
ۚ�z;Z+�X��ذ�a�Ǣ
�EV�%���PCW�M��T�cXB��)Q��e��m��bə��	���/rs��]�P����~U1�;=����-2"M|u�7�
�A�17��#�o"eq��d�5m����T���t<���@��I�Ļ���f3�~W�Yق8�O)�-X��A#�ƯӮ�xTz�?�;�U��g\>�~��/�Nٓ��>#���m���~5_�16�J��kd��-�X6���c90�����&�I2#�v�X�����!�jjK���A�uƠM��Y��x{�bO������v?��L�7Q�T�Munb�������i��(�-.���!�R�����6��!�&iX��p�o(tcrG?�Cטq ���[��^C3�*.7򙛜�2�ݦ�n\��]��^-�l�n���o�/Lq�!�jINx q�	 �ə6�·.�J��kǣ�;���� ��0�4w����fރ=��ǊtCS�4�!"<��n|ͷ��J�`"����+��5�5nW���/�	��ڭ�Ȼ������^�?c�N�+Ve��n��y����s����c;�_R���3g�d.��?8��M�
����
��!��H��o�H=��|z|"��] �D$�]#�Wߜ�M��]"�P�f���,��+��	���T�|K�n�%~�ZC��4��\�cAF��|��V⪑���,q���Џ�w���y�{��*�;#~���g��윶�m�L�Md��L��@&�)�,-�u�/�>|������}CH��(UI�d˞&9����e��A"(}��IF"�%�-������v@g����.P��dڴ���ei��3�GL��Q񐕦.5����E�C��aOj~��FW�Ekr��K�\�6��~Ź׃�!x�j\6�p@�%;� �MY,#t��Fa9=Z�������&�0��Qz�	�s�S��N����1�'���!����y%vo��C����G�]��f����H5P�T�l�誻�~���U��PC���lq��8Q�c���
�l=�X��L��3F���@-�Y��7U��;���V+�)�����,���o�qZ���8���;��%/� 4����4���z�/{g�;'��ԋ�1I��*�A�M\'�gE6�s�J�h+ZHIb���+���	��L�˒���Β��ݒf�:v�H�^d�Ǎ�Zr���Aiqs0��ʡ�n�=[-[+]�iz���a���	��F�'���)&�('��T8���C���9Uf	�I%:�aX2Mj�Sۤ]�[+����'���'��$M_3D�!����e0Ѹ4��c�;�m���D_KOLJ�.��n����v>��X��$����'����- ҸA�d�Y��C'�c�m�Fs4X�3�-�e�LY�f��4ʉ�o�I��/�8�NPع�ď���%�P�/��q`�j���mX����p���ۜ�sW��$2�n��fٳ��?G0��Ã���v)��`ڡi��>7	����pi���0����Qy��J��H�4ȩ!kiY���ZZaeS�Hm8%��R�i�!�?gG� ��Z�m��b��n#M��8J�� nsUgL N�������H3BqA����
��B��D�Dš��b��8q�	�s�wUh���������:J� 39$�E���>$
uԑw<�て�I�)�
(�C��YY�PDK�A��*:jt��kr e��a���p&����%�ϼ3��9��*��f�*e�h����k.Ji�sk�����R7f�e296���Y(4��$�ԲK�^��K��f=�9�7��9���c���oò�v�����x Me�g��KN�>�����}��=��6˞x&��C׏RT��x��x4D7ksE.<h<����r چE�j�����C��0r��!&��*Qm�#��[��6��a�` � G�^�\.�^�����@PKG���r%S���X�ia�Q��ӚZ�hspiF��+Wi�u�^�9���l��Y���H\-91�����߰}_���8ttd�.ղy�����	������~���,K�QUF|����%����5>�U��(��W��ʄ�����G�� �S�T��J��J�5�E��I����5���dO�4<|h�6������l����1����k���M�vq�,!���]-�;z�;�������4�Oi�i�i�>�CO�T�8��)��f-�9lLf�K9���V��E��~b[+&!��(�F%����E�n�ܵ^��'������́U7�2�0]�"��ߩ�����P/W�Oε~�������tJt8�
���R�@��CM"-s�+m[ґ5�1!��*�"9rE��>��B,X̌{%}	(��RsD��f���ӆΩ K�ǐ<_]Ϟ�1^��0�B��)I1�~1�:5Re���8
�%D�C�� s�[i�t�Q ������X�G��v5�<�o�-�I��[�\�~�kN�޺�qq�����jgQ��m�����z�g�o�Ba?:��{7�&����+��e��0�푿~\�&豚hm����.D�T���6�5>�C�c�4q�^�����M|��KOC���	������T�F{�k�}8�h�`��8�����ON���7��9d�^C���o:��D�&��۰imܒ����XN7W����&Y". J8�N�e�
����6q�V֨E��/?�W����O)c�ӗ�dTPB��ζ����㓧-n�c�ѥ��-:[<>�V�[4p?�E(q�N=o!�����p��;��� ��x��<˔[�����d��/�1z{әR��t�R�(.<�i��O�L��L�$T�wsp((K��`�]�S���!(m� p�]Nݍz{� ׊0�|TO��F!�'e���u�X��Ӧ�6�	������O�rq�rj��NZĦ8��LyIPw��S\�_Y֌jH+�x?��p2��G����N�D���g(9�2M.-r(�f�f\u3L����0Q���za�G�� ��jVt�k��qX�����RO���XKYG#�[b��r�v��=*![�@26E�b�%!e��	=�&26Ix�JZ]6AP����K�I0�^�������)�`E9 O�8[5�)q��yǫ[d:�sB5&���J �q;�h|�a�-���B8��_6��;a����b�4K�2t��L����{�C��Ե�����ɘ\0U<y�閗�b#�ӧ�P+(8{xZ՘$��+�������`DH��,9�Ќ�TԢ'r֪C><���.%����l�4���p;J�lH�t\&7E�|d���0 O90����6� ҍ&�ἀ�6|������]w���s�J��_�3m�#���c�v$�WG�1ۄr�BYf9Og<��5?�\I�hi�Ҩ)ʣRGh��nXB����ɑۢ�����lu/0�G
�/�� 2M:�Nmik���woM����c��<�z��A_crW�Y����_�����,��W����S,�� K��"fW/�sb1;��}��ҘHk���,�#��!#��/��2r7�'��v[(��K��Ɂ�RM��
Wr���rǭ@Zޡ����""6.!7'��f��O�l���&scd�x��2��6�j���_u\;�!�b��n�ؾ�_3��,_�y�v?K����l��h΋s��p_������z���]�h�*�ݝT!��cd�_�����SWV1.X.�gy�Z�?&N >4�g	jZ�� cW���	���%Ww�3ܞ��lO����[�Z=��A7��C~�F�͚���a�ƿ�D��GT�ߞ�~�߶����.��Yl���>#�
�%ת?�P[D�-�7��z�E^G��k��
����S�"D�������y9�b\��7$;Ш�AO�x�N�Lt�g�����=��٭6S6~=��D�nc��'�	��u�bq��}��;�����Ix�2�@�MO��؃+�&�vOjE�R�]�ǅ()�]�D;�>�~,���Һ46�Z����kQ���B�RZC]�ZE�R���/��r*�I�Grn�|�	�t�l9O�zp���Q���տ<kn�}���X-����^@=��c(��%��,��t�?��gm�\{h°����b-Lg����%��rF�v�	;FF�0����$Սd��s�f�`2٫UIB}�u��B�,�ʋ_u9�$���f�Q�l��b�N��PE��[{��Y�9��?�@�#72��q���z�:�7d�Z&�f�$�����rN�Ak���$�4jW���)=���P�7�E>4����v��hd�;YW�O�׻���ڶyH��~n]��^�|�N4f���5�J�ݖ�1;������
r�ؙ�Gw�.�����n'�ϟ ���r�#ʝbP�'a��q���[y]FW"䧄�!C�YTDyy�c��o�MN�������޼���k�q�%q�ɸ�c#sqT��'�ԧ���d/j�縰�� �3�eHEbi*v�,Y�,���z{�U7�+ꌽ0��|	B�9R-H1Z�Ko���"ە��΅��t�fm�.�s}1��xW+ݜ�ݖ�.�|��F��&2,���l2�W�^j}{�5�7q�x(��~��1��:��;��0��K�^2��a��ﳱ��r�F��CZR	������ك8�Fv\�z�nD<����j�b�&,w�1��7o�e*DYX�n��n����Fƍr�4
���z�`{A��po^���K�,��!��l�z=��c��陀�d�K��H�����<[,�c�و���Ms��r{O���� ���3�_���%�Nr�㲒�QP�g%{���F	#YB�!ݵH�N��/��3F`�� �E�n\V@e�7��q��v_)6LmD��X��8~5{����+;�M|�6׭���W��B�Vp��ڹ��p��g���K2!TO%?Z4�p�a�8��s��@2�+(R�nX�||L赇HnV�<%�y�w�La�d��>^��ñ.5���$.���rm�:��))7��P�iAe�X&��$~�lw����v�}��
'�	�Gv�~����#��@?���T��'��Es�$�P��� �voc�R�(@͛��?�tWV(�� ���s��F�烷\_�ON�3�Z�ĶaI�h��`2K�ɽ SD3���q3��c�V��˂�]�Q}�ȅ�M�k
^3���ؤ���6�փН��f���=Zd��K�L\���	�v&-�2�Iz�pd�W9o���$�1�9��D?"s�"'��$����`v"���-�z����}���Y�
�χ�DDp�8�	���;.?�	��3����1����v�6g�Q�6e��SOm��PH�O�_*�\�_��)�=���:u��#�Hi�ȹ��t��Du��S"3�;d�b!�ӒY�L��E��r�G��R�vd)	:��((q��Dz����*&|Fv�`�B����:	��/g�2��:�nwHlIB�]{U���O�Y��RB��] M�� ]����H@I�Y#`�q$`I~ ऒx���ɟ�H>M_Q��@-�-���(�C�l������ԶN�WC/��NO�+���dUJA7 ��lh�}� 0 �-H�O�j�\&�����O���Z,t���0z�3�}�kՂ&��/w����Ml��Jʭ���5�54���uo����b?9�����¨cO_��2h�������͚�����bIz�{`N�v���F�nA>q����S}F�7��ʽ�]uO^}L��2�v��sn�w˸钳~��Z>T��9��ɑ��F���Q�������<梶���}>����Zͅ��Ċj��YY�.��,�6Yq��>����.*I�ʆ�2?2�����?4� �F�7��U��DTv��g���]э�s��k��i�^�����U��p��������Q��"��h���o��}p�
l�J�O0%2ȼs�r�L^
Y`���չN�P��	�q��T�c�\F<D�*IIF�>!g��1���$�K2-���Lz���L��C�ভ�X��d�Z�4&�0'l�Y8QJq��}�������8�,R��5=�=ʸ�vd�8G��}�!ETQ,��K-�����VS����͜��Z����j�{��T$s����n�ڳ %9u�aPsg�g��Ls�t��tH1w���uٍ�(z�Օ�0\�,��W��
�1�GO�Y9�U���h'�ǫQj�@#�&~\j M= �xވLN��շ�0�,i�B���9��C�~�:]?�;Q��s�ϸ+�����r���9����9���9�V�� J�t�{ܢ|2G�Hǐnʾ"[V�z�<~��3\7l��6�#���۲[y8�{�"�h����G������$X�x](�a*?�.�Z�n�T��=X���&�9�좶�B��������,
ʋ1	@���\��a!
```

### Model card: License section (verbatim)

```text
[nvidia-open-model-license](https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/)
[Apache License 2.0](https://choosealicense.com/licenses/apache-2.0/)
```

## Family `stabilityai/stable-diffusion-3.5-medium`

- Representative repo: https://huggingface.co/stabilityai/stable-diffusion-3.5-medium (131,205 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: LICENSE.md
- Gated: yes

### `LICENSE.md` (verbatim)
Source: https://huggingface.co/stabilityai/stable-diffusion-3.5-medium/blob/main/LICENSE.md

```text
STABILITY AI COMMUNITY LICENSE AGREEMENT
Last Updated: July 5, 2024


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

### Model card: License section (verbatim)

```text
- **Community License:**  Free for research, non-commercial, and commercial use for organizations or individuals with less than $1M in total annual revenue. More details can be found in the [Community License Agreement](https://stability.ai/community-license-agreement). Read more at https://stability.ai/license.
- **For individuals and organizations with annual revenue above $1M**: please [contact us](https://stability.ai/enterprise) to get an Enterprise License.
```

## Family `cyberdelia/cyberrealisticpony`

- Representative repo: https://huggingface.co/cyberdelia/CyberRealisticPony (129,506 downloads)
=======
## Family `cyberdelia/cyberrealisticpony`

- Representative repo: https://huggingface.co/cyberdelia/CyberRealisticPony (130,241 downloads)
>>>>>>> origin/main
- Other repos: none
- HF license tags in family: creativeml-openrail-m
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

<<<<<<< HEAD
## Family `moonshotai/kimi-k2.6`

- Representative repo: https://huggingface.co/moonshotai/Kimi-K2.6 (128,247 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

### `LICENSE` (verbatim)
Source: https://huggingface.co/moonshotai/Kimi-K2.6/blob/main/LICENSE

```text
Modified MIT License

Copyright (c) 2026 Moonshot AI

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the “Software”), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED “AS IS”, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.

Our only modification part is that, if the Software (or any derivative works
thereof) is used for any of your commercial products or services that have
more than 100 million monthly active users, or more than 20 million US dollars
(or equivalent in other currencies) in monthly revenue, you shall prominently
display "Kimi K2.6" on the user interface of such product or service.

```

## Family `google/mobilenet-v2-1.0-224`

- Representative repo: https://huggingface.co/google/mobilenet_v2_1.0_224 (127,109 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `black-forest-labs/flux.1-kontext-dev`

- Representative repo: https://huggingface.co/black-forest-labs/FLUX.1-Kontext-dev (126,465 downloads)
=======
## Family `black-forest-labs/flux.1-kontext-dev`

- Representative repo: https://huggingface.co/black-forest-labs/FLUX.1-Kontext-dev (130,017 downloads)
>>>>>>> origin/main
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: LICENSE.md
- Gated: yes

### `LICENSE.md` (verbatim)
Source: https://huggingface.co/black-forest-labs/FLUX.1-Kontext-dev/blob/main/LICENSE.md

```text
FLUX.1 [dev] Non-Commercial License v1.1.1

Black Forest Labs Inc. (“we” or “our” or “Company”) is pleased to make available the weights, parameters and inference code for the FLUX.1 [dev] Model (as defined below) freely available for your non-commercial and non-production use as set forth in this FLUX.1 [dev] Non-Commercial License (“License”).  The “FLUX.1 [dev] Model” means the FLUX.1 [dev] AI models and models denoted as FLUX.1 [dev], including but not limited to FLUX.1 [dev], FLUX.1 Fill [dev], FLUX.1 Depth [dev], FLUX.1 Canny [dev], FLUX.1 Redux [dev], FLUX.1 Canny [dev] LoRA, FLUX.1 Depth [dev] LoRA, and FLUX.1 Kontext [dev], and their elements which includes algorithms, software, checkpoints, parameters, source code (inference code, evaluation code, and if applicable, fine-tuning code) and any other materials associated with the FLUX.1 [dev] AI models made available by Company under this License, including if any, the technical documentation, manuals and instructions for the use and operation thereof (collectively, “FLUX.1 [dev] Model”). Note that we may also make available certain elements of what is included in the definition of “FLUX.1 [dev] Model” under a separate license, such as the inference code, and nothing in this License will be deemed to restrict or limit any other licenses granted by us in such elements.

By downloading, accessing, using, Distributing (as defined below), or creating a Derivative (as defined below) of the FLUX.1 [dev] Model, you agree to the terms of this License. If you do not agree to this License, then you do not have any rights to access, use, Distribute or create a Derivative of the FLUX.1 [dev] Model and you must immediately cease using the FLUX.1 [dev] Model. If you are agreeing to be bound by the terms of this License on behalf of your employer or other entity, you represent and warrant to us that you have full legal authority to bind your employer or such entity to this License. If you do not have the requisite authority, you may not accept the License or access the FLUX.1 [dev] Model on behalf of your employer or other entity.

1. Definitions.
- a. “Derivative”  means any (i) modified version of the FLUX.1 [dev] Model (including but not limited to any customized or fine-tuned version thereof), (ii) work based on the FLUX.1 [dev] Model, or (iii) any other derivative work thereof. For the avoidance of doubt, Outputs are not considered Derivatives under this License.
- b. “Distribution” or “Distribute” or “Distributing” means providing or making available, by any means, a copy of the FLUX.1 [dev] Models and/or the Derivatives as the case may be.
- c. “Non-Commercial Purpose” means any of the following uses, but only so far as you do not receive any direct or indirect payment arising from the use of the FLUX.1 [dev] Model, Derivatives, or FLUX Content Filters (as defined below): (i) personal use for research, experiment, and testing for the benefit of public knowledge, personal study, private entertainment, hobby projects, or otherwise not directly or indirectly connected to any commercial activities, business operations, or employment responsibilities; (ii) use by commercial or for-profit entities for testing, evaluation, or non-commercial research and development in a non-production environment; and (iii) use by any charitable organization for charitable purposes, or for testing or evaluation. For clarity, use (a) for revenue-generating activity, (b) in direct interactions with or that has impact on end users, or (c) to train, fine tune or distill other models for commercial use, in each case is not a Non-Commercial Purpose.
- d. “Outputs” means any content generated by the operation of the FLUX.1 [dev] Models or the Derivatives from an input (such as an image input) or prompt (i.e., text instructions) provided by users. For the avoidance of doubt, Outputs do not include any components of the FLUX.1 [dev] Models, such as any fine-tuned versions of the FLUX.1 [dev] Models, the weights, or parameters.
- e.   “you” or “your” means the individual or entity entering into this License with Company.

2. License Grant.
- a. License. Subject to your compliance with this License, Company grants you a non-exclusive, worldwide, non-transferable, non-sublicensable, revocable, royalty free and limited license to access, use, create Derivatives of, and Distribute the FLUX.1 [dev] Models and Derivatives solely for your Non-Commercial Purposes. The foregoing license is personal to you, and you may not assign or sublicense this License or any other rights or obligations under this License without Company’s prior written consent; any such assignment or sublicense will be void and will automatically and immediately terminate this License.  Any restrictions set forth herein regarding the FLUX.1 [dev] Model also apply to any Derivative you create or that are created on your behalf.
- b. Non-Commercial Use Only.  You may only access, use, Distribute, or create Derivatives of the FLUX.1 [dev] Model or Derivatives for Non-Commercial Purposes.  If you want to use a FLUX.1 [dev] Model or a Derivative for any purpose that is not expressly authorized under this License, such as for a commercial activity, you must request a license from Company, which Company may grant to you in Company’s sole discretion and which additional use may be subject to a fee, royalty or other revenue share. Please see www.bfl.ai if you would like a commercial license.
- c. Reserved Rights. The grant of rights expressly set forth in this License are the complete grant of rights to you in the FLUX.1 [dev] Model, and no other licenses are granted, whether by waiver, estoppel, implication, equity or otherwise. Company and its licensors reserve all rights not expressly granted by this License.
- d. Outputs. We claim no ownership rights in and to the Outputs. You are solely responsible for the Outputs you generate and their subsequent uses in accordance with this License. You may use Output for any purpose (including for commercial purposes), except as expressly prohibited herein.  You may not use the Output to train, fine-tune or distill a model that is competitive with the FLUX.1 [dev] Model or the FLUX.1 Kontext [dev] Model.
- e. You may access, use, Distribute, or create Output of the FLUX.1 [dev] Model or Derivatives if you: (i) (A) implement and maintain content filtering measures (“Content Filters”) for your use of the FLUX.1 [dev] Model or Derivatives to prevent the creation, display, transmission, generation, or dissemination of unlawful or infringing content, which may include Content Filters that we may make available for use with the FLUX.1 [dev] Model (“FLUX Content Filters”), or (B) ensure Output undergoes review for unlawful or infringing content before public or non-public distribution, display, transmission or dissemination; and (ii) ensure Output includes disclosure (or other indication) that the Output was generated or modified using artificial intelligence technologies to the extent required under applicable law.

3. Distribution. Subject to this License, you may Distribute copies of the FLUX.1 [dev] Model and/or Derivatives made by you, under the following conditions:
- a. you must make available a copy of this License to third-party recipients of the FLUX.1 [dev] Models and/or Derivatives you Distribute, and specify that any rights to use the FLUX.1 [dev] Models and/or Derivatives shall be directly granted by Company to said third-party recipients pursuant to this License;
- b. you must prominently display the following notice alongside the Distribution of the FLUX.1 [dev] Model or Derivative (such as via a “Notice” text file distributed as part of such FLUX.1 [dev] Model or Derivative) (the “Attribution Notice”):

    “The FLUX.1 [dev] Model is licensed by Black Forest Labs Inc. under the FLUX.1 [dev] Non-Commercial License. Copyright Black Forest Labs Inc.
    IN NO EVENT SHALL BLACK FOREST LABS INC. BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH USE OF THIS MODEL.”

- c. in the case of Distribution of Derivatives made by you: (i) you must also include in the Attribution Notice a statement that you have modified the applicable FLUX.1 [dev] Model; (ii) any terms and conditions you impose on any third-party recipients relating to Derivatives made by or for you shall neither limit such third-party recipients’ use of the FLUX.1 [dev] Model or any Derivatives made by or for Company in accordance with this License nor conflict with any of its terms and conditions and must include disclaimer of warranties and limitation of liability provisions that are at least as protective of Company as those set forth herein; and (iii) you must not misrepresent or imply, through any means, that the Derivatives made by or for you and/or any modified version of the FLUX.1 [dev] Model you Distribute under your name and responsibility is an official product of the Company or has been endorsed, approved or validated by the Company, unless you are authorized by Company to do so in writing.

4. Restrictions.  You will not, and will not permit, assist or cause any third party to
- a. use, modify, copy, reproduce, create Derivatives of, or Distribute the FLUX.1 [dev] Model (or any Derivative thereof, or any data produced by the FLUX.1 [dev] Model), in whole or in part, (i) for any commercial or production purposes, (ii) military purposes, (iii) purposes of surveillance, including any research or development relating to surveillance, (iv) biometric processing, (v) in any manner that infringes, misappropriates, or otherwise violates (or is likely to infringe, misappropriate, or otherwise violate) any third party’s legal rights, including rights of publicity or “digital replica” rights, (vi) in any unlawful, fraudulent, defamatory, or abusive activity, (vii) to generate unlawful content, including child sexual abuse material, or non-consensual intimate images;  or (viii) in any manner that violates any applicable law and violating any privacy or security laws, rules, regulations, directives, or governmental requirements (including the General Data Privacy Regulation (Regulation (EU) 2016/679), the California Consumer Privacy Act, any and all laws governing the processing of biometric information, and the EU Artificial Intelligence Act (Regulation (EU) 2024/1689), as well as all amendments and successor laws to any of the foregoing;
- b. alter or remove copyright and other proprietary notices which appear on or in any portion of the FLUX.1 [dev] Model;
- c. utilize any equipment, device, software, or other means to circumvent or remove any security or protection used by Company in connection with the FLUX.1 [dev] Model, or to circumvent or remove any usage restrictions, or to enable functionality disabled by FLUX.1 [dev] Model;
- d. offer or impose any terms on the FLUX.1 [dev] Model that alter, restrict, or are inconsistent with the terms of this License;
- e. violate any applicable U.S. and non-U.S. export control and trade sanctions laws (“Export Laws”) in connection with your use or Distribution of any FLUX.1 [dev] Model;
- f. directly or indirectly Distribute, export, or otherwise transfer FLUX.1 [dev] Model  (i) to any individual, entity, or country prohibited by Export Laws; (ii) to anyone on U.S. or non-U.S. government restricted parties lists; (iii) for any purpose prohibited by Export Laws, including nuclear, chemical or biological weapons, or missile technology applications; (iv) use or download FLUX.1 [dev] Model if you or they are (a) located in a comprehensively sanctioned jurisdiction, (b) currently listed on any U.S. or non-U.S. restricted parties list, or (c) for any purpose prohibited by Export Laws; and (v) will not disguise your location through IP proxying or other methods.

5. DISCLAIMERS.  THE FLUX.1 [dev] MODEL AND FLUX CONTENT FILTERS ARE PROVIDED “AS IS” AND “WITH ALL FAULTS” WITH NO WARRANTY OF ANY KIND, EXPRESS OR IMPLIED. COMPANY EXPRESSLY DISCLAIMS ALL REPRESENTATIONS AND WARRANTIES, EXPRESS OR IMPLIED, WHETHER BY STATUTE, CUSTOM, USAGE OR OTHERWISE AS TO ANY MATTERS RELATED TO THE FLUX.1 [dev] MODEL AND FLUX CONTENT FILTERS, INCLUDING BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE, TITLE, SATISFACTORY QUALITY, OR NON-INFRINGEMENT. COMPANY MAKES NO WARRANTIES OR REPRESENTATIONS THAT THE FLUX.1 [dev] MODEL AND FLUX CONTENT FILTERS WILL BE ERROR FREE OR FREE OF VIRUSES OR OTHER HARMFUL COMPONENTS, OR PRODUCE ANY PARTICULAR RESULTS.

6. LIMITATION OF LIABILITY.  TO THE FULLEST EXTENT PERMITTED BY LAW, IN NO EVENT WILL COMPANY BE LIABLE TO YOU OR YOUR EMPLOYEES, AFFILIATES, USERS, OFFICERS OR DIRECTORS (A) UNDER ANY THEORY OF LIABILITY, WHETHER BASED IN CONTRACT, TORT, NEGLIGENCE, STRICT LIABILITY, WARRANTY, OR OTHERWISE UNDER THIS LICENSE, OR (B) FOR ANY INDIRECT, CONSEQUENTIAL, EXEMPLARY, INCIDENTAL, PUNITIVE OR SPECIAL DAMAGES OR LOST PROFITS, EVEN IF COMPANY HAS BEEN ADVISED OF THE POSSIBILITY OF SUCH DAMAGES. THE FLUX.1 [dev] MODEL, ITS CONSTITUENT COMPONENTS, FLUX CONTENT FILTERS, AND ANY OUTPUT (COLLECTIVELY, “MODEL MATERIALS”) ARE NOT DESIGNED OR INTENDED FOR USE IN ANY APPLICATION OR SITUATION WHERE FAILURE OR FAULT OF THE MODEL MATERIALS COULD REASONABLY BE ANTICIPATED TO LEAD TO SERIOUS INJURY OF ANY PERSON, INCLUDING POTENTIAL DISCRIMINATION OR VIOLATION OF AN INDIVIDUAL’S PRIVACY RIGHTS, OR TO SEVERE PHYSICAL, PROPERTY, OR ENVIRONMENTAL DAMAGE (EACH, A “HIGH-RISK USE”). IF YOU ELECT TO USE ANY OF THE MODEL MATERIALS FOR A HIGH-RISK USE, YOU DO SO AT YOUR OWN RISK. YOU AGREE TO DESIGN AND IMPLEMENT APPROPRIATE DECISION-MAKING AND RISK-MITIGATION PROCEDURES AND POLICIES IN CONNECTION WITH A HIGH-RISK USE SUCH THAT EVEN IF THERE IS A FAILURE OR FAULT IN ANY OF THE MODEL MATERIALS, THE SAFETY OF PERSONS OR PROPERTY AFFECTED BY THE ACTIVITY STAYS AT A LEVEL THAT IS REASONABLE, APPROPRIATE, AND LAWFUL FOR THE FIELD OF THE HIGH-RISK USE.

7. INDEMNIFICATION. You will indemnify, defend and hold harmless Company and our subsidiaries and affiliates, and each of our respective shareholders, directors, officers, employees, agents, successors, and assigns (collectively, the “Company Parties”) from and against any losses, liabilities, damages, fines, penalties, and expenses (including reasonable attorneys’ fees) incurred by any Company Party in connection with any claim, demand, allegation, lawsuit, proceeding, or investigation (collectively, “Claims”) arising out of or related to  (a) your access to or use of the FLUX.1 [dev] Model (including in connection with any Output, results or data generated from such access or use, or from your access or use of any FLUX Content Filters), including any High-Risk Use; (b) your Content Filters, including your failure to implement any Content Filters where required by this License such as in Section 2(e); (c)  your violation of this License; or (d) your violation, misappropriation or infringement of any rights of another (including intellectual property or other proprietary rights and privacy rights). You will promptly notify the Company Parties of any such Claims, and cooperate with Company Parties in defending such Claims. You will also grant the Company Parties sole control of the defense or settlement, at Company’s sole option, of any Claims. This indemnity is in addition to, and not in lieu of, any other indemnities or remedies set forth in a written agreement between you and Company or the other Company Parties.

8. Termination; Survival.
- a. This License will automatically terminate upon any breach by you of the terms of this License.
- b. We may terminate this License, in whole or in part, at any time upon notice (including electronic) to you.
- c. If you initiate any legal action or proceedings against Company or any other entity (including a cross-claim or counterclaim in a lawsuit), alleging that the FLUX.1 [dev] Model, any Derivative, or FLUX Content Filters, or any part thereof, infringe upon intellectual property or other rights owned or licensable by you, then any licenses granted to you under this License will immediately terminate as of the date such legal action or claim is filed or initiated.
- d. Upon termination of this License, you must cease all use, access or Distribution of the FLUX.1 [dev] Model, any Derivatives, and any FLUX Content Filters.  The following sections survive termination of this License  2(c), 2(d), 4-11.

9. Third Party Materials. The FLUX.1 [dev] Model may contain third-party software or other components (including free and open source software) (all of the foregoing, “Third Party Materials”), which are subject to the license terms of the respective third-party licensors. Your dealings or correspondence with third parties and your use of or interaction with any Third Party Materials are solely between you and the third party. Company does not control or endorse, and makes no representations or warranties regarding, any Third Party Materials, and your access to and use of such Third Party Materials are at your own risk.

10. Trademarks. You have not been granted any trademark license as part of this License and may not use any name, logo or trademark associated with Company without the prior written permission of Company, except to the extent necessary to make the reference required in the Attribution Notice as specified above or as is reasonably necessary in describing the FLUX.1 [dev] Model and its creators.

11. General. This License will be governed and construed under the laws of the State of Delaware without regard to conflicts of law provisions. If any provision or part of a provision of this License is unlawful, void or unenforceable, that provision or part of the provision is deemed severed from this License, and will not affect the validity and enforceability of any remaining provisions. The failure of Company to exercise or enforce any right or provision of this License will not operate as a waiver of such right or provision. This License does not confer any third-party beneficiary rights upon any other person or entity. This License, together with the documentation, contains the entire understanding between you and Company regarding the subject matter of this License, and supersedes all other written or oral agreements and understandings between you and Company regarding such subject matter.

```

### Model card: License section (verbatim)

```text
This model falls under the [FLUX.1 \[dev\] Non-Commercial License](https://github.com/black-forest-labs/flux/blob/main/model_licenses/LICENSE-FLUX1-dev).
```

<<<<<<< HEAD
=======
## Family `stabilityai/stable-diffusion-3.5-medium`

- Representative repo: https://huggingface.co/stabilityai/stable-diffusion-3.5-medium (129,662 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: LICENSE.md
- Gated: yes

### `LICENSE.md` (verbatim)
Source: https://huggingface.co/stabilityai/stable-diffusion-3.5-medium/blob/main/LICENSE.md

```text
STABILITY AI COMMUNITY LICENSE AGREEMENT
Last Updated: July 5, 2024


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

### Model card: License section (verbatim)

```text
- **Community License:**  Free for research, non-commercial, and commercial use for organizations or individuals with less than $1M in total annual revenue. More details can be found in the [Community License Agreement](https://stability.ai/community-license-agreement). Read more at https://stability.ai/license.
- **For individuals and organizations with annual revenue above $1M**: please [contact us](https://stability.ai/enterprise) to get an Enterprise License.
```

## Family `moonshotai/kimi-k2.6`

- Representative repo: https://huggingface.co/moonshotai/Kimi-K2.6 (127,680 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

### `LICENSE` (verbatim)
Source: https://huggingface.co/moonshotai/Kimi-K2.6/blob/main/LICENSE

```text
Modified MIT License

Copyright (c) 2026 Moonshot AI

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the “Software”), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED “AS IS”, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.

Our only modification part is that, if the Software (or any derivative works
thereof) is used for any of your commercial products or services that have
more than 100 million monthly active users, or more than 20 million US dollars
(or equivalent in other currencies) in monthly revenue, you shall prominently
display "Kimi K2.6" on the user interface of such product or service.

```

## Family `google/mobilenet-v2-1.0-224`

- Representative repo: https://huggingface.co/google/mobilenet_v2_1.0_224 (127,053 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `zaakirio/kokoro-ru`

- Representative repo: https://huggingface.co/zaakirio/kokoro-ru (120,480 downloads)
- Other repos: none
- HF license tags in family: openrail
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `rizvandwiki/gender-classification-2`

- Representative repo: https://huggingface.co/rizvandwiki/gender-classification-2 (118,959 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `nousresearch/meta-llama-3`

- Representative repo: https://huggingface.co/NousResearch/Meta-Llama-3-8B-Instruct (93,725 downloads)
- Other repos: NousResearch/Meta-Llama-3-8B
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: LICENSE
- Gated: no

### `LICENSE` (verbatim)
Source: https://huggingface.co/NousResearch/Meta-Llama-3-8B-Instruct/blob/main/LICENSE

```text
META LLAMA 3 COMMUNITY LICENSE AGREEMENT
Meta Llama 3 Version Release Date: April 18, 2024

“Agreement” means the terms and conditions for use, reproduction, distribution and modification of the
Llama Materials set forth herein.

“Documentation” means the specifications, manuals and documentation accompanying Meta Llama 3
distributed by Meta at https://llama.meta.com/get-started/.

“Licensee” or “you” means you, or your employer or any other person or entity (if you are entering into
this Agreement on such person or entity’s behalf), of the age required under applicable laws, rules or
regulations to provide legal consent and that has legal authority to bind your employer or such other
person or entity if you are entering in this Agreement on their behalf.

“Meta Llama 3” means the foundational large language models and software and algorithms, including
machine-learning model code, trained model weights, inference-enabling code, training-enabling code,
fine-tuning enabling code and other elements of the foregoing distributed by Meta at
https://llama.meta.com/llama-downloads.

“Llama Materials” means, collectively, Meta’s proprietary Meta Llama 3 and Documentation (and any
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
thereof), or a product or service that uses any of them, including another AI model, you shall (A) provide
a copy of this Agreement with any such Llama Materials; and (B) prominently display “Built with Meta
Llama 3” on a related website, user interface, blogpost, about page, or product documentation. If you
use the Llama Materials to create, train, fine tune, or otherwise improve an AI model, which is
distributed or made available, you shall also include “Llama 3” at the beginning of any such AI model
name.

      ii. If you receive Llama Materials, or any derivative works thereof, from a Licensee as part 
of an integrated end user product, then Section 2 of this Agreement will not apply to you.

      iii. You must retain in all copies of the Llama Materials that you distribute the following
attribution notice within a “Notice” text file distributed as a part of such copies: “Meta Llama 3 is
licensed under the Meta Llama 3 Community License, Copyright © Meta Platforms, Inc. All Rights
Reserved.”

      iv. Your use of the Llama Materials must comply with applicable laws and regulations
(including trade compliance laws and regulations) and adhere to the Acceptable Use Policy for the Llama
Materials (available at https://llama.meta.com/llama3/use-policy), which is hereby incorporated by
reference into this Agreement.

      v. You will not use the Llama Materials or any output or results of the Llama Materials to
improve any other large language model (excluding Meta Llama 3 or derivative works thereof).

2. Additional Commercial Terms. If, on the Meta Llama 3 version release date, the monthly active users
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
use “Llama 3” (the “Mark”) solely as required to comply with the last sentence of Section 1.b.i. You will
comply with Meta’s brand guidelines (currently accessible at
https://about.meta.com/brand/resources/meta/company-brand/ ). All goodwill arising out of your use
of the Mark will inure to the benefit of Meta.

  b. Subject to Meta’s ownership of Llama Materials and derivatives made by or for Meta, with
respect to any derivative works and modifications of the Llama Materials that are made by you, as
between you and Meta, you are and will be the owner of such derivative works and modifications.

  c. If you institute litigation or other proceedings against Meta or any entity (including a
cross-claim or counterclaim in a lawsuit) alleging that the Llama Materials or Meta Llama 3 outputs or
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

### `USE_POLICY.md` (verbatim)
Source: https://huggingface.co/NousResearch/Meta-Llama-3-8B-Instruct/blob/main/USE_POLICY.md

```text
# Meta Llama 3 Acceptable Use Policy

Meta is committed to promoting safe and fair use of its tools and features, including Meta Llama 3. If you
access or use Meta Llama 3, you agree to this Acceptable Use Policy (“Policy”). The most recent copy of
this policy can be found at [https://llama.meta.com/llama3/use-policy](https://llama.meta.com/llama3/use-policy)

## Prohibited Uses

We want everyone to use Meta Llama 3 safely and responsibly. You agree you will not use, or allow
others to use, Meta Llama 3 to:

1. Violate the law or others’ rights, including to:
    1. Engage in, promote, generate, contribute to, encourage, plan, incite, or further illegal or unlawful activity or content, such as:
        1. Violence or terrorism
        2. Exploitation or harm to children, including the solicitation, creation, acquisition, or dissemination of child exploitative content or failure to report Child Sexual Abuse Material
        3. Human trafficking, exploitation, and sexual violence
        4. The illegal distribution of information or materials to minors, including obscene materials, or failure to employ legally required age-gating in connection with such information or materials.
        5. Sexual solicitation
        6. Any other criminal activity
    2. Engage in, promote, incite, or facilitate the harassment, abuse, threatening, or bullying of individuals or groups of individuals
    3. Engage in, promote, incite, or facilitate discrimination or other unlawful or harmful conduct in the provision of employment, employment benefits, credit, housing, other economic benefits, or other essential goods and services
    4. Engage in the unauthorized or unlicensed practice of any profession including, but not limited to, financial, legal, medical/health, or related professional practices
    5. Collect, process, disclose, generate, or infer health, demographic, or other sensitive personal or private information about individuals without rights and consents required by applicable laws
    6. Engage in or facilitate any action or generate any content that infringes, misappropriates, or otherwise violates any third-party rights, including the outputs or results of any products or services using the Llama Materials
    7. Create, generate, or facilitate the creation of malicious code, malware, computer viruses or do anything else that could disable, overburden, interfere with or impair the proper working, integrity, operation or appearance of a website or computer system

2. Engage in, promote, incite, facilitate, or assist in the planning or development of activities that present a risk of death or bodily harm to individuals, including use of Meta Llama 3 related to the following:
    1. Military, warfare, nuclear industries or applications, espionage, use for materials or activities that are subject to the International Traffic Arms Regulations (ITAR) maintained by the United States Department of State
    2. Guns and illegal weapons (including weapon development)
    3. Illegal drugs and regulated/controlled substances
    4. Operation of critical infrastructure, transportation technologies, or heavy machinery
    5. Self-harm or harm to others, including suicide, cutting, and eating disorders
    6. Any content intended to incite or promote violence, abuse, or any infliction of bodily harm to an individual

3. Intentionally deceive or mislead others, including use of Meta Llama 3 related to the following:
    1. Generating, promoting, or furthering fraud or the creation or promotion of disinformation
    2. Generating, promoting, or furthering defamatory content, including the creation of defamatory statements, images, or other content
    3. Generating, promoting, or further distributing spam
    4. Impersonating another individual without consent, authorization, or legal right
    5. Representing that the use of Meta Llama 3 or outputs are human-generated
    6. Generating or facilitating false online engagement, including fake reviews and other means of fake online engagement

4. Fail to appropriately disclose to end users any known dangers of your AI system

Please report any violation of this Policy, software “bug,” or other problems that could lead to a violation
of this Policy through one of the following means:

● Reporting issues with the model: [https://github.com/meta-llama/llama3](https://github.com/meta-llama/llama3)
● Reporting risky content generated by the model:
developers.facebook.com/llama_output_feedback
● Reporting bugs and security concerns: facebook.com/whitehat/info
● Reporting violations of the Acceptable Use Policy or unlicensed uses of Meta Llama 3:
LlamaUseReport@meta.com
```

## Family `stabilityai/stable-diffusion-xl-refiner-1.0`

- Representative repo: https://huggingface.co/stabilityai/stable-diffusion-xl-refiner-1.0 (116,007 downloads)
- Other repos: none
- HF license tags in family: openrail++
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

### `LICENSE.md` (verbatim)
Source: https://huggingface.co/stabilityai/stable-diffusion-xl-refiner-1.0/blob/main/LICENSE.md

```text
Copyright (c) 2023 Stability AI
CreativeML Open RAIL++-M License dated July 26, 2023

Section I: PREAMBLE
Multimodal generative models are being widely adopted and used, and have the potential to transform the way artists, among other individuals, conceive and benefit from AI or ML technologies as a tool for content creation.
Notwithstanding the current and potential benefits that these artifacts can bring to society at large, there are also concerns about potential misuses of them, either due to their technical limitations or ethical considerations.
In short, this license strives for both the open and responsible downstream use of the accompanying model. When it comes to the open character, we took inspiration from open source permissive licenses regarding the grant of IP rights. Referring to the downstream responsible use, we added use-based restrictions not permitting the use of the model in very specific scenarios, in order for the licensor to be able to enforce the license in case potential misuses of the Model may occur. At the same time, we strive to promote open and responsible research on generative models for art and content generation.
Even though downstream derivative versions of the model could be released under different licensing terms, the latter will always have to include - at minimum - the same use-based restrictions as the ones in the original license (this license). We believe in the intersection between open and responsible AI development; thus, this agreement aims to strike a balance between both in order to enable responsible open-science in the field of AI.
This CreativeML Open RAIL++-M License governs the use of the model (and its derivatives) and is informed by the model card associated with the model.
NOW THEREFORE, You and Licensor agree as follows:
Definitions
"License" means the terms and conditions for use, reproduction, and Distribution as defined in this document.
"Data" means a collection of information and/or content extracted from the dataset used with the Model, including to train, pretrain, or otherwise evaluate the Model. The Data is not licensed under this License.
"Output" means the results of operating a Model as embodied in informational content resulting therefrom.
"Model" means any accompanying machine-learning based assemblies (including checkpoints), consisting of learnt weights, parameters (including optimizer states), corresponding to the model architecture as embodied in the Complementary Material, that have been trained or tuned, in whole or in part on the Data, using the Complementary Material.
"Derivatives of the Model" means all modifications to the Model, works based on the Model, or any other model which is created or initialized by transfer of patterns of the weights, parameters, activations or output of the Model, to the other model, in order to cause the other model to perform similarly to the Model, including - but not limited to - distillation methods entailing the use of intermediate data representations or methods based on the generation of synthetic data by the Model for training the other model.
"Complementary Material" means the accompanying source code and scripts used to define, run, load, benchmark or evaluate the Model, and used to prepare data for training or evaluation, if any. This includes any accompanying documentation, tutorials, examples, etc, if any.
"Distribution" means any transmission, reproduction, publication or other sharing of the Model or Derivatives of the Model to a third party, including providing the Model as a hosted service made available by electronic or other remote means - e.g. API-based or web access.
"Licensor" means the copyright owner or entity authorized by the copyright owner that is granting the License, including the persons or entities that may have rights in the Model and/or distributing the Model.
"You" (or "Your") means an individual or Legal Entity exercising permissions granted by this License and/or making use of the Model for whichever purpose and in any field of use, including usage of the Model in an end-use application - e.g. chatbot, translator, image generator.
"Third Parties" means individuals or legal entities that are not under common control with Licensor or You.
"Contribution" means any work of authorship, including the original version of the Model and any modifications or additions to that Model or Derivatives of the Model thereof, that is intentionally submitted to Licensor for inclusion in the Model by the copyright owner or by an individual or Legal Entity authorized to submit on behalf of the copyright owner. For the purposes of this definition, "submitted" means any form of electronic, verbal, or written communication sent to the Licensor or its representatives, including but not limited to communication on electronic mailing lists, source code control systems, and issue tracking systems that are managed by, or on behalf of, the Licensor for the purpose of discussing and improving the Model, but excluding communication that is conspicuously marked or otherwise designated in writing by the copyright owner as "Not a Contribution."
"Contributor" means Licensor and any individual or Legal Entity on behalf of whom a Contribution has been received by Licensor and subsequently incorporated within the Model.

Section II: INTELLECTUAL PROPERTY RIGHTS
Both copyright and patent grants apply to the Model, Derivatives of the Model and Complementary Material. The Model and Derivatives of the Model are subject to additional terms as described in 

Section III.
Grant of Copyright License. Subject to the terms and conditions of this License, each Contributor hereby grants to You a perpetual, worldwide, non-exclusive, no-charge, royalty-free, irrevocable copyright license to reproduce, prepare, publicly display, publicly perform, sublicense, and distribute the Complementary Material, the Model, and Derivatives of the Model.
Grant of Patent License. Subject to the terms and conditions of this License and where and as applicable, each Contributor hereby grants to You a perpetual, worldwide, non-exclusive, no-charge, royalty-free, irrevocable (except as stated in this paragraph) patent license to make, have made, use, offer to sell, sell, import, and otherwise transfer the Model and the Complementary Material, where such license applies only to those patent claims licensable by such Contributor that are necessarily infringed by their Contribution(s) alone or by combination of their Contribution(s) with the Model to which such Contribution(s) was submitted. If You institute patent litigation against any entity (including a cross-claim or counterclaim in a lawsuit) alleging that the Model and/or Complementary Material or a Contribution incorporated within the Model and/or Complementary Material constitutes direct or contributory patent infringement, then any patent licenses granted to You under this License for the Model and/or Work shall terminate as of the date such litigation is asserted or filed.
Section III: CONDITIONS OF USAGE, DISTRIBUTION AND REDISTRIBUTION
Distribution and Redistribution. You may host for Third Party remote access purposes (e.g. software-as-a-service), reproduce and distribute copies of the Model or Derivatives of the Model thereof in any medium, with or without modifications, provided that You meet the following conditions: Use-based restrictions as referenced in paragraph 5 MUST be included as an enforceable provision by You in any type of legal agreement (e.g. a license) governing the use and/or distribution of the Model or Derivatives of the Model, and You shall give notice to subsequent users You Distribute to, that the Model or Derivatives of the Model are subject to paragraph 5. This provision does not apply to the use of Complementary Material. You must give any Third Party recipients of the Model or Derivatives of the Model a copy of this License; You must cause any modified files to carry prominent notices stating that You changed the files; You must retain all copyright, patent, trademark, and attribution notices excluding those notices that do not pertain to any part of the Model, Derivatives of the Model. You may add Your own copyright statement to Your modifications and may provide additional or different license terms and conditions - respecting paragraph 4.a. - for use, reproduction, or Distribution of Your modifications, or for any such Derivatives of the Model as a whole, provided Your use, reproduction, and Distribution of the Model otherwise complies with the conditions stated in this License.
Use-based restrictions. The restrictions set forth in Attachment A are considered Use-based restrictions. Therefore You cannot use the Model and the Derivatives of the Model for the specified restricted uses. You may use the Model subject to this License, including only for lawful purposes and in accordance with the License. Use may include creating any content with, finetuning, updating, running, training, evaluating and/or reparametrizing the Model. You shall require all of Your users who use the Model or a Derivative of the Model to comply with the terms of this paragraph (paragraph 5).
The Output You Generate. Except as set forth herein, Licensor claims no rights in the Output You generate using the Model. You are accountable for the Output you generate and its subsequent uses. No use of the output can contravene any provision as stated in the License.

Section IV: OTHER PROVISIONS
Updates and Runtime Restrictions. To the maximum extent permitted by law, Licensor reserves the right to restrict (remotely or otherwise) usage of the Model in violation of this License.
Trademarks and related. Nothing in this License permits You to make use of Licensors’ trademarks, trade names, logos or to otherwise suggest endorsement or misrepresent the relationship between the parties; and any rights not expressly granted herein are reserved by the Licensors.
Disclaimer of Warranty. Unless required by applicable law or agreed to in writing, Licensor provides the Model and the Complementary Material (and each Contributor provides its Contributions) on an "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied, including, without limitation, any warranties or conditions of TITLE, NON-INFRINGEMENT, MERCHANTABILITY, or FITNESS FOR A PARTICULAR PURPOSE. You are solely responsible for determining the appropriateness of using or redistributing the Model, Derivatives of the Model, and the Complementary Material and assume any risks associated with Your exercise of permissions under this License.
Limitation of Liability. In no event and under no legal theory, whether in tort (including negligence), contract, or otherwise, unless required by applicable law (such as deliberate and grossly negligent acts) or agreed to in writing, shall any Contributor be liable to You for damages, including any direct, indirect, special, incidental, or consequential damages of any character arising as a result of this License or out of the use or inability to use the Model and the Complementary Material (including but not limited to damages for loss of goodwill, work stoppage, computer failure or malfunction, or any and all other commercial damages or losses), even if such Contributor has been advised of the possibility of such damages.
Accepting Warranty or Additional Liability. While redistributing the Model, Derivatives of the Model and the Complementary Material thereof, You may choose to offer, and charge a fee for, acceptance of support, warranty, indemnity, or other liability obligations and/or rights consistent with this License. However, in accepting such obligations, You may act only on Your own behalf and on Your sole responsibility, not on behalf of any other Contributor, and only if You agree to indemnify, defend, and hold each Contributor harmless for any liability incurred by, or claims asserted against, such Contributor by reason of your accepting any such warranty or additional liability.
If any provision of this License is held to be invalid, illegal or unenforceable, the remaining provisions shall be unaffected thereby and remain valid as if such provision had not been set forth herein.

END OF TERMS AND CONDITIONS

Attachment A
Use Restrictions
You agree not to use the Model or Derivatives of the Model:
In any way that violates any applicable national, federal, state, local or international law or regulation;
For the purpose of exploiting, harming or attempting to exploit or harm minors in any way;
To generate or disseminate verifiably false information and/or content with the purpose of harming others;
To generate or disseminate personal identifiable information that can be used to harm an individual;
To defame, disparage or otherwise harass others;
For fully automated decision making that adversely impacts an individual’s legal rights or otherwise creates or modifies a binding, enforceable obligation;
For any use intended to or which has the effect of discriminating against or harming individuals or groups based on online or offline social behavior or known or predicted personal or personality characteristics;
To exploit any of the vulnerabilities of a specific group of persons based on their age, social, physical or mental characteristics, in order to materially distort the behavior of a person pertaining to that group in a manner that causes or is likely to cause that person or another person physical or psychological harm;
For any use intended to or which has the effect of discriminating against individuals or groups based on legally protected characteristics or categories;
To provide medical advice and medical results interpretation;
To generate or disseminate information for the purpose to be used for administration of justice, law enforcement, immigration or asylum processes, such as predicting an individual will commit fraud/crime commitment (e.g. by text profiling, drawing causal relationships between assertions made in documents, indiscriminate and arbitrarily-targeted use).


```

>>>>>>> origin/main
