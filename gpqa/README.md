# GPQA Diamond on published GGUF files

Measures GPQA Diamond accuracy of a published quantized file (e.g. the 4-bit file of the best model that fits a 16 GB machine) on GitHub-hosted runners.

- Protocol: zero-shot chain of thought (simple-evals prompt), options shuffled per question with seed 1000+k, greedy decoding, a fixed token budget per question (thinking included), answer letter parsed from the last "Answer: X" line; unanswered = wrong.
- Runner: llama-server built from a pinned llama.cpp commit, 4 vCPU / 16 GB.
- Output: `docs/reports/gpqa_run<run id>.csv` (one row per question) and a Wilson 95% interval in the merge log.
- Plan / run / merge: `plan.py`, `run.py`, `merge.py`; workflow `.github/workflows/gpqa.yml` (trigger syntax in its header).
- The dataset (Idavidrein/gpqa) is gated; the runner uses the HF_TOKEN secret.

Modes (`modes=` in the trigger): `think` (default thinking; a reply cut at the budget is wrong), `forced` (budget forcing: at the budget the thinking block is closed and "Answer:" is forced, a few tokens), `nothink` (thinking disabled in the chat template). Run 48647379159 (think, 4,096 tokens) was cancelled after 4 of 20 shards: almost every reply hit the budget inside the thinking block.
