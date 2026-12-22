# Are small models scored less often than larger ones?

## Found

Among models with at least 1,000 downloads, compared within the same area and download band, 12.7% of small models (up to 10B parameters) have an outside score, against 29.3% of larger ones. The difference is 16.5 points (5.9 to 26.6), over 3,378 small and 542 larger models.

| Version | Small | Larger | Difference |
|---|---:|---:|---|
| Main | 12.7% | 29.3% | 16.5 (5.9 to 26.6) |
| Also the same release period | 11.8% | 38.9% | 27.1 (17.1 to 35.7) |
| Language only | 14.4% | 28.1% | 13.7 (4.0 to 22.4) |
| All but language | 11.2% | 30.3% | 19.2 (1.6 to 35.0) |
| Without the two sources that stopped | 6.5% | 16.4% | 9.8 (0.0 to 19.4) |

**Two small models can rarely be compared.** Among the ten most downloaded small models of a task, 3.2% of pairs share an outside score on one benchmark. In 14 of 19 tasks no pair does. With the scores we had missed and the boards we do not read it is 7.0%, and none in 13 of 19.

**Small models that keep up are not simply newer.** On nine image-and-text benchmarks the difference between benchmarks is about the same among models of 2024 and of 2025. Thinking at length before answering does help small models on MMMU: without such models their share of the best larger score falls from 88.7% to 84.9%.

## Limits

71% of larger models have no score either. In language the shortfall sits below 4B, not at 10B. The version without the two stopped sources touches zero. Speech, retrieval and audio have too few larger models to say anything. Larger models had to be more popular to enter the catalog.

## Files

`size_control.csv` (all versions), `size_control_crude.csv`, `pairs.csv`, `pairs_added.csv`, `dates.json` from `dates.py`. `dates.py` needs per-model scores we may not pass on.
