# Open-Weight Model Atlas

A living, cross-modality matrix of open-weight AI models: which model to use for a given **task**, **hardware** and **license** need. Every model gets a normalized score against the best open-weight model in its sub-area, quality retained at each quantization level, and measured or estimated speed per compute tier.

**Counts:** every published count (models, quantized files, scored, timed, per task, device and license) is defined and computed in `tools/atlas_counts.py`. The data also has load-time 8-bit settings, so the number of records is neither a number of models nor of files.

For each task area the atlas shows a **compute × model matrix**: rows are hardware tiers (with cores, RAM/VRAM and the machine numbers were measured on), columns are models, and each cell shows whether the model runs there, the best quantization for that hardware (down to binary/ternary), its score, its speed and how to run it.

## Layout

| Path | What |
|---|---|
| `docs/project-knowledge/` | Source-of-truth definitions: plan, taxonomy, schema, license tiers, compute tiers, normalization |
| `config/` | Machine-readable twins of those definitions (`taxonomy.yaml`, `atlas.schema.json`, `license_rules.yaml`, `compute_tiers.yaml`, `sources.yaml`) |
| `curated/` | Hand-checked data: license audit, model overrides, quantization retention |
| `pipeline/` | Ingest → classify → estimate → normalize → build → validate |
| `bench/` | Speed benchmark harness (GitHub-hosted runners + community submissions) |
| `site/` | Static GitHub Pages site, reads `site/data/atlas.json` only |
| `snapshots/` | Monthly tagged `atlas-YYYY-MM.json` (the first weekly full refresh of each month) |
| `paper/` | Resource paper; figures generated from snapshots |

## Quick start

```bash
python3 -m pip install -e ".[dev]"   # Python 3.11+
cp .env.example .env                 # optional keys; scripts fall back to no-key tiers
make validate                        # check configs + schema fixture
```

Make targets: `ingest`, `build`, `validate`, `site`.

API keys are read from environment variables only (see `.env.example`). Never commit `.env`.

## Evidence levels

Every number is tagged **MEASURED** (we or a community member ran it), **PUBLISHED** (paper, model card, leaderboard) or **PREDICTED** (computed by us). They are never mixed silently.

## How this is built

The atlas is built in collaboration with an AI assistant (code, data pipeline, literature triage, analysis and drafting). The maintainer reviews, verifies and approves everything that is merged and takes responsibility for it.

## Licenses

Code: MIT (`LICENSE`). Data: CC BY 4.0 (`DATA_LICENSE`). License tiers shown in the atlas are guidance, **not legal advice**. Where a license case is debatable the atlas takes the stricter reading and marks it with an asterisk.

## How this was made

Built with AI assistance (code, data pipeline, analysis and drafting). The author reviewed, verified and edited all of it and is responsible for the result.
