# Plan for the second round of checks

Written 2026-12-22T03:35:38Z. Seen so far in the saved panels (kept outside the repository, see README.md): model names, sizes, dates and column names. Not seen: any per-model score. Known: every printed statistic of the panels, README.md, and that active parameters move the MathVista ratio to about 100.6% in the 141-model set.
This adds to PLAN_WIDE.md, whose six items run as written. File time is the only time stamp; nothing is registered externally.

Panels: VL = 174 vision-language models, 20 benchmarks. TX = 443 text models, 6 benchmarks. V = the 141-model, 3-benchmark set. Small = up to 10B, larger = above 10B.

1. **Intervals on the ratio.** Best small as % of best larger, and the same with the mean of the top 3. 95% interval from resampling whole families, 4,000 draws. The top-3 version is the one to quote, because the interval of a single maximum is unreliable.
2. **Equal numbers.** Draw as many small models as there are larger ones, 4,000 times; median and 2.5 to 97.5 range. Second version: one model per family first, then equal numbers.
   Reading: if the equal-numbers median is lower by more than 2 points, part of the small models' standing comes from more tries, and every write-up must say so.
3. **Total or active parameters.** For mixture-of-experts models use active parameters per token, from the developers' statements. Report both the cut at 10B and the slope. A benchmark's ratio is "definition-dependent" if it crosses 100% or moves by more than 3 points.
4. **Within families.** (a) Slope with family held fixed. (b) For each family with a model on each side of 10B: best small / best larger member; median over families, interval from resampling families. A family is one developer's release series of one generation, assigned from names by a written rule, before scores are read.
5. **Ceiling and floor.** Per benchmark: share of models within 5 points of the best score, share within 10 points of guessing, slope in log-odds above guessing, and slope among models at least 10 points clear of guessing on that benchmark. A benchmark is "ceiling-suspect" if at least 20% of models, or the top 3 of both size groups, are within 5 points of its best score.
6. **Joint test of equal slopes.** Wald test with family-resampled covariance, and a wild family bootstrap of the spread (SD) of slopes that imposes equal slopes. On SD units, ranks and log-odds; for all benchmarks, for distinct benchmarks (repeat versions averaged), and without ceiling-suspect ones. Report the spread of slopes with its interval instead of a fold range.
   "Benchmarks differ" survives if both tests reject at 0.01 on SD units and ranks, for distinct benchmarks without the ceiling-suspect ones.
7. **Joint test of equal ratios**, same approach, top-3 version.
