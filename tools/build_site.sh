#!/usr/bin/env bash
# Build the static site into OUT (default _site). Used by the pages workflow
# (named site) and the anon-sync workflow (anonymous site, --anonymous).
# Run from the repository root (or the root of the anonymized tree).
set -euo pipefail
OUT="${1:-_site}"
ANON="${2:-}"
rm -rf "$OUT" && mkdir -p "$OUT" && cp -r site/. "$OUT"/
touch "$OUT/.nojekyll"
python3 tools/build_site_meta.py && cp site/data/meta.json site/data/licenses.json "$OUT/data/"
if [ -f site/data/atlas.json ]; then
  # Per-device kits and atlas scores on the Try it live catalog.
  python3 tools/build_kits.py site/data/atlas.json site/data/meta.json "$OUT/data/kits.json"
  # Findings page data (same code as the paper; needs numpy).
  if [ -f paper/analyses.py ]; then python3 tools/build_findings.py site/data/atlas.json "$OUT/data/catchup.json"; fi
  python3 tools/annotate_demo_models.py site/data/atlas.json "$OUT/data/demo_models.json"
  # Data page: CSV and JSON tables, data dictionary and checksums (docs/data_downloads.md).
  python3 tools/build_downloads.py site/data/atlas.json "$OUT/data/v1"
  # Per-task data files so a visitor downloads one task, not the whole snapshot.
  python3 tools/split_atlas.py site/data/atlas.json "$OUT/data/atlas" && rm "$OUT/data/atlas.json"
fi
# Hot-swap router results for the Findings page (newest complete bench/hotswap run; copies numbers only).
if [ -d bench/hotswap/results ]; then python3 tools/build_router_findings.py "" "$OUT/data/router.json"; fi
# Evidence counts for the About page headline.
if [ -f docs/reports/coverage.json ]; then cp docs/reports/coverage.json "$OUT/data/coverage.json"; fi
if [ "$ANON" = "--anonymous" ]; then
  cp site/config.anonymous.js "$OUT/config.js"
  rm -f "$OUT/config.anonymous.js"
fi
