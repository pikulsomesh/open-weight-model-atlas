# License batch 31 (2026-12-15)

> For each model family below, classify into tiers A-E per 03_license_tiers.md (strict policy: debatable cases take the more conservative tier with a treatment_note). For each, output YAML: family, license_name, tier, conditions (list: mau_cap, attribution, naming_restriction, aup, maas_restriction, region_exclusion, output_use_restriction, copyleft_scope, non_commercial), the verbatim clause (<= 2 sentences) driving each condition, effective use-case verdicts (internal_tool, saas, on_device, finetune_redistribute, api_resale: allowed / conditional / prohibited / unclear), treatment_note, and confidence. Mark anything ambiguous E.

## Family `nvidia/llama-3-3-nemotron-super`

- Representative repo: https://huggingface.co/nvidia/Llama-3_3-Nemotron-Super-49B-v1_5-FP8 (79,559 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

### Model card: License section (verbatim)

```text
GOVERNING TERMS: Your use of this model is governed by the [NVIDIA Open Model License.](https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/) Additional Information: [Llama 3.3 Community License Agreement](https://www.llama.com/llama3_3/license/). Built with Llama.

**Model Developer:** NVIDIA

**Model Dates:** Trained between November 2024 and July 2025

**Data Freshness:**  The pretraining data has a cutoff of 2023 per Meta Llama 3.3 70B
```

## Family `ideogram-ai/ideogram-4`

- Representative repo: https://huggingface.co/ideogram-ai/ideogram-4-fp8 (78,757 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: https://huggingface.co/ideogram-ai/ideogram-4-fp8/blob/main/LICENSE.md
- Gated: yes

### `LICENSE.md` (verbatim)
Source: https://huggingface.co/ideogram-ai/ideogram-4-fp8/blob/main/LICENSE.md

```text
Ideogram Non-Commercial Model Agreement

Last Updated: June 3, 2026

This Ideogram Non-Commercial Model Agreement (“Agreement”) is a legal agreement between you and Ideogram, Inc. (“Company”, “we” or “us”). This Agreement governs your access to and use of the Models (as defined below) that we make available to you under this Agreement. You expressly agree that if you accept the terms of this Agreement or if you otherwise download, access, use or Distribute any portion of the Model or Model Derivatives, then you agree to be bound by this Agreement. Company may designate certain materials that are designed to be used with the Models (such as related inference code) under a separate license or agreement, and nothing in this Agreement will be deemed to restrict or limit any other rights or licenses granted by Company in such other materials.

If you are entering into this Agreement on behalf of an entity, then “you” means that entity, and you represent and warrant that (a) you are an authorized representative of the entity with the authority to bind the entity to this Agreement and (b) you agree to this Agreement on the entity’s behalf.

1. Definitions.

(a) “Distribution” or “Distribute” means any distribution, making available, transmission, publication or other sharing of the Model or any Model Derivative with or to a third party, including by providing or making the Model or its functionality available as a hosted service via API, web access or any other electronic or remote means (“Hosted Service”), and including by incorporating the Model into products or services that you make available to third parties.

(b) “Model” means the machine learning model, software, algorithms, trained model weights, parameters and documentation that Company designates as subject to this Agreement. For clarity, the following are considered Models subject to this Agreement: Ideogram 4.

(c) “Model Derivative” means all (i) modifications to, and fine-tuned versions of, the Model, (ii) any other machine learning model which is created by transferring the weights and parameters of the Model (or patterns thereof) to such model in a manner that causes it to perform similar to the Model, or (iii) any other derivatives of the Model. For clarity, an Output is not a Model Derivative.

(d) “Non-Commercial Purposes” means activity or use that fits in any of the following categories: (i) use that does not directly or indirectly generate revenue and is not otherwise intended for or directed towards commercial advantage or monetary compensation, (ii) use by a for-profit entity solely for testing, evaluation, or research and development in a “non-production environment” (an environment that is not deployed in live systems, customer-facing applications or any other environment beyond internal development, testing or prototyping), (iii) personal use for research, experimentation, testing purposes as part of a personal study, private entertainment or hobby project, or (iv) use by a charitable organization for charitable purposes. Without limiting the foregoing, any use that involves training, fine tuning, or distilling AI models for commercial use or that involves generating Output to include in, or to advertise or promote, revenue-generating products or services, in each case, is not a Non-Commercial Purpose.

(e) “Output” means any content or other output generated by the inference operation of the Model or any Model Derivative, in response to an input or prompt provided by the user. For the avoidance of doubt, Outputs do not include any components of a Model, such as any fine-tuned versions of the Model, the weights, or parameters.

2. Grant of Rights.

We hereby permit you to use, reproduce, Distribute, copy, create derivative works of (including Model Derivatives), and make modifications to the Model for Non-Commercial Purposes subject to the terms of this Agreement, including any use restrictions set forth below. For clarity, you are only authorized to exercise the rights under this Agreement for Non-Commercial Purposes only, and may not exercise any of the rights under this Agreement for other purposes unless or until Company otherwise expressly grants you such rights in a separate agreement, which Company may grant or not grant in its sole discretion.

3. Redistribution and Use.

You may reproduce or Distribute copies of the Model or Model Derivatives only if you meet all of the following conditions: (i) all permitted use of the reproduced and re-Distributed Model or Model Derivatives must be on terms that are no less restrictive than those set forth in this Agreement for the Model (e.g., including the same standards for Non-Commercial Purposes as set forth in Section 2 above and at least the same use restrictions set forth in Section 4 below), (ii) you provide all third party recipients of the Model or Model Derivative a copy of this Agreement; (iii) you retain in all copies of the Model or Model Derivatives that you Distribute the following attribution notice within a “Notice” text file that accompanies such copy: “Ideogram 4 is provided under and subject to the Ideogram Non-Commercial Model Agreement available at https://github.com/ideogram-oss/ideogram-4/model_licenses/LICENSE-IDEOGRAM-4-NON-COMMERCIAL. All rights reserved. Copyright © Ideogram, Inc.”; (iv) you cause any modified files to carry prominent notices stating that you modified the files; (v) any terms and conditions you impose on third-party recipients must include a disclaimer of warranties and limitation of liability provisions that are at least as protective of Company as those set forth herein; and (vi) you must not misrepresent or imply that any Model Derivative made by you is an official product of Company or has been endorsed, approved or validated by Company.

4. Use Restrictions.

Your use of the Model and any Model Derivative must comply with applicable laws and regulations (including trade compliance laws and regulations) and adhere to the Acceptable Use Policy available at https://ideogram.ai/legal/usage-policy, which is hereby incorporated by reference into this Agreement. Without limiting the foregoing, you will not (and will not permit or enable any third party to) use the Model or any Model Derivative: (a) for military purposes or purposes of surveillance, including any research or development relating to surveillance; (b) for biometric processing; (c) in any manner that infringes, misappropriates, or otherwise violates any third party’s legal rights, including rights of publicity; (d) to generate unlawful content, including child sexual abuse material or non-consensual intimate images; (e) in any manner that violates any applicable privacy or data protection laws; or (f) to make automated decisions in domains that affect material or individual rights or well-being (e.g., finance, legal, employment, healthcare, housing, insurance and social welfare) or otherwise in a manner that poses a significant risk of harm to the health, safety or fundamental rights of persons, including to influence any “consequential decision” under applicable law or for any other use case that is categorized as “high risk” under applicable law (“High Risk Use Cases”). You are responsible for implementing appropriate safety measures, including content filters and human oversight, suitable for your use case and to prevent the creation, display, generation or reproduction of unlawful or infringing content, and for including any legally required disclosure (or other provenance measures) to disclose that the Output was generated or modified using artificial intelligence technologies. However, we may also implement certain safety measures, content protections and other technological measures for the Model, including content filters and watermarking, and you agree that you will not circumvent, remove, alter, deactivate, degrade or thwart any such measures. To the extent required under applicable law, you must ensure any Output includes disclosure or other indication that the Output was generated or modified using artificial intelligence technologies.

5. Disclaimer of Warranty.

UNLESS REQUIRED BY APPLICABLE LAW, THE MODEL, ANY MODEL DERIVATIVE AND ANY OUTPUT AND RESULTS THEREFROM ARE PROVIDED ON AN “AS IS” BASIS, WITHOUT WARRANTIES OF ANY KIND, AND WE DISCLAIM ALL WARRANTIES OF ANY KIND, BOTH EXPRESS AND IMPLIED, INCLUDING, WITHOUT LIMITATION, ANY WARRANTIES OF TITLE, NON-INFRINGEMENT, MERCHANTABILITY, OR FITNESS FOR A PARTICULAR PURPOSE. YOU ARE SOLELY RESPONSIBLE FOR DETERMINING THE APPROPRIATENESS OF, AND ASSUME ALL RISKS ASSOCIATED WITH, USING, REPRODUCING, MODIFYING, PERFORMING, DISPLAYING OR DISTRIBUTING THE MODEL, ANY MODEL DERIVATIVE OR ANY OUTPUT. YOU AGREE THAT THE MODEL AND ANY MODEL DERIVATIVE ARE NOT DESIGNED OR INTENDED FOR HIGH RISK USE CASES OR AS PART OF HIGH RISK AI SYSTEMS (AS DEFINED UNDER APPLICABLE LAWS), AND ANY SUCH USE IS IN VIOLATION OF THIS AGREEMENT AND AT YOUR OWN RISK.

6. Limitation of Liability.

IN NO EVENT WILL COMPANY OR ITS AFFILIATES BE LIABLE UNDER ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, TORT, NEGLIGENCE, PRODUCTS LIABILITY, OR OTHERWISE, ARISING OUT OF THIS AGREEMENT, FOR DAMAGES OF ANY KIND, INCLUDING DIRECT, INDIRECT, SPECIAL, CONSEQUENTIAL, INCIDENTAL, EXEMPLARY OR PUNITIVE DAMAGES OR LOST PROFITS OF ANY KIND, EVEN IF COMPANY OR ITS AFFILIATES HAVE BEEN ADVISED OF THE POSSIBILITY OF ANY OF THE FOREGOING.

7. Intellectual Property.

Company reserves any rights not expressly granted herein. Nothing in this Agreement grants you any rights to use Company’s trademarks, trade names, or logos (except as required for the attribution described above). Subject to Company’s ownership of the Model and Model Derivatives made by or for Company, with respect to any Model Derivatives that are made by you, as between you and Company, you own any incremental rights in such Model Derivatives beyond Company’s rights in the underlying Model or its own Model Derivatives. We claim no rights in outputs you generate using the Model. You are responsible for outputs and their subsequent uses. You may not use any Output to develop, train, fine-tune or distill a model or other product or services that is competitive with the Model or any of Company’s other products or services.

8. Indemnification.

You will indemnify and hold harmless the Company and its affiliates and each of their respective shareholders, directors, officers, employees, agents, successors, and assigns (collectively, the “Company Parties”) from and against any losses, liabilities, damages, fines, penalties, and expenses (including reasonable attorneys’ fees) incurred by any Company Party in connection with any claim, demand, allegation, lawsuit, proceeding, or investigation arising out of or related to your use, access, hosting or Distribution of the Model or Model Derivatives or any Outputs or your breach of this Agreement.

9. Term and Termination.

This Agreement continues in full force and effect until terminated in accordance with the terms and conditions herein. We may terminate this Agreement at any time upon notice to you. We may also terminate this Agreement if you are in breach of any term or condition of this Agreement. If you institute litigation or other proceedings against Company or any entity (including a cross-claim or counterclaim in a lawsuit) alleging that the Model, Model Derivative or output, or any portion of any of the foregoing, constitutes infringement of intellectual property or other rights owned or licensable by you, then any licenses granted to you under this Agreement shall terminate as of the date such litigation or claim is filed or instituted. Upon termination of this Agreement, you shall delete and cease use or Distribution of the Model and any Model Derivative. Sections 5–10 shall survive the termination of this Agreement.

10. General.

This Agreement will be governed and construed under the laws of the State of New York without regard to conflicts of law provisions. If any provision or part of a provision of this Agreement is unlawful, void or unenforceable, that provision or part of the provision is deemed severed from this Agreement, and will not affect the validity and enforceability of any remaining provisions. The failure of Company to exercise or enforce any right or provision of this Agreement will not operate as a waiver of such right or provision. This Agreement does not confer any third-party beneficiary rights upon any other person or entity. This Agreement contains the entire understanding between you and Company regarding the subject matter of this Agreement, and supersedes all other written or oral agreements and understandings between you and Company regarding such subject matter. You may not assign or transfer this Agreement, including any of your rights or obligations hereunder, without the prior written consent of Company. Any purported assignment not in accordance with this Section will be null and void. We may modify this Agreement from time to time in which case we will update the “Last Updated” date at the top of these Terms. It is your sole responsibility to review this Agreement from time to time to view any such changes. The updated Agreement will be effective as of the time of posting, or such later date as may be specified in the updated Agreement. Your continued access or use of the Model or any Model Derivatives after the modifications have become effective will be deemed your acceptance of the modified Agreement.
```

## Family `kblueleaf/tipo`

- Representative repo: https://huggingface.co/KBlueLeaf/TIPO-500M-ft (60,560 downloads)
- Other repos: KBlueLeaf/TIPO-200M-ft2, KBlueLeaf/TIPO-200M, KBlueLeaf/TIPO-500M, KBlueLeaf/TIPO-100M
- HF license tags in family: apache-2.0, other
- Current atlas tier (pre-audit): A, E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

### Model card: License section (verbatim)

```text
This model is released under [Kohaku License 1.0](https://kblueleaf.net/documents/kohaku-license/?[Your%20Organization/Name]=KohakuBlueLeaf&[Year]=2024) <br>
You can check the above provided URL or check the LICENSE file in this repo.

### Citation

ʼʼʼbibtex
@misc{yeh2024tipotextimagetext,
      title={TIPO: Text to Image with Text Presampling for Prompt Optimization}, 
      author={Shih-Ying Yeh and Sang-Hyun Park and Giyeong Oh and Min Song and Youngjae Yu},
      year={2024},
      eprint={2411.08127},
      archivePrefix={arXiv},
      primaryClass={cs.CV},
      url={https://arxiv.org/abs/2411.08127}, 
}
ʼʼʼ
```

## Family `gsdf/counterfeit-v2.5`

- Representative repo: https://huggingface.co/gsdf/Counterfeit-V2.5 (77,625 downloads)
- Other repos: none
- HF license tags in family: creativeml-openrail-m
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `keepitreal/vietnamese-sbert`

- Representative repo: https://huggingface.co/keepitreal/vietnamese-sbert (76,909 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `jhgan/ko-sbert-sts`

- Representative repo: https://huggingface.co/jhgan/ko-sbert-sts (76,511 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `lykon/dreamshaper-8`

- Representative repo: https://huggingface.co/Lykon/dreamshaper-8 (76,070 downloads)
- Other repos: none
- HF license tags in family: creativeml-openrail-m
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `nvidia/gpt-oss`

- Representative repo: https://huggingface.co/nvidia/gpt-oss-120b-Eagle3-short-context (71,128 downloads)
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

## Family `google/medgemma-1.5`

- Representative repo: https://huggingface.co/google/medgemma-1.5-4b-it (75,194 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: https://developers.google.com/health-ai-developer-foundations/terms
- Gated: yes

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `ostris/ostris-h3-image-vae`

- Representative repo: https://huggingface.co/ostris/ostris_h3_image_vae (73,756 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: https://huggingface.co/MiniMaxAI/MiniMax-H3-Image/blob/main/LICENSE
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

