# Pre-registered analysis: GPQA-Diamond budget x precision (written before results)

Committed before any of the runs below return a result. Changes after this
commit are logged at the end of the file with a date and reason.

## Question
Does 4-bit compression (Q4_K_M vs Q8_0, same GGUF repo and revision) cost
more GPQA-Diamond accuracy under a tight reasoning budget than under a long one?

## Design
- Models: Qwen3-1.7B, Qwen3-4B, DeepSeek-R1-Distill-Qwen-1.5B,
  Phi-4-mini-reasoning, Qwen3.5-9B (any that finish by the analysis cutoff).
- Cells per model: {Q8_0, Q4_K_M} x {4k, long} forced-answer reasoning
  (long = 16k for <=4B, 32k for 9B). Forced answer = when the budget is hit,
  the harness appends an answer cue and reads the next letter.
- All cells of a model on the same pinned llama.cpp build and item set.
- Placebo: Q8_0 vs Q8_0 rerun at 4k forced (at least one model) gives the
  run-to-run noise floor.

## Estimand
Per model m: I_m = (Q4 - Q8 at 4k) - (Q4 - Q8 at long), in accuracy points.
Pooled: mean of I_m over models. 95% CI from a two-stage bootstrap
(models, then items within model), 10,000 draws, seed 0.

## Decision rules (fixed now)
- Interaction supported: pooled CI excludes 0 AND I_m > 0 in >= 3 of the
  models that finish.
- Long-budget compression equivalent: pooled (Q4 - Q8 at long) 90% CI
  within +/-3 points (TOST).
- Otherwise the paper reports the interaction as not detected and falls back
  to "4-bit is near free except reasoning under a tight budget, in N models".
- The headline follows the pooled result even if it is null.

## Secondary (descriptive, no test)
Per precision and budget: truncation rate, no-answer rate, repeat-loop rate,
median trace length; items split into both-finished / both-truncated /
discordant. Placebo |Q8 - Q8| reported as the noise floor.

## Figure (body)
A: Q4 - Q8 vs budget, one line per model, pooled estimate with CI.
B: truncation rate by precision and budget.
C: per-model bars of harness bundle / budget / compression effects.

## Keys
acl.rq2.bp.<model>.<budget>.<prec>.acc, acl.rq2.bp.<model>.int,
acl.rq2.bp.pooled.int{,.lo,.hi}, acl.rq2.bp.long.gap{,.lo,.hi},
acl.rq2.bp.placebo.diff, acl.rq2.bp.trunc.<budget>.<prec>.

## Change log
- 2026-12-15 21:05Z (before any result): runs dispatched on build b13258-0f8f3d7b9.
  Qwen3.5-9B uses the same fixed 60-item subset (seed 0) at 4k and 32k, so its
  I_m is computed on those 60 items; small models use all 198. The placebo covers
  the four small models only (a 9B placebo costs ~15 runner-hours); the paper
  states this. Per-item loop flag = last 120 characters occur >=3 times in the
  trace; runs started before this change have loop = None (secondary only).
- 2026-12-16 07:00Z (before any grid result): runner pool is slow, so Distill-1.5B and
  Phi-4-mini-reasoning 16k runs are paused until the 4k grid, placebo, 9B 4k pair, Qwen3 16k
  and 9B 32k finish. The pooled interaction is computed on the models with both budgets at
  the analysis cutoff; models with only the 4k cells are reported per model, not pooled.
- 2026-12-16 12:35Z (before any grid result): the 07:00Z ordering was NOT applied. The
  owner chose to leave the runner queue as is, so the runs complete in creation order
  (Qwen3 16k, 9B 32k, then the 4k grid, placebo and 9B 4k pinned pair, then Distill/Phi 16k).
  The analysis rule is unchanged: models with both budgets at the cutoff are pooled; the
  others are reported per model.

## Change log, 2026-12-17 00:30Z

- Added a descriptive 8,192-token point for Qwen3.5-9B (forced, pinned build, the seed-0 60-item subset; runs 49941609383 Q8_0 / 49941632513 Q4_K_M), queued after every pre-registered run. No 8k result existed when this was added. It is reported as keys acl.rq2.bp.budgeteightk.* and stays outside the pre-registered interaction test (4k vs long). Motivated by an outside reviewer's request for an intermediate budget.
