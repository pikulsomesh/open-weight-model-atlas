# Do missing scores change which model is best?

We added every score we could find and looked at whether the best model that fits changes. `PLAN.md` was written before any pick was compared.

## Found

Outside language, 17 tasks have a best model on the 16 GB computer:

| After adding the scores | Tasks |
|---|---:|
| No new model that fits, so not tested | 11 |
| The pick stays | 3 |
| The pick changes, and the new model is better on a shared benchmark | 1 |
| The pick changes, but no benchmark scored both models | 2 |

- **No change is larger than chance.** Scores missing at random would change picks at least this often.
- Scores we had missed in our own sources changed no pick. Hiding as many random models would change 3.7 of 48 (0 to 12), so zero is not unusual.
- Embeddings is the best test: 36 models were added to 84, and the best of them ranks 19th of 120.
- Random gaps have a cost that varies. Keeping a random 11.4% of the scored models loses a median of 5.1 points of the best score over 12 benchmarks, from 0.8 to 31.
- For turning documents into text, the pick depends on the board: on the same models, two boards name a different best model in 12 of 21 pairs.

Safe to say: the gap mostly leaves us unable to judge. It would be wrong to say that it makes the picks wrong, or that the picks are safe from it.

## Limits

The one task with a clearly better new model needed a match that was made after the first run. The analyst had seen which models were newly scored before writing the plan. The added scores reach 130 of the 3,526 models without an outside score. Fit is computed, not run.

## Files

`slots.csv` (one row for each task and device), `coverage_curve.csv`, `mteb_partial.csv` with `mteb_partial.py`, `analyse.py`. Rows for speech recognition and document reading wait for the check that is running. `analyse.py` needs board copies we may not pass on.
