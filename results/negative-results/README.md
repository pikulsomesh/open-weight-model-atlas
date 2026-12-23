# Negative results

What we tried that did not work, predictions that failed, and results too weak to claim. They are here so that nobody has to find them out again.

## Predictions that failed

| We expected | What happened | Details |
|---|---|---|
| Tests of knowledge reward model size more than other tests | The opposite sign: -0.11 (-0.19 to -0.004). The sign is fragile, so read it as "no support". | [knowledge-and-size](knowledge-and-size/) |
| Several small specialists beat one larger general model | Not in the pilot: routed 1.5B coding and math models scored below one 7B model (0.783 against 0.865). At equal size specialists do win: routed 7B models scored 0.915. | [router_design.md](../../docs/router_design.md) |
| A small general model can route requests without training | Julia-1 picked the right kind of task for 44% of hand-written requests at best. Simple word rules got 51%. | [report.md](../../bench/router/results/report.md) |
| A planning model handles requests it was not tuned on | On held-out requests it got 27.7% of full plans right. That beats word rules (13.9%) but is not usable alone. | [hotswap_design.md](../../docs/hotswap_design.md) |

## Size

- **"Size matters several times more for some tasks" failed as a general claim.** The largest effect over the smallest was at least 3-fold in one of four sets of models, and there it rested on two benchmarks near their ceiling. Without them it is 1.7-fold.
- **"Between tasks" is not supported.** Two tests of the same task differ as much as tests of different tasks. Say "benchmarks".
- **The two ways to measure the effect can disagree.** In an older set of 114 text models, the benchmarks with the weakest link to size had the widest gap between small and larger models (rank agreement -0.43).
- **Equal effects could not be rejected for models released since 2025** (44 models, p = 0.2). A follow-up on one scale suggests this is the small sample.
- **A contrast we planned for reasoning tests was positive (0.52) but too weak** to report as a finding.
- An earlier set kept only models scored on all 20 benchmarks. It dropped many of the best small models and made small models look worse than they are. Do not use its ratios.

[All size checks](../findings/size-and-benchmarks/README.md)

## Scores and picks

- **Adding the missing scores did not show that our picks are wrong, or that they are right.** Scores missed in our own sources changed no pick, and no change was larger than chance. 11 of 17 tasks could not be tested. [Details](../findings/do-missing-scores-change-picks/README.md)
- **Downloads do not tell you which model is good**: median rank correlation 0.04 over 12 benchmarks.
- **A growing gap in scores is not established outside language.** In language, most of the fall is one leaderboard that stopped. [Details](../findings/evidence-gap-over-time/README.md)
- **A gap for other languages is not established outside speech** once size, age, downloads and area are held fixed (odds ratio 0.61, 0.22 to 1.68).
- **We cannot say that turnover is speeding up**, or that language models catch up more slowly.
- **Our first search for outside scores missed two thirds of them**, because it stopped at the first score found. [Details](../findings/unscored-models-check/README.md)
- **A best model often depends on the benchmark chosen.** With equal numbers of small and larger models, the standing of the small ones falls.

## Which tasks have enough evidence?

We asked for how many of the 24 tasks the public scores allow a fair comparison of small and larger models. A fair test had to score at least five of each under one setup, with recent models on both sides.

- As the atlas read its sources: 2 of 24. With missed scores and other boards: 4. With one web search for each task: 8.
- **The count depends on the rule.** Over 1,200 settings of the rule it runs from 0 to 15 with the sources we read and up to 23 with all evidence. A second reader agreed moderately to well (kappa 0.68 to 0.85).
- **It also rests on single sources.** Removing one source can cut the 8 to 5.
- At least 16 more outside scores would be needed to bring it to 18. Two tasks cannot be completed today, because too few larger open models exist. These are minimums for a fair test, not for a clear winner.

Which tasks these are is held back until a check by people ends.

## Ideas we dropped

| Idea | Why |
|---|---|
| Two small speech recognizers, and a larger one when they disagree | 1.26 to 1.38% errors against 1.44% for one model of similar cost, but found by searching thousands of combinations on the same 500 clips. Not credible. |
| Three recognizers voting | Under 0.1 points better than the best of the three. |
| Estimating the time to score every unscored model | For reranking the estimate runs from 267 to 1,287 hours, and many speech models are not English. |
| Counting how few base models are behind the catalog | 1,324 text models trace to 985 origins, but only 31% of small models name their base. |
| Errors added by 8-bit weights once shared errors are set aside | The typical rise goes from 7% to 13%, but only 14 of 19 models get worse, as before. |
| Webhooks from Hugging Face in place of a daily check | More parts to run, no gain for daily data. [Reasons](../../docs/live_updates.md) |
| One any-to-any model for everything | Mixed. The 7B model made ten times the speech errors of a 0.6B recognizer, but read documents better than two 2B models, and it filled nearly all of a 16 GB computer. [Pilot](../../docs/router_design.md) |

## Tests and runs that went wrong

- **First memory check** (run 48649716052): all 40 rows failed, because the test program no longer had an option we used. The logged peak of about 13 MB is the program stopping, not a model. [Record](../runs/memory-check/)
- **Second memory check**: 16 of 36 files looked too large for the estimate because of a test option. Corrected, it is 3 of 36.
- **Speed labels**: at least 329 rows were labelled 32-bit but ran in 16-bit. [Details](../findings/speed-and-memory/README.md)
- **Text to speech**: input in capital letters lowered the results of several models, so the runs were repeated in normal case. Two models, Parler-TTS large and Dia, are withheld.
- **Music**: `musicgen-melody` failed the check that a clip matches its own caption better than others, so it has no score.
- **Audio understanding (MMAU)**: our reruns used a different set of questions from the published scores, so the two cannot be compared.
- **Three measurements are excluded** because the model was loaded or used the wrong way: `curated/measurement_exclusions.csv`.
- **Daily updates**: 12 of the 27 finished runs from 10 to 22 December published nothing. The safety check stopped 10, mostly because old records carried dates that moved with the build day. [Every run](https://github.com/pikulsomesh/open-weight-model-atlas/blob/growth-stats/UPDATE_RUNS.md)
- **A build on 18 December lost 110 embedding scores**, repaired the same day. A check for lost scores was added.
- **One in 50 score matches was wrong** in the hand check: a score of a dated version had been given to the base model. `curated/audit/match_precision.csv`

## Never measured

Mac, graphics card and Windows speeds of our own; models read from a fast local disk on a personal computer; speech in languages other than English; how much quality image, video and vision models lose when they are compressed.
