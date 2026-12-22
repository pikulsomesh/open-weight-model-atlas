#!/usr/bin/env bash
# Build the static site into OUT (default _site). Used by the pages workflow
# (named site) and the anon-sync workflow (anonymous site, --anonymous).
# Run from the repository root (or the root of the anonymized tree).
set -euo pipefail
OUT="${1:-_site}"
ANON="${2:-}"
# The atlas is committed compressed. Stops here if it is missing, so the sample data is never deployed.
python3 -m pipeline.atlas_file unpack
rm -rf "$OUT" && mkdir -p "$OUT" && cp -r site/. "$OUT"/
touch "$OUT/.nojekyll"
python3 tools/build_site_meta.py && cp site/data/meta.json site/data/licenses.json "$OUT/data/"
if [ -f site/data/atlas.json ]; then
  # Per-device kits and atlas scores on the Try it live catalog.
  python3 tools/build_kits.py site/data/atlas.json site/data/meta.json "$OUT/data/kits.json"
  # Findings page data (same code as the paper; needs numpy).
  if [ -f paper/analyses.py ]; then python3 tools/build_findings.py site/data/atlas.json "$OUT/data/catchup.json"; fi
  python3 tools/annotate_demo_models.py site/data/atlas.json "$OUT/data/demo_models.json"
  # Every published count, from the snapshot being published (definitions in the script).
  python3 tools/atlas_counts.py site/data/atlas.json "$OUT/data/counts.json"
  # Small models the quality test cannot tell apart from the best one (needs numpy).
  python3 tools/close_calls.py site/data/atlas.json "$OUT/data/close_calls.json"
  # Every pair of models on the atlas's own tests, for the compare page (needs numpy).
  python3 tools/pair_tests.py site/data/atlas.json "$OUT/data/pair_tests.json"
  # Family links for the model pages (base, derived and sibling models).
  python3 tools/build_model_links.py site/data/atlas.json "$OUT/data/links"
  # Data page: CSV and JSON tables, data dictionary and checksums (docs/data_downloads.md).
  python3 tools/build_downloads.py site/data/atlas.json "$OUT/data/v1"
  # Per-task data files so a visitor downloads one task, not the whole snapshot.
  python3 tools/split_atlas.py site/data/atlas.json "$OUT/data/atlas" && rm "$OUT/data/atlas.json" "$OUT/data/atlas.json.gz"
  # The home page's own small files (list and cards), made from the per-task files.
  python3 tools/build_lite.py "$OUT/data/atlas"
fi
rm -rf "$OUT/data/changes" "$OUT/feed.xml"   # left over from a local render
# What's new page: weekly change summaries and the RSS feed (from data/changes, see docs/live_updates.md).
if [ -f data/changes/state.json ] && [ -f site/data/atlas.json ]; then
  CONFIG=site/config.js; [ "$ANON" = "--anonymous" ] && CONFIG=site/config.anonymous.js
  python3 tools/atlas_changes.py render --out "$OUT/data/changes" --feed "$OUT/feed.xml" --config "$CONFIG"
fi
# No feed (anonymous copy): drop the tag that advertises it to feed readers.
[ -f "$OUT/feed.xml" ] || sed -i '/type="application\/rss+xml"/d' "$OUT/whats-new.html"
# Hot-swap router results for the Findings page (newest complete bench/hotswap run; copies numbers only).
if [ -d bench/hotswap/results ]; then python3 tools/build_router_findings.py "" "$OUT/data/router.json"; fi
# Speeds people sent from their own computers (label USER-REPORTED, never part of atlas.json).
python3 tools/build_user_speeds.py "$OUT/data"
if [ "$ANON" = "--anonymous" ]; then
  cp site/config.anonymous.js "$OUT/config.js"
  rm -f "$OUT/config.anonymous.js"
fi
# One plain page per task, for search engines and shared links.
python3 tools/build_share.py "$OUT"
# Draft-copy markers (<!-- AUTHOR-... -->) are notes to the author: keep them out of the published pages.
find "$OUT" -name '*.html' -exec perl -0pi -e 's/[ \t]*<!--\s*AUTHOR-[A-Z]+:.*?-->\n?//gs' {} +
