# qeval: paired quantization evaluations on GitHub-hosted runners

Why: earlier quality runs scored each quant in a different job (sometimes a different llama.cpp build or uploader)
and never logged the Hub revision. qeval scores **every quant of a model on the same shard in the same job**, so a
Q4-vs-Q8 (or Q2-to-BF16 ladder) comparison shares the machine, the build, the prompts and greedy decoding, and the
difference is paired item by item.

- Models, named sets, sharding costs: `models.yaml`. All quants of a model come from one GGUF repo (the same repos as
  `retention/models.yaml`, so MC/KLD retention, speed and generative retention join on the same files).
- Plan: `plan.py` pins the GGUF repo to its current commit, finds one file per quant there, and records the original
  model's revision. Jobs download at that revision and check each file's SHA-256 against the Hub's LFS record.
- Run: `run.py` (tasks: `ifeval`, `gpqa`, `humanevalplus`, `gmmlu`, `speed`). One JSON per (quant, mode, shard) with
  per-item rows and provenance: model and GGUF revisions, file hash, dataset revision, llama.cpp commit and build,
  chat-template hash, CPU model, runner image, package versions, decoding settings, run/job ids.
- Merge: `merge.py` writes `docs/reports/qeval/<task>_run<id>_{items.csv.gz,summary.csv,paired.csv}` and
  `qeval_run<id>_provenance.json`. Paired stats: mean delta vs the reference (BF16 if run, else Q8_0) with a paired
  bootstrap 95% CI, discordant counts, exact McNemar (0/1 scores) or exact sign test (IFEval's fractional score).
  Model responses are kept only in the run artifacts (90 days).

Trigger: push to a `claude/**` branch whose head commit SUBJECT carries the tag, e.g.
`[qeval task=ifeval set=ladder]`, `[qeval task=gpqa set=gpqa modes=nothink]`,
`[qeval task=gmmlu models=qwen3-4b quants=Q8_0,Q4_K_M langs=en,sw limit=5 shards=1]` (limit = smoke, not committed).
Options: `set= models= quants= modes= shards= only= limit= runners= budget= langs=`. Never write the tag in a commit
body (workflows match it anywhere in the message).

Evidence level: MEASURED (project-run, GitHub-hosted 4 vCPU / 16 GB runners). x64 runners mix CPU SKUs; quality is
paired within a job, and speed rows carry the CPU model.

Run log (Dec 2026, ACL RQ2 support): smoke tests per task first (limit=, not committed), then the named sets
`code`, `mling`, `ladder`, `speed`. GPQA pairs are run by the RQ2 thread with `gpqa/` and are not duplicated here.

Paused 2026-12-16 06:58Z at the ACL lead's request (GPQA grid needs the runners); run 49570265085 cancelled, finished jobs harvested.

Resumed 2026-12-22 for the atlas (shared runners): batch A = Hermes-3-8B BFCL (2 shards; two earlier attempts failed
after 1-2 h with logs expired), batch B = `speed` set on x64 only (Q8_0 vs Q4_K_M, 22 jobs; launched separately).
