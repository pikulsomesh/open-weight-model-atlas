# Frontier reference models on NVIDIA's hosted API

Measures IFEval and GPQA Diamond on large open-weight reference models served by NVIDIA's OpenAI-compatible API
(build.nvidia.com), with the prompts, decoding and scoring of the edge runs (`ifeval/run.py`, `gpqa/run.py`). Edge
scores can then be divided by a reference that is measured with the same protocol, not only the published one.

- Models: `models.yaml` (atlas id -> candidate API ids; resolved against the live `/v1/models` list, never guessed).
- Trigger: push to `claude/**` with `[nim ...]` in the head commit message (filters in `plan.py`), or dispatch
  `.github/workflows/nim-eval.yml`. Results: `docs/reports/nim_run<id>.csv`, `_items.csv`, `nim_catalog_run<id>.json`.
- Key: the repo secret `NVIDIA_API_KEY` (added 2026-12-14; plan.py also accepts the other names in KEY_NAMES); only secret names are logged.
- Evidence label: MEASURED, hosted API, precision as served. The provider does not disclose precision or serving
  stack per request, and greedy decoding on batched GPU servers is not bit-deterministic: `repeats=` measures that.
- Differences from the runner protocol: thinking is toggled with `chat_template_kwargs` (recorded per item:
  `think_seen`); `forced` mode (`forced_api`) asks for the letter in a follow-up turn because a chat API cannot
  prefill the assistant turn; endpoints that reject `temperature: 0` fall back to 0.01/top_p 0.01 (recorded).

## Runs
- 2026-12-14 ~05:40 UTC: first full run (run 49220633886) cancelled after 2 h: one job per shard queued behind the shared runner pool (3 of 144 jobs started). Re-launched ~07:50 UTC with one packed job per (model, repeat). Config: `[nim ref_repeats=3]` (10 models, IFEval + GPQA nothink/forced; GPQA think
  at 16,384 tokens for Kimi K3.1 Pro only; 3 repeats for Kimi, 1 for the rest). The key is shared with another
  job, so throughput is lower than the endpoint's best case.
- 2026-12-14 ~19:45 UTC: Gemma-3-4B/12B re-launched alone (every request failed in run 49237335621; the pack log
  now prints the first error).
- 2026-12-15 ~00:40 UTC: run 49237335621 merged with partial coverage (429 rate limits; 290-min task deadline).
  Thinking-off was ignored by Mistral-Large-4, GLM-5.3-Flash and Inkling-2-Mini (rows relabelled
  nothink_ignored by the analysis); Bolt-E4B and Gemma-3 return HTTP 404 for this key. Resume support added
  (`resume=<run id>`: ask only unanswered items, merge pools by item, `res-pooled` artifact carries all rows
  forward). Resumes: Kimi GPQA (nothink/forced/think) and Nemotron Ultra/Super/Lightning (IFEval + GPQA).
- Resume A (Kimi GPQA) and resume B (Nemotron models) run as separate nim-eval runs.
- 2026-12-15 ~10:50 UTC: second resumes (Kimi from 49427025485, Nemotron-Super from 49427085761). Resume A was triggered twice (49427025485 and 49427496499 asked the same items: 158/164 overlapping GPQA answers agree), so the analysis pools GPQA items across runs, first answer wins. Nemotron-Super resume pushed separately.
- 2026-12-15 ~21:00 UTC: Kimi GPQA 16k-budget row completed by resume (ACL round 8 ask).
- 2026-12-16 ~01:10 UTC: the last 23 Kimi 16k items failed with HTTP 504 (gateway timeout on long non-streamed generations) and 503 (overloaded). run.py now streams when the budget is > 8,192 tokens; resumed again.
- 2026-12-16 ~05:10 UTC: streaming fixed the 504s; Kimi 16k think row complete (198; 16 replies truncated at 16,384 = wrong). Long-budget forced re-ask of those 16 items (mode forcedlong, label forced_long_api).
