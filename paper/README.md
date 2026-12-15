# Paper: resource paper for ICML 2027 (Datasets, Evaluations and Benchmarks)

Draft of the anonymized submission. Venue rules and dates: [`docs/venue_plan.md`](../docs/venue_plan.md). Writing rules: [`docs/writing_guide.md`](../docs/writing_guide.md). Section plan and evidence status: [`OUTLINE.md`](OUTLINE.md). Everything that needs the author: [`AUTHOR_REVIEW.md`](AUTHOR_REVIEW.md).

## Rules

1. **No hand-typed results.** Figures, tables and in-text numbers come from `figures.py` (`\AV{key}` in the text). Missing values print as red `[key]`.
2. **Placeholders are loud.** If the input is the schema fixture or the synthetic demo atlas, every figure is watermarked `FIXTURE DATA - NOT RESULTS` and every number is red.
3. **Anonymized.** No author names, no `pikulsomesh/...` URLs, no live-site link. Use `\anonurl` and `\anondata`.
4. **ICML 2027 format.** 8-page body; references, appendix, Impact Statement and AI Disclosure Statement do not count. The official style package is vendored unmodified in `icml2027_style/` (checksums in `icml2027_style/SHA256SUMS`, verified by CI); `latexmkrc` puts it on the TeX path. Never edit those files.

## Compiled PDF

`paper/pdf/atlas_icml2027_draft.pdf` is the latest compiled draft, built with the unmodified official ICML 2027 style (`icml2027.sty` SHA-256 `3a61b88d...`, `icml2027.bst` `0ec3d5eb...`). Black text is complete; red text is remaining work, listed in Appendix A (Draft status), which is removed before submission. Rebuild it after any change to `paper/` and commit it again.

## Build

CI (`.github/workflows/paper.yml`) runs on pushes to `claude/**` that touch `paper/`, and on demand. It generates figures, verifies the vendored ICML style checksums, compiles, reports the page count in the run summary, and uploads `paper-pdf` as an artifact.

Locally (needs TeX Live; run latexmk from `paper/` so `latexmkrc` finds the vendored style):

```bash
pip install matplotlib numpy pyyaml seaborn
make figures                                 # same as python paper/figures.py
python paper/figures.py                      # newest snapshots/atlas-*.json, else site/data/atlas.json, else fixture
python paper/review_sheet.py                 # refresh AUTHOR_REVIEW.md
cd paper && latexmk -pdf main.tex
```

Layout preview before real data exists:

```bash
python paper/demo_atlas.py --out /tmp/demo
python paper/figures.py --atlas /tmp/demo/atlas.json --router /tmp/demo/router_summary.json --calibration /tmp/demo/calibration.csv
```

## Inputs `figures.py` reads

| Input | Default path | Produced by |
|---|---|---|
| Atlas snapshot | newest `snapshots/atlas-*.json`, else `site/data/atlas.json` | data pipeline (`make build`) |
| Router study summary | `bench/router/results/summary.json` | `bench/router/aggregate.py` (router PR) |
| Speed calibration | `bench/results/calibration.csv` with columns `record_id, compute_tier, machine_id, measured, measured_sd, n_runs, estimated` | speed harness + `pipeline/estimate_speed.py` (to add) |
| Taxonomy, compute tiers | `config/taxonomy.yaml`, `config/compute_tiers.yaml` | frozen Phase 1 config |

Outputs go to `paper/generated/` (git-ignored) with `provenance.json` recording each input's path and SHA-256.

## Files

| Path | What |
|---|---|
| `main.tex`, `sections/*.tex`, `refs.bib` | Manuscript |
| `figures.py`, `demo_atlas.py` | Figure/table/number generation; synthetic layout data |
| `review_sheet.py` → `AUTHOR_REVIEW.md` | Author-review checklist built from the markers |
| `metadata/croissant.json` | Croissant 1.0 record with RAI fields (draft, validate with `mlcroissant` at freeze) |
| `metadata/datasheet.md` | Datasheet for the dataset |
| `review/` | Fresh-eyes reviewer pass and rejection risks |
| `related_work_draft.md` | Phase 2 prose source for Section 2 |
