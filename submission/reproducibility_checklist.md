# Reproducibility and resource checklist

ICML 2027 has no mandatory paper checklist (author instructions and call for
papers, read 2026-12-08; process updates were promised by Dec 15, re-check then).
This checklist follows the NeurIPS paper checklist and the questions the ICML
2027 contribution-types page asks of a Datasets, Evaluations and Benchmarks
paper (supported claims, assumptions and limits, licensing, provenance,
annotation, bias, contamination, intended use). It ships in the supplementary
material. Paths are relative to the repository root.

## Claims and limits

| Question | Answer | Where |
|---|---|---|
| What scientific claims does the resource support? | Within-sub-area comparisons of edge-sized open-weight models against the best open-weight model, by license tier, quantization level and compute tier. Not cross-sub-area rankings, not real-world task quality, not legal clearance. | paper (introduction, limitations); `paper/metadata/datasheet.md` (Uses) |
| Under which assumptions? | Scores are ratios to a reference that moves with each snapshot; published scores are taken at face value unless re-measured; predicted speed comes from a bandwidth model fitted on measured runs. | `docs/project-knowledge/05_normalization.md`, `06_speed_protocol.md` |
| Are limitations stated? | Yes: coverage bias toward popular, documented, English-centric models; arena biases; contamination; predicted vs measured evidence; reduced video protocol. | paper Limitations; datasheet; Croissant `rai:dataLimitations`, `rai:dataBiases` |
| Is every number tagged by evidence? | Yes. MEASURED, PUBLISHED and PREDICTED are stored per value and never mixed in one statistic. | `config/atlas.schema.json` (`evidence_level`) |

## Data

| Question | Answer | Where |
|---|---|---|
| Is the data released in full, without a request to the authors? | Yes: the snapshot, the license audit and every raw measurement row. | `site/data/atlas.json`, `site/data/licenses.json`, `data/measured/`, `bench/results/` |
| Machine-readable metadata? | Croissant 1.0 with Responsible-AI fields, validated with `mlcroissant` in CI; every record set loads. | `paper/metadata/croissant.json` (`make croissant`) |
| Datasheet? | Yes (Gebru et al. question list). | `paper/metadata/datasheet.md` |
| Provenance of each value? | Source id, URL, access date, setting string and evidence level per value; source reuse terms per source. | `config/sources.yaml`; `raw_scores[*]` in the snapshot |
| Redistribution rights? | Values from sources whose terms do not allow redistribution, or could not be confirmed, are stored as single per-model values with a link. | `config/sources.yaml` (`redistributable`) |
| Licenses of the release | Data CC BY 4.0; code MIT; third-party values keep their sources' terms. | `DATA_LICENSE`, `LICENSE` |
| Personal or sensitive data? | None: model metadata and benchmark results only. No human subjects. | datasheet |
| Human annotation and agreement | License tiers by a fixed decision procedure with the governing clause quoted; a random sample coded twice, Cohen's kappa 0.96. Benchmark-to-model matching audited on 50 sampled matches, 49 correct. | `docs/project-knowledge/03_license_tiers.md`, `curated/license_audit/` |
| Contamination | Published scores can be contaminated; the atlas flags self-reported values and re-measured a sample of them (IFEval re-check). | `docs/reports/ifeval_recheck_*.csv` |
| Maintenance | Monthly automated refresh through a reviewed pull request; immutable, checksummed snapshots; changelog per snapshot. | `.github/workflows/monthly-refresh.yml`, `docs/changelog/` |

## Measurements

| Question | Answer | Where |
|---|---|---|
| Hardware | GitHub-hosted runners: 4 vCPU / 16 GB x64 for every model, plus arm64 Linux and an M1 macOS VM for the top models per sub-area; CPU model logged per row. | `docs/project-knowledge/06_speed_protocol.md` §1 |
| Software versions | One llama.cpp and one whisper.cpp commit pinned per run and stored in every row; Python requirements pinned per harness. | `06_speed_protocol.md`; `quality/requirements/` |
| Repeats and error bars | Speed: one warm-up, three timed repeats, all samples stored with mean and SD. Quality: 95% percentile bootstrap over items, 1,000 resamples, seed 0. | `06_speed_protocol.md`, `08_quality_protocol.md` |
| Fixed inputs and seeds | Evaluation subsets are built once per run from official downloads with fixed seeds, with SHA-256 manifests; generation tasks use fixed prompts and seed 42. | `08_quality_protocol.md`, `07_quant_retention_protocol.md` |
| Can each number be traced to a run? | Yes: every measured row carries its Actions run id. | `data/measured/`, `bench/results/` |
| Total compute | Free GitHub-hosted CI minutes only; no GPUs. | workflow files |

## Code

| Question | Answer | Where |
|---|---|---|
| Is all code released? | Yes: ingestion, matching, normalization, build, measurement harnesses, figure and number generation. | `pipeline/`, `bench/`, `quality/`, `retention/`, `paper/*.py` |
| One command to rebuild the snapshot? | `make data` (ingest, build, validate). | `Makefile` |
| One command for every paper number and figure? | `make figures` (`paper/figures.py`) writes them with input SHA-256s in `paper/generated/provenance.json`. | `paper/figures.py` |
| Tests | `pytest tests` and schema validation run in CI on every pull request. | `.github/workflows/validate.yml` |
| How to run the measurement workflows | The workflow files are the exact recipes; the anonymized copy keeps them under `ci/workflows/`. | `.github/workflows/` |

## Anonymity for review

| Question | Answer | Where |
|---|---|---|
| Code and data link | Anonymous mirror of a branch that is regenerated from `main` and frozen at the deadline. | `submission/README.md` |
| Usable site | Anonymous copy of the website built from the same branch. | `submission/README.md` |
| Identifying strings | Removed by `tools/anonymize_repo.py`; every file is scanned before each sync. | `submission/anonymize.yaml` |
