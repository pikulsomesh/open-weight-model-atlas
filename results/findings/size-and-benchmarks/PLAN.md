# Stress test of the model size claim: plan

Written 2026-12-22T01:55:25Z, before computing anything on per-model scores in this thread.

## Claim under test
"How much model size matters differs several-fold between tasks, for the same models."
It has three parts, judged separately:
- **Differs.** Size slopes are not equal across benchmarks scored on the same models.
- **Several-fold.** The largest slope is at least 3 times the smallest. (1.5 to 3 times is "about twofold", not "several-fold".)
- **Between tasks.** The difference belongs to the task, not to the particular benchmark, its scale or its noise.

## What I had already seen
The published results: every slope, interval and best-small/best-large ratio in size_effect_run50934278099.tsv, size_tests.json and the knowledge test (including its points-per-tenfold follow-up). So this plan is fixed before my own analyses, but it is not blind to the headline numbers. I had not seen per-model scores.

## Data that can be used
- **V**: snapshot 2026-12.2, vision-language models with OCRBench, MathVista and MMMU (expected 141 models, 43 above 10B).
- **R**: Ruan et al. base text models with MMLU, ARC-C, HellaSwag, Winograd, XWinograd, GSM8K (expected 114, 32 above 10B).
- **T**: text models in the snapshot with two or more outside benchmarks, only if at least 40 models share a pair, 10 of them above 10B.
- **W**: the 20 + 6 + 27 benchmark table from run 50934278099, as printed statistics only. Its per-model scores were never saved and the sources are blocked here, so model-level checks cannot be run on W. No GitHub runs, as instructed.

## Planned checks
0. **Recompute** V and R from the raw scores with my own code. Pass: slopes within 0.02, ratios within 0.2 points.
1. **Ceilings, floors, guess rates.** Slopes on scores above chance; in log-odds after removing chance; without models in the top tenth of each benchmark's observed range.
2. **Scale.** Rank-based slope (scores replaced by normal quantiles, so any monotone rescaling gives the same answer); raw points; share of the observed range.
   Note fixed in advance: with the same models, an SD-per-tenfold slope without covariates is the correlation with size times a constant. It says how well size orders models on a benchmark, not how many points size buys.
3. **Noise.** A benchmark's squared correlation with any other one bounds its reliability from below. Largest slope noise could hide = slope / that correlation. If the corrected slopes can be equal, noise is a live explanation.
4. **One general ability.** Slope divided by the loading on a single common factor. If the ratios are equal, size acts on general ability alone and benchmarks differ only in how well they reflect it.
5. **Families.** Resample whole families; one model per family; compare within family; leave each family out.
6. **Influence.** Drop the 5% most influential models; Theil-Sen slope.
7. **Date.** With and without date; within quarter; models since 2025 (V). Family stands in for date in R.
8. **Which models and sizes.** 1B and up; up to 10B only; above 10B only; equal weight per size band; in R, every model each benchmark has instead of only shared ones.
9. **Slope against gap.** Bootstrap the best-small-to-best-large gap, in percent, in points and above chance; repeat with the mean of the top 3 and with equal numbers of small and large models; how often the two measures agree on the order.
10. **Task or benchmark.** In W, compare benchmarks of one task with each other (repeat versions of MMBench, ScienceQA, SEEDBench, the STS family) and benchmarks with the same label.
11. **Luck of the extremes.** The largest-over-smallest ratio is inflated by picking extremes. Simulate equal slopes with the observed residual correlations and compare.

## Decision rule
- "Differs" survives if equality is rejected (family bootstrap) in V and R, on the standard and the rank-based slope, and check 11 agrees.
- "Several-fold" survives in a panel if the largest-to-smallest ratio is at least 3 on most of the scales in checks 1 and 2, with a lower 95% limit of at least 2 on the main one. It survives as a general statement only if it holds in more than one panel.
- "Between tasks" survives if benchmarks of the same task sit clearly closer together than benchmarks of different tasks, and checks 3 and 4 do not explain the difference.
- Any check that reverses the order of the extreme benchmarks is reported in the main result, whatever the rest says.
