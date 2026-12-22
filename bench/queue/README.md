# Gap queue

Written by `tools/coverage_audit.py` (run `make coverage`, and after every data build).

- `speed_gaps.csv`: every edge model without a MEASURED speed, with the reason, the runner task and the last error.
- `speed_gaps.txt`: the models a plain run can close (not run yet, timed out, or a failure the harness now fixes).
  ASR and TTS are left out while other work owns those re-runs.

Run the queue on GitHub-hosted runners by pushing to a `claude/**` branch with
`[bench tasks=catalog runners=linux-x64 breadth=1 batch=8 queue=1]` in the commit message.
`queue=<path>` points at another list; `areas=` narrows it to some sub-areas.

Hand-written lists: `speed_backfill_2026-12-22.txt` (models left without a usable speed by the whole-size rebuild) and
`fp32_reruns_2026-12-22.txt` (speeds labelled FP32 that may be half precision; run with `hf_variants=FP32`; 303 of 367 are still in the catalog).
