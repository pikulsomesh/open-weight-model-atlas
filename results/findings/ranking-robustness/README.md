# How stable are the rankings?

## Found

- **Other test items, same models:** the top model keeps first place in only 34 to 91% of resamples, depending on the task.
- **Another metric, same models:** rankings agree only moderately (Kendall tau 0.44 to 0.69).
- **Another computer, same models:** speed rankings change between the processors GitHub assigns (tau 0.60 to 0.85).

So a first place is a group of good models, not one winner. Use the ranges in `fig_rank_ranges.png` rather than the order.

## Limits

Item resampling needs scores for each test item, so it covers our own tests only. The other sources of change, such as a different prompt, are not in these ranges.

## Files

`robustness.json` (all numbers) and two figures, made by [`paper/robustness.py`](../../../paper/robustness.py) on an earlier build of snapshot 2026-12.
