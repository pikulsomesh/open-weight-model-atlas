# Paired quantization evaluation protocol (qeval)

Scope: generative and multilingual quality retention of GGUF quants, plus long-context speed, on GitHub-hosted
runners (x64 and arm64, 4 vCPU / 16 GB). Harness and trigger syntax: `qeval/README.md`.

Design rules
1. Same repo, same revision: all quants of a model come from one GGUF repo pinned to one commit; the job checks each
   file's SHA-256 against the Hub's LFS record before use.
2. Same job: every quant of a (model, shard) is scored inside one job, so pairs share the CPU, llama.cpp build,
   prompts, and greedy decoding (temperature 0, top_k 1, seed 0).
3. Per-item rows: paired tests use the item-level 0/1 (or fractional) scores; no pooled-only numbers.
4. Provenance per file: original-model revision, GGUF repo revision, file hash and size, dataset revision, llama.cpp
   commit and build string, chat-template hash, CPU model, runner image, Python package versions, run/job ids, UTC
   date, wall time.

Tasks and settings
| task | items | decoding | score |
|---|---|---|---|
| IFEval | google/IFEval, 541 | chat template, thinking off where switchable, max 1280 tokens | mean(prompt strict, instruction strict), lm-eval checker |
| GPQA Diamond | 198 | simple-evals zero-shot CoT, options shuffled with seed 1000+k, budget 4096 tokens; nothink and forced (budget forcing) | accuracy, unanswered = wrong |
| HumanEval+ | 164 | max 1024 tokens, thinking off | pass@1 on base + plus tests (EvalPlus) |
| Global-MMLU-Lite | 400 per language, 10 languages | 0-shot, English instruction, 'Answer:' prefilled | argmax next-token log-probability over A-D |
| Speed | - | llama-bench, 4 threads, 1 warm-up + 3 timed repeats | prefill tok/s at 512/4096/16384 (TTFT = prompt tokens / prefill rate) and tg64 at depth 0/4096/16384 |

Statistics: paired mean difference vs the reference (BF16 when run, else Q8_0) with a 4,000-sample paired bootstrap
95% CI; exact McNemar test on discordant items for 0/1 scores; exact sign test for fractional scores.
