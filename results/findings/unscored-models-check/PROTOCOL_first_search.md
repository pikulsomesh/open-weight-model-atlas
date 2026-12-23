# Protocol, main pass (written 2026-12-22 before any model in this pass was opened)

Coder: Claude (a language model). This is not a human audit.
Disclosure: before writing this, the coder had seen about 15 rows of an earlier pass by another Claude session
(the first 10 and last 5 lines of ../audit_raw.jsonl). Those rows are flagged in the agreement analysis.

## Sample
../sample.csv, unchanged: 200 of the 3,364 edge models without a MEASURED or PUBLISHED normalized score in snapshot
2026-12.2. Seed 20261222; strata = area x download stratum; at least 12 per area.

## Question
Does a public number exist for this exact checkpoint on a named, public benchmark or test set?

## Search steps, same order for every model
1. Model card on huggingface.co, including its evaluation-results panel.
2. If the card gives no qualifying number: the paper or project page that the card names (abstract page, then HTML full text).
3. If still none: one web search, "<model name> benchmark results", reading the results that name the checkpoint.
A model stops at the first step that yields a qualifying number, so an outside score can be missed when the card
already gives a self-reported one. The outside-score rate is therefore a lower bound.
Search date 2026-12-22, three weeks after the snapshot.

## Codes
- found: yes / no / unresolved.
  - yes: a number for this checkpoint on a named public benchmark or test set.
  - unresolved: the page could not be opened, or the only pointer is a chart without readable numbers or a page not opened.
  - no: every step was completed and none gave one.
- Not counted as yes, recorded in `other`: base = only the base model's or original weights' score;
  private = private, unnamed or training-split evaluation; speed = speed, loss or acceptance length only.
- who: self (developer or uploader) / outside (leaderboard or another group) / both.
- metric_match: yes if on one of the atlas's primary metrics for the model's task (atlas_metrics column), else no.
- src: link where the number is.

## Estimates
Stratum-weighted rate with a 95% interval, overall and per area. Unresolved models are kept apart; the rate is
reported with bounds (all unresolved = no, all = yes).
Second coding: the earlier pass, made without sight of this one. Report raw agreement and Cohen's kappa on found.

## Not consulted
github.com pages (this session's GitHub access is limited to the project's repositories).
