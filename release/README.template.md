# Open-Weight Model Atlas, snapshot {{snapshot}}

A fixed copy of the Open-Weight Model Atlas: which open-weight AI models exist for 24 tasks, what license each one has, how much memory each file needs, and how fast and how good it is where that is known. The data was collected on {{build_date}} and does not change. The [live atlas](https://pikulsomesh.github.io/open-weight-model-atlas/) keeps updating.

{{models}} models: {{edge_models}} small models and {{reference_models}} larger ones kept for comparison. {{variants}} records: a record is a model's original weights, one compressed file of it, or a load-time 8-bit setting. {{cells}} model and device combinations.

## How to cite

{{citation}}

The same information for reference managers is in `CITATION.cff`.

## Files

| File | What it holds |
|---|---|
| `atlas-{{snapshot}}.json` | The snapshot: `records`, `cells` (model by device) and `references` (best open model per task) |
| `atlas-{{snapshot}}-csv.zip` | The same data as tables for a spreadsheet; `datapackage.json` inside explains every column |
| `atlas.schema.json` | Meaning and allowed values of every field (JSON Schema) |
| `licenses.json` | License audit: tier, conditions and the quoted clause per license |
| `taxonomy.yaml`, `compute_tiers.yaml` | Definitions of the tasks, metrics and device tiers |
| `SOURCES.csv` | Every score source: link, reuse terms, scores shared and withheld |
| `raw-inputs-{{snapshot}}.tar.gz` | The collected inputs behind the snapshot, as far as they may be shared |
| `raw_manifest.tsv` | Size and SHA-256 of every original input file, including the ones that could not be shared in full |
| `pipeline-{{snapshot}}.tar.gz` | The code, configuration and own measurements that built the snapshot |
{{extra_rows}}| `croissant-{{snapshot}}.json` | Machine-readable dataset description (Croissant 1.0) |
| `datasheet.md` | How the data was collected, its limits and intended uses |
| `CHANGELOG.md`, `rules_after.txt`, `rules_after.json`, `rebuild_identity.txt` | Corrections since the first December build, and the checks run on this one |
| `release_stats.json`, `SHA256SUMS` | Counts of this package and checksums of its files |

## Scores that are left out

Some leaderboards do not say whether their numbers may be republished. For those, the value is empty, and a `withheld` entry names the source and links to it. This covers {{scores_withheld}} of the benchmark values; {{scores_shared}} are included. Normalized scores compare a model with the best open model, so a withheld value could be worked out from them. They are empty too wherever a withheld source is involved ({{norm_withheld}} empty, {{norm_shared}} included), and so are {{refs_withheld}} of the {{references}} reference values.

{{restore_note}}

Everything else is complete: models, files, sizes, memory, licenses, speeds and the project's own measurements.

This package was made from the full snapshot file with SHA-256 `{{full_sha256}}`.

## Evidence levels

Every number says where it comes from. MEASURED: this project ran it. PUBLISHED: taken from the named source. PREDICTED: calculated. Do not mix them.

## Rebuild it

```
sha256sum -c SHA256SUMS
mkdir rebuild && cd rebuild
tar -xzf ../pipeline-{{snapshot}}.tar.gz && tar -xzf ../raw-inputs-{{snapshot}}.tar.gz
pip install -e .
python tools/check_release_rebuild.py --atlas ../atlas-{{snapshot}}.json --date {{build_date}}
```

The check rebuilds the catalog without network access and compares it with the snapshot. `faketime` should be installed, because missing dates are stamped with the build date. Speed estimates take about an hour more (`python -m pipeline.estimate_speed`, before `normalize`) and are not part of the check.

Raw inputs: {{raw_note}}

## Licenses

The atlas data is under CC BY 4.0 (`DATA_LICENSE` in the pipeline archive). The code is under the MIT license. Scores from other projects keep their own terms, listed in `SOURCES.csv`. License tiers are guidance, not legal advice.
