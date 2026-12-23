# Do the scores describe the models people use?

## Found

- **The scored version is often not the one you can run.** Of the 455 small models with an outside score, 141 (31%, 19 to 46) were scored as original weights that do not fit a 16 GB computer. For 140 of them a compressed file does fit. None of the 9,980 compressed files has a benchmark score of its own; 75 have a measured loss. The effect is mostly in language: 125 of 194 there, 16 of 261 elsewhere.
- **Models for other languages are rarely scored.** Of 351 small models that list only languages other than English, 13 (3.7%) have any score, all on an English benchmark. Of 1,020 that list only English, 17.6% have one. For speech this is partly our own choice, because our test is in English.
- **The most used models are mostly unscored by outsiders.** Of the ten most downloaded models in each of 18 tasks, 24 of 180 have an outside score and 59 any score.
- **Few models have everything a choice needs.** A score, a license read by the audit and a timed speed: 93 of 3,981 (2.3%). Half have none of the three.
- **Downloads do not stand in for a score.** Over 12 benchmarks outside language, the median rank correlation is 0.04, and the most downloaded model is the best on one.

## Limits

Fit is computed. Languages are what publishers list. Outside speech, the gap for other languages is not established once size, age, downloads and area are held fixed. Counts come from before the missed scores were added.

## Files

`results.json` has every number. `scored_original_does_not_fit.csv`, `other_language_models.csv`, `most_used_per_task.csv`, `popularity.csv` from `sweep.py`. A few models and one task are left out of the tables until the running check ends.
