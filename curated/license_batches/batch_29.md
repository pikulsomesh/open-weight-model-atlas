# License batch 29 (2026-12-15)

> For each model family below, classify into tiers A-E per 03_license_tiers.md (strict policy: debatable cases take the more conservative tier with a treatment_note). For each, output YAML: family, license_name, tier, conditions (list: mau_cap, attribution, naming_restriction, aup, maas_restriction, region_exclusion, output_use_restriction, copyleft_scope, non_commercial), the verbatim clause (<= 2 sentences) driving each condition, effective use-case verdicts (internal_tool, saas, on_device, finetune_redistribute, api_resale: allowed / conditional / prohibited / unclear), treatment_note, and confidence. Mark anything ambiguous E.

## Family `failspy/meta-llama-3`

- Representative repo: https://huggingface.co/failspy/Meta-Llama-3-8B-Instruct-abliterated-v3 (91,543 downloads)
- Other repos: none
- HF license tags in family: llama3
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `zai-org/glm-4`

- Representative repo: https://huggingface.co/zai-org/glm-4-9b-chat (33,690 downloads)
- Other repos: zai-org/GLM-4-9B-0414, zai-org/glm-4-9b-chat-1m, zai-org/glm-4-9b-chat-hf, zai-org/glm-4-9b
- HF license tags in family: mit, other
- Current atlas tier (pre-audit): A, E
- Card license_link: https://huggingface.co/THUDM/glm-4-9b-chat/blob/main/LICENSE
- Gated: no

### `LICENSE` (verbatim)
Source: https://huggingface.co/zai-org/glm-4-9b-chat/blob/main/LICENSE

```text
The glm-4-9b License

1. 定义

“许可方”是指分发其软件的 glm-4-9b 模型团队。
“软件”是指根据本许可提供的 glm-4-9b 模型参数。

2. 许可授予

根据本许可的条款和条件，许可方特此授予您非排他性、全球性、不可转让、不可再许可、可撤销、免版税的版权许可。
本许可允许您免费使用本仓库中的所有开源模型进行学术研究，对于希望将模型用于商业目的的用户，需在[这里](https://open.bigmodel.cn/mla/form)完成登记。经过登记的用户可以免费使用本模型进行商业活动，但必须遵守本许可的所有条款和条件。
上述版权声明和本许可声明应包含在本软件的所有副本或重要部分中。
如果您分发或提供 THUDM / 智谱AI 关于 glm-4 开源模型的材料（或其任何衍生作品），或使用其中任何材料（包括 glm-4 系列的所有开源模型）的产品或服务，您应:

(A) 随任何此类 THUDM / 智谱AI 材料提供本协议的副本；
(B) 在相关网站、用户界面、博客文章、关于页面或产品文档上突出显示 “Built with glm-4”。
如果您使用 THUDM / 智谱AI的 glm-4 开源模型的材料来创建、训练、微调或以其他方式改进已分发或可用的 AI 模型，您还应在任何此类 AI 模型名称的开头添加 “glm-4”。

3. 限制

您不得出于任何军事或非法目的使用、复制、修改、合并、发布、分发、复制或创建本软件的全部或部分衍生作品。
您不得利用本软件从事任何危害国家安全和国家统一，危害社会公共利益及公序良俗，侵犯他人商业秘密、知识产权、名誉权、肖像权、财产权等权益的行为。
您在使用中应遵循使用地所适用的法律法规政策、道德规范等要求。

4. 免责声明

本软件“按原样”提供，不提供任何明示或暗示的保证，包括但不限于对适销性、特定用途的适用性和非侵权性的保证。
在任何情况下，作者或版权持有人均不对任何索赔、损害或其他责任负责，无论是在合同诉讼、侵权行为还是其他方面，由软件或软件的使用或其他交易引起、由软件引起或与之相关
软件。

5. 责任限制

除适用法律禁止的范围外，在任何情况下且根据任何法律理论，无论是基于侵权行为、疏忽、合同、责任或其他原因，任何许可方均不对您承担任何直接、间接、特殊、偶然、示范性、
或间接损害，或任何其他商业损失，即使许可人已被告知此类损害的可能性。

6. 争议解决

本许可受中华人民共和国法律管辖并按其解释。 因本许可引起的或与本许可有关的任何争议应提交北京市海淀区人民法院。
请注意，许可证可能会更新到更全面的版本。 有关许可和版权的任何问题，请通过 license@zhipuai.cn 与我们联系。

1. Definitions

“Licensor” means the glm-4-9b Model Team that distributes its Software.
“Software” means the glm-4-9b model parameters made available under this license.

2. License

Under the terms and conditions of this license, the Licensor hereby grants you a non-exclusive, worldwide, non-transferable, non-sublicensable, revocable, royalty-free copyright license.
This license allows you to use all open source models in this repository for free for academic research. For users who wish to use the models for commercial purposes, please do so [here](https://open.bigmodel.cn/mla/form)
Complete registration. Registered users are free to use this model for commercial activities, but must comply with all terms and conditions of this license.
The copyright notice and this license notice shall be included in all copies or substantial portions of the Software.
If you distribute or provide THUDM / Zhipu AI materials on the glm-4 open source model (or any derivative works thereof), or products or services that use any materials therein (including all open source models of the glm-4 series), you should:

(A) Provide a copy of this Agreement with any such THUDM/Zhipu AI Materials;
(B) Prominently display "Built with glm-4" on the relevant website, user interface, blog post, related page or product documentation.
If you use materials from THUDM/Zhipu AI's glm-4 model to create, train, operate, or otherwise improve assigned or available AI models, you should also add "glm-4" to the beginning of any such AI model name.

3. Restrictions

You are not allowed to use, copy, modify, merge, publish, distribute, copy or create all or part of the derivative works of this software for any military or illegal purposes.
You are not allowed to use this software to engage in any behavior that endangers national security and unity, endangers social public interests and public order, infringes on the rights and interests of others such as trade secrets, intellectual property rights, reputation rights, portrait rights, and property rights.
You should comply with the applicable laws, regulations, policies, ethical standards, and other requirements in the place of use during use.

4. Disclaimer

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE
WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR
COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR
OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.

5. Limitation of Liability

EXCEPT TO THE EXTENT PROHIBITED BY APPLICABLE LAW, IN NO EVENT AND UNDER NO LEGAL THEORY, WHETHER BASED IN TORT,
NEGLIGENCE, CONTRACT, LIABILITY, OR OTHERWISE WILL ANY LICENSOR BE LIABLE TO YOU FOR ANY DIRECT, INDIRECT, SPECIAL,
INCIDENTAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES, OR ANY OTHER COMMERCIAL LOSSES, EVEN IF THE LICENSOR HAS BEEN ADVISED
OF THE POSSIBILITY OF SUCH DAMAGES.

6. Dispute Resolution

This license shall be governed and construed in accordance with the laws of People’s Republic of China. Any dispute
arising from or in connection with this License shall be submitted to Haidian District People's Court in Beijing.

Note that the license is subject to update to a more comprehensive version. For any questions related to the license and
copyright, please contact us at license@zhipuai.cn.

```

## Family `nousresearch/llama-2`

- Representative repo: https://huggingface.co/NousResearch/Llama-2-7b-hf (75,818 downloads)
- Other repos: NousResearch/Llama-2-7b-chat-hf
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

### `LICENSE.txt` (verbatim)
Source: https://huggingface.co/NousResearch/Llama-2-7b-hf/blob/main/LICENSE.txt

```text
LLAMA 2 COMMUNITY LICENSE AGREEMENT	
Llama 2 Version Release Date: July 18, 2023

"Agreement" means the terms and conditions for use, reproduction, distribution and 
modification of the Llama Materials set forth herein.

"Documentation" means the specifications, manuals and documentation 
accompanying Llama 2 distributed by Meta at ai.meta.com/resources/models-and-
libraries/llama-downloads/.

"Licensee" or "you" means you, or your employer or any other person or entity (if 
you are entering into this Agreement on such person or entity's behalf), of the age 
required under applicable laws, rules or regulations to provide legal consent and that 
has legal authority to bind your employer or such other person or entity if you are 
entering in this Agreement on their behalf.

"Llama 2" means the foundational large language models and software and 
algorithms, including machine-learning model code, trained model weights, 
inference-enabling code, training-enabling code, fine-tuning enabling code and other 
elements of the foregoing distributed by Meta at ai.meta.com/resources/models-and-
libraries/llama-downloads/.

"Llama Materials" means, collectively, Meta's proprietary Llama 2 and 
Documentation (and any portion thereof) made available under this Agreement.

"Meta" or "we" means Meta Platforms Ireland Limited (if you are located in or, if you 
are an entity, your principal place of business is in the EEA or Switzerland) and Meta 
Platforms, Inc. (if you are located outside of the EEA or Switzerland). 

By clicking "I Accept" below or by using or distributing any portion or element of the 
Llama Materials, you agree to be bound by this Agreement.

1. License Rights and Redistribution. 

      a. Grant of Rights. You are granted a non-exclusive, worldwide, non-
transferable and royalty-free limited license under Meta's intellectual property or 
other rights owned by Meta embodied in the Llama Materials to use, reproduce, 
distribute, copy, create derivative works of, and make modifications to the Llama 
Materials.  
      
      b. Redistribution and Use.  

            i. If you distribute or make the Llama Materials, or any derivative works 
thereof, available to a third party, you shall provide a copy of this Agreement to such 
third party. 
            ii.  If you receive Llama Materials, or any derivative works thereof, from 
a Licensee as part of an integrated end user product, then Section 2 of this 
Agreement will not apply to you. 

            iii. You must retain in all copies of the Llama Materials that you 
distribute the following attribution notice within a "Notice" text file distributed as a 
part of such copies: "Llama 2 is licensed under the LLAMA 2 Community License, 
Copyright (c) Meta Platforms, Inc. All Rights Reserved."

            iv. Your use of the Llama Materials must comply with applicable laws 
and regulations (including trade compliance laws and regulations) and adhere to the 
Acceptable Use Policy for the Llama Materials (available at 
https://ai.meta.com/llama/use-policy), which is hereby incorporated by reference into 
this Agreement.

            v. You will not use the Llama Materials or any output or results of the 
Llama Materials to improve any other large language model (excluding Llama 2 or 
derivative works thereof).  

2. Additional Commercial Terms. If, on the Llama 2 version release date, the 
monthly active users of the products or services made available by or for Licensee, 
or Licensee's affiliates, is greater than 700 million monthly active users in the 
preceding calendar month, you must request a license from Meta, which Meta may 
grant to you in its sole discretion, and you are not authorized to exercise any of the 
rights under this Agreement unless or until Meta otherwise expressly grants you 
such rights.
            
3. Disclaimer of Warranty. UNLESS REQUIRED BY APPLICABLE LAW, THE 
LLAMA MATERIALS AND ANY OUTPUT AND RESULTS THEREFROM ARE 
PROVIDED ON AN "AS IS" BASIS, WITHOUT WARRANTIES OF ANY KIND, 
EITHER EXPRESS OR IMPLIED, INCLUDING, WITHOUT LIMITATION, ANY 
WARRANTIES OF TITLE, NON-INFRINGEMENT, MERCHANTABILITY, OR 
FITNESS FOR A PARTICULAR PURPOSE. YOU ARE SOLELY RESPONSIBLE 
FOR DETERMINING THE APPROPRIATENESS OF USING OR REDISTRIBUTING 
THE LLAMA MATERIALS AND ASSUME ANY RISKS ASSOCIATED WITH YOUR 
USE OF THE LLAMA MATERIALS AND ANY OUTPUT AND RESULTS.

4. Limitation of Liability. IN NO EVENT WILL META OR ITS AFFILIATES BE 
LIABLE UNDER ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, TORT, 
NEGLIGENCE, PRODUCTS LIABILITY, OR OTHERWISE, ARISING OUT OF THIS 
AGREEMENT, FOR ANY LOST PROFITS OR ANY INDIRECT, SPECIAL, 
CONSEQUENTIAL, INCIDENTAL, EXEMPLARY OR PUNITIVE DAMAGES, EVEN 
IF META OR ITS AFFILIATES HAVE BEEN ADVISED OF THE POSSIBILITY OF 
ANY OF THE FOREGOING.
 
5. Intellectual Property.

      a. No trademark licenses are granted under this Agreement, and in 
connection with the Llama Materials, neither Meta nor Licensee may use any name 
or mark owned by or associated with the other or any of its affiliates, except as 
required for reasonable and customary use in describing and redistributing the 
Llama Materials.

      b. Subject to Meta's ownership of Llama Materials and derivatives made by or 
for Meta, with respect to any derivative works and modifications of the Llama 
Materials that are made by you, as between you and Meta, you are and will be the 
owner of such derivative works and modifications.

      c. If you institute litigation or other proceedings against Meta or any entity 
(including a cross-claim or counterclaim in a lawsuit) alleging that the Llama 
Materials or Llama 2 outputs or results, or any portion of any of the foregoing, 
constitutes infringement of intellectual property or other rights owned or licensable 
by you, then any licenses granted to you under this Agreement shall terminate as of 
the date such litigation or claim is filed or instituted. You will indemnify and hold 
harmless Meta from and against any claim by any third party arising out of or related 
to your use or distribution of the Llama Materials.

6. Term and Termination. The term of this Agreement will commence upon your 
acceptance of this Agreement or access to the Llama Materials and will continue in 
full force and effect until terminated in accordance with the terms and conditions 
herein. Meta may terminate this Agreement if you are in breach of any term or 
condition of this Agreement. Upon termination of this Agreement, you shall delete 
and cease use of the Llama Materials. Sections 3, 4 and 7 shall survive the 
termination of this Agreement. 

7. Governing Law and Jurisdiction. This Agreement will be governed and 
construed under the laws of the State of California without regard to choice of law 
principles, and the UN Convention on Contracts for the International Sale of Goods 
does not apply to this Agreement. The courts of California shall have exclusive 
jurisdiction of any dispute arising out of this Agreement. 


```

### `USE_POLICY.md` (verbatim)
Source: https://huggingface.co/NousResearch/Llama-2-7b-hf/blob/main/USE_POLICY.md

```text
# Llama 2 Acceptable Use Policy

Meta is committed to promoting safe and fair use of its tools and features, including Llama 2. If you access or use Llama 2, you agree to this Acceptable Use Policy (“Policy”). The most recent copy of this policy can be found at [ai.meta.com/llama/use-policy](http://ai.meta.com/llama/use-policy).

## Prohibited Uses
We want everyone to use Llama 2 safely and responsibly. You agree you will not use, or allow others to use, Llama 2 to: 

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
    6. Engage in or facilitate any action or generate any content that infringes, misappropriates, or otherwise violates any third-party rights, including the outputs or results of any products or services using the Llama 2 Materials
    7. Create, generate, or facilitate the creation of malicious code, malware, computer viruses or do anything else that could disable, overburden, interfere with or impair the proper working, integrity, operation or appearance of a website or computer system 



2. Engage in, promote, incite, facilitate, or assist in the planning or development of activities that present a risk of death or bodily harm to individuals, including use of Llama 2 related to the following:
    1. Military, warfare, nuclear industries or applications, espionage, use for materials or activities that are subject to the International Traffic Arms Regulations (ITAR) maintained by the United States Department of State
    2. Guns and illegal weapons (including weapon development)
    3. Illegal drugs and regulated/controlled substances
    4. Operation of critical infrastructure, transportation technologies, or heavy machinery
    5. Self-harm or harm to others, including suicide, cutting, and eating disorders
    6. Any content intended to incite or promote violence, abuse, or any infliction of bodily harm to an individual



3. Intentionally deceive or mislead others, including use of Llama 2 related to the following:
    1. Generating, promoting, or furthering fraud or the creation or promotion of disinformation
    2. Generating, promoting, or furthering defamatory content, including the creation of defamatory statements, images, or other content
    3. Generating, promoting, or further distributing spam
    4. Impersonating another individual without consent, authorization, or legal right
    5. Representing that the use of Llama 2 or outputs are human-generated
    6. Generating or facilitating false online engagement, including fake reviews and other means of fake online engagement 
4. Fail to appropriately disclose to end users any known dangers of your AI system 

Please report any violation of this Policy, software “bug,” or other problems that could lead to a violation of this Policy through one of the following means:

* Reporting issues with the model: [github.com/facebookresearch/llama](http://github.com/facebookresearch/llama)
* Reporting risky content generated by the model: [developers.facebook.com/llama_output_feedback](http://developers.facebook.com/llama_output_feedback)
* Reporting bugs and security concerns: [facebook.com/whitehat/info](http://facebook.com/whitehat/info)
* Reporting violations of the Acceptable Use Policy or unlicensed uses of Llama: [LlamaUseReport@meta.com](mailto:LlamaUseReport@meta.com)


```

## Family `google/pegasus-xsum`

- Representative repo: https://huggingface.co/google/pegasus-xsum (88,098 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `rizvandwiki/gender-classification-2`

- Representative repo: https://huggingface.co/rizvandwiki/gender-classification-2 (86,945 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `noctaluna/krea2-noct-uncensored`

- Representative repo: https://huggingface.co/Noctaluna/Krea2-Noct-Uncensored (86,869 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: https://huggingface.co/Noctaluna/Krea2-Noct-Uncensored/blob/main/LICENSE.pdf
- Gated: no

### `LICENSE.pdf` (verbatim, truncated)
Source: https://huggingface.co/Noctaluna/Krea2-Noct-Uncensored/blob/main/LICENSE.pdf

```text
%PDF-1.4
%����
1 0 obj
<</Title (KREA COMMUNITY LICENSE AGREEMENT)
/Producer (Skia/PDF m151 Google Docs Renderer)>>
endobj
3 0 obj
<</ca 1
/BM /Normal>>
endobj
6 0 obj
<</Filter /FlateDecode
/Length 11061>> stream
x��}ێ$In�{}E<h��FҌ�`���ia�����$@��,���n�p�`FV���a�J������9x)�r�	/�ҙ.���_��4������~��������������������_�����H������_���o�*& ���,���/�p��w�ot�\J)�_�/��^���?���/��/Ƞ��v��߿���A��˯����BQS%����/,��?]~�?_���ކ����JJ�rA6+h��~��P+��?WC��_@T��߆��;J��hz�D)�5�l�7lͱ,.�vj�*oc[c��1�����?/��������\������2,������
k#��%�ž�Ϡ`a�><��6<T�n�(_��O����O3�i��'�_~�@$j��~��'�2<EP*��8�7+.}X������(�|�5PT�=�N`��`�4Z�J�Z��'T k��O����}�m�I�ZJQƷ_iц���Q�l=��D��������?����u��Ij{�F��C�j|8��S�D`XzͶe��4:#���h+����jH�kIH-���v������'>�+�u��S�fvb�PZ�7���ءsmx���?}�?#�Fpþ��3��v|](��D�{�v���P���䨪A7m�o:�3_�
���6������@�ݔ��("��h֯������@4�ԑ�//���R��v�'=����_nG��К�>Ԣ|[1�t��i�����Cc���p���<
R�ޖ�{��Ȧ��%�V�R����4�V�b�.���ݘ>2G7�L���1�^���7����"�����U̱5�Iۼ��_{�Tm��o�L��1���x�嗥�i�9I�mLj���j��%o4�nme��_�A��Ͱs���K/U!P��ӬP�BeY�ϻ�k]���.�Z+�߇is�
��h�*����.�"@Ez˛�t�jVg�T��v�+}?��;��;rGY�v��3�(%���.��5�:���EE�J��A�
c�r���%�[:�����*BӞ�{���K�M�ܧ�����f����t��
����ߒ�m�fy� �@�\�ߚ��Sz����Swi��z8�m�z_˅N癧J?�TYŚ�R1Pk84����N��.z����ND	6�޻p�K����	kλ,]��)Pš��聶-}6�^�v��@j���Y�Qȋ�D�Υ�%@�T��}�*�/����0�}���O�23�*���j�v���]� :��Y�z�PO��) 6���9KR
Tf�9C�������O�~�2��|`�L�	A�:4۫#|\�ȝ�i��5o���S%`e�<\�+g0�DB?-�'濴�q*Փ�'�z��kc|������Q*C+�Ȝ�k��܉#��(|l�a�M�B�����CjЬ���s̏��E"��]K[��_U)m� 7���;-��QP��̴8xe���X���g%T�a)�e*�1���a��1@T�{a�m��
y@�dV@Q�'>�Ȓ��,<آ���B&�m�^�c�f�f�H2�(���o��^���8�+i�ձ\B���yݞHC������U�����5���Ů6;�����G�߂������d�h�?^!���b�A4�Ah�5#04eܥ�T`�^Y���X��)\!)�5-S;2�7w�
!?O���g��	��N�gW�2�k�v��Z��L�	j�>t�{�.�7�JX��J�Dz-Y"L,o���O�Uh[�˞�ԭ�?��z���BW-^�?Xf-��@j)M�s�Ѧ����ă2�L�y)Bo�Pq�W����w��C5�1-�Y����ʤɊ?v��=[J��=�J�RS��G�$Z%��?�;TnBi#7�����a����,�����)V�^F���1J�((�%m��c�����k%�
�;���BC�<�ba�;<6Q�7,S��O�5(��n�Z
h�6�9���,(#�Q_?�Q��E#p���d$����W���.�ċ�777�K�Q���ޞ��š�y��;�5o8,RpD�l��\�7eT`n��(�����ؘY@d��a)cq�[�W����G��|����_���T����t���U��+��'Ѧ���{��ę�3�͆�ځۆ��Y�r��!�p�}�:s��b�*�Q�Z��`��=��Ͳ�扵4�p���50��{��#gDoK�1����̰�qc)�ek�I"�
�խ|�Ű:��!&��Ҋ`m���;�I�����4�����\+[9x��n���9��R�Ro���FДƃ�XE	8�9��"��b�Q��j��-`\�LO'��<ʑ3���άw)���&M�mh��h�IS���ޝW�ދ�"5o{;��b���W�fE6!j�L"e�-����w�*+���|�(���WVo����޷���J�K�Ӎ���[rL��;|���I��~Na,�X�:�Gs�s}�f�Ҡ�y<ɚ���A&�j�a'�D�p����������b-��VM��'osck*�qh�4:�T�wB�0��qH;��D{m�;�*�7�����
�[���ZNf�bkFFK牙�f�Ïo�G��R��\�BI[bt6��?����e��ò���׌^u|xJk�qr̄fM��8۩Ì�O)J��?�=��҄��v^ӹ�����3�$-@g`�sy��N@�ѹ<��CQr<̲�<�6w
��\��T�ӽ%�9���*HS�HK�lk@��y���͙��� ���|N���Ӂ֖fc��m𫃕%��g����/�4rqZ�R|����Uqm��a�݋S�y�(i���A��i�qg6ճF+����y��F�p��t�'F"���"(̭��/�Ä*����{�,w!�F[=���6it���r ��p{�	:���h_߂#{�b����YK[g��������iEU 3����f��ƍ����'�6,T�,�T:�.���/��;;E��L)��S�b���B7Ʌ�х���pa�y���wT�5��=��\8�	��u�a���P�z��P�^��S��ײE�^�C�����	�?���>�# ��~�B������X�ϸ9�e�b0�Ȍ)��at@A,�����D��P^`�$m�}eH���A�;���߿-�'�������jS>i���.���M��2܃�_m���NhoҰ��]]�v��Zwu��[�h �F�
�[HRq��kY��}g(��k_��>�-����J��Ki��"t,�R�׻����_��q��N�T*�8*�J���X�T�qN*6w�L�ƇM[��T��qJ�M�@�<���E�Bu�R�ž\��nХm&��nm2Oޮ+8un8��K� E.�"�B���C��Ohq��n�����|-(3���Wnr&��������<��H�O#V��j�Y�z׏ƹ�
ʥ�!T�x�1��OCE���6�#�6�1�B����Bq<���֜?�{���.Z�����'6C{1�	�V\�%}4�󎓊����� /Y�jU�N���]�ӤO9��g��A-��0g	j��x�����j�_o����T�'~����]�˚*���E0���HO����w.��:�p�G�}}�f��:X՞7��ѵ��[E��~�4Z�+Oi�~��1�U�s�]�FW�7�zZ4�8!�v���y�]���Sᰩ���z'�^{�W0��!y?�U<@$�ƅ�l�-���*�W��z��US�M{��O,��\N�=~on۴-P��Ws�.�[�7��q5T�r`W�����͞d	��V�;�7K�!
&�������{E{S��>wC��U���p�
Q#�Z���p6C�8��v��ڕ�&������&u*#���]�E�W���YA�]����`�O�����G%�W`3Oy��jL��u�Oz��������r� Kg�K;��1�j^_;o�5Plwv��
�IC��uo�`�t9g�i�'�<k�_�H���H��S���0����}�>�aB�i��������M����P���*��ݕ��Z@�8]aN(���X�ڮBb��{^w0Re2w`��gh��-�o��I��´i���8b�+��Z^aF����3�ހ���篂"�΅�JXo�0���ٕ�s��ɳ�nD��I���ػ'N�ퟵ�B�`�.�t��6��x8-��~�J�k�[�*z�m"ڇ�����4@մ�ˣ�^���������
��35&M�eĈG�!���%5��*�╖$��4��Xܒ#XVW�H��(*N�|����Q+�W/�.�Ul�_�;\ȵ{�3���q�x�{�z����"����w�HR��[<r�U��|ǉQm����rځZ٘֓�I�9��7�x���+�ý'i��+���h�o��C��Z�V�ҽO6kZ��z(s��B(�ة& ���MK�ę�o�i&��&�h����Hк�6�g���'� ����Ug˲nu�����er��2@}7@oQ!�=��^����)�^���^�`~7�ɿ�F#��\��69�������/ynd|,� s�vH� B5�^EH����J��|����A�v���?&Z�.�k{��
):S��%�S�b��L�SIj��u�hH���t�ϓ�M���1M��<�&����������;�TW��w�Bŷ@vW}ioNj���X��e6�<a�Z*U��H^���h�ƭ'Ѡ�PX��9��4���qu�$�ff���Y=��y��+�'�*�����9a�ƎRu�~8��I�j�oU�������4�͓Le��]Vs�7w곦�*�hS\{���q�9��\E�Ͷ(��z<�ծ������UӘ�f)�b���?2�{���K}����M�{�
zG^xPd/��Y=��@���qi$|�B-�H}y�C���Um2t���B�2i�o���C:�Pa�p8�ˋ.f]�`�Jp;YW��jCƍ�&j������EL��;t}�H�Ml����\��JnG�UO�\�v�Ff7���#~��8aZh��Q2/�ת��=�#?��1~��Y�Y~�5�tcs�c��2X'����ЫI�ȱ؋����d�'Y:l�oHZ�����'�eNKi$�e:[���35��u��b�w�Ns��jSE[4�%��
�#��l�7|��/�"�� ##eͨ��A����E�:�J�`ڄ\Ҽ���(�s�vc��=��$��̰f�N\�"^���ԋ2E�gh5%��6ry�$$���EBiSb�@�Ot�R$Y6-�n�U��-��,E�\u�Tg�y���&D�ǉ��%09�Z�1�~_���W�����QQ��M;�c�~�]�捜�0$N�#���r_D�K1�����p�Eų�MR��5�-���od��A$��[+i�[���&�}{�����rS�lϋ�-e�U��f�dY�1��,O�]�	M<��3�.�{�0v��OM�2���t�n�ң:!���I'�=�����M�B����B�z�5���I2���Yl�l���?�����,�Ϟ�y9��1hżS+����)��O'��tr^֤���t�,�d����/jn�T����P��"y�t
o�n�,Eѯ��_ci�(�;�jZ�;����BY�GJ���6u��J��'_rl��[�|��W�i)u�ڤ�S����9ʷ�f�v�h�(qf�\Ma_�h�jqW0k.�� ��h�U��`�����O�r?GrO�9U@�B=e�)q�t���IXE�7[2�����c^J�2D1�V�+x��]�����$��{b �Ɔ)����b䮄��|t�\�����.�h���=:����	�zu"��I���/�4$vc�Цo�a�z�:�������[��z�|�ba��(�)(�`��E�B�v<)�u�~�C�����k��M@�[���y}�m5�H}�~��dN����SV��#��CW����y���3������,J�!>y����Y��%7׽�M�:�j�@Y�m��Dd]0=�;>n��Q��9�}�>I�^D��`��J0�E���]��c��Or�P��)Y<�c�$,�^^������<Ӯ��m�hn��{�Vq��z�����T�Օyi����
�:r�	�)���?:B�Ԑ~^�q�Sp��Aʦ��9]�T�Q��V��^5��.�ĉ����p�6�Ⱦs��8W�ǧ���c��'D����M{�� ����M(	�[tcR�|ʯ�A�r�!xz��eiG����.��ׇ��*B�>�Fu��V���\�T`D�\H�g�Q�X�Ϟԏ� ���}��k4�Y�ۗ�ʑ���v���l�9��K
A�2l�
s�������\un�bU��\fz�����ɋgq�� ���²i����|J�����hJ��1YC�]�)��i�řG+>���]$���Q �#�����Gؙ~�0R�뽔�����d�b� ��«4�����~!�cD:lnf����6N��;�^hz@�'en]}�� ����Ĭ���\N$è���tp�@�y� ����V_�+��LșL��)1Њ��:�(�+_�4h.{�M�	�d�	N�	ۇ�	C
��'i��"�;S�}�1�U��lH��Wր;������J⪖iw��w����!���=�["���^- �s�����i)��Ay@La�R�a[���)�R�O�~M55�R�Ʈ��	����Ay0�&��c���gB�����Z}�¾�P��jq{'_Wfz�7�/ $�̈ ��R�eO��ɦ)t4�G#�R웯��s(\ݻ��<.rg���=)ͣή��-�H��>�q��s	z�y�X"�-�M}Hﲨ_Q�� ��U_���Is ݔ&��;{������K3�� m���Bn6Þ����������g�P6k��@��Mh���8�ᓨ}�l�Չ��y�����l�!L����hS��do�6*i�Fm���7�u�)@�|&E�?x��;0�DXJ��\��E.>�o�2Tl�K��k��Ӽ�� I���\@1:#��sKdQ���Hg3��}��������X{E$U�^6����`;��,��B�m�K��(�Ȉ������[��D^�r�e-����0�#+P�ت���g�3T�!b��Rs�щ�ƫ+LV1���iw� q?,�u-e�F�2�(���~~4[M��B~�0؀{�����{�e��iZ���bf���Ż�?��bi�Ẓ2g-�Yĩ1"�Y{�5��I�i�襌>x��#��k�c-�eM�f#�|�1��uQ�������,E(�`�,X�24��	�O"�����:��Z�.*�u1�=*�9(}N�厇�ݻA�p���f20��
���F��x�}��@u޴�+7=��%2��`1�!S߳$�����"	c��X��(N�p?�M�ы�r!6��c�xZ���H���t�Z��"�1�_C,��w���vN�C��8��$�Q�]W�,c�p,�˲u0!�jnɣ@��4��tN~ͩP�p����P��x�*O�K�I�Y>kH4$&�����@�Z������]�"��NC-*����h6���D�$wS��1Y�|�Ypuċ���t���'ZԥK�A�/�y��5���\Co� �L�g�dH�4-J��B;�����TFU�����⾚���!]�4O{d�P�I�tE�<��-40��~�Qg����Q�.N��1�t�ٕ����̦�[���
�ww8%����0�J�]0u{��X-��9y,�'��`cNk�Q�P�~�f���D���@!'49��sJ�S�h�$ph��.̳�-����eͩw��v��������4 ->M�
��i�;2]m���]���,���:�.�MZ�2����)|C�V�7&���=&�7at9�̧>�NQ�z�#'RTr��sx½�"��8��W��n��7Ŕ�
ӁqM��5gPȃ�l������g��O��>�6����(W�P(ݕ�����B�I�����}1���E��q=��npMJ�y�]�<�A��C�̙�9<]�b֔�$QЯɅUC�ۘ�QM�ڊ�&jb��5��{��⊷��Z�S�L8,d��E��<?�׷k�{j�=v��XKd'�.j���ӳT��eW�����H(�u4��B7`�"��bO��5���.M�����Q�s� <�c���N�c��D��J����TG�R�P�p�c6@c��<?�O�$vpOM%|r�kt���I�N	�f~���M}�e� ����	^Z���3��y+�ZǏ�*pҏZ,��D�3wCUƐ�z��
(٘whQ��u��P�n��Y���� �	�C<��7yq7p�V��
�ߧhӽ��#���58��G m���jΟ�*��3s�~���YUĻ��^�s�><�`*�{ �t�w�:߂ԅkK?l���#��J`�|��:����-d:�ȣ�bVG}��d�!=�l��"dz:CP�mU�$k:9��g)�Ԥ�w�y]�hBe��t'�6��P�R-���$�� |��qd�8V����y�>����D
nԝY�$��4�1*f{x��c<����L�;]Y�o���B/C���iu���9����I3�j��~NpX]�����$���
ڌ�T��>S��?��>8���N�0Tγ1c��}��{o����-��4�Z���#�1X�Y��0!��E��V�*y
$�4�Alc����g�:S��C)?�Bp��<"�3i��n��|xF�<-�4r&0�n����:�-q)�'?��"����hr��Y�nO���I�	���3=M���s��%�10)��+�/6�:8V��"�7Jl��Y2�5� �C��Q+f� xy���O��A�6O�gͩW-�5��(}\Q�;Y�T��SSe�;��
6k�
i^t�m�u�褑��u�/[�|]Z���sھwa�N� ��O�U��V�/�[���ʵ4��Q
M�T��ϱ����#$�������y�L��ކ'��q������.F�Ā�X���Ԡ)�虝祈�<����}�^��z�B�u�5{�::���MǛx{��͹�G����)ڍ��	Z��~���L�o��۵� � ek���Rrl����`�����l���ī���/��[W[*�)+�!���n����֑��O6[o^)�!�y��`Kީ�����+�M5]�g0%�(,�[�EU�mɬ�\�W�����ض���kxo�/D��is���8�w�g�$_\5���I���!�ϓ�1�
�$N��$Ԝ�a�#��I��S��{/:*_Di����:;�:�X�6����5���-������~�s�Z`�}FGKi���%������!qU�mN�_��g�2K���΁R4�W�;'����J�a�h���R��1Q��S��ƈ��~VO�&��A�{\������������)�1��`�Ġ��Ѱl:K���Ӗ[T{�D��$�=DO�tVAOZ�q��fΟq�#��Ɵ�u(�|,�Y^�9��#�!t0����J������#�s荁�'+8�:��d��;k�᪟��T��;F��:b��s��+x�X�E�T"^�Ŷl]VGB�2R3Ε�	�V�j�(P<��8�^xLB*�Py� RP3g���iuŠ����~�]0�F�c���XN#�M/��U��y�I3m
M���[aA.dF����)\ե��<L�j�hM=J����.��H�@�b�H�7D¬a�K���tmN@^Ƞ��TI7��%jɇp �#��n�FYb������>ZL��Jky#����������l�k�=Xnu�Ӓw{�9��?f���&�y)�b�%;�M�O���4/H��$�P�����}�|q��C���5�L��q#�R�O.�޷���m@.^;����
"{/j�R�3��xe�qX�r�Yx�
5O�%I�v��m�@�H�}g{g��ԠZ�D����O���
��1��ƨ���*/�;�j��`D�Q�^��>���3C�B��p��"{i�]�1��ũ��:��)�P��V�@�T���A����%���H�$]42��mY����-�q�,|�+[�a�3�Ih��1���������S����ip�w`���6��\�39wX>g��[^Cp���ӣ��urU��gq���t�I}���<r�s�;;i��y�赃��^:���(�XT,q�Zي��݀�􈳉�fg��y-_��sp��	��C�DN��d�^&��a@ȣ�tVvqF��.[�6#oJq�׏�����䌼\~j$ܨ�-��9�hu�䎦���;U�yߏyT�Lx�r#�i^�K���OM��Q�YF��RnI����9�ANf6�
&�<�c��l##�au���.��R��=�9��w��i L�&�>0�jZ���s �o�pa��vTT�='gJ3)Iՙ-������K�IS�(��g���G�#ע��et��2�"X��������Ss����	�"��a�}j�ἥ��}�I�}��zXGk�sI>I��.y3���X��y�*#W����ֺڤ�y,�J f�ޭ�ߦ�4�!g��� �"jZ˸��WOO�ؘ� [���ك���THk^�Hyu!T��w��}��kQ�G��<��ձ/8�>;��]��a�\���J���� j�m�.ސc��qtfk�0�Fb�4pw԰����i�jNݿ���JGCo�I2N �I�>ۋ��_��y��d��N��c��6ٔ��mU�Zs������i�K�F�dI\q2^�iSC��Tl��	��Mrq���?�F�]��Zi����W�hh�Ҵ��V�ؗ&�D]�����/�p���~��{�gNQe�Ky+B�(��`�>Z��}�I,xA)�c��h��7n���H��Cu2�ɱ:�\�`��[�[s,��]۳&��uv��?q���
endstream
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
/Rect [339.97751 482.61328 429.75061 495.26221]
/A <</Type /Action
/S /URI
/URI (mailto:opensource@krea.ai)>>
/StructParent 2>>
endobj
10 0 obj
<</Filter /FlateDecode
/Length 12555>> stream
x��}M�l7r����ZP4�$`P�%c�q^��`l�{�?0V=Uf^F�%3^ճ��E[U*^2H��|)/��|)/M��_���}���_��_������Ͽ��/��/��[~�����_�� ���_��ۗ��_�����()�/��^��f�J/���wc������^������_~������?�����'F\D;�����u3?����.��߼�����_�aL�ҋt�bD��� ��^�%�j���3Se����Th/�fR�SEh��L�hy��&L���dy]��#Yܘ��A5yz�ey�7sx��9���_����w?��?����������i����c�Ӫ�z-���y���u̫SC�9����w���;a�:�Ի��l`j4�~"�k�_'O?�_T +d��a�� �|��ӂ��?��
pՊ�0��JK�֤�	�(SǙ�~|���"
���0�$�0b1խ�W+�y�j��Me��.�Zak���ED��u���3��_^S�J3�~qyݮ�\h��d(�M�����U�����_v�� 	MҶ���6�n�h��z�`R�p�P�[oY��P�f���
�ix$�ϗ𭀾N��#|5�Z���w�0y���pkr�1���~�|���A~ }{�k� 3��a���[��46`*�|צ^�z�vįoMmB�bo�u���m#��2Т(����Һ3kU`�&�P��d<��̥�|�"�W��3�*�:
�dķkۡV�"��!��Z�T�U��/~V����wH_��B-l�B���G����N>R�O�|S^PK}?���
@�	�7E,�B[WM@�h�y�3�eXC�����T��$S��9�ƀ������^��ӿ��� �(��ҠPә��j��{�b����f6 H)Xʉ���	y݄�"x��/[���ё�����ē=��rZ���Q��0������qiХLO��z�	�a�ߎ�~�.
�ۇa�B�4����Jn�����)XR`��=E�3�.�R%oM�B��8l�ޑl��ys��B/�gWP~�81Vd��/�ҕ�B����HW����]��=��i��u�{W���T��W3:�����ks��W�")��p`�]ٴ�D<��L�r	a���U"0�-�"�ܧ&ޏ��p���w/8���-��JނN�.~��*/?0��X���Y�����G~�?�`\�O*��~Y���NI�`]�qo7����ڥ�g��h+���P�?E����u�!<���!"$h2����O���q8C�_��a�p'O�_
�xM�a�C��\<D�$�V�vQ[�x�'�J��t�h�>q�'��\�_>�W����`��~���u�V<���a�F��q�Ȥ�����㆝Rd����.�hy2�z+8;��IۊJ���x�A���-:��b�S��u׳3 QN[*w�{|b�)�:����oD��U�/W�Z���įE����i��A�2�AS!<q����P{�Px/�<�jMɓ�Ic̓\��	x�BG��U���V/2�i��Փ49"(/?(B�^?LU�'
B?2��l��+�v����"Wr|;�[��,���ц��(��.��O��؊�c1��R4ko�thZ��q�Y����B$�ʅ�-�:p�G簨8�:S?�����025�.$-�j�a��_�!� �zd"�F.Fp6��� ���$�Z�m䃢����鹛 R���IV�6�\�ռ���\�x�Vg
nsA�.}v�ʠ����]X���]ˀ<�v�Y�s�49�_�x'�U�9�&��K�w�.�E�	zc/�9�H��ʖoLR9�>j�\q���hG)έ#/bP�fo�护C-�~����J������6�&Z'��2a(���[&Q$�����+�Tb��C�9�Q� �|<vQ��e#'o뫙W�ʉ߄�R�°a�C�n̆��y�f�����X��m/ä�;́m�"����8�]3D+�v0�:۽y�V'�U��Ի�d��Ŧ[�a��d-�Z��O���:�\�����j�����b�j�A��qq�OWJ^Ys�����,����. r�n�<�u;br4J�*<"&I�W*���������{	��b�����>�
Z�[0I���cSIG�}�xyg�����i
��Y�N�=�_zpr�.f&� �g6k���Yo�HX�w��������4���z��Y0�L����r���ff:WogKZjE��3,���^��Ѵ�{�:6��2R�/ŀ
y]X����3�;�(�o��FX:~�>���(�<�)z�bꭄ��ܸ�y9oI��_[�K:e�_�ZY,����{.J�O5=DU�Ъ`���ʠ������P������^��;p��V��ڼL�rutCu���U��K0R�����	���F	::K�R+U)3�ō���z)�� �a�Zz�Xm��;�ɂ��SQ��d�F�m�[��v����F0%wI{PP�:Q</-���kΚ�����v���リ��аA%tc+i�\���~0���g"�@Z0o�V�����r�����&^=������<�|X�oǿ`BЊ:9���&9<��=���D?ET�zF���x����{�;h\	�y?�JZ�j��zN���;��Ξ��Fٖ,E�x3O�-
'���͞��T��IS7��ٮ���*�]���3�T懩�嶏a&�qv�?I�^�����%��sm`g"֗2�Ԝ�.�=�䶃�X���j�N
������s�}����퀟�#�F�zE@�rM�:5�	�68��p]b�R�6I�$)tG�6q}p�B2,Z��Ĕ�,"�bq3�8��F�0L����6��0o�nDpw<��r�4uN���r������A�K��z' �T��
*}�~��1��h��)���h�J�ܺK�y�1ko��)���ȬC�Z�bԤ�T��Ѯ�24�2��9��nɖCl�C�?�L�
�����w*i�8���1_�`� �,�
ԼP>M�K�.�M!��$&wo��L�[��e#�@�ރ�pN�g��i��k&�ы,�t.���G%�+�B��u�.���ڼ�c
�W�E;��	��f�zr�㘪%ØR�lD2l�)����[���{Å��%"�R��u�I�������,���҆�4y-��� ��rmW��܍V��My v��X�d�枃�� g���t�A�@�DHU��=�u� 9ծ��U.e:�AJ�RT�2��JwD�rCd���Y���@����7�]��^E���s����­���,�	�S�YЏ'0¤�i�x����p����yG�	qe�C�%����>X���%h��^�#7�^%%\���eG����y��,t1w�`;�+yY����r"��ŕ����~O���m�t+��u�7w3r6�W`&̸�&��2.^�0z
R���@ePx��w��=�v��˯#}�%��24i^<����b�3B����?M
�%��7�Z~�#�7ʸ�ݢz��jЉ$�Ql��*��$8&F��O�������4OC��)�e|�ɰ�&�Mi��êO�+P������KSD�=�:@ly,y����L��v_�!���$�w�e-�z�Ӽ����껁+���/��;� Nc��=�&0M]�+���r�B�-ъ�Rv5r��c �[ b�r�7Ag⼇��ҵ��3n���S!1�*�JNJ�F�� l4-\�sŐn�"S��]��T��JnsvBt�5/;�hP֩^�� e���
�\�=��Nsz��mU� �o���8<��� t�.%�#^��e[���ܱ��&�fT�iБ块'#Q�zZ������䔒93�p�oo"��X�_9�T3���Z3.� '��{�F䁽��w�H)���9��:@%�ߔ�NP���	�V�4FM�q��?r�:�^�{��i�1�޹R��5�[�l�ǰ��@��~�z��5������Y�s�J��ٞ 93��)�I����|G�ֽ���G�>ތ_���y���Y���K��z�|�QrC5�$r?��r�B�y��~�r�8��(v͑��W�G�[�q>�pzb9����y9Ѽ�'�bz��hS�U��e�P��������K"r�ۣ�ʴweω�	����Y)�Hw���A��Dfq-�)b�s�j�5������6�4�'#"G�=-g�M�{{oδʶk��<E�*�X�鬂4�A��M2�7�'q�qSn�O=�s'�~�h9�>
]$���)����/۩��d������=Î��Nyϖo�z=�r	�
�'�X��pmP{��$��F *-�{o��*9�� q�n@&q��6Չ�� �>�>#���5��WӞ'��z��T�~�p�Kc:
��.B��u.'�J��vK�\�nEor��X�J�&��y6�MɆ���L�\�˱�MyO6�%OZQ�d�8.�}._<�>������t��a���^* �<p���������?���ߋ;�:�=y�U�t���~M��5^�c��k���ӮPd��%s �)pߨ[/�!�Q��gZ���v���[�:\��xQ*�D=���[���8�?���ru� 7o�����:�G��Cʈ��-�0��=U:^2I>-	���T��z�s>��������R�ؠ��b�9`:��퀹6�@C�mv� CE����UNGRA���==AE@���>x�;/�_��e0�&v�!T��&I���z�]Y^�q|�1��p����!KP�Q<�>��/G
<���.'7����tq;u�u"��.����~��{��B�l���c)m�Ľ��1Ӡ쎀䕕�%��q��er<^�g�XN�hK�IW`���&K�P�W�C�X���a�z��_� ꠼O��_��}��[5�����OK�*pmN�r8=zZB�T`y��5L[�,�?�^��)I�[g�u1n��jƅ��eZ���$�S� �R�m�.t/�3z(��۽F��:Hsf��Ux�
��A���V,
΃�Y�~����e�����r}C��Hs�-i�R��vL<�7r���Tq���Z��ił�rJ�j%9�d��66�	�{���d��=&�q�4>%"��Cj<��o�]"屵��R���z��[u�J�}�C� W��Gm�x�۩d����u������V� ��N����Q	�2��#b5���]9���u�1�$�4���	{~9�E�F�ˢ4(d�sy��3�#9S�B�]9������m�y����^�uרx�#��ݕ�{��
ff�n��BA��Z:��2Q�gzun��߂�/Ahҡ1�Ѥ��t�\��7<j���6j��a�~he���*P�����r�ATs;��J�7�'|R
z�w)��U�ԧ��T�5�rp�l|9��MLM�U΢�`#oɚ\D{
p���~=ֲ1�郚���I�6�ԋ��ÈϢ�ݧA<y0�R/)�\/aA����)Q��pY�'��sM��'il��Pἵ� �����fZ�3���Lg��E@�\��K���9(�\0���������l�������1̚�6@�N�h���]e�ڬ)�i�Ԥ4�Z��]�30&݂x�Ike���Z�Z1E��'���˰�^�N��Ɩ�IG ��y���=Q���
�Vd���L~T<��h�g��-�A���8 X֚حU�d�>q��V�˭e�2�����-e@q��>Qq^��^�u_�P��'�u]�߅l�LG1�af��W����{X�&I��"�b�Pm΢��z�-�E����%6���K�56V�R���7�V�e*hi�L5iQ�?\i:���D;�T�9�Eb`�Q�s��@|WgmZm�k�a
$�ƋzZ�<6�<� ��%QQ!��
L���ήpa-^$��Z��(t���4/�z�*w�����b��M��ʉ[�;�K%ςYN!(�8Q���#���P��sƂ��07�\��(<r`I�U��`A�O�+���b,��&s!}�q��z�9ig�=�7�<�J@��Q�>�FA���J�����#3�Ĥ���$���,G�[
�``~��Zm�[���U	���r-��6�C�S����+��`�T��/�`J	�a�S���¬ޱ�ȣ"
�vs���1)�gVr�6@l]��j�Qdq�C�3���:�k^�Pnd
�� ɤ�T���|y�É��ˤ�ɒk��u/�\w�Q p�[x���b�=���	}Ԛ�����:�һ8�u�eJ�:���G-@X�9�uC��M�!��a�%ͽ��O�Wכ�W��!$�j���E6J7�1���^+N���jz\��?0e��0������7?�ӿOG=c8�0Ba��dh'.s��0��pM��C/J��������|`��bK�Wez�0�'�Μ�ܹ��'�����{wa�Y9�|s��������z�v}Ao��nn�F� e~[��g�����[�kY��2�N��ܻ�ԍ2;;d�W�����A�J�.���0Y!�t�j��j�z��DX��.�4�Ec�����F��e`(t�ώS'��W綠3%��xG�-���+��o��o�a+�.<髿�r��|ۊ��p�'Λ툚]W1�HU�y�#�7j��}ZRP�M��3���t%�
'�X4z�x�C�!�i]v��Cb�L�X8�{���C���΃9�E�y�4ߎ���A����>v�鍖�eJ�\�l�5�%��Y�sQ�{ȀF]bV����MC�������T�Y:�<q���fˋ�o�'��������Lځ���{���W����*P?-�-b��IC$��Sی��Y$�hX�_�!��w%J��f?�w�Gx���~жY]Z�ƭ��uQ-w#aG@�,��ҝ^��N� ~��0�w�?�{yuxd��ŕl�NsP�f8*�F�U�)��Ng*,����ƀdN��%�f��k�p#n�\���3%ф�RA���Z�b�n�M�Zt�<%-�T�����������~♈���~R���s�:eK��#��f_�
�A���1&l�4�}"�N$�Z�+A��(�\'���`R)�vhWG�;�u�tՠ4�㒯�;n�r����,r˞����bK�Rlҽ��EGf��#2�3sJ�Z'_���A��wkm6�3���2Gh�9��_���"�g�n&AT��G��)��H1�Y�'u��9��\{.D����x�ݷ��P���a�m<-P�������▫_B*�U93����I{��b��d���y�'C�n���l�/h��gb��'�7�7b'�8�me�l�;*n�{T-�E(t*�u�]ej�;(�����`�.�@}Os~;WL�U�00gA֠`w���V�^�EX��ͻ1�Nn�sO��鹡�!`�z��A�Q~L�ɛ��I�z� �L^�e��LG7x�{;�E��Bˑ@����M|U�t�}�v��Բޝ2a���������C �:8xxaa�	i�VHC:�D�um��P��p��r;Wt�έ�K�jg�R{/(����D����67�r���1Q{����l��
��@�OZ-����N}8x÷-�Y�I1���a�5�$��5PP痴I_L.M�&�%�B1GN9ܔ���G�����h_�м�ɑ�&��p��B��ɠO�Z/�>{'$\왦���%�	=�T��J����$)�7���fw8��f���W? :SI�mz�Ժ�f�������r�S.1	��y��P�� �%�ӓA����A�6ۻ*�2�j#���"k�6�D��VT�Ԕj�GU���2g�4Q�+O�J-B�ۺ;��h*Ɉ�O������Sw��6�����ſ1W�h��ϛU���Ylϕ��o�0`�6t�^��u�,�ٹ�%u��K�\��a�{�v�lȚ���k8����o�_�[��c�+����y��r5D�&^�% 7��Kr8V���gP(�Y�fޛ���ɀ�'L�r��wZ�9�Ѽ�������ޓuP�H��&f7KZj�Μ�2P#pPn��TӉ���+�fޝ�n@�߽�ߌ��D��l;gALԍf[���Z|>@�Z ��"i�ʣ�Uلڟ-���dy�W��2���m4�h�i2d EG�=� Rwa��#�ύV�ދ��%-V|Ce����_�<P��USHm�V�&I:���ضA�Z^S"���-G
@1/\��ڌ��T�i�����<is; �H�_5nD#����5����#��w�����x��SG���aF�'R���HQ�=@{a���tѻ�:��7�4���E��7%�NZ9�D��|��E��X
:{xm��ñ����_�#n��ױ�x��˩��ͯ$�4lu�J��	ӖD����#�S=c!bo ���Q�r��\������lN�Q��O@��??��{��{��r�0�����'R=+��%L�u��ڑ"�? �X����;�I����$���ǰ-=<i��[G�9�l�;�q�ʃ�!���F�����-ء�S502#C�c��e�佌����Q�$�ց���O�	R��<z� bb�{9+U/��:�lC�`<h�';T��哴V�{c�=��H◱��_Xcv꽾����}Ӑr��j�r� _��r��<"Q~�* 	^���M"�E�V�mF�[��
;V6{>��Ձ��D�M�D��K���	(�G�Ҙ�`W����`���{I��E��<����֠�ԁ�x�VY�5���?l]?g+w��c���9��^q�AV�m#{�Ho�u�/���{�{�x�$Ͱ1�ފ}<��}F�M�f�ڭJ15Oc'�� M>��z#Ru`/�H��J)3e�M��0E�ˀ�LBS�y�R��6ٗ[\J���AvH�È��2eVpN����?�����S����yʙ2�%�Ъ>�Þ<ŀz]��l|�
-
�&��(L�YF7�V�@�Qп\�:��Z4��\��ʦ���J��$7/�����",���?�L>��������WA�ڽ�1���=xu�"�ch��J	u��4�Z���Y�S'x������zn��������j^1��c`<���$*96~lձ�~�^Ehyt5P�2e%_F7���/�*5
:�I����kC�C�x����Ň���"By��B��/�gv��lQm՛!},+����ʯ���抅j�M�LU��K�]D���	���d\`0��`�����q����N���|*P����>�ߌ�W�R��N��E��3Ζ3xX�!����D����/<rߖG���X�jk��Y��y���HF^�5�I�7󢮑�8���\��è�)ɢ1k��.�-L�
��r�X��3�
�x�5Β��%ݽ:�*����L�Y�6�_Xns�S�ձR��L��v��)3��3��93$q�T�4C-�W�L�۷�U:�0μ�o�*r"�t���$���Bo�.�>O^X0�ߋ��.ۣ�KE�x=�h�̚�(�RF(.�v���n��hE��S��]ll�����^��SyA0���]��Qw�Mm�D��m���!�x����vk�Xv�[���s�OG�=x��v_�:���X\��gZkR��E�ŰzqR�t�]�h{�o�O��
�����{g�����\3h��;���r���7"~{��d�69»5~��RXn��"����Tr�JnF�y�9�Z�8�zz iE2�_'�]m��T=2���pŞ���(����s�=��}��h�I�;A
��$�=�6J0���oX���8*0����m`���_6G���I����\<v;�5(�]x O���������0�i�j��0�LW|`�({_��N%-I=gP�I ��r�U�No둴����2{"b����A1V�5��5og�Ӓ�v��(�
 NU�n���ցGr8�a����{��
!�Mk�]�8�%i�`��bS/��bz��x�0&��Ð�u����i��@��=՜p�X����&<:z ,�j�Qc=6�w�ܐ�CoY�YM�%���p2��I)RZ|'�8(1��&&���� �j��,v��$N����87�[��81vk[��c^=O��Z�#��"(m
�+��J�f�9�-��㑏��\ܡ`DyJyT�4��.i�O���-6�X�����_PB�:ɮ6`J�Zo��BN9�^�3�!b��:x����hDs�1��}�##��h�k1ytc�ɹ<�߾,����}�Y�X����
��)��9��uc�f�0�!�d�U^w�R��7�X�ə���͚N���#����M[���1��6�V1As��0�U?a3]"`���Y�B����� ���$��X䝕�}��?j�ts���v�^�\a�����_�a%]�,��W�@�I�f��U(�IB��5�*�cRyn!o�]=��fw��HG�����*��rv��!{��퀫�]��\n�TuH��uW��e�p���wb�/G0T�A���}��(n��o�O;�M�%pt>�y�Q�Y4ϰpҰ2���#��Ew!LT��h�/�2���$P�L2K�B��^����ֱ�S�=�"%���$u+
.B\7� ��<q}��+c�{��yq�q_��wn׋KUD�������A'g<�f�]��,�\��#I�Rՙuq�S�"���j*֒��'4c��=���*�*�XF ��'����-��D���bh�ڊz��y���^bŽԜ59L1�ΘP��ùߑF��ԝ��Z�q���E˘J��'T�kJ˳[0�U��c��{=l��8�I�����w���3�M����b������id�NlOռ�[�l'�&L�z7�k��p�>���8Q�Q`�D���.�.��� �$r�zo�w�\��bGxq��4�r�S�L��o��a�Ây�Fb'�|�N���8�N-g�,�Y�I���q�9�׽����&��5w�f��Y �鞞�K�\���>=R+B e�º�\oPj��$"��	�@�=�jk ��u��㫗�v5���&��ZU���2X�#�>N�!g�~��& �u�+4�<K[Aj�Yڟ�`��s�L��W�t�\��:i,X�U��u�p�f����?*��: "z�}Ҫ�Gʃ�m2⃆#C�j����(5�-b1��f���-iS9"En �0��5���c�tӁL���pk�x�μܧ�݃��2%br ���$i�S�NMn>�ؠ��G�5w)`�/X�.��jq�Ֆ{��ɬ�$	x��{�ëKT. �h�@�^�rh*z#B��y��Q�5U��L����[OK�ŋ�����
cz�ѫ��Q��L��U{�^/S��22OIGW'N���4E��r���%����V��i����{׊���U���(���
�?,GK7�_����p��\�#^\ŏ��(Lu��00vO����l�[��&��l�����s��ͷ7w�������Z�3K:ֻ{���U'o��P�(�ա��\LT�e�(��k��:l0a��h9�
�]�Y,F��LG�j���X�pQZa1��i4F���1�xKgx"���gt:�Zi��K`��9�w�d/(�T�U�l�q��5x�����A$`�-�6Ѡ v/_Z?����P��w�D��Z�W���L_��^�v�tx`��{ʄ�߲�b���p��b��ZӸtp�m�o��?I�;�|��i�(d�W��5����㚖aB��U�9��t�7N9�.�Iq�yA&�QH�R9��Hc�3_��6�bԽ�y���"�W6��죸�fq��#.�4w��u�l��t�sr?��n�.౪�����<l��m�Y	� �pc�{�:*���tG�(4�Aæ�=��U����RKt=��4�S|O�-��4��Ȩ��VJ"b��s����/l^8�\S��[	������j�e��;�pd9o>�D�N�t��]��u�v�/H�1�.���L�,^�����c��H.��)G�P�7	d��q�UFʭ8S�U4s	�m7�Ё�����7a��ps��ŻHR$@�aX����*OZh��U?qՕ�ӓ`09{RZ�u�+�,���>��t
 %j)ګ� !���7��V���^uA��bb�e	� ��5�*8�}��w�J���p�?�I�L���m�2m)
��w6�o�h	V��4mގ�o�C�Qt\�A5�@�_T��.��b�6Ak����s��^)�9�=������l�'gAL��`���=[�x�o���h\�l�	E��AJm�Ͳ�N�s��kgEޯc���RĀ�E���u�v5CT}iP;�Z��2cA�l�&W^��Ŭ���G{�:p����_���_���q��ţ|�G���[q�WL���#p�NoH<����nX�V�����K4�v��f{w�?��zq��\�R&�iy���/N�s$���:���s����q��{��:���ח�h>����Y5�ե�7-�Z�)/�`�`}yE�?���|��/�0���O�˕
endstream
endobj
12 0 obj
<</Type /Annot
/Subtype /Link
/F 4
/Border [0 0 0]
/Rect [277.09964 683.7146 377.21548 696.36353]
/A <</Type /Action
/S /URI
/URI (https://krea.ai/krea-2-use-policy)>>
/StructParent 4>>
endobj
13 0 obj
<</Type /Annot
/Subtype /Link
/F 4
/Border [0 0 0]
/Rect [368.85269 256.60425 468.96854 269.25317]
/A <</Type /Action
/S /URI
/URI (https://krea.ai/krea-2-use-policy)>>
/StructParent 5>>
endobj
14 0 obj
<</Filter /FlateDecode
/Length 11982>> stream
x��}ۮd�q�{E=`0��@6IÀ�G�,Ȳ ���0����u���vFUf�j6e�A�9:��qY���)���S:U�����??@��������'����������?}���������~_���O����O�s��6=�"ʸ���������X�[ki���<ه����C��������)�����w2qmt���
Rn9�~���7)%������O�i�b��4h���j:!�X/X��֋��*o�\u��z�YR������V��M��(����;���13���ڨY�1M���ݼׇ����o�������N���w�<wKOX��'�v�4j%����ʐY��[��l�j�T��Oo?�O���2�FX�v>�>SMVȚ�� �� 2H![{O����?����	�h���'\�?��q�Mʉr��E��������/Q���ߠ���4���nV\�,��	k�I���Ȩ�t��@M9l`�HjH�myn�i��l%��;�7�[F���B/6YN����ߗ�IZ[	�
��;ok+��@�uw����(�=��_��w�)��^iд<p�E�$��M����o?^>x�,0�ޞ��<����_���|+0%{��Yv3-B���t�"}�iѵ
y_[9/zM�B��R�?��Ϟ@�)���V�/�Ǖq�
����\!HTk�����ՠ�Ih`ΧE�$�T�gN�;K lE���}t�B��q�nSJ�u���ލ�4zD�`�-n9Qp���[��<4@�X�<���ԇR�ƍ�d���ۤ��w�!~p$;�g鬚�!����r�j�ܛo�zK���6XN�R����`�Ew	݋�,uA�ƍI$��p��0��u3#:����m\3�-p�\9n��p�;0��`${$�'������zQ/vw��b�=9���]����(B�,ܰ�Q��
����6�����	�zP�֒��T(Q�����/Z�,{�ZGK++� %�%l�\��l|o�/[���N��^I�*v���Y[��K�w޹���Q��9by`J�<NFH-�Z{�������g��F�N����f��t��֫o����?�����������_�o~���ik�7�9Y'�{�(ga�wH~����m��y�|S߬��o?/J�]���MjQ�_��+[ڻ׆�9�ā���,]�~p�˽�=W�ms�vSM����oS ���B�����^D����i��~נ+��dHMj��)�Ek���[�N�����]_�-�;8���h����<mrC.�;��R<�$%k���K�k�R�v(h�o�A�R���]j����vuTU@2w�|���Ԗo#i��0W֡c<?hhv4L
X�s�o�B��=WG�j���-I@���j���%��C�&�7���s�SQ����W��e��׸5ȅK�Iw�ښề2HD��M*�d�nqo	���9�?�-�UV��^D'���v���^�R[\�3�C'�*�v��K�5�541<t�zn�(d�Rt��7��c7|���v��,��Rz��|;��!U�����E�T
����K��1�O�m�Ak�^;�C\���q�{�ua���)�u�����aN��Z7Y����J$Ij����V�@L�-���Ҡ�\_��������� Y;[$��������O��]Fnw*
```

### Model card: License section (verbatim)

```text
Krea Noct is a derivative of Krea 2 and follows the Krea 2 Community License (`LICENSE.pdf`). The model itself may not be sold. Don't use it on real people; every character must be an adult.

中文：Krea 2 写实无审查融合模型，无需绕过 LoRA，也能画动漫与插画。8 步、cfg 1、euler/simple、1024×1536。int8 convrot 需 12G 显存；8G 显存请在 Civitai 页面下载 int4 版本。
```

## Family `huggyllama/llama`

- Representative repo: https://huggingface.co/huggyllama/llama-7b (86,737 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

### `LICENSE` (verbatim)
Source: https://huggingface.co/huggyllama/llama-7b/blob/main/LICENSE

```text
LLaMA LICENSE AGREEMENT
This License Agreement (as may be amended in accordance with this License Agreement, “License”), between you, or your employer or other entity (if you are entering into this agreement on behalf of your employer or other entity) (“Licensee” or “you”) and Meta Platforms, Inc. (“Meta” or “we”) applies to your use of any computer program, algorithm, source code, object code, or software that is made available by Meta under this License (“Software”) and any specifications, manuals, documentation, and other written information provided by Meta related to the Software (“Documentation”).

By clicking “I Accept” below or by using the Software, you agree to the terms of this License. If you do not agree to this License, then you do not have any rights to use the Software or Documentation (collectively, the “Software Products”), and you must immediately cease using the Software Products. If you are agreeing to be bound by the terms of this License on behalf of your employer or other entity, you represent and warrant to Meta that you have full legal authority to bind your employer or such entity to this License. If you do not have the requisite authority, you may not accept the License or access the Software Products on behalf of your employer or other entity.



LICENSE GRANT

a. Subject to your compliance with the Documentation and Sections 2, 3, and 5, Meta grants you a non-exclusive, worldwide, non-transferable, non-sublicensable, revocable, royalty free and limited license under Meta’s copyright interests to reproduce, distribute, and create derivative works of the Software solely for your non-commercial research purposes. The foregoing license is personal to you, and you may not assign or sublicense this License or any other rights or obligations under this License without Meta’s prior written consent; any such assignment or sublicense will be void and will automatically and immediately terminate this License.

b. You may make a reasonable number of copies of the Documentation solely for use in connection with the license to the Software granted above.

c. The grant of rights expressly set forth in this Section 1 (License Grant) are the complete grant of rights to you in the Software Products, and no other licenses are granted, whether by waiver, estoppel, implication, equity or otherwise. Meta and its licensors reserve all rights not expressly granted by this License.


RESTRICTIONS

You will not, and will not permit, assist or cause any third party to:

a. use, modify, copy, reproduce, create derivative works of, or distribute the Software Products (or any derivative works thereof, works incorporating the Software Products, or any data produced by the Software), in whole or in part, for (i) any commercial or production purposes, (ii) military purposes or in the service of nuclear technology, (iii) purposes of surveillance, including any research or development relating to surveillance, (iv) biometric processing, (v) in any manner that infringes, misappropriates, or otherwise violates any third-party rights, or (vi) in any manner that violates any applicable law, including accessing the Software Products from an embargoed country as prohibited by the U.S. government, and violating any privacy or security laws, rules, regulations, directives, or governmental requirements (including the General Data Privacy Regulation (Regulation (EU) 2016/679), the California Consumer Privacy Act, and any and all laws governing the processing of biometric information), as well as all amendments and successor laws to any of the foregoing;

b. alter or remove copyright and other proprietary notices which appear on or in the Software Products;

c. utilize any equipment, device, software, or other means to circumvent or remove any security or protection used by Meta in connection with the Software, or to circumvent or remove any usage restrictions, or to enable functionality disabled by Meta; or

d. offer or impose any terms on the Software Products that alter, restrict, or are inconsistent with the terms of this License.


ATTRIBUTION

Together with any copies of the Software Products (as well as derivative works thereof or works incorporating the Software Products) that you distribute, you must provide (i) a copy of this License, and (ii) the following attribution notice: “LLaMA is licensed under the LLaMA license, Copyright (c) Meta Platforms, Inc. All Rights Reserved.”


DISCLAIMERS

THE SOFTWARE PRODUCTS ARE PROVIDED “AS IS” and “WITH ALL FAULTS” WITH NO WARRANTY OF ANY KIND, EXPRESS OR IMPLIED. META EXPRESSLY DISCLAIMS ALL REPRESENTATIONS AND WARRANTIES, EXPRESS OR IMPLIED, WHETHER BY STATUTE, CUSTOM, USAGE OR OTHERWISE AS TO ANY MATTERS RELATED TO THE SOFTWARE PRODUCTS, INCLUDING BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE, TITLE, SATISFACTORY QUALITY, OR NON-INFRINGEMENT. META MAKES NO WARRANTIES OR REPRESENTATIONS THAT THE SOFTWARE PRODUCTS WILL BE ERROR FREE OR FREE OF VIRUSES OR OTHER HARMFUL COMPONENTS, OR PRODUCE ANY PARTICULAR RESULTS.


LIMITATION OF LIABILITY

TO THE FULLEST EXTENT PERMITTED BY LAW, IN NO EVENT WILL META BE LIABLE TO YOU (A) UNDER ANY THEORY OF LIABILITY, WHETHER BASED IN CONTRACT, TORT, NEGLIGENCE, STRICT LIABILITY, WARRANTY, OR OTHERWISE UNDER THIS LICENSE, OR (B) FOR ANY INDIRECT, CONSEQUENTIAL, EXEMPLARY, INCIDENTAL, PUNITIVE OR SPECIAL DAMAGES OR LOST PROFITS, EVEN IF META HAS BEEN ADVISED OF THE POSSIBILITY OF SUCH DAMAGES. THE SOFTWARE PRODUCTS, THEIR CONSTITUENT COMPONENTS, AND ANY OUTPUT (COLLECTIVELY, “SOFTWARE MATERIALS”) ARE NOT DESIGNED OR INTENDED FOR USE IN ANY APPLICATION OR SITUATION WHERE FAILURE OR FAULT OF THE SOFTWARE MATERIALS COULD REASONABLY BE ANTICIPATED TO LEAD TO SERIOUS INJURY OF ANY PERSON, INCLUDING POTENTIAL DISCRIMINATION OR VIOLATION OF AN INDIVIDUAL’S PRIVACY RIGHTS, OR TO SEVERE PHYSICAL, PROPERTY, OR ENVIRONMENTAL DAMAGE (EACH, A “HIGH-RISK USE”). IF YOU ELECT TO USE ANY OF THE SOFTWARE MATERIALS FOR A HIGH-RISK USE, YOU DO SO AT YOUR OWN RISK. YOU AGREE TO DESIGN AND IMPLEMENT APPROPRIATE DECISION-MAKING AND RISK-MITIGATION PROCEDURES AND POLICIES IN CONNECTION WITH A HIGH-RISK USE SUCH THAT EVEN IF THERE IS A FAILURE OR FAULT IN ANY OF THE SOFTWARE MATERIALS, THE SAFETY OF PERSONS OR PROPERTY AFFECTED BY THE ACTIVITY STAYS AT A LEVEL THAT IS REASONABLE, APPROPRIATE, AND LAWFUL FOR THE FIELD OF THE HIGH-RISK USE.


INDEMNIFICATION

You will indemnify, defend and hold harmless Meta and our subsidiaries and affiliates, and each of our respective shareholders, directors, officers, employees, agents, successors, and assigns (collectively, the “Meta Parties”) from and against any losses, liabilities, damages, fines, penalties, and expenses (including reasonable attorneys’ fees) incurred by any Meta Party in connection with any claim, demand, allegation, lawsuit, proceeding, or investigation (collectively, “Claims”) arising out of or related to: (a) your access to or use of the Software Products (as well as any results or data generated from such access or use), including any High-Risk Use (defined below); (b) your violation of this License; or (c) your violation, misappropriation or infringement of any rights of another (including intellectual property or other proprietary rights and privacy rights). You will promptly notify the Meta Parties of any such Claims, and cooperate with Meta Parties in defending such Claims. You will also grant the Meta Parties sole control of the defense or settlement, at Meta’s sole option, of any Claims. This indemnity is in addition to, and not in lieu of, any other indemnities or remedies set forth in a written agreement between you and Meta or the other Meta Parties.


TERMINATION; SURVIVAL

a. This License will automatically terminate upon any breach by you of the terms of this License.

b. We may terminate this License, in whole or in part, at any time upon notice (including electronic) to you.

c. The following sections survive termination of this License: 2 (Restrictions), 3 (Attribution), 4 (Disclaimers), 5 (Limitation on Liability), 6 (Indemnification) 7 (Termination; Survival), 8 (Third Party Materials), 9 (Trademarks), 10 (Applicable Law; Dispute Resolution), and 11 (Miscellaneous).


THIRD PARTY MATERIALS

The Software Products may contain third-party software or other components (including free and open source software) (all of the foregoing, “Third Party Materials”), which are subject to the license terms of the respective third-party licensors. Your dealings or correspondence with third parties and your use of or interaction with any Third Party Materials are solely between you and the third party. Meta does not control or endorse, and makes no representations or warranties regarding, any Third Party Materials, and your access to and use of such Third Party Materials are at your own risk.


TRADEMARKS

Licensee has not been granted any trademark license as part of this License and may not use any name or mark associated with Meta without the prior written permission of Meta, except to the extent necessary to make the reference required by the “ATTRIBUTION” section of this Agreement.


APPLICABLE LAW; DISPUTE RESOLUTION

This License will be governed and construed under the laws of the State of California without regard to conflicts of law provisions. Any suit or proceeding arising out of or relating to this License will be brought in the federal or state courts, as applicable, in San Mateo County, California, and each party irrevocably submits to the jurisdiction and venue of such courts.


MISCELLANEOUS

If any provision or part of a provision of this License is unlawful, void or unenforceable, that provision or part of the provision is deemed severed from this License, and will not affect the validity and enforceability of any remaining provisions. The failure of Meta to exercise or enforce any right or provision of this License will not operate as a waiver of such right or provision. This License does not confer any third-party beneficiary rights upon any other person or entity. This License, together with the Documentation, contains the entire understanding between you and Meta regarding the subject matter of this License, and supersedes all other written or oral agreements and understandings between you and Meta regarding such subject matter. No change or addition to any provision of this License will be binding unless it is in writing and signed by an authorized representative of both you and Meta.

```

## Family `rizvandwiki/gender-classification`

- Representative repo: https://huggingface.co/rizvandwiki/gender-classification (86,575 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `krea/krea-2-turbo`

- Representative repo: https://huggingface.co/krea/Krea-2-Turbo (85,567 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: https://cdn.jsdelivr.net/gh/krea-ai/krea-2@db3984fbc6e13b34c0064990fc2d95ac64d00058/assets/hf_samples/LICENSE.pdf
- Gated: yes

### `LICENSE.pdf`: NOT FETCHED (gated or missing; set HF_TOKEN and accept the terms)
Link: https://huggingface.co/krea/Krea-2-Turbo/blob/main/LICENSE.pdf

### Model card: License section (verbatim)

```text
Krea does not claim copyright or other intellectual property rights over content generated by users of this model. Users are solely responsible for their outputs and any subsequent use of those outputs. As with other generative tools, the nature of a user's inputs influences the outputs produced, and prompts may produce images that implicate third-party rights. Users are solely responsible for assessing and addressing those risks. See the Krea 2 Community License for more information.
```

## Family `fastvideo/fastvideo-fasth3-4-step`

- Representative repo: https://huggingface.co/FastVideo/FastVideo-FastH3-4-step-Preview-v1-VSA-DataFree (85,302 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: LICENSE
- Gated: no

### `LICENSE` (verbatim)
Source: https://huggingface.co/FastVideo/FastVideo-FastH3-4-step-Preview-v1-VSA-DataFree/blob/main/LICENSE

```text
MiniMax H3 COMMUNITY LICENSE AGREEMENT
MiniMax H3 release date/License date: August 2, 2026.
The scope of this License Agreement (this “Agreement”) is expressly limited to the “Applicable Territory” as defined below.
By clicking to accept, or by using, reproducing, modifying, distributing, running, or displaying any portion or element of the MiniMax H3 Works (including through any Hosted Services) in any manner, you acknowledge and accept the terms of this Agreement, and this Agreement shall take immediate effect upon the occurrence of such act.
I.  Definitions
1. “Acceptable Use Policy” means the policy published by MiniMax in Exhibit A.
2. “Agreement” means the terms and conditions set forth herein that govern the use, reproduction, distribution, modification, running, and display of the MiniMax H3 Works or any portion or element thereof.
3. “Applicable Territory” means worldwide, excluding the Excluded Territories.
4. “Documentation” means the specifications, manuals, and documentation concerning MiniMax H3 that are publicly released by MiniMax.
5. “Excluded Territories” means the European Union, the United Kingdom, the Republic of Korea and the United States of America.  
6. “MiniMax H3” means the video generation model, together with its software and algorithms, including trained model weights, parameters (including optimizer states), machine-learning model code, inference-supporting code, and other elements thereof made publicly available by Us, as released at https://huggingface.co/MiniMaxAI/MiniMax-H3.
7. “MiniMax H3 Works” means (i) the Materials, (ii) the Model Derivatives, and (iii) all derivatives thereof.
8. “Hosted Services” means hosted services provided via application programming interfaces (APIs), web access, or any other electronic or remote means.
9. “Licensee,” “you,” or “your” means the natural or legal person exercising rights and/or using the MiniMax H3 Works for any purpose in any field of use under this Agreement.
10. “Materials” means, collectively, MiniMax H3 and the Documentation (and any portion thereof), in each case as made available by MiniMax under this Agreement and proprietary to MiniMax.
11. “Model Derivatives” means all of the following: (i) any modification of MiniMax H3 or any Model Derivative thereof; (ii) any work based on MiniMax H3 or any Model Derivative thereof; or (iii) any other machine learning model created by transferring the patterns of the weights, parameters, operational patterns, or Outputs of MiniMax H3 or any Model Derivative thereof to another model, such that the latter model exhibits behavior similar to MiniMax H3 or its Model Derivatives, including by distillation methods, methods using intermediate data representations, or methods based on training using synthetic-data Outputs generated by MiniMax H3 or its Model Derivatives. For the avoidance of doubt, Outputs are not deemed Model Derivatives.
12. “Output” means any result of operating or otherwise using MiniMax H3 or any Model Derivatives (including through Hosted Services).
13. “Third Party” means any natural or legal person that is not under common control with us or with you.
14. “Including” means “including but not limited to.”
15. “We,” “Us”  or  “MiniMax” means Nanonoble Pte. Ltd..
II.  Grant of Rights
Solely within the Applicable Territory, we grant you a non-exclusive, non-transferable, royalty-free, limited license to use, reproduce, distribute, create derivative works (including Model Derivatives), and modify the Materials in accordance with the terms of this Agreement and the Acceptable Use Policy, based on the intellectual property and other rights owned by MiniMax that are embodied in or used by the Materials. You shall not violate (or encourage or permit any person to violate) any term of this Agreement or the Acceptable Use Policy.
We will continuously evaluate the applicable laws, regulations and compliance requirements for the Excluded Territories. In the meantime, should any person in such Excluded Territories be interested in deploying our models, you are welcome to contact us about obtaining a license, which will be granted based on robust controls and guardrails for purposes of complying with the laws, regulations and compliance requirements of the Excluded Territories.
III.  Distribution and Redistribution
Subject to and conditioned on your continuing compliance with this Agreement, including its territorial restrictions and the Acceptable Use Policy, and solely within the Applicable Territory, you may distribute or make available the MiniMax H3 Works to Third Parties within the Applicable Territory; provided, that all of the following conditions are met:
1. You must provide a copy of this Agreement to all such Third Parties who receive the MiniMax H3 Works or use your products or services related thereto;
2. You must cause any modified files to carry prominent notices stating that you have modified such files;
3. You are encouraged to:
  a. display a notice on any product or service developed using MiniMax H3 indicating that the product or service is “Powered by MiniMax H3”; 
  b. add an AI-generation identifier to files produced using generative AI models including MiniMax H3; and
  c. publish at least one technical blog post or a public statement describing your experience using MiniMax H3 Works;
4. All distributions to Third Parties (other than through Hosted Services) must be accompanied by a “NOTICE” text file containing the following notice:
  “MiniMax H3 is licensed under the MiniMax H3 Community License Agreement, Copyright © 2026 MiniMax. All Rights Reserved.”
You may add your own copyright notices on your modifications; except as provided in this Section and in Section V, however, you may not impose additional or different terms and conditions on the use, reproduction, or distribution of your modifications or of any aggregate Model Derivatives, and your use, reproduction, modification, distribution, running, and display of the work must otherwise comply with the terms and conditions of this Agreement (including the provisions concerning the Applicable Territory). If you receive the MiniMax H3 Works from a Licensee as part of an integrated end-user product, the provisions of Section III of this Agreement do not apply to you, but Section V and Exhibit A remain applicable.
IV.  Additional Commercial Terms
1. You shall obtain a separate, prior written authorization from MiniMax by contacting api@minimax.io with the subject line “MiniMax H3 licensing - authorization request”, if your commercial products and services generate more than 20 million US dollars (or equivalent in other currencies) in yearly revenue.
2. You shall prominently display “MiniMax H3”on the user interface of commercial product or service that uses MiniMax H3 or MiniMax H3 Works.
V. Use Restrictions
1. Your use of the MiniMax H3 Works must comply with applicable laws and regulations (including trade-compliance laws and regulations) and must comply with the Acceptable Use Policy for the MiniMax H3 Works, which is incorporated into this Agreement by reference. 
2. Before providing access to the MiniMax H3 Works or any product, service, or Hosted Service incorporating them, you must bind each recipient or user to enforceable terms at least as protective as the use restrictions in this Section V and Exhibit A, and you must notify each recipient or user that those restrictions apply.
3. You may not use the MiniMax H3 Works or any of their Outputs or results to improve any other artificial intelligence model (other than MiniMax H3 or its Model Derivatives).
4. You may not use, reproduce, modify, distribute, or display the MiniMax H3 Works or any of their Outputs or results outside the Applicable Territory. Any such use outside the Applicable Territory is not authorized by this Agreement.
5. If you provide or make available to any Third Party a product, service, or Hosted Service that permits the generation of Outputs using MiniMax H3 or any Model Derivative, you must, before making that product or service available and throughout its operation, implement, maintain, test, and periodically review reasonable and proportionate technical and organizational safeguards designed to prevent and mitigate access, uses, and Outputs that violate this Section V or Exhibit A, including uses or Outputs that infringe, misappropriate, or otherwise violate any Third Party’s intellectual-property or other rights. You must not knowingly disable, materially weaken, or permit the circumvention of those safeguards. You must maintain a reasonably accessible mechanism for reporting suspected violations. Upon receiving a good-faith report or otherwise obtaining actual knowledge of a violation, you must promptly investigate and take reasonable steps within your control to stop or mitigate the violation, including removing or disabling access to offending content or services and suspending or terminating repeat violators where appropriate. You are responsible for implementing and enforcing these requirements with respect to your products, services, systems, users, and downstream recipients.
VI.  Intellectual Property
1. Subject to MiniMax’s rights in the MiniMax H3 Works (and the intellectual property therein), and to your compliance with the terms and conditions of this Agreement, as between you and MiniMax, you will own the derivative works and modifications of the Materials that you have created or had created, as well as any Model Derivatives.
2. Except for the limited license expressly granted in this paragraph, no trademark license is granted under this Agreement; with respect to MiniMax H3 Works, the Licensee may not use any name or mark owned by or associated with MiniMax or any of its affiliates, except as reasonably and customarily necessary to describe and distribute the MiniMax H3 Works. MiniMax hereby grants you a license to use the “MiniMax H3” mark (the “Mark”) within the Applicable Territory solely for the purpose of complying with Section III.3; provided, that you comply with all applicable trademark-protection laws. All goodwill arising from your use of the Mark shall inure to the benefit of MiniMax.
3. If you bring or assert any suit or other legal proceeding (including a cross-claim or counterclaim in any action) against us or any other natural or legal person alleging that the Materials, any Output, or any portion of the foregoing infringes any intellectual property right or other right owned by you or for which you can obtain a license, all licenses granted to you under this Agreement will terminate as of the date such suit or proceeding is filed. You shall defend, indemnify, and hold us harmless against any Third-Party claim arising out of or related to the use or distribution of the MiniMax H3 Works by you or by any Third Party.
4. MiniMax claims no rights over the Outputs you generate. You and your users are entirely responsible for the Outputs and any subsequent use thereof.
VII.  Disclaimers and Limitations of Liability
1. We have no obligation to support, update, provide training for, or develop any further version of the MiniMax H3 Works, or to grant any license with respect thereto.
2. UNLESS AND ONLY TO THE EXTENT REQUIRED BY APPLICABLE LAW, THE MINIMAX H3 WORKS AND ANY OUTPUT AND RESULTS THEREFROM ARE PROVIDED “AS IS” WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES OF ANY KIND INCLUDING ANY WARRANTIES OF TITLE, MERCHANTABILITY, NONINFRINGEMENT, COURSE OF DEALING, USAGE OF TRADE, OR FITNESS FOR A PARTICULAR PURPOSE. YOU ARE SOLELY RESPONSIBLE FOR DETERMINING THE APPROPRIATENESS OF USING, REPRODUCING, MODIFYING, PERFORMING, DISPLAYING OR DISTRIBUTING ANY OF THE MINIMAX H3 WORKS OR OUTPUTS AND ASSUME ANY AND ALL RISKS ASSOCIATED WITH YOUR OR A THIRD PARTY’S USE OR DISTRIBUTION OF ANY OF THE MINIMAX H3 WORKS OR OUTPUTS AND YOUR EXERCISE OF RIGHTS AND PERMISSIONS UNDER THIS AGREEMENT.
3. TO THE FULLEST EXTENT PERMITTED BY APPLICABLE LAW, IN NO EVENT SHALL MINIMAX OR ITS AFFILIATES BE LIABLE UNDER ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, TORT, NEGLIGENCE, PRODUCTS LIABILITY, OR OTHERWISE, FOR ANY DAMAGES, INCLUDING ANY DIRECT, INDIRECT, SPECIAL, INCIDENTAL, EXEMPLARY, CONSEQUENTIAL OR PUNITIVE DAMAGES, OR LOST PROFITS OF ANY KIND ARISING FROM THIS AGREEMENT OR RELATED TO ANY OF THE MINIMAX H3 WORKS OR OUTPUTS, EVEN IF MINIMAX OR ITS AFFILIATES HAVE BEEN ADVISED OF THE POSSIBILITY OF ANY OF THE FOREGOING.
VIII.  Term and Termination
1. This Agreement is effective from the moment you accept this Agreement or begin accessing the Materials, and, subject to your compliance with its terms and conditions, will remain in effect until terminated as provided herein.
2. If you breach any term or condition of this Agreement, we have the right to terminate this Agreement. Upon termination, you must immediately cease accessing, using, and distributing the MiniMax H3 Works; delete or destroy all copies within your possession or control; and notify each downstream recipient that your authorization has ended. The obligations in the preceding sentence and Sections VI.1, VI.3, VII, and IX survive termination.
IX.  Governing Law and Jurisdiction
1. This Agreement, and any dispute arising out of or related to this Agreement, shall be governed by the laws of the Hong Kong Special Administrative Region of the People’s Republic of China, without regard to its conflict-of-laws rules. The United Nations Convention on Contracts for the International Sale of Goods does not apply to this Agreement.
2. Any dispute arising out of or related to this Agreement shall be subject to the exclusive jurisdiction of the courts of the Hong Kong Special Administrative Region of the People’s Republic of China with competent jurisdiction. Both MiniMax and the Licensee hereby consent to the exclusive jurisdiction of such courts for any such dispute.
Additional Note: Please note that the encoder of MiniMax H3 uses Qwen3-VL-32B, which is licensed under Apache 2.0 License: https://github.com/QwenLM/Qwen3-VL/blob/main/LICENSE.

Exhibit A — Acceptable Use Policy
MiniMax reserves the right to update this Acceptable Use Policy from time to time. 
Last revised: August 2, 2026.
MiniMax is committed to promoting the safe and fair use of its tools and features, including MiniMax H3. You agree not to use MiniMax H3, any Model Derivatives, or any Output in any of the following ways:
1. Use outside the Applicable Territory;
2. Use in any manner that violates any applicable national, federal, state, local, or international law, regulation, or other legal requirement, or that infringes, misappropriates, or otherwise violates any Third Party’s intellectual-property or other proprietary rights, including through unauthorized reproduction, distribution, public display, public performance, or creation of derivative works;
3. Use in any manner that may harm yourself or others;
4. Use to repurpose or distribute the Outputs of MiniMax H3 or any Model Derivatives in order to harm yourself or others;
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

