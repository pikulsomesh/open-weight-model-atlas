# Where the results are

Every result in the atlas, the file that holds it and the code that made it. Numbers are kept in those files and on the site, so this page never goes out of date with them.

Analyses built on this data, [negative results](../results/negative-results/README.md), run records and limitations are in [`results/`](../results/README.md).

## The atlas itself

| What | File | On the site |
|---|---|---|
| All models, files, scores, speeds and memory needs | `site/data/atlas.json.gz` (`python -m pipeline.atlas_file unpack` writes the plain file) | [Find a model](https://pikulsomesh.github.io/open-weight-model-atlas/) |
| The same as tables | made by `tools/build_downloads.py` ([details](data_downloads.md)) | [Get the data](https://pikulsomesh.github.io/open-weight-model-atlas/downloads.html) |
| Current totals and what each one counts | made by `tools/atlas_counts.py` | [Research](https://pikulsomesh.github.io/open-weight-model-atlas/about.html#coverage-sec) |
| Scored and measured models per task | [reports/coverage.md](reports/coverage.md) | |
| Fixed copies that do not change | `snapshots/`: 2026-12.2 is the current one, and it corrects 2026-12.1 | |

## Our own measurements

All of these ran on GitHub's hosted computers. Each row in the result files names the run or the machine it came from.

| What | Results | Code | Protocol |
|---|---|---|---|
| Speed and peak memory | `bench/results/` | `bench/` | [06](project-knowledge/06_speed_protocol.md) |
| Quality: speech to text, text to speech, voice cloning, rerankers, segmentation, image generation and editing, music | `data/measured/quality/` | [`quality/`](../quality/README.md) | [08](project-knowledge/08_quality_protocol.md) |
| Quality kept after compression | `curated/quant_retention_measured.csv` | `retention/` | [07](project-knowledge/07_quant_retention_protocol.md) |
| Instruction following: published scores measured again | `docs/reports/ifeval_recheck_run*.csv` | `ifeval/` | in the code |
| Audio understanding | `docs/reports/mmau_check_run*.csv` | `mmau/` | in the code |
| Audio understanding, larger models: our own runs of quantized files on 20 questions per task (not RAIL leaderboard scores) | `docs/reports/rail_run*.csv` | `rail/` | in the code |
| Visual math: our own runs of quantized files with a local judge model (not MathVista leaderboard scores) | `docs/reports/mathvista_run*.csv` | `mathvista/` | in the code |
| Peak memory against our estimate | `docs/reports/memcheck_run48671868182.csv` | in the notes | [04](project-knowledge/04_compute_tiers.md) |
| Mixture-of-experts models partly outside memory | `bench/moe/results/` | `bench/moe/` | [notes](moe_partial_memory.md) |

Runs we left out, and why: `curated/measurement_exclusions.csv`. Runs whose precision was wrong or not logged: `bench/half_precision_runs.csv` and `bench/unlogged_precision_models.csv`.

## The router

| What | Results | Notes |
|---|---|---|
| Pilot: does a small router pick the right model? | [`bench/router/results/report.md`](../bench/router/results/report.md) | [router_design.md](router_design.md) |
| Sessions that switch between models in 16 GB | `bench/hotswap/results/` | [hotswap_design.md](hotswap_design.md) |

## Predictions

| What | File |
|---|---|
| Speed model, its ranges and its error on held-out runs | `bench/calibration/speed_model.json`, [04](project-knowledge/04_compute_tiers.md) |
| Published device speeds used to fit it | `bench/calibration/published_device_speeds.csv` |

## Licenses, model families and languages

| What | File |
|---|---|
| License audit, with the clause behind each tier | `curated/license_audit.yaml`, `curated/license_files.yaml` |
| Duplicates and derived models | [reports/lineage.md](reports/lineage.md), `site/data/lineage.json` |
| Languages each model claims | [reports/languages.md](reports/languages.md), `site/data/languages.json` |

## Checks on the data

| What | File |
|---|---|
| Are scores matched to the right model? Hand check of 50 | `curated/audit/match_precision.csv` |
| Do two readings of a license agree? Hand check of 50 | `curated/audit/license_second_coding.csv` |
| Models missing from the atlas | [reports/recall_sweep.md](reports/recall_sweep.md), [reports/hub_probe.md](reports/hub_probe.md) |
| Tasks and models that still need results | [reports/coverage_audit.md](reports/coverage_audit.md), `docs/reports/quality_gaps.csv` |
| Leaderboard names that match no model | `docs/reports/unmatched_scored.tsv`, `docs/reports/unmatched_named.tsv` |
| How current each score source is | [reports/source_dates.md](reports/source_dates.md) |
| Known problems to fix | [snapshots/NEXT_FIXES.md](../snapshots/NEXT_FIXES.md) |

## Speeds from other people's computers

Reports sent through the [speed test](../speedtest/README.md) are labelled USER-REPORTED. They have their own page and change no score, speed or pick in the atlas.
