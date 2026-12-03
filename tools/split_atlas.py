"""Split site/data/atlas.json into per-task files the site loads on demand.

The full snapshot is ~20 MB; a visitor only needs one task at a time.
Writes site/data/atlas/index.json (versions, references, task list, one
compact row per model for the coverage chart) and site/data/atlas/<task>.json
(that task's cells plus every record those cells or its models refer to).
Run by the pages workflow before deploying; the output is not committed.
    python tools/split_atlas.py [site/data/atlas.json] [site/data/atlas]
"""
import json
import re
import sys
from collections import defaultdict
from pathlib import Path


# Links into this repository become "repo:<path>" and the page resolves them with
# config.js, so an anonymous build carries no owner name in its data files.
REPO_URL = re.compile(r"https://github\.com/[^/\"]+/open-weight-model-atlas/?")


def main(src: str = "site/data/atlas.json", out: str = "site/data/atlas") -> None:
    atlas = json.loads(REPO_URL.sub("repo:", Path(src).read_text()))
    outdir = Path(out)
    outdir.mkdir(parents=True, exist_ok=True)
    recs_by_model = defaultdict(list)
    for r in atlas["records"]:
        recs_by_model[r["model_id"]].append(r)
    cells_by_sub = defaultdict(list)
    for c in atlas["cells"]:
        cells_by_sub[c["sub_area"]].append(c)
    subs = sorted({r["sub_area"] for r in atlas["records"]} | set(cells_by_sub))
    index_subs = {}
    for sub in subs:
        cells = cells_by_sub.get(sub, [])
        model_ids = {c["model_id"] for c in cells} | {r["model_id"] for r in atlas["records"] if r["sub_area"] == sub}
        records = [r for m in sorted(model_ids) for r in recs_by_model[m]]
        fname = sub.replace(".", "__") + ".json"
        (outdir / fname).write_text(json.dumps({"sub_area": sub, "records": records, "cells": cells}, separators=(",", ":")))
        index_subs[sub] = {"file": fname, "models": len(model_ids), "cells": len(cells), "records": len(records)}
    seen, models = set(), []
    for r in atlas["records"]:
        if r["model_id"] in seen:
            continue
        seen.add(r["model_id"])
        models.append([r["model_id"], r["area"], r.get("params_total"), r.get("role")])
    index = {k: atlas[k] for k in ("schema_version", "atlas_version", "generated_at", "references")}
    index.update(sub_areas=index_subs, models=models)
    (outdir / "index.json").write_text(json.dumps(index, separators=(",", ":")))
    sizes = sorted(((p.stat().st_size, p.name) for p in outdir.glob("*.json")), reverse=True)
    print(f"split {src}: {len(subs)} tasks, largest {sizes[0][1]} {sizes[0][0] / 1e6:.1f} MB, index {(outdir / 'index.json').stat().st_size / 1e3:.0f} kB")


if __name__ == "__main__":
    main(*sys.argv[1:])
