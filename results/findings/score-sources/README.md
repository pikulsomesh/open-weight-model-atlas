# How complete are the score sources, and who ran the tests?

## Found

| What is counted | Small models with an outside score | Share of 3,981 |
|---|---:|---:|
| As published in snapshot 2026-12.2 | 455 | 11.4% |
| Plus scores we had missed in our own sources | 523 | 13.1% |
| Plus embedding results with some tasks missing | 611 | 15.3% |
| Plus every other board we could match | 801 | 20.1% |

- Including our own tests, the shares run from 15.5% to 23.5%.
- Coverage depends strongly on which models are cataloged. Adding every small model that the sources list, but the atlas does not, gives 45.8% of 6,382.
- By downloads the picture is better: scored models get 33.1% of downloads as published and 65.6% after every addition. Of the 100 most downloaded models, 49 have no score of any kind as published and 27 after every addition.
- Who ran the test, for the 455: the evaluator for 342, anyone may submit for 85, a mix for 28. Of the 342, 108 rest only on an evaluator that also publishes the files, almost all of them image classifiers.

**Why scores were missed:** embedding results split over two revisions of one model (41 complete models dropped), renamed repositories, matches still waiting for review, and leaderboard names that matched no model. The first cause is fixed in the data since 2026-12-22.

## Are the sources old, or only our copy?

We read all 15 boards again on 2026-12-22 and compared them row by row with our copy of 2026-12-18. For 12 the live version was identical. Epoch AI had 3 new rows and LMArena 2 new models. MTEB showed 83 more models, 81 of them because of our fix. So the scores are mostly old at the source. The exception is OpenVLM, which continues on another site we do not read: 10 open models were added there after September 2025.

## Limits

These are bounds from the boards we could match, not a census. Many entries on Hugging Face boards are reported by the developer. An archived board with 7,260 rows (Open LLM Leaderboard v1) could not be matched. Source types were coded from each source's own pages and no person has checked them.

## Files

`headline_sensitivity.csv` (the table above), `by_area.csv`, `per_source.csv`, `per_model.csv`, `unread_boards.csv`, `summary.json` from `completeness.py`; `source_types.csv` (the rule for each source, with links), `coverage_by_type.csv`, `published_by_source.csv`, `per_model_type.csv` from `classify.py`. Neither script runs from this repository alone: both read copies of boards we may not pass on.
