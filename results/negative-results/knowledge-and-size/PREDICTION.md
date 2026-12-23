# Do knowledge-heavy tests reward model size most? Labels and prediction

Written 2026-12-22T01:39:38Z, before any score in the test table was looked at.
Seen beforehand: column names, model names, sizes, families, and how many models each benchmark covers. Not seen: any score.

## Why this test
In the first test (run 50934278099) the widest gaps between small and large models were on MMLU-Pro and MMMU. That pattern was noticed after the fact, so it needs a fresh test on other benchmarks.

## Data
Published base-model table of Ruan et al. (observational scaling laws, 2405.10938), file eval_results/base_llm_benchmark_eval.csv, 148 models with sizes, 49 above 10B parameters.
sha256 511996815735a4c46251dc585dcc525e370d148201f86561e6f927f9df2d0db8
No release dates in the table, so size is compared within model families instead (family fixed effects). Families of one size add nothing to the slope.

## Labels (fixed)
- Knowledge: MMLU, ARC-C (school and exam facts).
- Other: HellaSwag, Winograd, XWinograd (everyday inference and language), GSM8K (grade-school arithmetic).
- Left out: TruthfulQA (measures resisting common falsehoods, fits neither label). HumanEval is left out of the main test because it covers fewer models and is code; it is added to "other" as a check.

## Panel
General-purpose models only: Codegen, CodeLlama, DeepSeek-Coder, DeepSeek-Coder-V2, StarCoder and StarCoder2 are left out. Models must have all six main benchmarks.

## Prediction
P1 (main). Mean size slope of the knowledge tests minus mean slope of the other tests is above zero, with a 95% interval that excludes zero. Slope = standard deviations of the score per tenfold parameters, within family. Interval: 2,000 bootstrap draws of whole families.
P2. The best model at or below 10B, as a percentage of the best above 10B, is lower on both knowledge tests than on every other test.

## Reading the result
- P1 and P2 hold: supported. P1 only or P2 only: mixed. Neither: not supported, and no write-up may say it.
- An interval for P1 wholly below zero counts as evidence against.

## Checks reported whichever way they go
Models of 1B and larger only; no family effects; each benchmark dropped in turn; scores above chance (MMLU, ARC-C and HellaSwag 25%, Winograd and XWinograd 50%, GSM8K 0%); HumanEval added to "other"; first differences are not used.

## Limits known in advance
- The labels are ours (made by the AI assistant doing this analysis), not an independent coder's.
- Only two knowledge tests, and MMLU is the parent of MMLU-Pro, so this is not fully independent of the first test. ARC-C is the cleaner new one.
- Typical scores on these well-known benchmarks are public knowledge, so the prediction is fixed in advance but not blind to the field.
- Base models up to 2024, and text only.
