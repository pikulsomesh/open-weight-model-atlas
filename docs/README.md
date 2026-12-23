# Documentation

New to the project? Read [Taking over the project](handover.md) first. [../results/](../results/README.md) holds the findings, the negative results and the run records. [results.md](results.md) says which file holds which measurement, and `project-knowledge/` has the definitions behind them.

## Definitions

| Page | What it defines |
|---|---|
| [01_taxonomy.md](project-knowledge/01_taxonomy.md) | Areas, tasks and the metrics that score each task |
| [02_schema.md](project-knowledge/02_schema.md) | Every field in `site/data/atlas.json` |
| [03_license_tiers.md](project-knowledge/03_license_tiers.md) | License tiers A to E and the rules for assigning them |
| [04_compute_tiers.md](project-knowledge/04_compute_tiers.md) | Devices, the memory rule and the speed predictions |
| [05_normalization.md](project-knowledge/05_normalization.md) | How raw scores become a percentage of the best open model |

## Test protocols

| Page | What it covers |
|---|---|
| [06_speed_protocol.md](project-knowledge/06_speed_protocol.md) | Speed |
| [07_quant_retention_protocol.md](project-knowledge/07_quant_retention_protocol.md) | Quality kept after compression |
| [08_quality_protocol.md](project-knowledge/08_quality_protocol.md) | Quality tests we run ourselves |

## How parts of the atlas work

| Page | What it covers |
|---|---|
| [live_updates.md](live_updates.md) | Daily updates, weekly rebuilds and monthly snapshots |
| [data_downloads.md](data_downloads.md) | The download tables, and which scores they leave out |
| [license_audit_report.md](license_audit_report.md) | The first license audit (2026-12-01); current tiers are in the data |
| [model_features.md](model_features.md) | Model features read from the Hub |
| [bigger_machines_and_extra_tasks.md](bigger_machines_and_extra_tasks.md) | 24 GB and 32 GB machines, and tasks outside the main list |
| [moe_partial_memory.md](moe_partial_memory.md) | Running mixture-of-experts models partly outside memory |
| [router_design.md](router_design.md), [hotswap_design.md](hotswap_design.md) | The router pilot, and the router that loads one model at a time |
| [hotswap_contract.md](hotswap_contract.md) | Formats shared by the router, the local kit and the browser demo |

## Reference

| Page | What it holds |
|---|---|
| [10_related_work.csv](project-knowledge/10_related_work.csv), [11_related_work_notes.md](project-knowledge/11_related_work_notes.md) | Related papers and notes on them |
| [20_model_inventory.csv](project-knowledge/20_model_inventory.csv) | Models found on the Hub by the last update |
| [reports/](reports/) | Generated reports; [results.md](results.md) says what each one shows |
| [changelog/](changelog/) | What each update changed |
| [figure_guide.md](figure_guide.md), [web_design.md](web_design.md) | Style rules for figures and pages |
