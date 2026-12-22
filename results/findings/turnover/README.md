# How long does a best model stay best?

## Found

- **About 5 months while its benchmark is still used** (5.4; 4.0 to 14.1), counting the best small model on each benchmark. For the best open model of any size it is 2.8 months (1.9 to 7.4). Counting also the time when nobody was testing new models gives 11 to 12 months, which says more about the benchmark than the model.
- **Leaders change because models improve**, not only because more are scored: 73 changes over 17 benchmarks against 30 expected by chance (20 to 42).
- **Smaller devices wait longer** for a small model to match an earlier best: after a year, 28% of steps are unmatched on a 16 GB computer and 61% on a 4 GB board.
- About half of the changes are within the noise of the test: 35 changes become 19 when a clear win is required.
- **No pick in the atlas had changed because of a new release by 21 December 2026.** Of 41 changed task-and-device picks, 19 came from catching up on older models and 22 from correcting our own records. Daily updates added 121 small models, none with a score.

## Limits

Not established: that language catches up more slowly than other areas, or that turnover is speeding up or slowing down. The noise check covers six benchmarks and treats errors as independent.

## Files

`leaders.csv` (one row for each benchmark), `leaders_by_device.csv`, `observed.json` (every build and each change with its cause), `history.csv`, `cohort.json`, `replay.json` and the figure. In its panel b, "rule of the earlier draft" is the older way of counting, which includes the time when nobody was testing new models. The three scripts read the builds from this repository's git history; they were run together with a small shared module that is not included.
