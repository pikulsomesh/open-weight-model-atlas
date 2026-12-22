# Runs and records

| Folder | What it records |
|---|---|
| [rebuild-2026-12-22/](rebuild-2026-12-22/) | The full rebuild of 2026-12-22: counts before and after, every model that left or changed group and why, helper repositories taken out, corrected sizes, and models whose speed or file size was still missing |
| [rehearsal-2026-12-22/](rehearsal-2026-12-22/) | The trial of that rebuild: conflicts, problems found, and models that would leave the small group |
| [memory-check/](memory-check/) | `files_tested.csv` is the list for both memory checks; `run48649716052_failed.csv` is the first one, which failed. The second is `docs/reports/memcheck_run48671868182.csv` |
| [offline-rebuilds/](offline-rebuilds/) | Can a build be repeated from its saved inputs, without network? Three builds of December 2026 came out identical. `raw_manifest_*.tsv` lists the inputs with their checksums. The record of the third check will be added later |
| [license-drift/](license-drift/) | License fields of the 2026-12-09 build and the script that compares two builds. Between that build and the next snapshot, 4 of 13,339 records changed tier: one real change of license, one license added, two effects of our build |

Kept elsewhere:

- Every daily and weekly update since 2026-12-10, with logs: branch [`growth-stats`](https://github.com/pikulsomesh/open-weight-model-atlas/blob/growth-stats/UPDATE_RUNS.md)
- Speed runs: `bench/results/`; quality runs: `data/measured/quality/`; router runs: `bench/router/results/`, `bench/hotswap/results/`
- What each update changed: `docs/changelog/`, `data/changes/`

GitHub deletes the logs and files of a run after about 90 days, so a run number here may stop opening. The result files stay.
