# quality/

Measured quality evals for sub-areas without usable public leaderboards (ASR, TTS, reranking,
segmentation, text-to-image). Protocol: [`docs/project-knowledge/08_quality_protocol.md`](../docs/project-knowledge/08_quality_protocol.md).

| File | Role |
|---|---|
| `models.yaml` | curated models, handlers (pip/apt per handler), batching, caps, exclusions with reasons |
| `catalog_auto.py` | adds `bench/catalog.json` models by conservative name/metadata rules |
| `plan.py` | builds the Actions matrix; reads `[quality ...]` filters from the commit message |
| `prepare.py` | fixed, hashed evaluation subsets from official dataset URLs |
| `run_asr.py`, `run_tts.py` (also `--mode clone`), `run_rerank.py`, `run_seg.py`, `run_t2i.py`, `run_music.py`, `run_edit.py` | score one model (and its INT8 variant) |
| `prefetch.py` | Hub downloads with rate-limit retries; the eval then runs offline |
| `merge.py` | per-job JSON → `data/measured/quality/*.csv` (pipeline long format) + anchors + per-item scores |
| `run_job.sh` | one Actions job: install, prefetch, run each model of the batch |

Trigger from a `claude/**` branch with a commit message containing, for example:

    [quality tasks=tts]                          full TTS run
    [quality tasks=asr models=whisper-tiny limit=8]   smoke test of one model
    [quality tasks=asr,rerank,seg auto=only]     catalog models only
    [quality skip=a,b merge_runs=123]            skip slugs; fold in artifacts of run 123
    [quality shard=1/2]                          half of a plan larger than 256 jobs
    [quality tasks=none merge_runs=123,456]      collect only: commit finished jobs of runs still running

## Closing coverage gaps

`docs/reports/quality_gaps.csv` (from `tools/coverage_audit.py`) lists the top-10 models per sub-area, by downloads
and by score, that have no measured quality yet, and names the harness that could measure them. Re-run the ones
listed in `models.yaml` with `[quality tasks=<task> models=<slugs>]`.

Voice cloning (task `clone`) passed its 2-item smoke test on 2026-12-07 for all seven models and the human anchor.
