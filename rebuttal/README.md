# Review-response kit

Ready answers to the questions reviewers are most likely to ask about the paper, each backed by a figure or
table generated from data already in this repository. Nothing here needs a new benchmark run.

- [ANSWERS.md](ANSWERS.md): an opening statement and 14 answers, each with the data it rests on, what we
  would do if pressed, and where the paper already discloses the point. Generated from
  [answers_template.md](answers_template.md).
- [figures/](figures/): R1-R6, vector PDF plus 300 dpi PNG, in the atlas figure style (`paper/style.py`).
- [tables/](tables/): T1-T7 as Markdown and CSV.
- [kit_values.json](kit_values.json): the computed values and the paper commit they came from.

## Regenerate

The kit reads the paper's generated numbers, so it needs the paper code (`paper/figures.py`,
`paper/analyses.py`) and a fresh `paper/generated/`:

```bash
python paper/figures.py                       # writes paper/generated/
python rebuttal/build_kit.py                  # writes figures/, tables/, ANSWERS.md, kit_values.json
# or, from a checkout without the paper code:
python rebuttal/build_kit.py --root ../paper-checkout
# Croissant check needs mlcroissant (pip install mlcroissant), optionally in its own venv:
python rebuttal/build_kit.py --croissant-python /path/to/venv/bin/python
```

The script stops if a number it recomputes (headline medians, metric counts, 4-bit sample sizes) differs
from the paper's, and if the answer template names a value it cannot fill. Edit `answers_template.md`, never
`ANSWERS.md`.

## Figures

**R1. The headline does not depend on small benchmarks.** A: each gap metric's best fitting model (% of the
best open model) against the number of scored models; filled = robust set (n >= 20, >= 5 models above 9B).
B: median over all gap metrics and over the robust set, under the upper bound (any file of >= 3.5 bits
fits), the lower bound (unquantized file fits) and range normalization. C: robust median with each metric
left out (dashed line = all five).

**R2. Score joins and license tiers hold up under audit.** A: share of a random sample of 50 published-score
joins that point to the right checkpoint, by source, with Wilson 95% intervals. B: pipeline license tier
against a second coding of 50 families, coded blind. C: agreement by area.

**R3. Published IFEval scores reproduce.** A: published leaderboard IFEval against our re-run (llama.cpp
Q8_0, 541 prompts) with 95% intervals; diamonds fall outside the interval. B: re-run minus published.
C: the two model-card claims we could re-run.

**R4. 4-bit weights keep embedding and ASR quality, and simulation predicts real files.** A: real llama.cpp
Q4_0 and Q4_K_M embedding files (% of the converted F16 file) against simulated Q4_0 (% of FP32), same
SciFact subset. B: share of embedding models keeping a given share of FP32 nDCG@10 under simulated 4-bit
and dynamic INT8. C: WER points added for ASR models.

**R5. Speed predictions are good on the host they were fitted on, not across CPUs.** A: predicted against
measured generation speed for every GGUF file and host pair. B: fitted bandwidth efficiency per host
(k-quants). C: error when the efficiency is fitted on the other hosts (dashed = error on the same host).
Untested devices are therefore labelled PREDICTED and kept out of findings.

**R6. The headline is stable across daily pipeline builds.** A: best fitting model (% of best) on each
robust metric for every daily build since the 16 GB scope change. B: median over the metrics present in
every build (solid) and over the paper's robust set as present (dashed; it changes only when BigCodeBench
enters the set). C: metrics whose best model and best fitting model are the same as in the paper snapshot.

## Tables

| Table | Content |
|---|---|
| T1 | Every gap metric: n, models above 9B, best and best fitting model, lower/upper/range-normalized ratios |
| T2 | Reference (best open) model per robust metric, for the recall check |
| T3 | Every text-to-video model with a VBench total |
| T4 | 7-9B text models measured against their Q8_0 file, per quant type, with CI and KL divergence |
| T5 | Router case study: accuracy and difference from the 7B generalist |
| T6 | Rank stability under the alternative normalizations S1-S5 |
| T7 | Worked decision: ASR plus chat on 16 GB devices, commercially usable files only |

The anonymous submission mirror should leave this folder out.
