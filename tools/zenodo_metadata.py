"""Print the Zenodo deposition metadata for an atlas snapshot (JSON, with a reserved DOI)."""
import argparse
import json

p = argparse.ArgumentParser()
p.add_argument("--snapshot", required=True)
p.add_argument("--croissant", help="patch this Croissant file with the DOI and exit")
p.add_argument("--doi")
a = p.parse_args()

if a.croissant:
    with open(a.croissant) as f:
        cr = json.load(f)
    cr["citeAs"] = (
        f"@misc{{atlas{a.snapshot.replace('-', '')}, title={{Open-Weight Model Atlas, snapshot {a.snapshot}}}, "
        f"author={{Mohapatra, Somesh}}, year={{{a.snapshot[:4]}}}, doi={{{a.doi}}}}}"
    )
    cr["identifier"] = f"https://doi.org/{a.doi}"
    cr["version"] = a.snapshot
    with open(a.croissant, "w") as f:
        json.dump(cr, f, indent=1)
    raise SystemExit(0)

meta = {
    "upload_type": "dataset",
    "title": f"Open-Weight Model Atlas, snapshot {a.snapshot}",
    "creators": [{"name": "Mohapatra, Somesh", "affiliation": "Independent Researcher"}],
    "description": (
        f"Frozen {a.snapshot} snapshot of the Open-Weight Model Atlas: a catalog (rebuilt weekly, archived monthly) of "
        "open-weight models that run on edge hardware (up to 16 GB of memory), with license tiers, "
        "memory fit per device tier, measured and published scores and measured speed, each value "
        "labelled by evidence level (MEASURED, PUBLISHED, PREDICTED). The archive holds the snapshot "
        "JSON, the raw ingest inputs that rebuild it offline, the source code at the snapshot commit, "
        "the Croissant record, the datasheet and SHA-256 checksums."
    ),
    "access_right": "open",
    "license": "cc-by-4.0",
    "keywords": ["open-weight models", "edge AI", "model catalog", "quantization", "licenses", "benchmarks"],
    "related_identifiers": [
        {"identifier": "https://github.com/pikulsomesh/open-weight-model-atlas",
         "relation": "isSupplementTo", "scheme": "url"},
        {"identifier": "https://pikulsomesh.github.io/open-weight-model-atlas/",
         "relation": "isDocumentedBy", "scheme": "url"},
    ],
    "version": a.snapshot,
    "prereserve_doi": True,
}
print(json.dumps({"metadata": meta}))
