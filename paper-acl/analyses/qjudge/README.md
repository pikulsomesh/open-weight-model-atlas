# Q4 vs Q8 pairwise judge (ACL RQ2 add-on)

Asks whether 4-bit quantization changes open-ended answer quality in ways a binary checker misses.
Inputs are the IFEval responses already generated on GitHub-hosted runners for 24 same-repo
Q4_K_M / Q8_0 pairs (greedy, same prompts); nothing is regenerated.

1. `build_pairs.py`: matches responses by prompt, measures how often Q4 and Q8 outputs are byte-identical,
   samples up to 80 differing pairs per model (seed 20261214) and 48 identical placebo pairs.
2. `judge.py`: Claude (`claude-opus-5-5`, effort low, structured JSON verdict, Message Batches at 50% price)
   gives an Arena-Hard 5-point verdict. Position swap on every pair, a repeated judgment on 15% of pairs,
   placebo pairs. `estimate` uses the free token-count endpoint; `submit` refuses above `--max-usd`.
3. `analyze.py`: win rate of Q4 vs Q8 (on differing pairs and over all prompts), position bias, swap
   consistency, self-consistency (weighted kappa), placebo accuracy, length-controlled win rate, and
   agreement with the IFEval checker. Writes `paper-acl/generated/acl_qj_numbers.tex` (`acl.qj.*`).

Runs on GitHub Actions (`.github/workflows/qjudge.yml`), stages `prepare` -> `submit` -> `collect`,
outputs in `paper-acl/generated/qjudge/`. The judge never sees model names, quant labels or checker results.
