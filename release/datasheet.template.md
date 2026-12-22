# Datasheet: Open-Weight Model Atlas, snapshot {{snapshot}}

*Follows the questions of Gebru et al., "Datasheets for Datasets" (CACM 2021). Counts come from the snapshot itself.*

## Motivation

**Why was the dataset created?** To answer one question across modalities: which open-weight model should I use for this task, on this hardware, under this license? Leaderboards cover one modality at a time, at full precision, on datacenter hardware, and do not record licenses. Quantization studies are one-off text evaluations. License audits are not linked to performance. The atlas joins the three.

**Who created it and who funded it?** Somesh Mohapatra, independent researcher. No external funding. All measurements run on free GitHub-hosted runners.

## Composition

**What do the instances represent?** Three record types in one JSON file:
- `records[]`: one model × one quantization variant (original weights are a record with `quant_method: none`).
- `cells[]`: the compute-tier × model matrix per task, i.e. the best feasible variant of a model on a tier.
- `references[]`: the reference (best) model per task × metric × frontier (overall, commercial).

**How many instances?** {{models}} models ({{edge_models}} in the edge set, {{reference_models}} larger reference models), {{variants}} records, {{cells}} device-by-model cells and {{references}} reference entries, across 24 tasks. Collected {{build_date}}.

**Is it a sample?** The edge set is every open-weight model in one of the 24 tasks with at least one variant that runs on a 4-core CPU with 16 GB RAM (up to about 9B parameters at 4 bits); models of at most 4B get the full quantization ladder, 4-9B models the variants that fit. Coverage is reported per evidence level (cataloged, published score, measured speed, measured quality); larger models are included only as frontier references with published scores. Within that, it covers models that (a) carry a Hugging Face `pipeline_tag` mapped to one of the 24 tasks and (b) either appear in at least one of the task's benchmark sources or rank among the most-downloaded models of that task (thresholds in `config/pipeline.yaml`). This favours popular, documented models. Inclusion rules are in the pipeline archive so anyone can audit the selection.

**What data does each instance contain?** Identity and lineage; parameters; quantization method and bits; format, disk size, estimated minimum memory; license id, tier A–E, conditions, per-use-case verdicts, decision source and treatment note; raw benchmark scores with source, setting and date; normalized scores (overall and commercial); quality retained; per-tier memory fit and speed. Full field list: `atlas.schema.json`.

**Labels?** License tiers are the only labels assigned by judgement; the rest is collected or computed. A random sample was coded a second time; agreement was Cohen's kappa 0.96.

**Missing information?** Missing benchmark values are left out and lower a `coverage` field; scores with coverage under 0.5 are null. Sub-areas with no credible benchmark are marked unscored or proxy. Speed on uncalibrated tiers is null.

**Relationships between instances?** Variants point to their original via `model_id`; models to their base via `base_model`; models to license audit entries via `family`.

**Splits?** None. It is not a training set.

**Errors, noise, redundancy?** Benchmark self-reports can be biased; arena ratings carry sampling bias; CI runners vary in CPU model (logged per row); matching of benchmark names to repositories can err (auto-accepted only above a confidence threshold; the rest is human-reviewed). Every value carries an evidence level (MEASURED, PUBLISHED, PREDICTED). Match precision was audited on a random sample of 50 matched entries (49 correct).

**Self-contained?** Mostly. It links to external sources (leaderboards, model cards, license files) with access dates. Scores are included only where the source allows reuse; the others are null and marked `withheld` with a link ({{scores_withheld}} withheld, {{scores_shared}} included). `SOURCES.csv` lists the terms per source.

**Confidential, offensive, or personal data?** No. Only public model metadata and benchmark results.

## Collection process

**How was data acquired?** Hub API and public benchmark repositories, fetched by `pipeline/` in a scheduled GitHub Actions job; speed and part of the quality data measured by `bench/`, `quality/` and `retention/` on GitHub-hosted runners (4 vCPU / 16 GB), with every raw repeat in `bench/results/` and `data/measured/`; licenses from the license files and cards, read by the rule engine and by hand for the audited families.

**Who was involved?** The authors and automated pipelines. Community speed submissions are accepted through a template and labelled `measured_by: community`.

**Timeframe?** Collected on {{build_date}}. Benchmark values carry their own `as_of` dates; measurements carry their CI run id.

**Ethical review?** Not applicable: no human subjects or personal data.

## Preprocessing

Name and lineage matching; unit conversion; normalization against the best open-weight model per task and metric (`ratio_v1`, see `atlas.schema.json`); memory and fit estimates; speed estimates from a bandwidth model fitted on measured runs only. The shareable raw inputs and the raw speed repeats are in this package.

## Uses

**Intended:** choosing a model for a task, hardware and license need; research on quantization retention across modalities, on the commercial-vs-overall frontier gap and on speed estimation.

**Not intended:** ranking models across tasks; legal decisions (tiers are not legal advice); claims about real-world task quality without separate validation; marketing claims about vendors.

**Risks:** a reader may treat a normalized score as absolute quality, or a license tier as legal clearance. The site and paper say otherwise wherever these appear. Easier local deployment also lowers the barrier to unmonitored use of capable models. Each model's acceptable-use terms are linked.

## Distribution

As this package and on the project website. Atlas data CC BY 4.0; code MIT. Third-party values keep their sources' terms.

## Maintenance

**Who maintains it?** The author. The live atlas adds new releases every day and is rebuilt every week; dated snapshots are kept.

**Errata?** Snapshots are immutable. Corrections land in the next snapshot and are listed in its changelog.

**Will older versions stay available?** Yes. Each published version keeps its DOI and checksum.

**Can others contribute?** Yes, through pull requests: speed results via the community template (machine spec, backend commit, raw repeats required), license corrections with the quoted clause, and new benchmark sources with their reuse terms.

**Hand-off plan:** the pipeline needs only the repository, free CI runners and a Hugging Face token. There is no second maintainer yet; `CONTRIBUTING.md` and the workflow files document every step needed to take the pipeline over.
