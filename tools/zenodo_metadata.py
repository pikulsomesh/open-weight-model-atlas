"""Print the Zenodo deposition metadata for a built release package (JSON, asks for a reserved DOI)."""
import argparse
import json
from pathlib import Path

p = argparse.ArgumentParser()
p.add_argument("--snapshot", required=True)
p.add_argument("--package", type=Path, required=True, help="folder made by tools/build_release.py")
a = p.parse_args()
n = json.loads((a.package / "release_stats.json").read_text())

description = (
    f"<p>A fixed snapshot ({a.snapshot}, collected {n['build_date']}) of the Open-Weight Model Atlas, a catalog of "
    f"open-weight AI models across 24 tasks: {n['models']:,} models and {n['variants']:,} records of their original "
    "and compressed files, with license tiers, memory needs per device, speed, and benchmark scores. Every value is "
    "labelled MEASURED (run by this project), PUBLISHED (from a named source) or PREDICTED (calculated).</p>"
    f"<p>{n['scores_shared']:,} benchmark scores are included. {n['scores_withheld']:,} scores from sources without "
    "confirmed reuse terms are empty, with a link to the source.</p>"
    "<p>The package holds the snapshot (JSON), the raw inputs that may be shared, the code and the project's own "
    "measurements that built it, a Croissant record, a datasheet, a changelog and SHA-256 checksums. Atlas data: "
    "CC BY 4.0. Code: MIT. Scores from other projects keep their own terms (SOURCES.csv). License tiers are "
    "guidance, not legal advice.</p>")
print(json.dumps({"metadata": {
    "upload_type": "dataset",
    "title": f"Open-Weight Model Atlas, snapshot {a.snapshot}",
    "creators": [{"name": "Mohapatra, Somesh", "affiliation": "Independent Researcher",
                  "orcid": "0000-0001-9498-3834"}],
    "description": description,
    "access_right": "open",
    "license": "cc-by-4.0",
    "keywords": ["open-weight models", "edge AI", "model catalog", "quantization", "licenses", "benchmarks"],
    "related_identifiers": [
        {"identifier": f"https://github.com/pikulsomesh/open-weight-model-atlas/tree/atlas-{a.snapshot}",
         "relation": "isSupplementTo", "scheme": "url"},
        {"identifier": "https://pikulsomesh.github.io/open-weight-model-atlas/",
         "relation": "isDocumentedBy", "scheme": "url"}],
    "version": a.snapshot,
    "language": "eng",
    "prereserve_doi": True,
}}))
