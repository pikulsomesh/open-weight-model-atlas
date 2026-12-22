# Data downloads

`site/downloads.html` offers the atlas as CSV and JSON tables under `data/v1/`. `tools/build_site.sh` rebuilds
them from `site/data/atlas.json` (unpacked from `atlas.json.gz`) on every deploy; they are not committed.

    python tools/build_downloads.py <atlas.json> <output folder>

- **Columns** are described once, in `tables()` of `tools/build_downloads.py`. The build stops if the rows and
  that list differ. `datapackage.json` and the Data page are generated from it.
- **Addresses are a promise.** Adding a column to `v1` is fine. Renaming, removing or redefining one needs a
  `v2` folder, with `v1` kept beside it.
- **Withheld scores.** Only sources marked `redistributable: true` in `config/sources.yaml` ship their scores
  (`tools/redistribution.py`). Atlas scores that rest on a withheld score are blank too, because the raw score
  can be worked out from them. To include a source, read its terms, quote them in `sources.yaml`, set the flag.
- **Fetching withheld scores.** For a released snapshot, `tools/restore_scores.py` reads them from the original
  sources and rebuilds the complete file. The addresses are in `release/restore/`, never the scores.
- **Snapshots** are not offered: the page serves the current data only.
