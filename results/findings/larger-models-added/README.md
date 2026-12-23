# What happens when larger models are added?

On 13 benchmarks the atlas had no score for any model above 10B. On 11 of them the best small model therefore reached "100% of the best open model" by default. We looked for published scores of larger models and asked whether that holds.

## Found

| Benchmark | Before | After | Still 100%? |
|---|---:|---|---|
| Speech recognition, LibriSpeech | 100% | 70 to 88%, depending on which numbers are compared | No, on scores reported by the developer |
| Reranking, two datasets | 100% | 98.4 to 100% | Yes, as a tie |
| Audio understanding, MMAU | 100% | 84.5% | No, on scores reported by the developer |

For the other benchmarks we found no larger model with a comparable score. **So a 100% on a benchmark without larger models should be read as "not tested against them".**

A wider search over 13 tasks found 31 outside tests that scored small and larger models side by side. The larger one was ahead on 20, they tied on 7 and the small one was ahead on 4. Among pairs from the same family it was 19 to 0, with 4 ties. An earlier version of this count had 35 tests (18, 7 and 10); it was replaced when size began to count every part a model needs to run.

## Limits

The two losses rest on developers' own numbers. The names of the 31 tests and the result of each are held back until a check by people ends.
