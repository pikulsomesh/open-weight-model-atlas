# How much does model size matter?

The claim under test was that size matters several times more for some tasks than for others. Three plans were written before the scores of each model were read; the headline numbers were already known.

## Found

**Benchmarks do differ, on the same models.** 220 image-and-text models, 70 of them above 10B, all scored on nine benchmarks:

| Benchmark | Best three small models, as % of the best three larger | With equal numbers of small and larger |
|---|---|---:|
| MMMU | 88.7 (84.8 to 97.1) | 85.5 |
| MMBench, Chinese | 95.1 (93.6 to 100.1) | 94.2 |
| MMBench, English | 96.2 (94.6 to 100.3) | 95.3 |
| AI2D | 97.6 (96.0 to 101.5) | 96.9 |
| MathVista | 97.7 (92.2 to 105.6) | 94.9 |
| MMStar | 97.7 (92.3 to 105.3) | 95.3 |
| MMVet | 99.0 (94.4 to 106.8) | 94.6 |
| OCRBench | 99.4 (97.6 to 104.4) | 98.7 |
| HallusionBench | 100.8 (91.9 to 108.4) | 96.1 |

- Equal effects of size are rejected (p < 0.001), also within model families.
- **Part of the small models' standing comes from their number.** Many more small models exist. With equal numbers, most ratios fall by 1 to 7 points.
- Within one family, the small model does worse than the table suggests: a median of 84% of its larger sibling on MMMU and 96% on OCRBench.

**What failed:** "several times more" and "between tasks". See [negative results](../../negative-results/README.md#size).

## Limits

Released models, not an experiment. The boards stopped in 2025. MathVista is 98% by total parameters and 101% if only the active part of a mixture-of-experts model counts. Some benchmarks are near their ceiling (POPE, ScienceQA) or near guessing, so their numbers say little.

## Files

Plans: `PLAN.md`, `PLAN_WIDE.md`, `PLAN_SECOND.md`. Results: `nine_benchmarks.tsv`, `size_effect_by_scale.tsv` and the printed outputs. Code: `stress.py`, `posthoc.py`, `wide.py`, `wide_battery.py`, `families.py`. The scores of each model come from two boards without clear reuse terms, so they are not here and the scripts do not run without them.
