# Knowledge-heavy tests do not reward model size most: the prediction failed

The labels, prediction and failure rule were written first (`PREDICTION.md`). Scores are PUBLISHED (Ruan et al., 2405.10938). 114 general-purpose base models from 36 families, 32 above 10B.

| Benchmark | Label | Size slope (95% interval) | Best up to 10B, % of best above 10B |
|---|---|---|---|
| HellaSwag | other | 0.96 (0.85 to 1.13) | 93.7 |
| Winograd | other | 0.86 (0.72 to 1.08) | 96.0 |
| ARC-C | knowledge | 0.83 (0.70 to 1.05) | 95.8 |
| XWinograd | other | 0.75 (0.58 to 0.98) | 98.3 |
| MMLU | knowledge | 0.44 (0.23 to 0.76) | 85.8 |
| GSM8K | other | 0.42 (0.24 to 0.67) | 87.4 |

Slope = standard deviations of score per tenfold parameters, compared within model family.

- **P1 failed.** Knowledge minus other is -0.11 (-0.19 to -0.004): the wrong sign, with an interval just below zero. By the rule set in advance, this counts as evidence against.
- **The negative sign is fragile.** Among models of 1B and larger it is -0.08 (-0.19 to 0.04). Without MMLU it turns positive, 0.09 (0.03 to 0.15); without ARC-C it is -0.30. The two knowledge tests do not behave alike. Read this as "no support", not as "knowledge needs less size".
- **P2 failed.** MMLU does have the widest gap between best small and best large model, but ARC-C has a narrower one than GSM8K and HellaSwag.

## Noticed afterwards (not predicted)
- Benchmarks still differ about twofold in this third panel. HellaSwag minus GSM8K is about 0.5 (0.3 to 0.8), and 0.5 (0.2 to 0.75) from 1B up.
- The two ways of measuring "rewards size" can disagree. Rank agreement between slope and best-small-to-best-large gap is 0.64 over 20 vision-language benchmarks, 0.26 over 6 text benchmarks and -0.43 over these 6. Six benchmarks are too few for a firm number.
- The slope divides by the spread of all scores. MMLU and GSM8K have the widest spread (20 and 27 points), so their slopes come out small. In raw points from 1B up, GSM8K gains the most per tenfold size (15.8) and XWinograd the least (8.6).

## Limits
Labels were ours, not an independent coder's. Two knowledge tests only. No release dates in the source, so family stands in for date. Base text models up to 2024.

## Files
`knowledge_size_test.py` (the planned test), `result.json`, `posthoc.py`, `posthoc.txt`, `measure_agreement.txt`. The only edit to the test after its first run fixed how the result file is saved; the first run stopped before showing any result. The source score table is not copied here.
