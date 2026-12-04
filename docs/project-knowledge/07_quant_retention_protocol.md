# Quantization retention protocol (v0.1, draft)

How the atlas measures how much quality a quantized GGUF file keeps relative to the same
model's unquantized weights. Harness: `retention/`, workflow `.github/workflows/quant-retention.yml`.
Results: `curated/quant_retention_measured.csv` (all numbers) and `curated/quant_retention.csv`
(the factors `pipeline/normalize.py` applies, see `05_normalization.md` §5).

## What is measured

| Measurement | Tool | Data | Size |
|---|---|---|---|
| HellaSwag accuracy (acc_norm) | `llama-perplexity --hellaswag` | `hellaswag_val_full.txt` (klosax/hellaswag_text_data) | 1,000 tasks |
| Winogrande accuracy | `llama-perplexity --winogrande` | `winogrande-debiased-eval.csv` (ikawrakow/winogrande-eval-for-llama.cpp) | 1,267 tasks (all) |
| ARC-Challenge accuracy | `llama-perplexity --multiple-choice` | `arc-challenge-validation.bin` (ikawrakow/validation-datasets-for-llama.cpp) | 1,172 tasks (all) |
| KL divergence, same top-1 token, PPL ratio | `llama-perplexity --kl-divergence` | WikiText-2 test, 32 chunks × 512 tokens | ~8k scored tokens |

* The reference is the model's own BF16 GGUF (F16 if the repo ships no BF16) from the **same repo**.
  Retention is never measured against another quant.
* Models and GGUF repos are the speed harness's (`bench/models.yaml`), so speed and retention rows
  join one-to-one on `(model_id, variant_repo_id, quant_type)`. Same file-matching rule.
* llama.cpp shuffles task order with a fixed seed, so every quant of a model sees exactly the same
  task subset. Statistics are therefore paired.
* One llama.cpp commit per workflow run (recorded in `llama_cpp_sha`); CPU only, GitHub-hosted
  `ubuntu-24.04` x64 runners (4 vCPU, 16 GB). Accuracy does not depend on the machine beyond
  floating-point noise, so the runner only affects run time.

## Retention number

Chance-adjusted, so a model that collapses to random guessing keeps 0 %, not 25–50 %:

    retained_adj_pct(task) = 100 × (acc_quant − chance) / (acc_ref − chance)

chance = 0.25 (HellaSwag, ARC-Challenge), 0.50 (Winogrande). A task whose reference accuracy is within
5 points of chance is left out (the ratio is meaningless there). The per-(model, quant) factor is the
mean over the remaining tasks, with a paired bootstrap 95 % CI (2,000 resamples over tasks).
Raw ratios (`retained_raw_pct`) are kept in the measured CSV for comparison with the literature.

## How the atlas uses it (evidence levels)

* Measured CSV rows are **MEASURED**.
* `quant_retention.csv` rows with a `model_id` are same-model comparisons. Applied to that model's
  variant (score = original score × factor), the variant's score is **ESTIMATED**, because the original
  score comes from a different benchmark than the retention tasks. Factors above 100 % are capped at
  100 % (noise); the uncapped value stays in the notes.
* Bucket rows (no `model_id`) are the median over ≥2 measured models in one size bucket (`lt1b`,
  `1-4b`) and quant type; ESTIMATED. Buckets with no measured model get no row, so larger models get
  no retention-based score (small-model retention is not extrapolated to other sizes).
* Ternary/binary natively trained models are not quants and never get a factor (`05_normalization.md` §5.4).

## Known limits

* Three short multiple-choice tasks measure knowledge and commonsense, not instruction following,
  long context or coding; lower-bit quants are known to lose more on those (see `11_related_work_notes.md`).
  Store a separate factor per sub-area before applying these factors outside text.chat-like areas.
* ±1–2 points of accuracy noise at these task counts; differences above ~Q5 are mostly inside the CI.
  KLD is the more sensitive signal for high-bit quants and is reported alongside.
* imatrix calibration differs between GGUF publishers; a factor belongs to the measured repo's file,
  and applying it to another publisher's file of the same quant type is an approximation.

## Reference selection (2026-12-04)

1. The model's own unquantized GGUF (BF16, then F16), if it fits the runner disk (`--max-gb`, 9.5 GB).
2. Otherwise, an unquantized GGUF of the same weights from another publisher (`ref_repos` in `retention/models.yaml`). The reference rows keep the model's own repo as `variant_repo_id`, and `variant_file` names the file that was used.
3. Otherwise, `Q8_0` from the model's own repo (`reference_fallback`). This applies to 7–9B models, whose BF16 files are 15–18 GB. Their retention is relative to Q8_0, which the `reference_quant` column records. On the ≤4B models measured so far, Q8_0 retained a median 100% vs BF16.
