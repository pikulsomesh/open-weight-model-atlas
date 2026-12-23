# Plan for the 20-benchmark panel, written before its per-model scores exist here

Written 2026-12-22T02:01:54Z. Run 50949995346 will save them (vlm, text, embeddings). Known already: the printed statistics of run 50934278099 and everything in README.md.

1. Recompute the printed slopes and ratios (same filter). Pass: within 0.01 and 0.1.
2. Run checks 1 to 9 and 11 of PLAN.md unchanged, vision-language and text panels, same decision rule. Embeddings: slopes only (2 models above 10B).
3. Count repeats of one test (MMBench, ScienceQA, SEEDBench) as one benchmark, by their mean.
4. Main gap measure: mean of the top 3 up to 10B as % of the top 3 above, family resampling. "Benchmarks differ in the gap" holds if equality is rejected across the distinct benchmarks.
5. Prediction from the follow-up on guessing: among models clear of guessing (10 points above chance on every benchmark with a known guess rate), the slope in points agrees better with the gap than the SD slope does. It fails if agreement is no higher in both panels.
6. Benchmarks left out for coverage: report each on the models it has, separately and not mixed into the main range.
