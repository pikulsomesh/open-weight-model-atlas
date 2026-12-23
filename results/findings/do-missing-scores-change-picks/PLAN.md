# Do missing scores change the pick? Plan

Written 2026-12-22, 03:03 UTC, before any pick was compared. Changes made after this are listed at the end with a time.

**Already seen by the analyst (Claude) when writing:** the list of newly scored models with their normalized scores
(`docs/reports/score_changes.md` on the branch of "Fill missing model scores"), so a change of leader in speech recognition,
document reading, detection and reranking was foreseeable. No device pick, class, count or baseline had been computed.

## Question
When missing scores of small models are filled in, how often does the best model for a task on a device change, and by how much?

## Fixed inputs
- Catalog: the 3,981 edge models of snapshot 2026-12.2. No model is added; only scores are.
- Fit: the snapshot's files and memory rule. A slot is a task on one of the 10 devices.
- Pick: the scored model that fits with the highest atlas score (atlas rule: mean of the available primary metrics, each
  relative to the best open model; a compressed file takes its original's score times the retention the atlas uses).
  Equal scores: smaller model first, so that speed data play no part.
- Text tasks are computed but reported apart and never in the headline.
  The summarization proxy is dropped.

## Fills (cumulative)
- F1: scores the atlas missed in sources it already read (same yardstick): renamed repositories, MTEB results split over revisions, unjoined names.
- F2: F1 plus four boards on benchmarks that define a task: Open ASR Leaderboard, OmniDocBench, Roboflow COCO, one reranking paper.
- F3: other unread boards that fit a non-text task (ParseBench 1 and 2, olmOCR-bench, OmniParseBench, MDPBench, Real5-OmniDocBench,
  longshot-bench). They have no place in the atlas rule, so they are only used board by board. Entries are often self-reported.
- MTEB results with tasks missing: not a fill. Tested head to head against the pick on the tasks both have.

## Classes, for each slot that had a pick
Old pick = P0, pick after the fill = P2.
1. STAY: P2 = P0.
2. HIDDEN: P2 had no score for this task before, and beats P0 on a benchmark that scored both.
3. SOURCE ONLY: P2 already had a score before; the new benchmark orders the known models differently.
4. CANNOT TELL: P2 is newly scored but no benchmark scored both P2 and P0. Neither a better model nor a pure source effect can be shown. Never counted as hidden.
Also counted apart: slots with no pick before, and slots the fill could not touch (no new score for a model that fits).

Second view, for each new board alone (separates the two effects by design):
P0 = old pick; P1 = best on the new board among models the atlas had already scored for the task; P2 = best on the new board among all.
P0 to P1 is the source effect; P1 to P2 is the hidden-model effect on one yardstick.

## How much
Gain of P2 over the model it replaces on the shared benchmark, in the benchmark's own unit and in points of the best open score.
"Material" = at least 2 points of the best open score (1 and 5 as checks).

## Chance baselines
- B1: on each yardstick with N scored fitting models, of which k were newly filled, hide k random models (whole models, across all devices)
  and see how often the pick changes and how much is lost. 10,000 draws. This is what filling k scores does if missing scores are no better
  or worse than known ones. For one slot the chance is k/N.
- B2: the same, hiding models of the same release years as the filled ones.
Verdict: hidden scores matter MORE than chance if the observed count is above the 97.5th percentile of B1, LESS if below the 2.5th, else AS CHANCE.
- B3, coverage curve: on each yardstick with at least 20 fitting scored models, keep a random 11.4% (the published outside coverage), and record the
  mean loss of the best pick. It shows how much thin coverage costs if scores go missing at random.

## Units
Devices share models, so slots are not independent. Counts are given by slot and by task; a task counts as changed if its pick changes on the
16 GB CPU tier (main) or on any device (check).

## Reported whatever comes out
If picks barely move, that is the result.

## Changes made after the plan (all 2026-12-22, after the first run)
1. The planned rule matched models by repository name. It found no HIDDEN pick because our harness scored `Qwen/Qwen3-ASR-1.7B` and the Open ASR
   board lists its converted copy `Qwen/Qwen3-ASR-1.7B-hf`. `followups.py` joins the two. README gives both counts.
2. Added in `followups.py`: document-parsing boards compared pair by pair, distance of the filled embedders from the pick, top three.
3. Added in `downloads.py`: do downloads stand in for a score (asked by another thread).
4. In the second view, only the speech board had models the atlas had already scored next to new ones that fit; the other boards could not separate the two effects.
