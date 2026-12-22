# Datasheet: Open-Weight Model Atlas

*Updated 2026-12-22. Follows the question list of Gebru et al., "Datasheets for Datasets" (CACM 2021). Counts, checksums and dates for a given snapshot are in the Croissant record (`paper/metadata/croissant.json`, regenerated from the snapshot by `make croissant`), which is the authority if the two ever differ. The anonymized copy for review replaces repository links with the anonymous mirror.*

## Motivation

**Why was the dataset created?** To answer one question across modalities: which open-weight model should I use for this task, on this hardware, under this license? Leaderboards cover one modality at a time, at full precision, on datacenter hardware, and do not record licenses. Quantization studies are one-off text evaluations. License audits are not linked to performance. The atlas joins the three.

**Who created it and who funded it?** Withheld for anonymous review. No external funding; all measurements run on free GitHub-hosted CI runners.

## Composition

**What do the instances represent?** Three record types in one JSON file:
- `records[]`: one model × one quantization variant (original weights are a record with `quant_method: none`).
- `cells[]`: the compute-tier × model matrix per sub-area, i.e. the best feasible variant of a model on a tier.
- `references[]`: the reference (best) model per sub-area × metric × frontier (overall, commercial).

**How many instances?** Snapshot 2026-12.2: 5,127 models (3,981 in the edge set, 1,146 larger reference models), 16,691 records (a model's original weights, one compressed file of it, or a load-time 8-bit setting), 57,280 compute-tier x model cells and 89 reference entries, across 24 sub-areas. The live atlas grows every day; its current totals are on the website and are computed by `tools/atlas_counts.py`.

**Is it a sample?** The edge set is every open-weight model in a v1 sub-area with at least one variant that runs on a 4-core CPU with 16 GB RAM (up to about 9B parameters at 4 bits); models of at most 4B get the full quantization ladder, 4-9B models the variants that fit. Coverage is reported per evidence level (cataloged, published score, measured speed, measured quality); larger models are included only as frontier references with published scores. Within that, it covers models that (a) carry a Hugging Face `pipeline_tag` mapped to a v1 sub-area and (b) either appear in at least one of the sub-area's benchmark sources or rank among the most-downloaded models of that sub-area (thresholds in `config/pipeline.yaml`). This favours popular, documented models. Inclusion rules are in the repository so anyone can audit the selection.

**What data does each instance contain?** Identity and lineage; parameters; quantization method and bits; format, disk size, estimated minimum memory; license id, tier A–E, conditions, per-use-case verdicts, decision source and treatment note; raw benchmark scores with source, setting and date; normalized scores (overall and commercial); quality retained; per-tier memory fit and speed. Full field list: `docs/project-knowledge/02_schema.md`.

**Labels?** License tiers are the only human annotation. A random sample was coded a second time; agreement was Cohen's kappa 0.96 (`curated/audit/license_second_coding.csv`). Everything else is collected or computed.

**Missing information?** Missing benchmark values are left out and lower a `coverage` field; scores with coverage under 0.5 are null. Sub-areas with no credible benchmark are marked unscored or proxy. Speed on uncalibrated tiers is null.

**Relationships between instances?** Variants point to their original via `model_id`; models to their base via `base_model`; models to license audit entries via `family`.

**Splits?** None. It is not a training set.

**Errors, noise, redundancy?** Benchmark self-reports can be biased; arena ratings carry sampling bias; CI runners vary in CPU model (logged per row); matching of benchmark names to repositories can err (auto-accepted only above a confidence threshold; the rest is human-reviewed). Every value carries an evidence level (MEASURED, PUBLISHED, PREDICTED). Match precision was audited on a random sample of 50 matched entries (49 correct, `curated/audit/match_precision.csv`).

**Self-contained?** It links to external sources (leaderboards, model cards, license files) with access dates. Scores are stored, so the snapshot stays usable if a source disappears. Reuse terms are recorded per source (`redistributable` in `config/sources.yaml`). Scores from sources that do not clearly allow republishing are kept in the repository with a link to the source, and left empty in the downloads and releases.

**Confidential, offensive, or personal data?** No. Only public model metadata and benchmark results.

## Collection process

**How was data acquired?** Hub API and public benchmark repositories, fetched by `pipeline/` in a scheduled GitHub Actions job; speed and part of the quality data measured by `bench/`, `quality/` and `retention/` on GitHub-hosted runners (4 vCPU / 16 GB), with every raw repeat in `bench/results/` and `data/measured/`; licenses from the license files and cards, read by the rule engine and by hand for the audited families.

**Who was involved?** The authors and automated pipelines. Community speed submissions are accepted through a template and labelled `measured_by: community`.

**Timeframe?** Monthly snapshots from 2026-12, with daily additions and a full weekly rebuild in between. Benchmark values carry their own `as_of` dates; measurements carry their CI run id.

**Ethical review?** Not applicable: no human subjects or personal data.

## Preprocessing

Name and lineage matching; unit conversion; normalization against the best open-weight model per sub-area and metric (`ratio_v1`, `docs/project-knowledge/05_normalization.md`); memory and fit estimates; speed estimates from a bandwidth model fitted on measured runs only. Raw ingested files are kept as CI artifacts for each run, and raw speed repeats are released.

## Uses

**Intended:** choosing a model for a task, hardware and license need; research on quantization retention across modalities, on the commercial-vs-overall frontier gap and on speed estimation.

**Not intended:** ranking models across sub-areas; legal decisions (tiers are not legal advice); claims about real-world task quality without separate validation; marketing claims about vendors.

**Risks:** a reader may treat a normalized score as absolute quality, or a license tier as legal clearance. The site and paper say otherwise wherever these appear. Easier local deployment also lowers the barrier to unmonitored use of capable models. Each model's acceptable-use terms are linked.

## Distribution

In the code repository (`site/data/atlas.json.gz` plus the raw measurement files), with the Croissant record (`paper/metadata/croissant.json`). During review, reviewers get an anonymized mirror of the repository and an anonymous copy of the website, both regenerated from the same commits. A Zenodo deposit with a DOI per release follows the review period, because Zenodo records name their creators. Data license CC BY 4.0; code MIT. Third-party values keep their sources' terms, recorded per source.

## Maintenance

**Who maintains it?** The authors. A daily CI job adds new models, and a weekly one rebuilds everything and opens a refresh pull request listing reference-model changes, license-tier changes and suspicious jumps for human review before merge.

**Errata?** Snapshots are immutable. Corrections land in the next snapshot and are listed in its changelog.

**Will older versions stay available?** Yes. Every snapshot stays in the repository with its checksum. Published releases also get a DOI.

**Can others contribute?** Yes, through pull requests: speed results via the community template (machine spec, backend commit, raw repeats required), license corrections with the quoted clause, and new benchmark sources with their reuse terms.

**Hand-off plan:** the pipeline needs only the repository, free CI runners and a Hugging Face token. There is no second maintainer yet; `CONTRIBUTING.md` and the workflow files document every step needed to take the pipeline over.
