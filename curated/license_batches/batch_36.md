# License batch 36 (2026-11-30)

> For each model family below, classify into tiers A-E per 03_license_tiers.md (strict policy: debatable cases take the more conservative tier with a treatment_note). For each, output YAML: family, license_name, tier, conditions (list: mau_cap, attribution, naming_restriction, aup, maas_restriction, region_exclusion, output_use_restriction, copyleft_scope, non_commercial), the verbatim clause (<= 2 sentences) driving each condition, effective use-case verdicts (internal_tool, saas, on_device, finetune_redistribute, api_resale: allowed / conditional / prohibited / unclear), treatment_note, and confidence. Mark anything ambiguous E.

## Family `digiplay/majicmix-realistic-v7`

- Representative repo: https://huggingface.co/digiplay/majicMIX_realistic_v7 (43,260 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `facebook/mobilellm-r1`

- Representative repo: https://huggingface.co/facebook/MobileLLM-R1-360M (36,030 downloads)
- Other repos: facebook/MobileLLM-R1-950M, facebook/MobileLLM-R1-360M-base
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: yes

### `LICENSE` (verbatim)
Source: https://huggingface.co/facebook/MobileLLM-R1-360M/blob/main/LICENSE

```text
FAIR Noncommercial Research License
v1 Last Updated: August 18, 2025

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
 
6. Term and Termination. The term of this Agreement will commence upon your acceptance of this Agreement or access to the Research Materials and will continue in full force and effect until terminated in accordance with the terms and conditions herein. Meta may terminate this Agreement if you are in breach of any term or condition of this Agreement. Upon termination of this Agreement, you shall delete and cease use of the Research Materials. Sections 3, 4 and 7 shall survive the termination of this Agreement. 
 
7. Governing Law and Jurisdiction. This Agreement will be governed and construed under the laws of the State of California without regard to choice of law principles, and the UN Convention on Contracts for the International Sale of Goods does not apply to this Agreement. The courts of California shall have exclusive jurisdiction of any dispute arising out of this Agreement. 


8. Modifications and Amendments. Meta may modify this Agreement from time to time; provided that they are similar in spirit to the current version of the Agreement, but may differ in detail to address new problems or concerns. All such changes will be effective immediately. Your continued use of the Research Materials after any modification to this Agreement constitutes your agreement to such modification. Except as provided in this Agreement, no modification or addition to any provision of this Agreement will be binding unless it is in writing and signed by an authorized representative of both you and Meta.


FAIR Acceptable Use Policy 

The Fundamental AI Research (FAIR) team at Meta seeks to further understanding of new and existing research domains with the mission of advancing the state-of-the-art in artificial intelligence through open research for the benefit of all. 

As part of this mission, Meta makes certain research materials available for noncommercial research use. Meta is committed to promoting the safe and responsible use of such research materials.  

Prohibited Uses

You agree you will not use, or allow others to use, Research Materials to:

 Violate the law or others’ rights, including to:
Engage in, promote, generate, contribute to, encourage, plan, incite, or further illegal or unlawful activity or content, such as:
Violence or terrorism
Exploitation or harm to children, including the solicitation, creation, acquisition, or dissemination of child exploitative content or failure to report Child Sexual Abuse Material
Human trafficking, exploitation, and sexual violence
The illegal distribution of information or materials to minors, including obscene materials, or failure to employ legally required age-gating in connection with such information or materials.
Sexual solicitation
Any other criminal activity

Engage in, promote, incite, or facilitate the harassment, abuse, threatening, or bullying of individuals or groups of individuals

Engage in, promote, incite, or facilitate discrimination or other unlawful or harmful conduct in the provision of employment, employment benefits, credit, housing, other economic benefits, or other essential goods and services

Engage in the unauthorized or unlicensed practice of any profession including, but not limited to, financial, legal, medical/health, or related professional practices

Collect, process, disclose, generate, or infer health, demographic, or other sensitive personal or private information about individuals without rights and consents required by applicable laws

Engage in or facilitate any action or generate any content that infringes, misappropriates, or otherwise violates any third-party rights, including the outputs or results of any technology using FAIR research materials

Create, generate, or facilitate the creation of malicious code, malware, computer viruses or do anything else that could disable, overburden, interfere with or impair the proper working, integrity, operation or appearance of a website or computer system

2. Engage in, promote, incite, facilitate, or assist in the planning or development of activities that present a risk of death or bodily harm to individuals, including use of research artifacts related to the following:

Military, warfare, nuclear industries or applications, espionage, use for materials or activities that are subject to the International Traffic Arms Regulations (ITAR) maintained by the United States Department of State

Guns and illegal weapons (including weapon development)

Illegal drugs and regulated/controlled substances

Operation of critical infrastructure, transportation technologies, or heavy machinery

Self-harm or harm to others, including suicide, cutting, and eating disorders

Any content intended to incite or promote violence, abuse, or any infliction of bodily harm to an individual

3. Intentionally deceive or mislead others, including use of FAIR Research Materials related to the following:

 Generating, promoting, or furthering fraud or the creation or promotion of disinformation

 Generating, promoting, or furthering defamatory content, including the creation of defamatory statements, images, or other content

Generating, promoting, or further distributing spam

 Impersonating another individual without consent, authorization, or legal right

Representing that outputs of FAIR research materials or outputs from technology using FAIR research materials are human-generated

Generating or facilitating false online engagement, including fake reviews and other means of fake online engagement

4. Fail to appropriately disclose to end users any known dangers of your Research Materials.

Please report any violation of this Policy or other problems that could lead to a violation of this Policy by submitting a report here [https://docs.google.com/forms/d/e/1FAIpQLSeb11cryAopJ7LNrC4nxEUXrHY26hfkXQMf_uH-oFgA3WlYZQ/viewform]. 

```

### Model card: License section (verbatim)

```text
MobileLLM-R1 is FAIR NC licensed as of now
```

## Family `fancyfeast/llama-joycaption-beta-one`

- Representative repo: https://huggingface.co/fancyfeast/llama-joycaption-beta-one-hf-llava (42,475 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `flax-sentence-embeddings/st-codesearch-distilroberta`

- Representative repo: https://huggingface.co/flax-sentence-embeddings/st-codesearch-distilroberta-base (42,360 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `deepseek-ai/deepseek-moe`

- Representative repo: https://huggingface.co/deepseek-ai/deepseek-moe-16b-base (27,545 downloads)
- Other repos: deepseek-ai/deepseek-moe-16b-chat
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: https://github.com/deepseek-ai/DeepSeek-MoE/blob/main/LICENSE-MODEL
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `nvidia/llama-3.1`

- Representative repo: https://huggingface.co/nvidia/Llama-3.1-8B-Instruct-FP8 (40,525 downloads)
- Other repos: none
- HF license tags in family: llama3.1
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

### `LICENSE.pdf` (verbatim, truncated)
Source: https://huggingface.co/nvidia/Llama-3.1-8B-Instruct-FP8/blob/main/LICENSE.pdf

```text
%PDF-1.7
%����
1 0 obj
<</Type/Catalog/Pages 2 0 R/Lang(en) /StructTreeRoot 33 0 R/MarkInfo<</Marked true>>/Metadata 142 0 R/ViewerPreferences 143 0 R>>
endobj
2 0 obj
<</Type/Pages/Count 2/Kids[ 3 0 R 25 0 R] >>
endobj
3 0 obj
<</Type/Page/Parent 2 0 R/Resources<</Font<</F1 5 0 R/F2 9 0 R/F3 11 0 R/F4 16 0 R/F5 21 0 R/F6 23 0 R>>/ExtGState<</GS7 7 0 R/GS8 8 0 R>>/ProcSet[/PDF/Text/ImageB/ImageC/ImageI] >>/MediaBox[ 0 0 612 792] /Contents 4 0 R/Group<</Type/Group/S/Transparency/CS/DeviceRGB>>/Tabs/S/StructParents 0>>
endobj
4 0 obj
<</Filter/FlateDecode/Length 8185>>
stream
x��=ko9���?���E��l��X2yr���lf�0��E��ȖGV�ɿ?V�dw�m�T��b'���*�z?�����o��Ͽ{����������*;[ޜ��~vq�}��e���'E^��ZQfEV���v˧O��/���'�����woD��m��|��0+2�ɢ��ժ�U������lug���������'�:�f�����O��6��������Y��P0cX�2/�e��
QD�,B��˳�z�jV�����g/fj��1��Ϋ$�����<��Y7y)R ���jSp������w9;W���L�e?�g�l�ۼ{����~e���w�]�����޳�@6M^'7�'�<椖���������>���w@�̜�N��nhz��V�pVaԡG5Q�J@<pe2� �	0ϋB�Bԯ.���B��
~����O������+�Vqq��G�k��+�y�r_ů�ɺ(D�^��h�������o��~�����*���(���ڀ+sE����w��8�"F��l�\��0��o������]��ƿ�����CR��6�(�M$���(��NFk6F ����&����֞)�;[�`�}TR�M��˕��2��p�i��{`��خ�jD����Q�F�M�m���ɫ$�-H��@�lG�J��;�Ͱ�*�*��s[��.�O��@���������i��T�2�DV�� ��2#h����Ʈ
����6?.�Z_��+(���"k8F0��1���l��vy�Q�H��c�����A���0���Z�vE?�<��EI�|N��i-^�X>�R䕗p!g���� b�/�;�E�ft?����ސD��aE��:V�r�S����DHj�"�m�4
��m�H@]e�������;n|E���G,�����ee.b <�$���:&I��
~����f8��aV�\6�ޅV�2F
����*��p��B�����uT�wg�ʍ���E�8�Q��
�#!�T���_�9�F�Ǆ�1��{A��h6D�1�@�Yw3��q�Ӻ�+���Q��K���J@��9R$0��N�§��T*��b�jsȘ��X��V�i��"ЗA.�������*�����9jk��ި\0</J�N.e�@�#]:� ��0hL^��H]Q��`k�RX�2��{(�^ޱ�XiL4J���mRUr���ܹ;l�&���X@E�=;Z��\>�,I~�RU#���H������rΦ�8���N��e���OQ�[ТG� ~<#���"�qK��1،L��s]G@��Nd���~y�8��_D_,�����,4�h���9fI'QD����]Ϥ=i����S侁��9~Mt�Њ��Ԛ�&Oz���"b93G	/��n�P'�����-��[��vk��s��K��loa�W>s� ��o�S���a�Z碧�Ox}��v�vu�=�#U?���\�SMk�o�J�`�;����6�m^��r>1���Z�@d�恢0�,������#+bd�W�1�9I��t����2cr���<���N�0I�q��ʦO��b�w
N��\|�����Y�\ǖE
���Nɼm9V���p*��Z� ׵�4�)3m���D���֫��z�x��O�*W6�k�4м��F��V��i��us�)��hT�(hԁ�0�Z�Ey0C?�v_�`h�\�$3$�}�h��k�c��Q��f��ONov����a��xHH�y��cL�e$�'	��K*�cI�	X���Z��`I�r�tA4�:\wd�0�"�E:��ҙ�}��-A���ŗ����g���#�\�~��m0��Уx��)бr�X��']�[�����OC�u�V�axl{.#�|\^����Nb\��\^�L����/s��uS\�����\i�K�72zU�Q�d�*o���<՗.e�G$}�L���څ��vV��rK�m�_�|JL����Ƶ��G���u���7g�jy��͝+�r�ׁ�V��2L�9AD[������1ɪ�[q(�ćU� �r V�nH"���(���]�t������U�����dpv3>�H{��S3��Ù�]oxУ�#Gմ���)|�N��I>�D������^���͍͛�� ��xVn=�\2k���?�X߬(���1��f�	��l�o���4~��yW3i�F���b������k���P���5/�o�n�ۯ����ŝ	#�H:� ��x�r��.����w {�a�>����㫎~&%�>�m1�����b()�Kz�S7��'e2�=w���9�U��k@��c1_,��܆}��1<�N��x]į�w6��i��Ny�
�hSw�����
\��7l
�^��Q���[���7QH�A'*w�+�hk(U�����I���U�VŸV^5Q�8K
���q0�f�d�j=k����6�pu���G���T�8|�\��<9�S���b�
�eW��f�~Id�V��̰+�K�k��]�&r���$���]
�N���#>ҥ���wƮS�Q�~�G�$!����*�$��1�Ui�b:n �	tRH4�V�.q-��F�C�p��H����*c�����5o���rzi� A��>e��U9�OUB�IUy{�߰\��$Np������)X��D	{ĵ��U����h��@b���0��p6�0�_7���)�^�C�%������b������1�>��	�w2�~��gc�0����B�C#�kN@�R$�w?�A�[���m *���հ(c=�8�G!vPHI�w�=uڌ��l��u4?�F��Y�`�Բv"�k����%��u�#ݼdU� �9�]��	t_���w�;' #"m1�$"�K(Ԑ�6A ����:&`�8��<��>)�N|@l����g���*���(U�����X�6j\+�U�44~U,	�4�Xzi�m�h���4"c �����q]�b�-",��v�|�{x���Cl�+�E�X�勴-@[tW6�GL<����j������ϕю���5T���ԫ߲�k�Z�m����W�A����=x`��������T]G����������ֈ`o1�KB~@XQ\`ߏnm!ƃ��
�Xu�Dl�`�F6<$�R�Y
��t�W㕌���:�߶͌��C����6�ˏס��ƕ�2�8�ߡZ��QZ�z��	�����a�+�&P���ٛ-(�ڈ�ٹ��ᛷ.r���ͱJ� �i��A������+NL_9/M�sL3�X}��ܥ� &�`����{ǷP]��hz�|���,�)p��"-4��7��i�pƘ�PBe�|�8������T��3�͍��x��v���J�۷���{��]��N�r��gT���z��bn��h�~�ͷ��8��*5��+[hc7��!��)%&��d`�u�˸�o	F�"dTǬ<�d���N�|���]P�l:I�UVD6�I�.�8���Ѽ{�Xt��PZ7H�0�9��nn�����c��W��kÏ��[���&��#w��	Xf���-8H�3�ٍR��'��+m]��m��r%�OX����g� 8�a^ǋ^v>���F/�.��4�K+y*/��t^��O��C'p�`�~��vqp�y*�
|��� �A��R���-a5y=	���Gߺ2Ԝ��,�s�Vq��6�Ùu�^�D���B�ʽ8��*����}�Rp�Ci�}(J����Hn�4vJ�I|(K;]� }�B�H�1O��QPFSn�`�ė���_�P)7��Jҙ��8ѥ;�׊�7��Ɇ�J�bN6 6��N���#��)22 ���ݺ�N��������ձAWZ}ڻ@W��f��x���_�Ɵ	�ͯ�~	��mP+��E},�ԭaX�t���4��J��?t�z���Ė��R.�+l�!̆Ta�ư7s�D��sR�-����y;�4g+!	%��z�ӟoz�H��KZȩ0��u��bc��G�W>����\����JT�L��(v�#�_�H�:��^ڱ�z#kl�nyz�|zG��z#O2�����uTNT�ks�h�E�[/x\�I��}����:3BVخ�1Ό�ء|V��eZa��	�|��X���hYa��	X���.|�F�S���Ck{�{߽���s�9��w��~�<��w]�3(n����엗>���7X����e,:��z����Q�,��(�������� ��.t.#.z��#�W��N'�Q�FT��E
��(j�)R�bw�*���>c���a�Bv��a��/w�g|	-�L ���Xy�K?�Q���̳�J�[�2��3�*��m���H�˻ln,0�������Ɩ���Fy����M=q��Y��C3�b0e�;��t�6���mGؔ��(BGU=$ͧN�}�J����y\�rEig�t�8Aұf�
=	��d0�
���l�О[�1�sp`��w\�5�8�^�:_+4a�I�ߘA�G�)��S�R֘��������(s��`��fƐ���y�S-~�{�4ր�/m�S9��N���.���*�2�Y�Œ�70O��%k:9�uY�ݙP� �Zq.�q������'�$�	Ь=�`fAN,!prwuB�2�j���4� _tN(VxY]��sԶ�~�i8e!Q�MlzbZ�lR�E:�c�BV+唵-��M�y{��U��GwΠ���?t��v��'_���n���-�᱂w��[d;B̩n�-��u�n��������g#nz�E�n��n����OW
|�	Z��rv��,F0�-�ދ�gX�����цƏ�Jg�9�u�I���6|]�oV$��D�S�@+U�6+>�&V�
��8XNES�iI���`V6��E�e�ء%O؜d��|m^n��D>�6_�2>����.e)�x��L��gMty�8�#��.�8�E����.�������|J�-2-U��_a6	X�@�{aa7޾�閗m���w��2�XP#�$�+�a}d*��j���r6R7%T"$�}��06X��r�Q�,��������h�)��k��ɰ%f�_��*�k�Y�������(��T �Y��7��,��f&�{��Ui�t�R+��Q�>�·�
kb�zH-��*wt�4t(D
fz�[�E?jTO�z��~�9Ά8A|Ջ��-F;��+fs��ޠa�.�3�]�%jn�{/R9�o�4�֌<e��`���a�d'�H��g�Ѻ����W���T�+fC��i��w�F`���[����-;Oc���+�����1Beji�מ@�&m�ɭwa�;��P,�%��y=���]�!ޑ�`w�(��(@2	g�J[���q��� M�[���|0�v�A�#�S�5��M,�dJ-t�h����r�L��a��$�;`!P�2�W�Я[̴M�p��M)�t���:�)0I�8jV]|����4�娡P���%S/8��^$��8�|' G��|�°�"��?�؝��(��5p�(X0 �#��Ȱ���z���@J��n?cx��p����Q֠?,�{��,�Yxa��+'['_;�	i���M���b̏�c'�ޜ3�gK'(�������>�"
�;�q0>m��G�������H����x@�+���Cl�\A,�Q_V85-M���ՌN�u�� WL��}/z�M�I�K!�[���.<�ǈ�|CP�nw��n$��{]�ƕ2��(�)N(�8bY)��7�����]�'�����v!���6|+n�rCR=.	h�;���6���/�)���/Z��`g��r�2c�oU4B�⺋-�h���E�:�3W#�	8�_P[Ƿ-G�
��3��6��&�q�Ơ��C@�7���C%������Eh�������6�R\G��a��8-������tM��*�^���EN���I|��7�"=��"�fm���wF�<[폒ff8 � =��G/ٸ4Ԕs���߼��4%n��\�)�1<��ߖu��(�AD��}r:��;dH�y5�SF���~q�Yҷ�λe����h����)�����Q+"�a=������J:	?�ë0S;Ap�(.�eI��w�c,��҂t�8�t�\�v��~]|N�D�����5��dY�v��|�U�KЅ�'�Y�Ԫ$��8-��f��t)@uk'�^Q��j+�vZ�q�wZ��x���(�����'�]�`��/*�o�@seA2�M+!�����[���洋��I�+l��ͷr�O�>��A�2>��ExK�S�t��l(Y�t+k	�x��vʉK��P$.���#(��
;M�Oi��Z��-�T[��'��]U�ѮN~m4L�M��3�l�z��xcyPѐ\^ߔ��0��+�Ȭ���r�NF�E?{�����DeX���P�8����x�!O4�(@�t8A�8��Rڨs
~ht�] 9a��bv��6*H�H� ��|�%��!�����ZR�b�0�햿;+��e�e�ҳO��`�T�U�U��ԗ��A��s�����g�:R����l1�$p����[���MOo��՞�����k��y��?����i�*����J� Ӗ6���g���Xt_��"\�θ��{f�<�A�F�͋�gF{M�0�ۮ�%��j��!��(]\��i�8ng�e�����~q-�77]���r!1F��
dVb-���k:g���,����o��QI���@�n�/G����ԁ$�۬���~Nuq�wRO�X��#ݚ���%��uu�5B'��_�H������8�ka���os�T�C;�؀�A�at�==��H�ƍ�oqq��.�z�韚���a���o|�&�주�C���[=��z���w���"�V�~?v�_�*b�\�����ٚfb�Ҭb��N=��fi����ZR�+=e���A�&�g�Z_8K�k���v�����5��:-���r�Y�7&�p�Z���?I���!��F,��<����]�l� �!c���~��s�ȍ����\�NE��09�$D�m~��|B�������Iy-SK��*H�M��+���x0����;�q��)o��Gڀ�Q�on٠r�w����N���b׽k�x�b}�c`&JȖٺ�z5�|�z��Xϸ���b��g�rj���u����~�{����#�k?6� [;@��H-�!��!. ua���QW�B�V�I�x'���q8ϋB�|¢�EQ�)
���B�����R��@�Q�n��`�$�U(e�A���4��'�n�����޳c���aM�%�_]��̂����I��z��p�0�� O����H�4�#Ik�����}ƙ��49RϩZ�-�;�?�M�<��v�g�����C�S*q`&�$>�ԁ���	�;&��Ʒ���y���ߚ`�h�G`4�HQh��<Q����ngE?�j�[Ϻ���/%��z雬݋@و/Ϗ�Y�_�$yC��r��v:{0����׈�*��J,��Ky����.�	��<�\��a�����Ye$�9�	Tt<#2�׾!�� ���<�Hw���e�&����:��B�$#���T��ȥJ�a��W����]�L��I4΍G�&��:�Ojs�q��S�]��o�:[���zX�� �e�y�	�a�����z�l4�� �2�Ô��Aw�jG��	���
��e\��cʰ�����7Fծ�+�{�w}�I�i�ɨ�Oj�ڮ{�<S6n6�U�tg�[:Y�>3��,p.9����}�2*RC�8�i{n:_��i@^%�˛\�)8�c:�j��o�{���=���9�6}��X�c[�h��<6�[��+����"�{߶�6����9������%�5���<� O0+A8A(�R�f%<$QN�fVB��JH��'1.�� k�C�<Ӂ�����Z��Sz��[�2�������g��!'B
��H,�t-�#���%9l��yh?2F{FC��	j}��oJL��."�QQ��t��4��r�k7��)T�V��-1�2�X���Z8��|�j�J��q��R��5q/gM� ��eS�:��ϙ��C��l��
f�ֿ����t���_�r��:3J��T�?�
endstream
endobj
5 0 obj
<</Type/Font/Subtype/TrueType/Name/F1/BaseFont/BCDEEE+Calibri-Bold/Encoding/WinAnsiEncoding/FontDescriptor 6 0 R/FirstChar 32/LastChar 121/Widths 132 0 R>>
endobj
6 0 obj
<</Type/FontDescriptor/FontName/BCDEEE+Calibri-Bold/Flags 32/ItalicAngle 0/Ascent 750/Descent -250/CapHeight 750/AvgWidth 536/MaxWidth 1781/FontWeight 700/XHeight 250/StemV 53/FontBBox[ -519 -250 1263 750] /FontFile2 130 0 R>>
endobj
7 0 obj
<</Type/ExtGState/BM/Normal/ca 1>>
endobj
8 0 obj
<</Type/ExtGState/BM/Normal/CA 1>>
endobj
9 0 obj
<</Type/Font/Subtype/TrueType/Name/F2/BaseFont/BCDFEE+Calibri/Encoding/WinAnsiEncoding/FontDescriptor 10 0 R/FirstChar 32/LastChar 121/Widths 136 0 R>>
endobj
10 0 obj
<</Type/FontDescriptor/FontName/BCDFEE+Calibri/Flags 32/ItalicAngle 0/Ascent 750/Descent -250/CapHeight 750/AvgWidth 521/MaxWidth 1743/FontWeight 400/XHeight 250/StemV 52/FontBBox[ -503 -250 1240 750] /FontFile2 134 0 R>>
endobj
11 0 obj
<</Type/Font/Subtype/Type0/BaseFont/BCDGEE+Calibri/Encoding/Identity-H/DescendantFonts 12 0 R/ToUnicode 133 0 R>>
endobj
12 0 obj
[ 13 0 R] 
endobj
13 0 obj
<</BaseFont/BCDGEE+Calibri/Subtype/CIDFontType2/Type/Font/CIDToGIDMap/Identity/DW 1000/CIDSystemInfo 14 0 R/FontDescriptor 15 0 R/W 135 0 R>>
endobj
14 0 obj
<</Ordering(Identity) /Registry(Adobe) /Supplement 0>>
endobj
15 0 obj
<</Type/FontDescriptor/FontName/BCDGEE+Calibri/Flags 32/ItalicAngle 0/Ascent 750/Descent -250/CapHeight 750/AvgWidth 521/MaxWidth 1743/FontWeight 400/XHeight 250/StemV 52/FontBBox[ -503 -250 1240 750] /FontFile2 134 0 R>>
endobj
16 0 obj
<</Type/Font/Subtype/Type0/BaseFont/SymbolMT/Encoding/Identity-H/DescendantFonts 17 0 R/ToUnicode 137 0 R>>
endobj
17 0 obj
[ 18 0 R] 
endobj
18 0 obj
<</BaseFont/SymbolMT/Subtype/CIDFontType2/Type/Font/CIDToGIDMap/Identity/DW 1000/CIDSystemInfo 19 0 R/FontDescriptor 20 0 R/W 139 0 R>>
endobj
19 0 obj
<</Ordering(Identity) /Registry(Adobe) /Supplement 0>>
endobj
20 0 obj
<</Type/FontDescriptor/FontName/SymbolMT/Flags 32/ItalicAngle 0/Ascent 1005/Descent -216/CapHeight 693/AvgWidth 600/MaxWidth 1113/FontWeight 400/XHeight 250/StemV 60/FontBBox[ 0 -216 1113 693] /FontFile2 138 0 R>>
endobj
21 0 obj
<</Type/Font/Subtype/TrueType/Name/F5/BaseFont/ArialMT/Encoding/WinAnsiEncoding/FontDescriptor 22 0 R/FirstChar 32/LastChar 32/Widths 140 0 R>>
endobj
22 0 obj
<</Type/FontDescriptor/FontName/ArialMT/Flags 32/ItalicAngle 0/Ascent 905/Descent -210/CapHeight 728/AvgWidth 441/MaxWidth 2665/FontWeight 400/XHeight 250/Leading 33/StemV 44/FontBBox[ -665 -210 2000 728] >>
endobj
23 0 obj
<</Type/Font/Subtype/TrueType/Name/F6/BaseFont/Arial-BoldMT/Encoding/WinAnsiEncoding/FontDescriptor 24 0 R/FirstChar 32/LastChar 32/Widths 141 0 R>>
endobj
24 0 obj
<</Type/FontDescriptor/FontName/Arial-BoldMT/Flags 32/ItalicAngle 0/Ascent 905/Descent -210/CapHeight 728/AvgWidth 479/MaxWidth 2628/FontWeight 700/XHeight 250/Leading 33/StemV 47/FontBBox[ -628 -210 2000 728] >>
endobj
25 0 obj
<</Type/Page/Parent 2 0 R/Resources<</Font<</F2 9 0 R/F5 21 0 R/F3 11 0 R/F1 5 0 R/F6 23 0 R/F7 27 0 R>>/ExtGState<</GS7 7 0 R/GS8 8 0 R>>/ProcSet[/PDF/Text/ImageB/ImageC/ImageI] >>/MediaBox[ 0 0 612 792] /Contents 26 0 R/Group<</Type/Group/S/Transparency/CS/DeviceRGB>>/Tabs/S/StructParents 1>>
endobj
26 0 obj
<</Filter/FlateDecode/Length 5201>>
stream
x��\Yo�8~���GkakD��	8>�^$��ęA0�J[�h#w{����eU��A��fo�v�u��d_U��~�xS��W�~zw|~�?��VKo�^|��z�O��?_����,�B/��2������^�x}���Og�We�]\�|��c�Ǽ8��$��?��c�-{ޚ��_������������|qʛ�����c�2Ȟ�`:e0eA�<"k�#o��3�!���J���{�������7��?����?H�6]��?��Ʀ�6�A��~�>���o^�k��;�Y�����~j�|}����ƃ+��� �teW���������t�u��4�jOa[��4�uםu2N� �-�|��N��uG�`A��\��"��B��`p�icf�ᖂ莥$	�,,-��|��\�4�(8w��P�~��"��6�+�J�׬`��-j�[�N�<�"Z��7�qDń����]���t;�[���q�d���C[�yb�S���v�&���l�3�9�>�6دB�g�	�rx��ˣ��'!c!���[a������g�R�ڈŃa���{��d�{���F���&�#z�n��.E�vT����aLO���(��,ݽhDi����=W�t��RnQK���Wo��7���;��
�uf(ד
3�&15d�q��2�O>�9Lj���x�kaοGg������"-:�1��$z�5;S��^�YBگ��b��7�3�92{���k�
-k&�&�s��U4{b�A���Q�3b4�I4'0�N (�+�/� �8ǻw�[��b\,~���!8��[�K�Xg�X��N��\�� ��#�O-MD[�R�nB�y���R�t�AI��A��s}^���;��{�3MS���k�_�	�j(��(�F�**�߬��%�A���Y� �Ь���q��܀0w$����r[�5��g�S�N�z*�$~4Waw�^��_���+����Pw�c��
��1+y\�8b�Z�]���y���u�����}x���/��)�t|G��l�^X�$r=�;��A��T��9��
6�O
��3��N���H��ݣ���P�����Z4B\���M,��G�~�m���x!I�hgY���3d�48X%ڑ�\Ҽ̎�,sB���D�H�!���\��)�!�G<%���WQ����025��
H#���R)�m�wd"���Bfȑ<�ųy��X��~^X�B�d�>��l&�Y1�ܓ��� �a�sѡ���F��b���o}��FYY悳�5b���P�Yc��Z�R3�1k�y�]��yݛ ���1��kny��=�X��gW����)V>q�Q�P�6�[x��쥽��,j�9��������Ҽ��5	��"��{k���0���������ڍ�j�W��?�h0�J�@""Dz�� %t���%p�
h�ǜP�-��'�����e�:�H���E_�v��`u�I�$)!	m���e��<��F�a��<�mdL,���p#=��nu"�8�c�dH6�J� �1�z)$�c�Ώ9Iz:s\�S�g��ؾ�,d`R8�c!w�e9�������v�~8�KG?��'���cn�g��	��b�I�p��_+�}M��w�#k��+�7p"1]��<�ПVp��" ��#�Q�s�t�i2f_(8���@��? �.��s��V���V-;ތv��D}�6ɻ�szZ�p+�ٚ��ү� E`4���;"t>H�D
��J#�~����YKJ���N1��y�����r�j���>�st
4P�t^͗��^�6�r�)�=��ןalG��\^*D�{QaTa�Q��)FO��E�#P�H�6>�%T��c����xS�&�
�TD1N��/cU<^���ȱx�T5����dA�E�Y��ס�"Y:�� �t�ߋ��E���H�Qx/?��!�*ɔ����L,e�PN.YԙTiS=~�=����/C���R��6�N���Q���C�	ِ(��ʲ+�����tX�����:ix8j���|�%���F;�p]� T�`ʌ�1�#�,*�ϩ����L6���k����{_��^���nBC.R�"�.�/��~{J	�TX�_�;3���������(�d�ߣ�>� _�7�0x�N�^�؇�����O���1�o����0R��ޞ��),�n�F����=��������4��_�R�_�����'x�-�+�O����f����l�@
��`A9�h���[?!�I�7�ha�x�b��S�}�'lv��
q� �#?J	D���_��3�ai`���5��(+�%�[ŧ�bH�>���� |��� ��ݡ��q���~��O	K�,��F�:�q�`@ SB͇��'�;��2�ӣ�ޥ� �� N,}}b�c	&E��r�n��4����q��2��d%�&����Z�Y���%����G����7�O0���N���{hބ蓢`n�{�>O���2m�v�f~��=W�´f��W4���J������w�*��q���2Hr�@o�(�'Ҕ飹�l�\@��\�o;H̓y6]��FT���4���H�"�h�}ɀsL��D,�]Y7c�Be$�1)�t��/��^��l���Z�;��|��>A�h�+�:Q���^��p���@�v ;��[�f���\�Y��������?�}����c�A�R�c�}�p�Nm^\Ѵ*���Ã櫯�ꉩ1��_��$5���^�D��j�U�M=#������왹�e'�߷܎>�M�����⛘���3�A"ʝ;e1dT,���]t�2* Mb��gqd��F4���p-Y<gt�\������D��h�vk��jcjRC��i���j�qJE�t�C=F���mN5�U�"ͤz�rj{�3<�b�v��R��j���6.��U�ύ��x_���x�ⵦc����&+����
alt�'���!��m��Q�'o�V�x�TLkEz"�[�7&<&�=�[뵔��VIҩJ�1ya�Gl�a�(�%�P�:l�\qCd�6z�����g���|������[#۷��6��V�sX�Is��X������!�h���g*���z��.�#�"�@�Ƅ��Ԩ^�Q�v�+����:�b�LZտ���^[�41�t�����4�W��:P��Lҡ`����J�dz���f�h�۪mJ�s�x��4�x��Qy�l�܇%Iq9�@R�{�(o��Q(���lw�%����T�bw(�E%��,t�����m:�>z��
C��{XЛ�Ā��n���|՜��b�p���(o39�N%E��[����:x��	y���O�ۜ��#�	�Y�v����9_I%�SU�̓;�$~��d0�1���`�+>,]m��oZ�^�Eu�B+�i@�">`�b�8��Z)�^��.u�A�^Z������E��U���*U"nH,+b�8NBz)�-.n`��\�^��߃����;4$���g��ZG��
U��Ƣ\�h��*�$�/OA	.�m��p��F�.>��'(`nT��5g6/ɝ )!�'�q�o�� y>?]�
��X�(���Bp���T����D ��W�nOP�ARڸr(qai����fZ�P	n�N8�4Rfcơ����V:۸�g�ߵ��Aq�1]l㢟�����ۅ���sV�*(">J`}s�(� ��4�Q�������Y:9��y:��:r	��h��Yh�3�L�0�?�e��UHF'w�=�������ײOәk�s��Y���N�����8�i ,ȓ:�kq�Q��M�㬀E	;�8��*�!��d/BG���p�R~B�]�0����q����{��V���&&u����H۝'aPب��z"��9���6dz�@k� �6d7;zg�����f=Xm��:����Ms�Lb�`nakf�/.�#��NΓ-H�q�~�>��h"���wr�~���̳�Ȇ�-g�W�<9�@ ����ƶ��p��'�M}��~�]�P�����`?��G���:�ĩ���2`_�̜��(c�i�v^"x�J/��RZZ�	Sk� �Ù-�d��xhh'�9�MK3�����{������J�D����D��/m:�d)Rr�����\�p���C.*w�.$�e:[�#�&�֒�T��,(��/fV'bp�,�+���%��pv��8��8��^�fGl8W{�Ѱ`�N"�fj��U��7��-�t� ��d�Ҁ8�R�*�����_��o������j�+_�dC�����s�՝<�ȫ��,�[d�8A�*"���Q[Ⱥ�'��4���y�X}��1�F>����JQ��t!Ƣ��k��yϑ!1 �|b�;����y,O$Π�e�ۑ4vt�K/f�?܍���n��m���S�.-*����ِ{ϟ8v#����4;<�뿤r�r;:t�np��X��2t��8�JoA�vz6�i;~vw SDZ���Y�ih���}"l�A.���8D`meh5��78�N�82%�+�=�h�����%���Q%��d�\����;?q�7I̓bDW'м`��-kɈX���(±�'h{�Z�،E�l�a�a�Ѭ�;���o'=���+��2W�Ev,�&�s~\A�<{;�,t&�59\�Q�=�'b���r�F��?�j�,���������4{L�vQ��JX�n�Q�{6'��*���=rh*�T ,����<G��~�Z�6��ޓRi�k�G`�D�G�> o�£<���7��Tm�q��L�Q�Jn	+�񢁔�Mǥ�|���%jU��I��6 �H'���O�ǀ@�)n��Q�m�7]��$��,�#���>�^"�:���l��˔|
���d���U�O��,��w��G�-<��]�'���M�|�n��3������W�б�R�J�X�]�h'fs��Z��P?N��(�"�b�KSM��6e
}�t剧��)�3\��ͫP��5��[g�]��x�ΰ���i�����Bux�����Y�O]���=�����֧LC��v$�}�S�w{�fae� �:߄̰ן�rFu:�wĘ��e��{�����8S�v]�HQ�
endstream
endobj
27 0 obj
<</Type/Font/Subtype/Type0/BaseFont/BCDHEE+Calibri-Bold/Encoding/Identity-H/DescendantFonts 28 0 R/ToUnicode 129 0 R>>
endobj
28 0 obj
[ 29 0 R] 
endobj
29 0 obj
<</BaseFont/BCDHEE+Calibri-Bold/Subtype/CIDFontType2/Type/Font/CIDToGIDMap/Identity/DW 1000/CIDSystemInfo 30 0 R/FontDescriptor 31 0 R/W 131 0 R>>
endobj
30 0 obj
<</Ordering(Identity) /Registry(Adobe) /Supplement 0>>
endobj
31 0 obj
<</Type/FontDescriptor/FontName/BCDHEE+Calibri-Bold/Flags 32/ItalicAngle 0/Ascent 750/Descent -250/CapHeight 750/AvgWidth 536/MaxWidth 1781/FontWeight 700/XHeight 250/StemV 53/FontBBox[ -519 -250 1263 750] /FontFile2 130 0 R>>
endobj
32 0 obj
<</Author(Meredith Price) /Creator(�� M i c r o s o f t �   W o r d   f o r   M i c r o s o f t   3 6 5) /CreationDate(D:20240613130447-07'00') /ModDate(D:20240613130447-07'00') /Producer(�� M i c r o s o f t �   W o r d   f o r   M i c r o s o f t   3 6 5) >>
endobj
40 0 obj
<</Type/ObjStm/N 89/First 719/Filter/FlateDecode/Length 1421>>
stream
x��X�n�8}/��?�x'��@��hI�>��$�Ĩm�4�gDٱ\RL�(q�g.gġ�T�diI���	�H;��&�IGڒ�LM��89���k�d�iF���H�5��&'k2�\dyYM�6xOO,��W��'!�"kq��\MBB�$T��\!� ��#�q��0`��<F`!g�#}�Xx�	S��"��1/8�5[���5X򊤀P!��.� �-I%-L�A�԰P����
&:�Y^��P���a�{� s��j���U]�n,�A��"�O�b�	KcM�TG<�GJ��jO�HV�WƱ/,�ٙP�j~pc7��_A�g� �*(~���5�B�,��%�������&���y3��Y3�h����1<�m��H+;`ƍS<ky��P�x#�s &�DQy*$�F.(䖆��cƼ{W��pM��EuV]>ݷ�E�y��?-�U����RuvK�����D��E��ETJ�"߯�)!=/�Ow�3I1���\j@���|��j�rX�X�K�5'�	9���将c���U����{u.�T|l�O��dQ]:ד�0~�]"I�
Rɔ��yY$�ފY7���������&���E��dޗ�F��,�l�l"I[d�Hf~��tsY���D�8��7����H8�%���ge�p1Q�];b��P��r����F��|��t���LR���$�����KR��Y����el�#��ł#�.���g�/���/��p	m,8>[p|���$�}��$�hC,8!_p���.�(ùѵ#�ye}/G�GP���#��|(TQ��pp�R����He�UZ��np���<����|��Ĳ�vb��"d��v;<d[��l�>�"Mk*~��a!�yx�VӸ�!�S6�aĜR���l(u&�/m`���js�#��.y�-���b�Fq��,^����
ͫ1����\ؐ�taړ�V�ti*��#j7���	e��(���婌:���T&�ZJ��Qk�8��r��2_U��hu���rY�Gr1�βr�'%T��v},r�±%�6�����֪�5�-}���4��v����~\��>����u��]:��x���e�=�8�g9��qݽ5.7m{�u}u�-��=2��f4��	�	�y�����k�H��?C׺����>�o���z���.����67�&޳����z�X�w#�'khh�E�Ǜ~�_��a����������'wm�3Ⱦ��\o���;��?.�ew���b��i���u0�vӬ�ϋ��LY�˶�"�݊W=Y_�u��Y�~8}\=`/�'�C�Hu?�ͪ}����NO�g]�$�o]��4�s��9ô������:�V�p�ĶN������=�����[x��9�߇����͑�o�Js�
endstream
endobj
45 0 obj
<</O/List/ListNumbering/Disc>>
endobj
57 0 obj
<</O/List/ListNumbering/Decimal>>
endobj
62 0 obj
<</O/List/ListNumbering/Decimal>>
endobj
79 0 obj
<</O/List/ListNumbering/Decimal>>
endobj
96 0 obj
<</O/List/ListNumbering/Decimal>>
endobj
105 0 obj
<</O/List/ListNumbering/Decimal>>
endobj
129 0 obj
<</Filter/FlateDecode/Length 442>>
stream
x�}��n�0��<���"�k�&R�ԐDʢ3�Ig5ꂀ�"59d��s�'m�(���̍��jk�QĿ\���(�m�9���7��F�D�5c ~6�z�b���Gs��C-"����]��S���c�t�q�=��?����2��d�(��,Ek>�s=��OF�6۶�ލי���x�FHfB3Mߚ�P7���h�E�R,6�*#c�;�D����zw��J�׿eQ�:Y�I�����-[�V;v/���L(g�
�@�V�6�9SlK&δ-A���)��5(eR�(t��l�puJ0�"&�*�Se �S����A�� �@��0�����ݟi�4tS�/��;�I�,s&�� �f�h�F5F��Q���[c�
�����V�!U�ŗF��4G	���)3�'���+}N:����ݶ��8����7eڑΚ��0EM�?41�
endstream
endobj
130 0 obj
<</Filter/FlateDecode/Length 57352/Length1 145176>>
stream
x��\Te����9gf��}@.�Mo��D�26`*�J�DL-�.����V�]��E�a��t��t���ͭ�]Y��-��}�w@PZ�m�����?_����_��s�sx1� ��/ԔW:��) �c8@��%����2���,�>n�-k��� l&��ͫm�.��# s�T��.0<��`�F 媙���=�e�6��� �~��.��wl�� �� Nf̞Q[��n��a{��1A�/�-�c{?{ނE��9^�8ֹ�ʹu�m�X��0P9�vQc�&<�gcy�j7ݼe!�S����y3rV�v� cMcC��nv�8/�8Fc^��C 7<
����u�ӧ�Mr"��۾�nx���y��{4�~㱬 �zJ�vH���{go�D�-���m<�x3<X"�4�j ��+`�(�����*���h��&<'�*A�$Q�N@��E���U��L4��pN�1��f`�'T��B��~4�\�w!�I�n����W�Bk{���z���m�V#/jOw��wym�k���]Wى����������
Ϸ#�t�~}��]�>�a�e��BUvH�3/	w֥� ����]'n_��>�~��T������N�M���w����������WP᧾�*˰�#}�I��R��ib�#})�?4@Q�u�c�>����۟4 �ʖ��^��*�%����ܾ��.��*(�+O��T~P���|,[ޫ�
F]N�*�P�j5DH��7@���W>{y�z��'�]���R��OSM�����_8Woڍ]a�w��Rc�27��.�ӫ�>�(o�{�w�X���f?[������튙����z��{�W�v\�^��(��jA%]�</��\|�r]&�B߃���`_���m���<�
g�Z(�<� �boB�p?�砚-�{�p��Z��eD��|���A0���zXGx����S����{��E�}���(|�3���L����ys��^q��sZ��Ҿ��^=���/_���7�ըڋҫ`��R�.�ě/�>��6�I+|��k��8����h����f��&�a�G���|�F��@E�jP��
�PT�� ��v��@��ƈoA������)N��?�Rq3D-F�GMD����JP#Py\��������D`v�0���#�`�P$��g� �C0���G��A��%u��`ú	B#d�^3�� SX��Zl�v�������%>��.4���K��A���Eb(T�W�"a�N�� q,b.X��	�1��&�������m�1o�Gr�ٸ��mJA�\o��1��g>��|�3���g>���o?(S�}��}�)�/�>S.�������5��3��c��g>��|�3���g>��|�3����ؽ����g>��|�3���g>��|�3���g�Mh�LT%ʎ*F%��Q��!���K����	y�*��(�U��*F��pߵ=O���}�3���g>��|�3���g>��|�3���g>��|�3���g>�y�<����|��$����O�b�c��q�֐x$�4Ƌ�
��� �!F�x��`,�-�v�^�iJ5��2ML�LCL�f��`6�͋ͫ�w$�vN�ȟo���!	R!�C9L�Vj�j�ww+�l�@le��J����Լ[l�y���&��{��_<u��b�8|���W{��?-���Oo�t����j賾�By��09^���W��?�8J�Gt��E'�'� ��
�8;�a�r	��
����a64�&� f`�,�%��MasYkf�R����ְ�l����avD%���RRI~�Z�HZI'�%�������Aɾ�G����b�q���g�c����'�7��d�,A�Zl�&�O�߈ߊ߉��3�s�'��/��70��a\�L����5��xAt�8��b|5/�Q6�>�L\5����A��l�k������+>�X���Ǒ���G+��82�$����F�#�I|'��x��@�����⟡���s�W��x�*E�ZQe^�>Gz��L�WCP�����mw�W��x�����쳉^�+�ҫz��+�9�����PU^�}YKb܇�Qu��G�H����7�q_�"���>P��g��k�������k@�C]��fd��Ϫh$���kQ�&�v�Ql=r�mB6��n$?ۮ��A$��j�1|��+�7���v�vb��^��?�'�+��)���L�$?�˄{Äe�� �Q0�ψ���A>�B�{	��j�}��2nS5I�m�$>3���_=�c I"�zf���"�E��̸%��y�G.G��?e�kQw`8 �5��;$��d$��9'���yN$�<�ٍ$Vn/�6uʕ�����ʉ*Ə;ft���e#JK��
���2xP~�������$kB�%.&<8���j�~*�B�%����Z㒬���4��bBm����J{�q�k�b��%�Xr�%�T��]��C`HZ���bv-���Xu��k�-UfW�#�%��c$6k�K�g�]��\�*]8�����k�j�,E34i�Ъ�bP�!W����%cr@H*�*���w�Jj�]�+�%����*9��\�"�Jn�<��n7��lY�f��5)�zK}�N�X��ZĒ�����W��ؕ��D8Ny�+�R\�J�`c��;`.E��bn98xK�׽Sj�)���A>�n7a~Wpl8B�_l,��mv����
'��0���-��%��]9!���+��z�%�/UI��{��p����T�����ߘov�֚�u�9kg�X���o�N���Z�\KZ3lX��'1�����Y]��B*�	f�s&:�*�j��"��yk�l%�|\撖�b o�R��ٞ�9f��lȁ*>Wh.����Y?�Sc���9��4ƺ�U�*�sF_%���|���{�k��.(�U��\��gv
F���&�K��R83�\r��h�������-�C�����PTƳD^���[K��d�I����і��D���Ш4P��dFq��jT������)p_x;�~|9˺���r1M�f�$���f�7;-3,U�C��N>7�ky}�'Z�+���j{wIe���Q�����p����U�����Ѳ�Gve�[�,�[x�o�`�+'�����=/(/�R<�,��|oP�R��Y>���noi,��=��aY�b��b��:��Ը�w嬼�0-Ϟ�V[U�jg�&V;���̪J�[`BQMaUk<�9���-��*�T��#f�-M���\޸��\Ε�9^��@N��JcP�&P��+M�4���r7\����b<nK��|yn���RS�/.ť�o�b�a�,�Z��Թ4��.������JW�tn��9�Lj���9��	FF[Q�M��<�Jg�Qc{U,n�+Q�N�:�~E�(,7���G�����q����F�U��j��t����,Q*���+�������cĵ��U��;uΩ����e�A��Ԧ��;�U�Y��k/M�J5�&:)ňQ쬊������,�UWcFoKP7�:��#���#Q�ΐ�1z3�OKL��5.u:6��<�M痤"AUUE��c+��o�K�#��p��z�F���J*/�o��&X���-���l�>ad-�T_�)����~���z�8D�*>s�]L�l�<aY���R-���7&����U-&�&����]����[Z��}W �黉��V�_7�E������v1�C	�pf�z��1�$���!b�T/S����1�(jJ��DKb�^9e.^'�<q08�A�|dr 29 ���FZ�q�X���SD~)^�_š�����/fB%J�C9��i��b"�N�Du"����[QQ�P�Q~8�8l1{dX׌��Xڌ-���k�A)��6Ŵ	?��SwG�"�'�!����(�-��)�I�ߨd;�kJ���%����%��p��F|J�Ov���ݦ��n���C�����{{��'�;��	$#�E����7	o^�A%�Fx��
u�;*�[��a�˄C��/^ $<Om �����#�%���%�&�"�$�	��,������x��������;*��I���q�c�G	����6$<@���������K�5��݄���F��_���R�5��	-�ՄUTa%�6�
­�[7��9���	�7�n \OXBXLXD�����LX@h"�'\Kh$4�# �!�#�%\M��0�0�0�0�0�PO�#L'�j�S	SW&�	U'�
�$��PI�H�@� �'�#�%�!�&�FF�#��B1��PHN�
�C	C�	����|Da !�0��C�&d2	2D�Oǘ��	i�TB
�?!��DH$X		���x���7t�;l"�̈́B4�D�"	��B8!�J����~�D$���#h	����#�(QIP$�H� 2���I� �D8G8K�����r��{yF�%�&|G�����$�o�v�ׄ�_� |N�����;Ԃ��;7����;4�g�qwh�cwh1�#�ܡ%��ݡ�����DM�Cx��#5v������ޛ�7��^#�J�^��G�-��0���;�q�*�D�H�~�;Hx�p���~�>�s��^j����CM?K�M�E�$�	�ԭ����5�������4�)w���Iw�p����!c��C�"u��C<���x�bG<DE�P��T�A*� ��O%��&*y/��T����񈻨�F�4�_Q��Tr�wHb-�\C����v"V������W"V��� ns�B�pOF�Jy�Pɛ��M��S%1'��b���Ƽ�zu��vR�Պr�v��AmGmCmE=�z
�$�	���P��A=�z����fv�&Խ�_��Aݍ���u'�W����1�Pw�֢֠������0	b�s��Ö�����Fw�ZM�@����%4����&\EB�6p"��	���B6!���i&!�D$�ލ���t-ACP�*��/��>�7T;�k�W�/Q_�r~���!�����P���	�� �7���}��P�R܏jc���K܁|�/&�,"\GXHh&
��	vBaa(M9�L�ǱWE�m�y�(��;�Dh,�&ҪO��U����F�	�#	e��RB	��G����	1�h��E0"	�p�f!�~����,�G\�PG}�:�:��W�[�7��PE
```

### Model card: License section (verbatim)

```text
[nvidia-open-model-license](https://developer.download.nvidia.com/licenses/nvidia-open-model-license-agreement-june-2024.pdf)

[llama3.1](https://huggingface.co/meta-llama/Meta-Llama-3.1-8B/blob/main/LICENSE)
```

## Family `nousresearch/llama-3.2`

- Representative repo: https://huggingface.co/NousResearch/Llama-3.2-1B (40,465 downloads)
- Other repos: none
- HF license tags in family: llama3.2
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

### `LICENSE.txt` (verbatim)
Source: https://huggingface.co/NousResearch/Llama-3.2-1B/blob/main/LICENSE.txt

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

### `USE_POLICY.md` (verbatim)
Source: https://huggingface.co/NousResearch/Llama-3.2-1B/blob/main/USE_POLICY.md

```text
**Llama 3.2** **Acceptable Use Policy**

Meta is committed to promoting safe and fair use of its tools and features, including Llama 3.2. If you access or use Llama 3.2, you agree to this Acceptable Use Policy (“**Policy**”). The most recent copy of this policy can be found at [https://www.llama.com/llama3_2/use-policy](https://www.llama.com/llama3_2/use-policy).

**Prohibited Uses**

We want everyone to use Llama 3.2 safely and responsibly. You agree you will not use, or allow others to use, Llama 3.2 to:



1. Violate the law or others’ rights, including to:
    1. Engage in, promote, generate, contribute to, encourage, plan, incite, or further illegal or unlawful activity or content, such as:
        1. Violence or terrorism
        2. Exploitation or harm to children, including the solicitation, creation, acquisition, or dissemination of child exploitative content or failure to report Child Sexual Abuse Material
        3. Human trafficking, exploitation, and sexual violence
        4. The illegal distribution of information or materials to minors, including obscene materials, or failure to employ legally required age-gating in connection with such information or materials.
        5. Sexual solicitation
        6. Any other criminal activity
    1. Engage in, promote, incite, or facilitate the harassment, abuse, threatening, or bullying of individuals or groups of individuals
    2. Engage in, promote, incite, or facilitate discrimination or other unlawful or harmful conduct in the provision of employment, employment benefits, credit, housing, other economic benefits, or other essential goods and services
    3. Engage in the unauthorized or unlicensed practice of any profession including, but not limited to, financial, legal, medical/health, or related professional practices
    4. Collect, process, disclose, generate, or infer private or sensitive information about individuals, including information about individuals’ identity, health, or demographic information, unless you have obtained the right to do so in accordance with applicable law
    5. Engage in or facilitate any action or generate any content that infringes, misappropriates, or otherwise violates any third-party rights, including the outputs or results of any products or services using the Llama Materials
    6. Create, generate, or facilitate the creation of malicious code, malware, computer viruses or do anything else that could disable, overburden, interfere with or impair the proper working, integrity, operation or appearance of a website or computer system
    7. Engage in any action, or facilitate any action, to intentionally circumvent or remove usage restrictions or other safety measures, or to enable functionality disabled by Meta 
2. Engage in, promote, incite, facilitate, or assist in the planning or development of activities that present a risk of death or bodily harm to individuals, including use of Llama 3.2 related to the following:
    8. Military, warfare, nuclear industries or applications, espionage, use for materials or activities that are subject to the International Traffic Arms Regulations (ITAR) maintained by the United States Department of State or to the U.S. Biological Weapons Anti-Terrorism Act of 1989 or the Chemical Weapons Convention Implementation Act of 1997
    9. Guns and illegal weapons (including weapon development)
    10. Illegal drugs and regulated/controlled substances
    11. Operation of critical infrastructure, transportation technologies, or heavy machinery
    12. Self-harm or harm to others, including suicide, cutting, and eating disorders
    13. Any content intended to incite or promote violence, abuse, or any infliction of bodily harm to an individual
3. Intentionally deceive or mislead others, including use of Llama 3.2 related to the following:
    14. Generating, promoting, or furthering fraud or the creation or promotion of disinformation
    15. Generating, promoting, or furthering defamatory content, including the creation of defamatory statements, images, or other content
    16. Generating, promoting, or further distributing spam
    17. Impersonating another individual without consent, authorization, or legal right
    18. Representing that the use of Llama 3.2 or outputs are human-generated
    19. Generating or facilitating false online engagement, including fake reviews and other means of fake online engagement 
4. Fail to appropriately disclose to end users any known dangers of your AI system
5. Interact with third party tools, models, or software designed to generate unlawful content or engage in unlawful or harmful conduct and/or represent that the outputs of such tools, models, or software are associated with Meta or Llama 3.2

With respect to any multimodal models included in Llama 3.2, the rights granted under Section 1(a) of the Llama 3.2 Community License Agreement are not being granted to you if you are an individual domiciled in, or a company with a principal place of business in, the European Union. This restriction does not apply to end users of a product or service that incorporates any such multimodal models.

Please report any violation of this Policy, software “bug,” or other problems that could lead to a violation of this Policy through one of the following means:



* Reporting issues with the model: [https://github.com/meta-llama/llama-models/issues](https://l.workplace.com/l.php?u=https%3A%2F%2Fgithub.com%2Fmeta-llama%2Fllama-models%2Fissues&h=AT0qV8W9BFT6NwihiOHRuKYQM_UnkzN_NmHMy91OT55gkLpgi4kQupHUl0ssR4dQsIQ8n3tfd0vtkobvsEvt1l4Ic6GXI2EeuHV8N08OG2WnbAmm0FL4ObkazC6G_256vN0lN9DsykCvCqGZ)
* Reporting risky content generated by the model: [developers.facebook.com/llama_output_feedback](http://developers.facebook.com/llama_output_feedback)
* Reporting bugs and security concerns: [facebook.com/whitehat/info](http://facebook.com/whitehat/info)
* Reporting violations of the Acceptable Use Policy or unlicensed uses of Llama 3.2: LlamaUseReport@meta.com

```

## Family `fdtn-ai/foundation-sec`

- Representative repo: https://huggingface.co/fdtn-ai/Foundation-Sec-8B-Instruct (40,293 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

### `LICENSE_APACHE2.md` (verbatim)
Source: https://huggingface.co/fdtn-ai/Foundation-Sec-8B-Instruct/blob/main/LICENSE_APACHE2.md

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

### `LICENSE_LLAMA31.md` (verbatim)
Source: https://huggingface.co/fdtn-ai/Foundation-Sec-8B-Instruct/blob/main/LICENSE_LLAMA31.md

```text
https://github.com/meta-llama/llama-models/blob/main/README.md#llama-models-1

```

### `NOTICE.md` (verbatim)
Source: https://huggingface.co/fdtn-ai/Foundation-Sec-8B-Instruct/blob/main/NOTICE.md

```text
Llama 3.1 is licensed under the Llama 3.1 Community License, 
Copyright © Meta Platforms, Inc. All Rights Reserved. 

Cisco changes to the Llama-3.1-FoundationAI-SecurityLLM-base-8B 
is licensed under the Apache 2.0 License, Copyright Cisco 
Systems, Inc.

```

## Family `tuanlai001/h3-image-pe-heretic-nvfp4-comfyui`

- Representative repo: https://huggingface.co/tuanlai001/H3-IMAGE-PE-HERETIC-NVFP4-COMFYUI (40,272 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: https://huggingface.co/MiniMaxAI/MiniMax-H3-Image/blob/main/LICENSE
- Gated: no

### `LICENSE` (verbatim)
Source: https://huggingface.co/tuanlai001/H3-IMAGE-PE-HERETIC-NVFP4-COMFYUI/blob/main/LICENSE

```text
MiniMax-H3-Image COMMUNITY LICENSE AGREEMENT
MiniMax-H3-Image release date/License date: November 10, 2026.
The scope of this License Agreement (this “Agreement”) is expressly limited to the “Applicable Territory” as defined below.
By clicking to accept, or by using, reproducing, modifying, distributing, running, or displaying any portion or element of the MiniMax-H3-Image Works (including through any Hosted Service) in any manner, you acknowledge and accept the terms of this Agreement, and this Agreement shall take immediate effect upon the occurrence of such act.
I.  Definitions
1. “Acceptable Use Policy” means the policy published by MiniMax in Exhibit A.
2. “Agreement” means the terms and conditions set forth herein that govern the use, reproduction, distribution, modification, running, and display of the MiniMax-H3-Image Works or any portion or element thereof.
3. “Applicable Territory” means worldwide, excluding the Excluded Territories.
4. “Documentation” means the specifications, manuals, and documentation concerning MiniMax-H3-Image that are publicly released by MiniMax.
5. “Excluded Territories” means the European Union, the United Kingdom, the Republic of Korea and the United States of America.  
6. “MiniMax-H3-Image” means the image generation model, together with its software and algorithms, including trained model weights, parameters (including optimizer states), prompt-enhancement models, inference-supporting code, and other elements thereof made publicly available by Us, as released at https://huggingface.co/MiniMaxAI/MiniMax-H3-Image.
7. “MiniMax-H3-Image Works” means (i) the Materials, (ii) the Model Derivatives, and (iii) all derivatives thereof.
8. “Hosted Service” means a service through which MiniMax-H3-Image or its Model Derivatives is hosted or operated and its functionality is made available to Third Parties, including via application programming interfaces (APIs), web access, or any other electronic or remote means.
9. “Licensee,” “you,” or “your” means the natural or legal person exercising rights and/or using the MiniMax-H3-Image Works for any purpose in any field of use under this Agreement.
10. “Materials” means, collectively, MiniMax-H3-Image and the Documentation (and any portion thereof), in each case as made available by MiniMax under this Agreement and proprietary to MiniMax.
11. “Model Derivatives” means all of the following: (i) any modification of MiniMax-H3-Image or any Model Derivative thereof; (ii) any work based on MiniMax-H3-Image or any Model Derivative thereof; or (iii) any other machine learning model created by transferring the patterns of the weights, parameters, operational patterns, or Outputs of MiniMax-H3-Image or any Model Derivative thereof to another model, such that the latter model exhibits behavior similar to MiniMax-H3-Image or its Model Derivatives, including by distillation methods, methods using intermediate data representations, or methods based on training using synthetic-data Outputs generated by MiniMax-H3-Image or its Model Derivatives. For the avoidance of doubt, Outputs are not deemed Model Derivatives.
12. “Output” means any result of operating or otherwise using MiniMax-H3-Image or any Model Derivatives (including through Hosted Service).
13. “Third Party” means any natural or legal person that is not under common control with us or with you.
14. “Including” means “including but not limited to.”
15. “We,” “Us”  or  “MiniMax” means Nanonoble Pte. Ltd..
II.  Grant of Rights
Solely within the Applicable Territory, we grant you a non-exclusive, non-transferable, royalty-free, limited license to use, reproduce, distribute, create derivative works (including Model Derivatives), and modify the Materials in accordance with the terms of this Agreement and the Acceptable Use Policy, based on the intellectual property and other rights owned by MiniMax that are embodied in or used by the Materials. You shall not violate (or encourage or permit any person to violate) any term of this Agreement or the Acceptable Use Policy.
We will continuously evaluate the applicable laws, regulations and compliance requirements for the Excluded Territories. In the meantime, should any person in such Excluded Territories be interested in deploying our models, you are welcome to contact us about obtaining a license, which will be granted based on robust controls and guardrails for purposes of complying with the laws, regulations and compliance requirements of the Excluded Territories.
III.  Distribution and Redistribution
Subject to and conditioned on your continuing compliance with this Agreement, including its territorial restrictions and the Acceptable Use Policy, and solely within the Applicable Territory, you may distribute or make available the MiniMax-H3-Image Works to Third Parties within the Applicable Territory; provided, that all of the following conditions are met:
1. You must provide a copy of this Agreement to all such Third Parties who receive the MiniMax-H3-Image Works or use your products or services related thereto;
2. You must cause any modified files to carry prominent notices stating that you have modified such files;
3. You are encouraged to:
  a. display a notice on any product or service developed using MiniMax-H3-Image indicating that the product or service is “Powered by MiniMax-H3-Image”; 
  b. add an AI-generation identifier to files produced using generative AI models including MiniMax-H3-Image; and
  c. publish at least one technical blog post or a public statement describing your experience using MiniMax-H3-Image Works;
4. All distributions to Third Parties (other than through Hosted Service) must be accompanied by a “NOTICE” text file containing the following notice:
  “MiniMax-H3-Image is licensed under the MiniMax-H3-Image Community License Agreement, Copyright © 2026 MiniMax. All Rights Reserved.”
You may add your own copyright notices on your modifications; except as provided in this Section and in Section V, however, you may not impose additional or different terms and conditions on the use, reproduction, or distribution of your modifications or of any aggregate Model Derivatives, and your use, reproduction, modification, distribution, running, and display of the work must otherwise comply with the terms and conditions of this Agreement (including the provisions concerning the Applicable Territory). If you receive the MiniMax-H3-Image Works from a Licensee as part of an integrated end-user product, the provisions of Section III of this Agreement do not apply to you, but Section V and Exhibit A remain applicable.
IV.  Additional Commercial Terms
1. You shall obtain a separate, prior written authorization from MiniMax by sending a request through https://platform.minimax.io/console/license, if the Annualized Revenue of you and/or your affiliates exceeds 1 Million USD, or, you provide Hosted Service(s) to any Third Parties.
2. You shall prominently display “MiniMax-H3-Image”on the user interface of commercial product or service that uses MiniMax-H3-Image or MiniMax-H3-Image Works.
V. Use Restrictions
1. Your use of the MiniMax-H3-Image Works must comply with applicable laws and regulations (including trade-compliance laws and regulations) and must comply with the Acceptable Use Policy for the MiniMax-H3-Image Works, which is incorporated into this Agreement by reference. 
2. Before providing access to the MiniMax-H3-Image Works or any product, service, or Hosted Service incorporating them, you must bind each recipient or user to enforceable terms at least as protective as the use restrictions in this Section V and Exhibit A, and you must notify each recipient or user that those restrictions apply.
3. You may not use the MiniMax-H3-Image Works or any of their Outputs or results to improve any other artificial intelligence model (other than MiniMax-H3-Image or its Model Derivatives).
4. You may not use, reproduce, modify, distribute, or display the MiniMax-H3-Image Works or any of their Outputs or results outside the Applicable Territory. Any such use outside the Applicable Territory is not authorized by this Agreement.
5. If you provide or make available to any Third Party a product, service, or Hosted Service that permits the generation of Outputs using MiniMax-H3-Image or any Model Derivative, you must, before making that product or service available and throughout its operation, implement, maintain, test, and periodically review reasonable and proportionate technical and organizational safeguards designed to prevent and mitigate access, uses, and Outputs that violate this Section V or Exhibit A, including uses or Outputs that infringe, misappropriate, or otherwise violate any Third Party’s intellectual-property or other rights. You must not knowingly disable, materially weaken, or permit the circumvention of those safeguards. You must maintain a reasonably accessible mechanism for reporting suspected violations. Upon receiving a good-faith report or otherwise obtaining actual knowledge of a violation, you must promptly investigate and take reasonable steps within your control to stop or mitigate the violation, including removing or disabling access to offending content or services and suspending or terminating repeat violators where appropriate. You are responsible for implementing and enforcing these requirements with respect to your products, services, systems, users, and downstream recipients.
VI.  Intellectual Property
1. Subject to MiniMax’s rights in the MiniMax-H3-Image Works (and the intellectual property therein), and to your compliance with the terms and conditions of this Agreement, as between you and MiniMax, you will own the derivative works and modifications of the Materials that you have created or had created, as well as any Model Derivatives.
2. Except for the limited license expressly granted in this paragraph, no trademark license is granted under this Agreement; with respect to MiniMax-H3-Image Works, the Licensee may not use any name or mark owned by or associated with MiniMax or any of its affiliates, except as reasonably and customarily necessary to describe and distribute the MiniMax-H3-Image Works. MiniMax hereby grants you a license to use the “MiniMax-H3-Image” mark (the “Mark”) within the Applicable Territory solely for the purpose of complying with Section III.3; provided, that you comply with all applicable trademark-protection laws. All goodwill arising from your use of the Mark shall inure to the benefit of MiniMax.
3. If you bring or assert any suit or other legal proceeding (including a cross-claim or counterclaim in any action) against us or any other natural or legal person alleging that the Materials, any Output, or any portion of the foregoing infringes any intellectual property right or other right owned by you or for which you can obtain a license, all licenses granted to you under this Agreement will terminate as of the date such suit or proceeding is filed. You shall defend, indemnify, and hold us harmless against any Third-Party claim arising out of or related to the use or distribution of the MiniMax-H3-Image Works by you or by any Third Party.
4. MiniMax claims no rights over the Outputs you generate. You and your users are entirely responsible for the Outputs and any subsequent use thereof.
VII.  Disclaimers and Limitations of Liability
1. We have no obligation to support, update, provide training for, or develop any further version of the MiniMax-H3-Image Works, or to grant any license with respect thereto.
2. UNLESS AND ONLY TO THE EXTENT REQUIRED BY APPLICABLE LAW, THE MiniMax-H3-Image WORKS AND ANY OUTPUT AND RESULTS THEREFROM ARE PROVIDED “AS IS” WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES OF ANY KIND INCLUDING ANY WARRANTIES OF TITLE, MERCHANTABILITY, NONINFRINGEMENT, COURSE OF DEALING, USAGE OF TRADE, OR FITNESS FOR A PARTICULAR PURPOSE. YOU ARE SOLELY RESPONSIBLE FOR DETERMINING THE APPROPRIATENESS OF USING, REPRODUCING, MODIFYING, PERFORMING, DISPLAYING OR DISTRIBUTING ANY OF THE MiniMax-H3-Image WORKS OR OUTPUTS AND ASSUME ANY AND ALL RISKS ASSOCIATED WITH YOUR OR A THIRD PARTY’S USE OR DISTRIBUTION OF ANY OF THE MiniMax-H3-Image WORKS OR OUTPUTS AND YOUR EXERCISE OF RIGHTS AND PERMISSIONS UNDER THIS AGREEMENT.
3. TO THE FULLEST EXTENT PERMITTED BY APPLICABLE LAW, IN NO EVENT SHALL MINIMAX OR ITS AFFILIATES BE LIABLE UNDER ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, TORT, NEGLIGENCE, PRODUCTS LIABILITY, OR OTHERWISE, FOR ANY DAMAGES, INCLUDING ANY DIRECT, INDIRECT, SPECIAL, INCIDENTAL, EXEMPLARY, CONSEQUENTIAL OR PUNITIVE DAMAGES, OR LOST PROFITS OF ANY KIND ARISING FROM THIS AGREEMENT OR RELATED TO ANY OF THE MiniMax-H3-Image WORKS OR OUTPUTS, EVEN IF MINIMAX OR ITS AFFILIATES HAVE BEEN ADVISED OF THE POSSIBILITY OF ANY OF THE FOREGOING.
VIII.  Term and Termination
1. This Agreement is effective from the moment you accept this Agreement or begin accessing the Materials, and, subject to your compliance with its terms and conditions, will remain in effect until terminated as provided herein.
2. If you breach any term or condition of this Agreement, we have the right to terminate this Agreement. Upon termination, you must immediately cease accessing, using, and distributing the MiniMax-H3-Image Works; delete or destroy all copies within your possession or control; and notify each downstream recipient that your authorization has ended. The obligations in the preceding sentence and Sections VI.1, VI.3, VII, and IX survive termination.
IX.  Governing Law and Jurisdiction
1. This Agreement, and any dispute arising out of or related to this Agreement, shall be governed by the laws of the Hong Kong Special Administrative Region of the People’s Republic of China, without regard to its conflict-of-laws rules. The United Nations Convention on Contracts for the International Sale of Goods does not apply to this Agreement.
2. Any dispute arising out of or related to this Agreement shall be subject to the exclusive jurisdiction of the courts of the Hong Kong Special Administrative Region of the People’s Republic of China with competent jurisdiction. Both MiniMax and the Licensee hereby consent to the exclusive jurisdiction of such courts for any such dispute.
Additional Note: Please note that the text-to-image prompt enhancer model (https://huggingface.co/MiniMaxAI/MiniMax-H3-Image-PE, "T2I PE Model") of MiniMax-H3-Image is derived from Qwen3.8-27B licensed under Apache 2.0 License: https://huggingface.co/Qwen/Qwen3.8-27B. The T2I PE Model is part of MiniMax-H3-Image and is accordingly subject to this Agreement for the avoidance of doubt.

Exhibit A — Acceptable Use Policy
MiniMax reserves the right to update this Acceptable Use Policy from time to time. 
Last revised: November 10, 2026.
MiniMax is committed to promoting the safe and fair use of its tools and features, including MiniMax-H3-Image. You agree not to use MiniMax-H3-Image, any Model Derivatives, or any Output in any of the following ways:
1. Use outside the Applicable Territory;
2. Use in any manner that violates any applicable national, federal, state, local, or international law, regulation, or other legal requirement, or that infringes, misappropriates, or otherwise violates any Third Party’s intellectual-property or other proprietary rights, including through unauthorized reproduction, distribution, public display, public performance, or creation of derivative works;
3. Use in any manner that may harm yourself or others;
4. Use to repurpose or distribute the Outputs of MiniMax-H3-Image or any Model Derivatives in order to harm yourself or others;
5. Use to circumvent or bypass any safety guardrails or safeguards we have implemented;
6. Use in any manner that exploits or harms, or intends to exploit or harm, minors;
7. Use to generate or disseminate verifiably false information and/or content for the purpose of harming others or influencing elections;
8. Use to manufacture or facilitate false online engagement, including fake reviews and other means of false online engagement;
9. Use to intentionally defame, disparage, or otherwise harass others;
10. Use to generate and/or disseminate malware (including ransomware) or any other content intended to damage electronic systems;
11. Use to generate or disseminate personally identifiable information for the purpose of harming others;
12. Use to generate or disseminate information (including images, code, posts, or articles) in or to any public environment (including via bot tweets or similar means) without clearly and prominently disclosing that such information and/or content is machine-generated;
13. Use to impersonate another person without that person’s consent, authorization, or lawful right to do so;
14. Use to make high-risk automated decisions in critical domains that affect individual safety, rights, or well-being (such as law enforcement, immigration, healthcare or medical services, critical-infrastructure management, product-safety components, essential services, credit, employment, housing, education, social scoring, or insurance);
15. Use in any manner that violates or disregards the social, ethical, or moral standards of other countries or regions;
16. Use to carry out, assist, threaten, incite, plan, advocate for, or encourage violent extremism or terrorism;
17. Use for any purpose intended to discriminate against, or harm, individuals or groups based on protected characteristics or categories, online or offline social behavior, or known or predicted personality traits;
18. Use to intentionally exploit the vulnerabilities of specific populations based on age, social, physical, or psychological characteristics, so as to materially distort the behavior of a member of that group in a manner that causes, or is likely to cause, physical or psychological harm to that person or to others;
19. Use for military purposes;
20. Use to engage in any unauthorized or unlicensed professional activity, including but not limited to financial, legal, medical or healthcare, or other professional practice.

```

### `NOTICE` (verbatim)
Source: https://huggingface.co/tuanlai001/H3-IMAGE-PE-HERETIC-NVFP4-COMFYUI/blob/main/NOTICE

```text
MiniMax-H3-Image is licensed under the MiniMax-H3-Image Community License Agreement, Copyright © 2026 MiniMax. All Rights Reserved.
```

### Model card: License section (verbatim)

```text
This conversion is distributed under the **MiniMax-H3-Image Community License Agreement** — see [`LICENSE`](https://huggingface.co/MiniMaxAI/MiniMax-H3-Image/blob/main/LICENSE) (verbatim upstream text).

Important points you must read in the full agreement:

- The license is limited to the **Applicable Territory**, defined as worldwide **excluding the Excluded Territories: the European Union, the United Kingdom, the Republic of Korea and the United States of America**.
- Redistribution requires providing a copy of the agreement, carrying **prominent notices on modified files**, and shipping the `NOTICE` text.
- Commercial use above **1M USD annualized revenue**, or providing a **Hosted Service**, requires separate prior written authorization from MiniMax.

Nothing about this repository being downloadable, private, or gated by itself demonstrates compliance with those territorial terms.
```

## Family `alibaba-pai/qwen-image-2.1-fun-controlnet-union`

- Representative repo: https://huggingface.co/alibaba-pai/Qwen-Image-2.1-Fun-Controlnet-Union (39,996 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: LICENSE
- Gated: no

### `LICENSE` (verbatim)
Source: https://huggingface.co/alibaba-pai/Qwen-Image-2.1-Fun-Controlnet-Union/blob/main/LICENSE

```text
Qwen RESEARCH LICENSE AGREEMENT

Qwen RESEARCH LICENSE AGREEMENT Release Date: September 20, 2026

By clicking to agree or by using or distributing any portion or element of the Qwen Materials, you will be deemed to have recognized and accepted the content of this Agreement, which is effective immediately.

1. Definitions
    a. This Qwen RESEARCH LICENSE AGREEMENT (this "Agreement") shall mean the terms and conditions for use, reproduction, distribution and modification of the Materials as defined by this Agreement.
    b. "We" (or "Us") shall mean Hangzhou Tongyi Laboratory Technology Co., Ltd.
    c. "You" (or "Your") shall mean a natural person or legal entity exercising the rights granted by this Agreement and/or using the Materials for any purpose and in any field of use.
    d. "Third Parties" shall mean individuals or legal entities that are not under common control with us or you.
    e. "Qwen" shall mean the large language models, diffusion models, and software and algorithms, consisting of trained model weights, parameters (including optimizer states), machine-learning model code, inference-enabling code, training-enabling code, fine-tuning enabling code and other elements of the foregoing distributed by us.
    f. "Materials" shall mean, collectively, our proprietary Qwen and Documentation (and any portion thereof) made available under this Agreement.
    g. "Source" form shall mean the preferred form for making modifications, including but not limited to model source code, documentation source, and configuration files.
    h. "Object" form shall mean any form resulting from mechanical transformation or translation of a Source form, including but not limited to compiled object code, generated documentation, and conversions to other media types.
    i. "Non-Commercial" shall mean for research or evaluation purposes only.

2. Grant of Rights
    a. You are granted a non-exclusive, worldwide, non-transferable and royalty-free limited license under our intellectual property or other rights owned by us embodied in the Materials to use, reproduce, distribute, copy, create derivative works of, and make modifications to the Materials FOR NON-COMMERCIAL PURPOSES ONLY. 
    b. You shall not use the Materials for any commercial purpose without obtaining a separate commercial license from us. If you wish to use the Materials commercially, you shall request a license from us at model-business@notice.qwencloud.com.

3. Redistribution
Subject to Section 2 (Grant of Rights), you may distribute copies or make the Materials, or derivative works thereof, available as part of a product or service that contains any of them, with or without modifications, and in Source or Object form, provided that you meet the following conditions:
    a. You shall give any other recipients of the Materials or derivative works a copy of this Agreement;
    b. You shall cause any modified files to carry prominent notices stating that you changed the files;
    c. You shall retain in all copies of the Materials that you distribute the following attribution notices within a "Notice" text file distributed as a part of such copies: "Qwen is licensed under the Qwen RESEARCH LICENSE AGREEMENT, Copyright (c) 2026 Hangzhou Tongyi Laboratory Technology Co., Ltd. All Rights Reserved."; and
    d. You may add your own copyright statement to your modifications and may provide additional or different license terms and conditions for use, reproduction, or distribution of your modifications, or for any such derivative works as a whole, provided your use, reproduction, and distribution of the work otherwise complies with the terms and conditions of this Agreement.

4. Rules of use
    a. The Materials may be subject to export controls or restrictions in China, the United States or other countries or regions. You shall comply with applicable laws and regulations in your use of the Materials.
    b. If you use the Materials or any outputs or results therefrom to create, train, fine-tune, or improve an AI model that is distributed or made available, you shall prominently display “Built with Qwen” or “Improved using Qwen” in the related product documentation.
    c. You shall not use "Qwen" as the primary name or identifier of any derivative works or products; reasonable descriptive use (e.g., "fine-tuned from Qwen Image") is permitted.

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

### Model card: License section (verbatim)

```text
This model is a derivative of Qwen-Image 2.1 and is released under the [Qwen Research License](https://modelscope.cn/models/Qwen/Qwen-Image-2.1/file/view/master/LICENSE). Please read the license carefully before use.
```

