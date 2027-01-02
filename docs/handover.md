# Taking over the project

For someone who joins with nothing but this repository. Read it once, then use it as a map.

## What this is

The atlas lists open-weight AI models that run on ordinary computers. For each one it shows the published or measured quality, the speed, the memory it needs and what its license allows. The aim is to help people choose a model for a task and a computer, and to show where the evidence is missing. It covers 24 tasks in language, speech, audio, vision, images, video and search.

It is run at no cost: GitHub builds the data, runs the tests and hosts the [website](https://pikulsomesh.github.io/open-weight-model-atlas/).

## Read in this order

1. [README](../README.md): the site and the code at a glance.
2. [results/](../results/README.md): what we found, [what did not work](../results/negative-results/README.md) and the [limitations](../results/limitations.md).
3. [project-knowledge/01 to 08](README.md): the definitions. Every number depends on them.
4. [live_updates.md](live_updates.md): how the data stays current.
5. [results.md](results.md): which file holds which result.

## How the data is made

| Step | Code |
|---|---|
| Find models and their files on Hugging Face | `pipeline/ingest_hf.py` |
| Give each one a task, size and license tier | `pipeline/classify.py`, with the hand-checked files in `curated/` |
| Read published scores | `pipeline/ingest_benchmarks.py`, sources in `config/sources.yaml` |
| Estimate memory and speed | `pipeline/classify.py`, `pipeline/estimate_speed.py`, `pipeline/speed_model.py` |
| Compare scores with the best open model | `pipeline/normalize.py` |
| Build and check | `pipeline/build.py`, `pipeline/validate.py` |
| Publish | `tools/build_site.sh`, then `pages.yml` |

The result is one file, `site/data/atlas.json`, committed compressed as `atlas.json.gz`. After a clone or pull, run `python -m pipeline.atlas_file unpack`. Never commit the plain file: GitHub refuses files over 100 MB. Do not edit it by hand: change the inputs in `curated/` or `config/` and rebuild.

## What runs by itself

| Workflow | When (UTC) | What |
|---|---|---|
| `monthly-refresh.yml` | daily, and Saturday 05:17 | Adds new models daily; rebuilds everything weekly. Both publish themselves. A weekly result waits for a person, and an issue says so, if a model is missing without a confirmed reason, more than 25 are gone from Hugging Face, or a task loses many scores ([rules](live_updates.md)) |
| `atlas-extras.yml` | after each update | Extra data for the site |
| `atlas-watchdog.yml` | four times a day | Starts a missed update and opens an issue when something fails |
| `freeze-snapshot.yml` | daily, and after each update | Freezes the first full rebuild of each month as that month's snapshot and prepares a draft release. A person publishes the release |
| `license-scan.yml` | Friday | Reads the license text and model card of new models, so that Saturday's rebuild can use them |
| `lineage.yml`, `model-features.yml` | Sunday | Copies and families; model features |
| `catalog-recall.yml` | the 2nd of each month | Looks for models we miss |
| `restore-scores.yml` | the 3rd of each month | Checks that withheld scores can still be fetched |
| `growth-stats.yml` | daily | Keeps the record of all update runs |

Everything else starts by hand or with a pull request. Limits on use that only a model card states are still read by a person and go into `curated/license_lineage.yaml`. The updates need one secret, `HF_TOKEN`. The names of optional keys are in `.env.example`.

## Decisions already taken

- **Small means it runs on a 4-core computer with 16 GB of memory.** Up to 4B parameters, or up to 10B if a compressed version fits. Larger models are listed only for comparison.
- **Size counts everything a model needs to run.** This moved 42 models out of the small group on 2026-12-22.
- **Kinds of evidence are never mixed.** MEASURED (we ran it), PUBLISHED (someone else did), PREDICTED (calculated), USER-REPORTED (sent in by a reader).
- **License tiers run from A to E.** In doubt, the stricter tier. A model is never looser than the model it was made from.
- **Helper files are not models.** 177 draft heads and similar repositories were taken out in December 2026.
- **Scores are passed on only where their source allows it.** The flag is `redistributable` in `config/sources.yaml`.
- **Snapshots never change.** Corrections go into the next one.
- **Updates are a daily check**, not messages from Hugging Face ([why](live_updates.md)).
- **Our tests run on GitHub's computers only**, so that every speed comes from the same kinds of machine.

## Where things stand (22 December 2026)

- All 24 tasks have scored models, but the evidence is uneven. [coverage.md](reports/coverage.md) has the counts for each task.
- The data was fully rebuilt on 22 December. The next weekly rebuild is on 26 December. The first one of January becomes snapshot 2027-01.
- The current snapshot is 2026-12.2. It was published on 2 January 2027 as [10.5281/zenodo.25891124](https://doi.org/10.5281/zenodo.25891124) and as the GitHub release atlas-2026-12.2. Both stay as they are.

## Open work, most useful first

1. **Measure the last withheld speeds again.** 106 of 117 models whose precision was mislabelled were measured again in December 2026; 11 have no 32-bit speed yet, and 57 speeds still carry a note that their precision was not logged. Lists: `bench/half_precision_runs.csv`, `bench/unlogged_precision_models.csv`.
2. **Get outside scores where they are missing**, above all for models of 2026. The [gap analysis](../results/findings/evidence-gap-over-time/README.md) says where, and [coverage_audit.md](reports/coverage_audit.md) lists the tasks.
3. **Test speech and retrieval in other languages.** Today both are tested in English.
4. **Read the newer OpenVLM site.** Our copy stopped in September 2025.
5. **Measure memory again** with the corrected test, instead of the calculated correction.
6. **Speeds from real Macs, graphics cards and phones.** Our numbers there are predictions. Readers can send theirs with the [speed test](../speedtest/README.md).
7. The remaining items in [NEXT_FIXES.md](../snapshots/NEXT_FIXES.md).

## Working on it

```bash
python3 -m pip install -e ".[dev]"
make validate                 # configs and data
python3 -m pytest -q          # tests
tools/build_site.sh _site && python3 -m http.server -d _site
```

- Change things in a pull request. Checks must pass before it is merged.
- Do not merge a data change while an update run is publishing.
- Some words in a commit message start long test runs. They are written in brackets, for example in `quality-eval.yml`. Read the workflow before using one.
- Write an analysis plan before looking at the numbers, and file the result under `results/`, also when it fails.

## What is not in this repository

- Scores that others do not let us pass on. `tools/restore_scores.py` fetches most of them from the sources.
- Answers to a check that people are still doing.
- Analyses and texts still in preparation, and working notes. Ask the maintainer for these.
