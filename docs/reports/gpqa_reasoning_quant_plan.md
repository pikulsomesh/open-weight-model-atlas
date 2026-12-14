# Paired GPQA Diamond, Q8_0 vs Q4_K_M, reasoning models (ACL RQ2)

Why: the RQ2 GPQA result (thinking on, -11.6 points at Q4_K_M) rests on one model (Qwen3.5-9B) under a 4,096-token
budget that 91% of traces hit. This extends it to more reasoning models under a budget that rarely binds.

Protocol: gpqa/run.py unchanged (198 GPQA Diamond items, options shuffled with seed 1000+k, simple-evals zero-shot
CoT prompt, greedy, model chat template). Budget 16,384 generated tokens. Modes: forced (thinking on; at the budget
the thinking is closed and "Answer:" forced) for all; nothink also for the hybrid Qwen3 models. Same Hugging Face
repository for both precisions (checked in the plan log); same llama.cpp ref pinned per run.
Models (<= 4B so a 16k budget fits the 5.5 h job limit on 4-vCPU runners): Qwen/Qwen3-1.7B, Qwen/Qwen3-4B,
deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B, microsoft/Phi-4-mini-reasoning.
Pairing: tools/gpqa_paired.py on the Q8_0 and Q4_K_M runs (exact McNemar, paired bootstrap).

Run log (appended per trigger commit):
- smoke Q8_0, 2 shards x 1 item, all four models, forced
- gguf header metadata (imatrix flags) for every file in the study: tools/gguf_meta.py via gguf-meta.yml
- smoke Q8_0 run 49210021017: Qwen3-1.7B answered in ~5 min/question at 16k budget (llama.cpp b13258-0f8f3d7b9)
- full runs: workflow_dispatch with llama_ref=0f8f3d7b93ffb4db5b0ab5b159fe94b13d6593c9 for both precisions (one pinned
  build), revision=pin (Hugging Face commit of each GGUF repo recorded per row), shards=40, budget=16384
  - Qwen/Qwen3-1.7B,Qwen/Qwen3-4B: modes=forced,nothink; Q8_0 and Q4_K_M
  - deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B,microsoft/Phi-4-mini-reasoning: modes=forced; Q8_0 and Q4_K_M
- IFEval same-build re-run of the 24 pairs: ifeval/pairs_same_build.yaml, same llama_ref, revision=pin, Q8_0 and Q4_K_M;
  per-prompt results in docs/reports/ifeval_items_run*.json.gz
