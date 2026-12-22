"""Split site/data/atlas.json into per-task files the site loads on demand.

The full snapshot is ~20 MB; a visitor only needs one task at a time.
Writes site/data/atlas/index.json (versions, references, task list, one
compact row per model for the coverage chart and model pickers) and site/data/atlas/<task>.json
(that task's cells, every record those cells or its models refer to, and the models' lineage).
Also writes site/data/models/<shard>.json (next to the atlas folder), so a page about one
model downloads one small file: {model_id: {records, cells, lineage}}, read by site/modeldata.js.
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


N_MODEL_SHARDS = 256  # keep in step with N_SHARDS in site/modeldata.js


def shard_of(model_id: str) -> str:
    """FNV-1a (32-bit) of the UTF-8 id, modulo the shard count, as two hex digits."""
    h = 0x811C9DC5
    for b in model_id.encode():
        h = ((h ^ b) * 0x01000193) & 0xFFFFFFFF
    return f"{h % N_MODEL_SHARDS:02x}"


def write_model_shards(recs_by_model: dict, cells: list, out: Path) -> int:
    """One file per shard, every shard present so that a 404 always means a broken build."""
    out.mkdir(parents=True, exist_ok=True)
    cells_by_model = defaultdict(list)
    for c in cells:
        cells_by_model[c["model_id"]].append(c)
    shards = {f"{i:02x}": {} for i in range(N_MODEL_SHARDS)}
    for mid in sorted(recs_by_model):
        shards[shard_of(mid)][mid] = {"records": recs_by_model[mid], "cells": cells_by_model[mid]}
    sizes = []
    for name, body in shards.items():
        p = out / f"{name}.json"
        p.write_text(json.dumps(body, separators=(",", ":")))
        sizes.append(p.stat().st_size)
    return max(sizes)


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
    # where each model comes from (tools/build_lineage.py); models added since it was built have no entry
    lp = Path(src).with_name("lineage.json")
    lineage = json.loads(lp.read_text())["models"] if lp.exists() else {}
    subs = sorted({r["sub_area"] for r in atlas["records"]} | set(cells_by_sub))
    index_subs = {}
    for sub in subs:
        cells = cells_by_sub.get(sub, [])
        model_ids = {c["model_id"] for c in cells} | {r["model_id"] for r in atlas["records"] if r["sub_area"] == sub}
        records = [r for m in sorted(model_ids) for r in recs_by_model[m]]
        fname = sub.replace(".", "__") + ".json"
        lin = {m: lineage[m] for m in sorted(model_ids) if m in lineage}
        (outdir / fname).write_text(json.dumps({"sub_area": sub, "records": records, "cells": cells, "lineage": lin},
                                               separators=(",", ":")))
        index_subs[sub] = {"file": fname, "models": len(model_ids), "cells": len(cells), "records": len(records)}
    # Positional rows; new columns go at the end (coverage.js reads the first four).
    models = [[m, rs[0]["area"], rs[0].get("params_total"), rs[0].get("role"), rs[0]["sub_area"],
               int(any(r.get("raw_scores") for r in rs))] for m, rs in recs_by_model.items()]
    largest = write_model_shards(recs_by_model, atlas["cells"], outdir.parent / "models")
    print(f"model shards: {len(recs_by_model)} models in {N_MODEL_SHARDS} files, largest {largest / 1e3:.0f} kB")
    (outdir / "measured.json").write_text(json.dumps(measured_extract(atlas), separators=(",", ":")))
    (outdir / "search.json").write_text(json.dumps(search_extract(atlas), separators=(",", ":")))
    index = {k: atlas[k] for k in ("schema_version", "atlas_version", "generated_at", "references")}
    index.update(sub_areas=index_subs, models=models)
    (outdir / "index.json").write_text(json.dumps(index, separators=(",", ":")))
    sizes = sorted(((p.stat().st_size, p.name) for p in outdir.glob("*.json")), reverse=True)
    print(f"split {src}: {len(subs)} tasks, largest {sizes[0][1]} {sizes[0][0] / 1e6:.1f} MB, index {(outdir / 'index.json').stat().st_size / 1e3:.0f} kB")


def _variant(r: dict) -> str:
    """Short variant label: the quant type (Q4_K_M, int8-dynamic, bf16...) or the id suffix."""
    return r.get("quant_type") or r["id"].split("::")[-1]


def search_extract(atlas: dict) -> dict:
    """One compact row per model for the name search, which covers every task at once.

    `tasks` = the tasks the site lists the model under (its cells; a reference model has none, so its
    own task), `fits` = the device tiers it fits on for any of them. Both are positions in the
    `tasks` and `tiers` lists.
    """
    first, tasks, fits, scored = {}, defaultdict(dict), defaultdict(set), set()
    for r in atlas["records"]:
        first.setdefault(r["model_id"], r)
        if any(s.get("value") is not None for s in (r.get("norm_score") or {}).values()):
            scored.add(r["model_id"])
    tier_ids = list(dict.fromkeys(c["compute_tier"] for c in atlas["cells"]))
    for c in atlas["cells"]:
        tasks[c["model_id"]][c["sub_area"]] = None
        if c["feasibility"] != "no" and c.get("best_variant_id"):
            fits[c["model_id"]].add(tier_ids.index(c["compute_tier"]))
    task_ids = sorted({r["sub_area"] for r in first.values()} | {c["sub_area"] for c in atlas["cells"]})
    rows = []
    for mid, r in first.items():
        # The model's own task first, so a search result opens there.
        listed = sorted(tasks[mid] or {r["sub_area"]: None}, key=lambda t: (t != r["sub_area"], t))
        rows.append([mid, [task_ids.index(t) for t in listed], r.get("params_total"), r.get("license_tier"), r.get("release_date"),
                     r.get("role"), sorted(fits[mid]), r.get("family"), r.get("base_model"), int(mid in scored)])
    return {"tasks": task_ids, "tiers": tier_ids,
            "columns": ["model_id", "tasks", "params_total", "license_tier", "release_date", "role", "fits", "family", "base_model", "scored"], "rows": rows}


def measured_extract(atlas: dict) -> dict:
    """Compact rows for the Measured page: every MEASURED speed and quality number, and
    every quantization-retention value (MEASURED and PREDICTED, labelled).

    Rows are positional lists to keep the file small; the column names travel with them.
    """
    speed, quality, retention = [], [], []
    for r in atlas["records"]:
        base = [r["model_id"], _variant(r), r["sub_area"], r.get("params_total"), r.get("license_tier")]
        for tier, s in (r.get("speed") or {}).items():
            if s.get("evidence_level") == "MEASURED":
                speed.append(base + [tier, s.get("metric"), s.get("value"), s.get("std"), s.get("n_repeats"),
                                     s.get("machine_id"), s.get("hardware"), s.get("backend")])
        for s in (r.get("raw_scores") or {}).values():
            if s.get("evidence_level") == "MEASURED":
                ns = (r.get("norm_score") or {}).get(r["sub_area"]) or {}
                quality.append(base + [s.get("metric"), s.get("value"), s.get("unit"), s.get("higher_is_better"),
                                       ns.get("value") if ns.get("evidence_level") == "MEASURED" else None,
                                       s.get("settings"), s.get("as_of")])
        q = r.get("quality_retained_pct")
        if isinstance(q, dict) and q.get("value") is not None:
            retention.append(base + [r.get("bits_per_weight"), q["value"], q.get("evidence_level"), q.get("vs"), q.get("metric")])
    head = ["model_id", "variant", "sub_area", "params_total", "license_tier"]
    return {
        "generated_at": atlas.get("generated_at"),
        "references": [x for x in atlas.get("references", []) if x.get("reference_scope") == "measured_edge"],
        "speed": {"columns": head + ["tier", "metric", "value", "std", "n_repeats", "machine_id", "hardware", "backend"], "rows": speed},
        "quality": {"columns": head + ["metric", "value", "unit", "higher_is_better", "norm_score", "settings", "as_of"], "rows": quality},
        "retention": {"columns": head + ["bits_per_weight", "retained_pct", "evidence_level", "vs", "metric"], "rows": retention},
    }


if __name__ == "__main__":
    main(*sys.argv[1:])
