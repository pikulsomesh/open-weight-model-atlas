# License batch 70 (2026-12-18)

> For each model family below, classify into tiers A-E per 03_license_tiers.md (strict policy: debatable cases take the more conservative tier with a treatment_note). For each, output YAML: family, license_name, tier, conditions (list: mau_cap, attribution, naming_restriction, aup, maas_restriction, region_exclusion, output_use_restriction, copyleft_scope, non_commercial), the verbatim clause (<= 2 sentences) driving each condition, effective use-case verdicts (internal_tool, saas, on_device, finetune_redistribute, api_resale: allowed / conditional / prohibited / unclear), treatment_note, and confidence. Mark anything ambiguous E.

## Family `kkonjeong/wav2vec2`

- Representative repo: https://huggingface.co/Kkonjeong/wav2vec2-base-korean (6,902 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `lykon/dreamshaper-xl-turbo`

- Representative repo: https://huggingface.co/Lykon/dreamshaper-xl-turbo (6,891 downloads)
- Other repos: none
- HF license tags in family: openrail++
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `facebook/mask2former-swin-tiny-ade-semantic`

- Representative repo: https://huggingface.co/facebook/mask2former-swin-tiny-ade-semantic (6,877 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `shenzhi-wang/llama3.1`

- Representative repo: https://huggingface.co/shenzhi-wang/Llama3.1-8B-Chinese-Chat (6,838 downloads)
- Other repos: none
- HF license tags in family: llama3.1
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `joker141/bunny-h3-conditioning-bridge`

- Representative repo: https://huggingface.co/JOKER141/BUNNY_H3_Conditioning_Bridge (6,780 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/LICENSE
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `ai-sage/gigachat4`

- Representative repo: https://huggingface.co/ai-sage/GigaChat4-37B-A4B-bf16 (2,832 downloads)
- Other repos: ai-sage/GigaChat4-37B-A4B-base, ai-sage/GigaChat4-708B-A41B-bf16, ai-sage/GigaChat4-708B-A41B-base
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

## Family `tiiuae/falcon-h1-tiny-r`

- Representative repo: https://huggingface.co/tiiuae/Falcon-H1-Tiny-R-0.6B (2,407 downloads)
- Other repos: tiiuae/Falcon-H1-Tiny-R-90M, tiiuae/Falcon-H1-Tiny-R-0.6B-pre-GRPO
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: https://falconllm.tii.ae/falcon-terms-and-conditions.html
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `bigcode/gpt-bigcode-santacoder`

- Representative repo: https://huggingface.co/bigcode/gpt_bigcode-santacoder (6,687 downloads)
- Other repos: none
- HF license tags in family: openrail
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

### Model card: License section (verbatim)

```text
The model is licenses under the CodeML Open RAIL-M v0.1 license. You can find the full license [here](https://huggingface.co/spaces/bigcode/license).
```

## Family `kyutai/hibiki-zero`

- Representative repo: https://huggingface.co/kyutai/hibiki-zero-3b-pytorch-bf16 (6,651 downloads)
- Other repos: none
- HF license tags in family: (none)
- Current atlas tier (pre-audit): E
- Card license_link: none
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

## Family `seesee21/anisee`

- Representative repo: https://huggingface.co/SeeSee21/AniSee (6,644 downloads)
- Other repos: none
- HF license tags in family: other
- Current atlas tier (pre-audit): E
- Card license_link: https://huggingface.co/circlestone-labs/Anima/blob/main/LICENSE.md
- Gated: no

_No LICENSE / USE_POLICY / NOTICE file in the repo root._

