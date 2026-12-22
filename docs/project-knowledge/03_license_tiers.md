# 03 · License tiers

**Status:** v0.2.0, signed off by the owner 2026-11-30. Frozen: later changes go through the changelog below. Machine-readable twin: [`config/license_rules.yaml`](../../config/license_rules.yaml).

> **Not legal advice.** Tiers are a navigation aid for readers. They summarize our reading of a license's text and always link to the clause that drives the decision. Deployers must read the license themselves and consult counsel for their situation.

## The five tiers

| Tier | Name | One-line test | Typical licenses (examples, to be confirmed in the Phase 4 audit) |
|---|---|---|---|
| **A** | Permissive commercial | Commercial use, modification and redistribution allowed; only obligations are notice/attribution retention and (for Apache-2.0) patent/NOTICE terms. | MIT, Apache-2.0, BSD-2-Clause, BSD-3-Clause, CC0-1.0 |
| **B** | Commercial with conditions | Commercial use allowed, but with at least one extra condition: user/MAU cap, naming or "built with" requirements, an acceptable-use policy, model-as-a-service restrictions, regional exclusions, or restrictions on using outputs to train other models. | CC-BY-4.0\* (strict policy); OpenRAIL-M family (use-based restrictions); bespoke community licenses of major model families (e.g. Llama, Gemma) — UNVERIFIED until audited |
| **C** | Copyleft | Commercial use allowed, but derivatives (weights, and possibly software or services that incorporate them) must be released under the same license. | GPL-3.0, AGPL-3.0, CC-BY-SA-4.0 |
| **D** | Research / non-commercial | Commercial use prohibited, or use limited to research/evaluation. | CC-BY-NC-4.0, CC-BY-NC-SA-4.0, bespoke research licenses |
| **E** | Unclear / needs review | License missing, contradictory, ambiguous, or bespoke and not yet audited. | HF tag `other` or `unknown`; card says one license and repo files another |

## Decision procedure

Apply in order. The first rule that fires sets the tier. The clause that fires it is quoted (≤ 2 sentences) in `curated/license_audit.yaml`.

1. **Identifiable?** Is there exactly one license text that governs the weights (license file, card metadata and card prose agree)? If **no** → **E**.
2. **Non-commercial?** Does any clause prohibit commercial use or limit use to research/evaluation/personal use? If **yes** → **D** (also add condition `non_commercial`). D outranks C: a non-commercial share-alike license is D.
3. **Copyleft?** Must derivatives of the weights (fine-tunes, merges, quantizations) be released under the same terms, or must source/weights be offered to network users? If **yes** → **C** (condition `copyleft_scope`, with the scope quoted: weights only, weights + code, network use).
4. **Extra conditions?** Does any of these apply: MAU or revenue cap (`mau_cap`); naming/branding/"built with" requirement beyond notice retention (`naming_restriction`); acceptable-use or use-based restrictions (`aup`); hosting/MaaS restriction (`maas_restriction`); territory exclusion (`region_exclusion`); restrictions on using outputs, e.g. to train other models (`output_use_restriction`); registration with the publisher before commercial use (`registration`)? If **yes** → **B**.
5. **Permissive.** Otherwise → **A**. Plain notice/attribution retention (MIT, Apache-2.0) stays A and is recorded as condition `attribution` for information only.

**Ambiguity rule:** if any step cannot be answered from the text with confidence, stop and assign **E**, recording the open question. E is a work queue, not a verdict.

**Inheritance rule:** a quantized repackage or fine-tune inherits the most restrictive license in its lineage unless its own license text says otherwise and that is permissible under the parent license. If the repackager's tag disagrees with the parent's license, the record is E until audited (strict policy, below).

## Strict policy for edge cases (marked \* on the site)

Owner decision, 2026-11-30: where a case is debatable, the atlas takes the **more conservative tier** and says so. Every such record carries a `license_treatment_note`, and the site shows an asterisk next to the tier: "\* how the atlas treats this". This is a statement of our method, not a legal reading.

| Edge case | Atlas treatment |
|---|---|
| CC-BY-4.0 on weights | **B\*** — Creative Commons licenses were not written for model weights or software, so the atlas classifies them conservatively. |
| OpenRAIL-style use restrictions | **B\*** (`aup`) — restrictions travel to downstream users, but commercial use is allowed. |
| Output-use restrictions (e.g. no training other models on outputs) | at least **B\*** (`output_use_restriction`). |
| Community quant whose license tag differs from the original | **E\*** until reviewed; no automatic inheritance. |
| Gated download (accept terms / share contact info) | No tier change; flagged with `gated_access: true`. |

## Questions a deployer must answer, per tier

| Tier | Questions |
|---|---|
| A | Am I keeping the license and NOTICE/attribution text with redistributed weights? (Apache-2.0) Am I making patent claims that would terminate the patent grant? |
| B | Am I over the user/MAU or revenue threshold? Does my product name or UI need the required attribution? Is my use case on the acceptable-use prohibited list? Am I offering the model itself as a hosted service? Am I in, or serving, an excluded region? Am I using outputs to train another model? |
| C | Will I distribute fine-tuned or merged weights, and if so am I releasing them under the same license? Does the license reach network/SaaS use (AGPL-style)? Does it reach my application code? |
| D | Is my use genuinely non-commercial research? Would publishing a demo, consulting, or internal business use count as commercial under this text? |
| E | What exactly is unclear? Who is the licensor and can they be asked? Is there an alternative model in A–C? |

## Use cases the site filters on

| Use case id | Meaning |
|---|---|
| `internal_tool` | Used inside an organization by its own staff; not exposed to outside users; weights not redistributed. |
| `saas` | Powers a product or feature used by outside users over a network; weights stay on our servers. |
| `on_device` | Weights shipped inside an app that runs on the end user's device (distribution of weights). |
| `finetune_redistribute` | Fine-tune, merge or quantize the weights and publish the result. |
| `api_resale` | Offer the model itself as an API/model-as-a-service to third parties. |

Verdicts per use case: `allowed`, `conditional` (allowed if the listed conditions are met), `prohibited`, `unclear`.

### Default verdicts by tier (overridden per family by the audit)

| Tier | internal_tool | saas | on_device | finetune_redistribute | api_resale |
|---|---|---|---|---|---|
| A | allowed | allowed | allowed | allowed | allowed |
| B | conditional | conditional | conditional | conditional | conditional |
| C | allowed | conditional | conditional | conditional | conditional |
| D | prohibited (unless research) | prohibited | prohibited | conditional (non-commercial only) | prohibited |
| E | unclear | unclear | unclear | unclear | unclear |

Notes: C defaults are `conditional` because obligations attach on distribution (and for AGPL-style text, on network use). D `internal_tool` is shown as prohibited on the site because commercial internal use is the common case; the drawer explains the research exception.

## Changelog

- 2026-11-30 · v0.1.0 · First draft.
- 2026-11-30 · v0.2.0 · Owner sign-off: strict policy with asterisk notes; CC-BY-4.0 moved A → B\*; `gated_access` flag added.
