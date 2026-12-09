# Review-response kit: ready answers to anticipated reviewer questions

<!-- Generated from rebuttal/answers_template.md by rebuttal/build_kit.py. Edit the template, not ANSWERS.md. -->

Paper snapshot: atlas {{atlas.version}}, built {{atlas.date}}; paper numbers from commit `{{k.paper_commit}}`.
Every number below comes from `paper/generated/numbers.tex` or from data in the repository. No new runs.
The kit stops with an error if a number it recomputes differs from the paper's.

How to use it: copy the **Answer** paragraph into the reply, attach the named figure or table if the venue
allows it, and keep the **If pushed** line for a second round. Section names refer to the r6c draft; check them against the final PDF.

## Opening statement (for the general response)

We thank the reviewers for their careful reading. Three points answer most of the questions. First, the headline does not rest on
small benchmarks: on the {{frontier.large.robust.n}} gap metrics with at least 20 scored models and at least 5 above
9B, the best model that fits a 16 GB machine reaches a median of {{frontier.large.robust.ratio.median}}% of the best open
model (upper bound), {{frontier.large.robust.lo.median}}% when only unquantized files count, and
{{frontier.large.robust.rn.median}}% range-normalized; dropping any one of these metrics leaves the median between
{{k.loo_min}}% and {{k.loo_max}}%. Second, the inputs hold up under checks: {{match.correct}}/{{match.n}} sampled score joins were
correct, a second license coding agreed with kappa {{license.kappa}}, and {{ifeval.lb.inside}} of {{ifeval.lb.n}} published IFEval
scores fall inside our re-run's 95% interval. Third, low-bit retention holds outside text: real llama.cpp
4-bit embedding files match our simulation within a median {{x.rvs.diff.mad}} nDCG points ({{x.rvs.n}} models). We state the
remaining limits (speed on untested hardware is PREDICTED, one snapshot, a small router study) in the paper
and below.

## Summary table

| # | Likely ask | Status | Evidence in this kit | Paper location |
|---|---|---|---|---|
| 1 | Who did the second license coding and the match audit? | Ready (wording decided) | R2, `curated/audit/` | §4.1, §6 |
| 2 | Speed on consumer hardware (Apple M2, Raspberry Pi) | Ready; a new run needs the author's machine | R5 | §4.3, §5.4, App. speed protocol |
| 3 | A second snapshot | Ready (build-to-build check); January rebuild planned | R6 | §6, App. sensitivity |
| 4 | Retention of 7-9B files on their own metric | Ready (3 tasks); IFEval at Q4_K_M not run | T4 | §5.3 |
| 5 | Recall of large-model scores | Ready | T2 | §6, App. robustness of the headline |
| 6 | Real 4-bit files outside text | Ready (embeddings); ASR still simulated | R4 | §5.3, App. real vs simulated 4-bit |
| 7 | Are self-reported scores inflated? | Ready | R3 | §6 |
| 8 | Chance floors in the ratio (S2) | Ready | T6 | App. sensitivity |
| 9 | Is the VBench text-to-video result real? | Ready (flagged, excluded) | T3 | §5.1, Fig. 1B |
| 10 | Is the headline driven by small n? | Ready | R1, T1 | §5.1, Table 3 |
| 11 | Live links and a validated Croissant record | Croissant loads; links by Jan 22 | validator output below | Software and Data, App. datasheet |
| 12 | Router: more families, a realistic router | Ready (case study) | T5 | §5.6, App. router |
| 13 | Does the atlas help a real decision? | Ready | T7 | §5, App. worked queries |
| 14 | The 2.5-bit split in the fixed-memory result was chosen post hoc | Ready (labelled in r6c) | paper Fig. 7 | §5.3, App. fixed memory |

---

## 1. Who did the second license coding and the match audit?

**Data.** Match audit: a random sample of {{match.n}} published-score joins across {{match.nsources}} sources; {{match.correct}}/{{match.n}}
joined the right checkpoint ({{match.pct}}%, Wilson 95% CI {{match.lo}}-{{match.hi}}%). The one error joins an LMArena
instruct entry (Qwen3-235B-A22B-Instruct-2507) to its base model. License second coding: {{license.kappa.n}} license families,
stratified by area and coded blind to the pipeline's tiers; {{license.kappa.agree}}/{{license.kappa.n}} agree, Cohen's kappa
{{license.kappa}} (bootstrap 95% CI {{license.kappa.lo}}-{{license.kappa.hi}}). The single disagreement is
`pyannote/speaker-diarization-community-1` (CC BY 4.0): the second coding says A (permissive), the pipeline says
B (conditions). The pipeline is the stricter of the two, which matches the paper's rule for ambiguous cases.

**Answer.** Both samples were drawn at random by script, coded
blind to the pipeline's output, and every row was checked and approved by an author. The coded sheets ship
with the data (`curated/audit/`), so any reader can re-check them. Figure R2 shows precision by source and the
license confusion matrix.

**If pushed.** Offer a third, fully independent human coding of the same 50 license families during the
discussion period (about 2 hours of reading; the sheet and answer key already exist).

Figure: [R2](figures/R2_audits.png).

## 2. Speed on consumer hardware (Apple M2, Raspberry Pi)

**Answer.** All MEASURED speeds come from GitHub-hosted runners. The speed model was calibrated on {{k.n_x64}}
file-host pairs on x64 4-vCPU, {{k.n_arm}} on Arm64 4-vCPU and {{k.n_mac}} on macOS Arm64. Speeds for other tiers, including the Raspberry Pi 5
and phones, are labelled PREDICTED and never enter a finding. The paper reports why: on the host it was fitted on, the
bandwidth model is off by {{speed.mape.all}}% on average, but its efficiency term does not transfer across CPU
types (fitted eta {{speed.eta.kquant.min}}-{{speed.eta.kquant.max}}; leave-one-host-out error {{speed.loho.mapemin}}-{{speed.loho.mapemax}}%). We therefore
make no speed claim for an untested device. Figure R5.

**If pushed.** Run the text quantization ladder with `llama-bench` on an Apple M2 16 GB machine and report
it as a separate MEASURED host (about one day, on the author's machine; needs the author's go-ahead).
Raspberry Pi numbers would need borrowed hardware; we would say so rather than extrapolate.

Figure: [R5](figures/R5_speed_prediction.png).

## 3. A second snapshot

**Answer.** The atlas is rebuilt by a scheduled pipeline, and we kept every build. We recomputed the
headline on {{k.nbuilds}} daily builds between {{k.build_first}} and {{k.build_last}}, during which the pipeline added new
models and sub-areas. On the {{k.ncommon}} robust metrics present in every build, the ratio of every metric, the best
open model and the best fitting model were identical in all {{k.nbuilds}} builds (median {{k.med_common}}%). The
paper's 5-metric median ({{frontier.large.robust.ratio.median}}%) appears once BigCodeBench enters the set in the last
build; it changed because a metric was added, not because scores drifted. The paper also recomputes the headline as of mid-2025, end of 2025 and mid-2026 using release dates: it is
{{x.sens.as202506.median}}%, {{x.sens.as202512.median}}% and {{x.sens.as202606.median}}%. The paper also replays the
snapshot at every month end from December 2024 to December 2026 (release dates only): the median gap-metric ratio
is {{x.retro.gap.202412.median}}% in December 2024 ({{x.retro.gap.202412.n}} metrics scored then) and {{x.retro.gap.202612.median}}% in December 2026 ({{x.retro.gap.202612.n}} metrics). The flat
2026 stretch mostly reflects that recent releases are not yet scored. A one-week window of builds is not a
monthly snapshot, and we say so. The first scheduled monthly rebuild (January) will be reported with rank
stability against this snapshot. Figure R6.

**If pushed.** Rebuild from the January sources and report Kendall's tau per sub-area against this snapshot
(about 2 hours of pipeline time, no new measurements).

Figure: [R6](figures/R6_build_stability.png).

## 4. Retention of 7-9B files on their own metric

**Answer.** For the four 7-9B text models whose BF16 weights do not fit the runner, retention is
measured against the Q8_0 file and reported separately from the BF16-referenced models. At Q4_K_M they keep
{{k.q8_q4km_min}}-{{k.q8_q4km_max}}% of their Q8_0 accuracy (chance-adjusted mean of ARC-Challenge, HellaSwag and WinoGrande),
and every file from 3.9 to 6.6 bits stays at or above {{k.q8_ge39_min}}%. The 2.6-2.7-bit files fall to a median of
{{k.q8_lt3_med}}% (lowest {{k.q8_lt3_min}}%). Table T4 gives every file with its 95% interval and KL divergence to Q8_0. We have not run IFEval itself on these
quantized files: our IFEval re-runs used Q8_0 files only.

**If pushed.** Run IFEval on the four models at Q4_K_M and Q8_0 (a few runner hours on the existing
harness).

Table: [T4](tables/T4_retention_7to9B_q8ref.md).

## 5. Recall of large-model scores (are stronger large models missing?)

**Answer.** A missed large model would make our ratios optimistic, so we checked. A data build recorded
every leaderboard row on the five robust metrics that the pipeline could not join to a catalog model, with
its score ({{x.recall.unmatched.total}} rows). Recall of leaderboard rows is {{x.recall.ifeval.recall}}% on IFEval and
{{x.recall.bigcodebenchcomplete.recall}}% on BigCodeBench, {{x.recall.mmmuval.recall}}% on MMMU, and {{x.recall.lmarenatext.recall}}% on the text arena
and GPQA Diamond, where many rows are closed or not on Hugging Face. Only {{x.recall.above.total}} unmatched rows score
above our reference model. Taking them as the reference (the pessimistic reading) moves the arena ratio from
{{frontier.m.textchatlmarenatext.ratio}}% to {{x.recall.lmarenatext.adj}}%, GPQA Diamond from {{frontier.m.textreasoninggpqadiamond.ratio}}% to
{{x.recall.gpqadiamond.adj}}% and MMMU from {{frontier.m.visionvqammmuval.ratio}}% to {{x.recall.mmmuval.adj}}%; the robust median stays at
{{x.recall.adj.median}}%. Table T2 lists the reference model per robust metric; the paper's recall table and
`docs/reports/unmatched_scored.tsv` give every unmatched row.

**If pushed.** We do not count unmatched rows that look small by name as edge models (one such model would
raise GPQA Diamond to {{x.recall.gpqadiamond.eadj}}%), because their size comes from a name heuristic.

Table: [T2](tables/T2_recall_checklist.md).

## 6. Real 4-bit files outside text

**Answer.** We converted embedding models to real llama.cpp files in the benchmark job and compared them
with our simulated 4-bit rounding on the same test. Over {{x.rvs.n}} models (of {{x.rvs.converted}} converted; the rest failed the
F16 sanity check or conversion), the real Q4_0 file differs from the simulation by a median of {{x.rvs.diff.mad}} nDCG
points (Spearman rho {{x.rvs.rho}}; {{x.rvs.diff.within1}} of {{x.rvs.n}} within 1 point). Real Q4_0 files keep a median
{{x.rvs.q40.median}}% of the F16 file, Q4_K_M {{x.rvs.q4km.median}}% and Q8_0 {{x.rvs.q80.median}}%. At scale, the simulation gives
embedders a median {{w4.embed.median}}% of FP32 nDCG@10 (n = {{w4.embed.n}}; {{w4.embed.n95}} keep at least 95%), while dynamic INT8
keeps only {{w4.embed.int8.median}}% on the same models. For speech recognition, simulated 4-bit adds a median {{w4.asr.median}} WER points
(n = {{w4.asr.n}}; 90th percentile {{w4.asr.p90}}). Published 4-bit ASR files remain untested, and the paper says so.

**If pushed.** Repeat the real-file check for Whisper-family ASR models with whisper.cpp files (a few runner
hours).

Figure: [R4](figures/R4_lowbit_outside_text.png).

## 7. Are self-reported scores inflated?

**Answer.** We re-ran IFEval on {{ifeval.lb.n}} models scored by a third-party leaderboard. Our re-run differs from the
published value by a median of {{ifeval.lb.median}} points (median absolute difference {{ifeval.lb.mad}}), and {{ifeval.lb.inside}} of
{{ifeval.lb.n}} published values fall inside our 95% interval. The three outside are {{k.ifeval_outside}}. Only {{ifeval.mc.n}}
model-card claims could be re-run, and neither was inflated (claimed {{ifeval.mc.0.claimed}} vs measured {{ifeval.mc.0.measured}};
claimed {{ifeval.mc.1.claimed}} vs measured {{ifeval.mc.1.measured}}). We therefore make no claim about self-report bias, and
model-card scores are excluded from the paper's extended analyses.

**If pushed.** Re-run 10-20 more model-card IFEval claims where the card states the protocol (a few runner
hours).

Figure: [R3](figures/R3_ifeval_reproducibility.png).

## 8. Chance floors in the ratio (S2)

**Answer.** Sensitivity S2 subtracts each metric's chance level before taking the ratio. It changes
rankings only in the two sub-areas with multiple-choice primary metrics and few models (video and audio
understanding), and there Kendall's tau is 1.00. Across all sensitivity variants (S1-S5) the median tau is
{{sens.all.taumedian}}; the minimum ({{sens.all.taumin}}) is speech synthesis when one of its two metrics is dropped, which is a choice
of metric, not of normalization. Table T6.

Table: [T6](tables/T6_sensitivity.md).

## 9. Is the VBench text-to-video result real?

**Answer.** We do not claim it. In our join the 1.3B Wan model scores {{k.vb_small}} and the 14B model {{k.vb_large}}, while the
Wan report places the 14B above the 1.3B. Until we resolve which VBench run each value comes from, the row is
drawn faint in Fig. 1B, flagged in the tables, and excluded from every conclusion. Table T3 lists all
{{k.vb_n}} text-to-video models with a VBench total.

**If pushed.** Fix the match in the pipeline, regenerate, and report the corrected row (under a day, no runs).

Table: [T3](tables/T3_vbench_t2v.md).

## 10. Is the headline driven by small benchmarks?

**Answer.** No. The headline uses only the {{frontier.large.robust.n}} gap metrics with at least 20 scored models and at
least 5 above 9B ({{k.robust_names}}). There the best fitting model reaches a median of
{{frontier.large.robust.ratio.median}}% (upper bound), {{frontier.large.robust.lo.median}}% (lower bound) and {{frontier.large.robust.rn.median}}% range-normalized. Using
all {{frontier.large.n}} gap metrics gives {{frontier.large.ratio.median}}% (range-normalized {{frontier.large.rn.median}}%). Dropping any one robust metric
gives {{k.loo_min}}-{{k.loo_max}}%. Using the second-best model as the reference gives {{x.sens.second.median}}%, dropping the top large model
{{x.sens.drop1.median}}%, dropping the top three {{x.sens.drop3.median}}%, and published scores only {{x.sens.pub.median}}%. The number does depend on
the device: limiting the edge to 4B parameters gives {{x.sens.le4b.median}}%, and 8 GB CPU laptops, 8 GB phones and the 4 GB
Pi reach {{x.sens.tier.cpu4c8g.median}}%. Every variant is in the paper's robustness appendix. The weakest metrics are named in the paper: LMArena text ({{frontier.m.textchatlmarenatext.ratio}}%) and
GPQA Diamond ({{frontier.m.textreasoninggpqadiamond.ratio}}%). Figure R1 and Table T1 (small-n rows marked).

Figure: [R1](figures/R1_headline_robustness.png). Table: [T1](tables/T1_gap_metrics.md).

## 11. Live links and a validated Croissant record

**Answer.** The Croissant record (`paper/metadata/croissant.json`) loads with the `mlcroissant` reference
library: {{k.croissant}}. The anonymous data and code mirrors will be live before the paper deadline, and the
Software and Data section will point to them.

**To do before submission.** Replace the two non-standard `@context` keys the validator warns about
({{k.croissant_warn}}) with the standard Croissant 1.0 context, and put the anonymous URLs in.

## 12. Router: more families and a realistic router

**Answer.** The router result is a case study, not a headline. On {{router.n}} prompts, oracle-routed 7B specialists
beat an always-loaded 7B generalist by {{router.oracleroutedspecialists7beach.delta}} points (95% CI {{router.oracleroutedspecialists7beach.deltaci}}), and a
keyword router keeps most of that gain ({{router.keywordflatblindroutedspecialists7beach.delta}}, {{router.keywordflatblindroutedspecialists7beach.deltaci}}). A small
learned router (Julia-1) without area hints loses {{router.juliaflatblindroutedspecialists7beach.delta}} points, and 1.5B specialists lose to the
7B generalist ({{router.oracleroutedspecialists15beach.delta}}). The routing decision, not the specialists, is the bottleneck.
Table T5.

**If pushed.** Add one more model family to the specialist pool (about a day of runner time).

Table: [T5](tables/T5_router.md).

## 13. Does the atlas help a real decision?

**Answer.** Yes, and a reader can check it in one query. For a 16 GB laptop that must transcribe speech and
chat, using only commercially usable files (license tier A or B), the atlas returns {{k.w_asr}} for speech
recognition ({{k.w_asr_score}}% of the best commercially usable model) and {{k.w_chat}} ({{k.w_chat_file}}) for chat ({{k.w_chat_score}}%),
with license and memory for each (Table T7). Both fit in memory at once. The chat file runs at {{k.w_chat_speed}} on
the 4-core CPU; the ASR model has no speed measurement for this tier yet, which the table shows as a dash. More broadly, a
commercially usable toolkit covers {{x.kit.n}} of {{x.kit.nsub}} sub-areas in {{x.kit.disk}} GB of disk, with no model needing more than
{{x.kit.peak}} GB of memory ({{k.kit_missing}} is the one sub-area it does not cover).

Table: [T7](tables/T7_worked_example.md).

## 14. The 2.5-bit split was chosen after seeing the data

**Answer.** Agreed, and the r6c draft labels it post hoc and calls the reader rule provisional. With exact
file sizes the larger-model-at-fewer-bits choice wins {{x.mem.wins}}, ties {{x.mem.ties}} and loses {{x.mem.losses}} of {{x.mem.pairs}} comparisons; at
2.5 bits or more it is {{x.mem.ge.wins}} wins in {{x.mem.ge.pairs}} with no losses, and both losses are 1-2-bit files. The
comparisons are not independent ({{x.mem.pairs.qwen3}} of {{x.mem.pairs}} involve Qwen3), so we present it as a description,
not a test.
