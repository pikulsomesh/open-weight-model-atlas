# 05 · Normalization

**Status:** v0.2.0 (+ v0.3.0 edge reference, 2026-11-30), signed off by the owner 2026-11-30. Frozen: later changes go through the changelog below. Implemented by `pipeline/normalize.py` (method id `ratio_v1`). Numbers in examples below are arithmetic illustrations, not model results.

## Goal

Give every record a 0–100 score per sub-area that answers one question: **"How close is this model to the best open-weight model in this sub-area, on this sub-area's primary metrics?"** 100 = matches the best open-weight model; scores are only comparable within a sub-area.

Raw values, the reference model and its date are always published next to the score.

## 1. Per-metric score

Let `m` be the model's value on metric *k* and `m_ref` the reference value (§2).

| Metric kind | Formula | Notes |
|---|---|---|
| Higher is better (accuracy, pass@1, nDCG, GenEval…) | `s = 100 × m / m_ref` | Primary method. |
| Lower is better (WER, FAD) | `s = 100 × m_ref / m` | If `m = 0` (perfect), `s = 100`. |
| Arena rating (Elo or Bradley–Terry on Elo scale) | `s = 200 / (1 + 10^((R_ref − R)/400))` | = 2 × expected win-rate vs the reference; see §4. |

All per-metric scores are clipped to `[0, 100]`. A value above the reference can only happen for a quantized or non-reference variant (noise); it is clipped and flagged.

**Floor-adjusted variant (sensitivity only, §6):** for metrics with a chance level `f` (`chance_floor` in `taxonomy.yaml`, e.g. 0.25 for 4-way multiple choice): `s = 100 × max(0, m − f) / (m_ref − f)`.

## 2. Choosing the reference model

For each sub-area × metric, at build time:

1. **Candidates:** records in the sub-area with `quant_method: none` (original precision) and a score whose `evidence_level` is `PUBLISHED` or `MEASURED`. PREDICTED values can never be a reference.
2. **Comparable settings:** the score's `settings` must match the canonical setting for that metric in `config/sources.yaml` (e.g. same SWE-bench scaffold class, same AIME year). Non-matching scores are kept as raw values but excluded from normalization.
3. **Two frontiers.** The **overall** reference is chosen among all license tiers ("best open-weight" means best among open weights). The **commercial** reference is chosen only among tiers A and B. Both are stored in `references[]` (`frontier: overall | commercial`). Since v0.3.0 (edge scope) a third, the **edge** reference, is the best model with `role: edge` (≤ 4B parameters); it is stored for display and ranking only and does not change `norm_score`. The overall reference still includes the larger reference-ceiling models, so `norm_score.value` of an edge model reads as "% of the best open-weight model of any size".
4. **Reference = the candidate with the best value.**
5. **Ties:** scores are identical whichever is named; the named reference is the earliest `release_date`, then lexicographic `model_id`.
6. **Reference changes** (new model takes the top spot) shift every score in the sub-area. The build records `previous_model_id` in `references[]`, and the monthly refresh PR lists every reference change for human review before merge.
7. **Sanity guard:** a new reference whose value beats the previous one by more than a set margin (threshold to decide) is held for manual review, since a single mis-matched or mis-reported score would rescale the whole sub-area.

### Commercial (A+B) frontier column

Every score is computed twice: `norm_score.value` against the overall reference and `norm_score.value_commercial` against the commercial reference, using the same formulas. The site shows both as separate columns, so a reader who can only use A/B-licensed models sees at once how close each model is to the best model they can actually deploy, and how far that commercial frontier sits below the overall one. A model in tier A or B scores ≥ its overall score on the commercial column. Models in C–E still get a commercial-column value (it can exceed 100 before clipping), but the site greys it out because they are not themselves commercial-safe.

## 3. Missing benchmarks and aggregation

Sub-areas with two primary metrics aggregate with weights `w_k` from `taxonomy.yaml` (default equal):

```
norm_score = Σ_k∈available w_k · s_k / Σ_k∈available w_k
coverage   = Σ_k∈available w_k / Σ_k w_k
```

- **No imputation.** A missing metric is left out and lowers `coverage`.
- **Minimum coverage (signed off):** `norm_score` is published only if `coverage ≥ 0.5` (with two equal-weight metrics, at least one present). Below that, `value: null`, and the site shows "insufficient data".
- Records scored on different metric subsets are flagged in the UI (coverage < 1 badge), because comparing a model scored only on metric 1 with one scored only on metric 2 is weaker.
- Each metric is normalized against its **own** reference, so no model need reach 100 on the aggregate unless it is best on every metric.
- **Proxy sub-areas** (`text.summarization`) copy the score of the proxied sub-area with `proxy_of` set, and the UI labels it.

## 4. Arena ratings

Arena ratings are differences on a logistic scale, so a ratio of two ratings is meaningless (it depends on an arbitrary offset). We convert to the expected win-rate against the reference and double it, giving 100 at parity:

| Rating gap to reference | 25 | 50 | 100 | 200 | 400 |
|---|---|---|---|---|---|
| Score | 92.8 | 85.7 | 72.0 | 48.1 | 18.2 |

Arena confidence intervals are carried in `raw_scores[...].settings` and shown in the tooltip; models whose interval overlaps the reference's are marked "statistically tied with reference".

## 5. Quantized variants

For a quantized record of the same model:

1. If the variant has its **own** score on the metric (MEASURED by us or PUBLISHED), normalize it directly with §1.
2. Otherwise `s_quant = s_original × quality_retained_pct / 100`, where `quality_retained_pct` comes from, in order: a MEASURED or PUBLISHED same-model comparison; else `curated/quant_retention.csv` by (quant method, bits, size bucket, area), which is PREDICTED.
3. The variant's `norm_score.evidence_level` is the weakest of its inputs, so most quantized scores will be PREDICTED until measured.
4. Ternary and binary variants follow the same rule. Natively trained low-bit models (`native_low_bit: true`) are their own model, not a quant of another, so they get direct scores, not a retention factor.
5. When the file chosen for a tier has no score because its loss was never measured, the cell's `norm_score` stays null. If the original weights have a score, the site shows it beside the file, labeled "Scored at full size, loss not measured". It is never ranked, and it is not a fourth evidence level.
6. In the compute × model matrix each cell shows the score of the variant chosen for that tier (`04_compute_tiers.md`, cell rule).

## 6. Sensitivity analysis (reported in the paper and on the methodology page)

For each sub-area, recompute scores under each alternative and report: Kendall τ between the default and alternative ranking, median and max |Δscore|, and top-5 set overlap.

| # | Alternative | Tests |
|---|---|---|
| S1 | Reference = median of top-3 instead of top-1 | Dependence on a single outlier reference |
| S2 | Floor-adjusted formula for chance-floored metrics | Ratio compression on multiple-choice benchmarks |
| S3 | Geometric instead of arithmetic aggregation | Aggregation choice |
| S4 | Leave-one-metric-out | Dependence on any single benchmark |
| S5 | Arena: linear rescale `100 × (R − R_min)/(R_ref − R_min)` instead of win-rate | Elo conversion choice |
| S6 | Gap between overall and commercial frontier per sub-area (now a first-class column; summarized here) | How much quality the A/B restriction costs |
| S7 | Previous month's reference | Temporal stability of scores |

## 7. Top 5 reviewer objections and our answers

1. **"Ratio-to-best is arbitrary; why not z-scores or ranks?"** Ratio-to-best answers the user's question directly ("what fraction of the best open model do I get?"), keeps units interpretable, and is stable when weak models are added (z-scores move with population). We publish raw values and report rank-based and floor-adjusted alternatives (S2, S4) to show conclusions do not hinge on the choice.
2. **"Ratios on saturated or chance-floored benchmarks compress differences."** True: on a 4-way multiple-choice benchmark a random-guessing model still scores 100 × 0.25 / m_ref (about 31 if the best open model scores 0.80). We store `chance_floor`, report the floor-adjusted variant (S2), and prefer unsaturated, contamination-limited benchmarks when choosing primary metrics (`01_taxonomy.md`).
3. **"The reference moves every month, so scores aren't comparable over time."** By design scores are relative to the current frontier. Every snapshot stores the reference model and value, so absolute comparisons remain possible from raw values; S7 quantifies drift; reference changes are reviewed in the refresh PR.
4. **"Self-reported numbers and mixed eval settings make the scores noisy."** Every score carries `evidence_level`, `settings` and a source URL. Only settings-matched scores are normalized (§2.2); third-party results are preferred over self-reports where both exist; quantized scores are marked PREDICTED unless measured.
5. **"Cross-modality comparison of normalized scores is meaningless."** Agreed, and we don't make it: scores are never compared across sub-areas. The cross-modality contribution is a common *frame* (license, compute, quantization) and per-area questions like "what fraction of the open frontier fits on a 16 GB laptop", not a single cross-area leaderboard.

## Still open

1. Sanity-guard margin for new references (§2.7). To be set from the spread of scores once real data exists (Phase 3).
2. Clipping quantized variants at 100 vs allowing small values above 100 to show noise honestly.

## Changelog

- 2026-11-30 · v0.1.0 · First draft.
- 2026-11-30 · v0.2.0 · Owner sign-off: commercial (A+B) frontier is its own column (`value_commercial`, `frontier` on references); coverage threshold 0.5 confirmed; low-bit and matrix-cell notes added.
- 2026-11-30 · v0.3.0 · Edge scope: `edge` frontier added to `references[]` (best `role: edge` model); scores still normalized against the overall reference, which keeps larger models as ceilings.
- 2026-12-21 · v0.3.1 · The site shows the original's score, unranked, when the fitting file's quality loss is unknown (§5.5). Compressed files join their model's coding and reasoning tasks; there the general-knowledge loss is an estimate, so the score is PREDICTED. They do not join long documents, because memory is computed for a 4k context.
