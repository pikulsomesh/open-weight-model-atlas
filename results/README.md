# Results

Everything the project tested, including what did not work. [docs/results.md](../docs/results.md) lists the data files the site uses; this folder holds the analyses built on them.

| Folder | What is in it |
|---|---|
| [findings/](findings/README.md) | Questions we answered from the data, with the numbers, the limits and the code |
| [negative-results/](negative-results/README.md) | Predictions that failed, ideas we dropped, and results too weak to claim |
| [runs/](runs/README.md) | Records of builds, rebuilds, checks and failed runs |
| [limitations.md](limitations.md) | What the atlas and these results cannot show |

New here? Start with [Taking over the project](../docs/handover.md).

## How to read the numbers

- Unless a page says otherwise, the data is snapshot 2026-12.2, which never changes. "Small" means a model the atlas counts as able to run on a 4-core computer with 16 GB of memory: 3,981 models.
- An "outside score" is a benchmark score that the atlas reads from a public source, so not our own test and not a number on the developer's model page.
- Ranges in brackets are 95% intervals. They usually resample whole publishers or model families, because models from one family are not independent.
- Where a plan was written before the numbers were seen, it is in the folder as `PLAN.md` or `PREDICTION.md`. The plans were not registered anywhere outside the project. Checks added afterwards are marked as such.
- The analyses, and the hand coding described in them, were done by Claude, a language model. Pages say where no person has checked the result.

## What is not here

- **Scores that others do not let us pass on.** The verdicts and percentages are here; tables of the raw scores are not. [tools/restore_scores.py](../tools/restore_scores.py) fetches most of them again from their sources.
- **Answers to a check that is still running.** People are scoring a sample of models and tasks without seeing our answers. Until they finish, we give totals only, and the 90 sampled models are left out of the per-model tables here.
- **Analyses still being prepared.** They are added when they are ready.

Some scripts read files we cannot publish. Each page says which scripts run from this repository alone.
