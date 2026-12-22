"""One place for every count the atlas publishes: site/data/atlas.json -> counts.json (+ Markdown).

    python tools/atlas_counts.py [atlas.json] [counts.json] [--md COUNTS.md]

The site build (tools/build_site.sh) runs this on the snapshot it publishes, so a page never carries a
hand-typed count: it reads data/counts.json. DEFINITIONS below is the single wording of what each count means.

Units. A *model* is one original repository on the Hugging Face Hub. Each atlas record belongs to one model
and is exactly one of: the original weights, a quantized file somebody published, or our load-time 8-bit
setting (PyTorch dynamic int8 of the same download, so there is no separate file).
"""
from __future__ import annotations

import argparse
import json
import re
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FITS = ("fits", "tight")
LICENSE_NAMES = {"A": "Open, commercial use OK", "B": "Commercial use with conditions", "C": "Share-alike (copyleft)",
                 "D": "Research or non-commercial only", "E": "Not yet reviewed"}

# id, short name, plain meaning (shown on the site), exact rule (for people reading the data)
DEFINITIONS = [
    ("models", "Models", "Different models in the atlas. A model counts once, however many compressed files or tasks it has.",
     "distinct model_id"),
    ("distinct_models", "Distinct models", "Models left after dropping plain copies of another listed model (re-uploads and format "
     "conversions). Fine-tunes and merges are different models and stay in.",
     "models minus those whose lineage.json same_as names another listed model; empty until that check is published"),
    ("small_models", "Small models", "Models meant for ordinary computers: up to 4 billion parameters, or up to 10 billion "
     "when a version fits a PC with 16 GB of memory.", "models with role = edge"),
    ("reference_models", "Larger comparison models", "Models too big for the small set. They only show how close small models get to the best.",
     "models with role = reference"),
    ("quantized_files", "Quantized files", "Compressed versions of small models that you can download. We track at most one file per "
     "compression level and format for each model, so many more exist on Hugging Face.",
     "records that are neither original weights nor quant_method = torch_dynamic (a multi-file repository counts once)"),
    ("models_with_quantized_files", "Models with a quantized file", "Small models with at least one compressed version listed.",
     "models with at least one quantized_files record"),
    ("int8_settings", "Load-time 8-bit settings", "Models we also list in an 8-bit mode that is made while loading. It is a setting, not a "
     "separate download, so it is never counted as a file.", "records with quant_method = torch_dynamic"),
    ("entries", "Entries", "Every row in the data: models + quantized files + load-time 8-bit settings. Do not call this a number of models or files.",
     "records; always models + quantized_files + int8_settings"),
    ("fit_pc16", "Fit a 16 GB PC", "Small models with a version whose estimated memory fits a PC with 16 GB of memory and no graphics card.",
     "small models with a cell on cpu_4c_16g that is fits or tight; versions under 3.5 bits per weight do not count (natively low-bit models excepted)"),
    ("memory_unknown", "Memory need unknown", "Small models whose memory need we could not work out yet. They are not counted as fitting.",
     "small models whose cpu_4c_16g cells are all unknown"),
    ("fit_pc16_scored", "Fit a 16 GB PC, with a score", "Small models where the version that fits the PC has a score (its own, or one worked out from a measured compression loss).",
     "small models with a cpu_4c_16g cell that fits and has a norm_score"),
    ("fit_pc16_full_size_only", "Scored at full size, loss not measured", "Small models that fit the PC only as a compressed version, and only the original has a score. "
     "Nobody has measured how much quality that version loses.",
     "scored models that fit cpu_4c_16g but have no norm_score in any cpu_4c_16g cell"),
    ("scored", "With a quality score", "Small models with a benchmark result the atlas can compare with the best open model for a task.",
     "small models with a norm_score value; every one rests on a PUBLISHED or MEASURED result"),
    ("scored_published", "Score published by others", "The result comes from a paper, model card or leaderboard.",
     "scored models with a PUBLISHED norm_score"),
    ("scored_measured", "Score measured by us", "We ran the test ourselves.", "scored models with a MEASURED norm_score"),
    ("speed_measured", "Speed measured by us", "Small models we timed on a 4-core computer with 16 GB of memory.",
     "small models with at least one MEASURED speed"),
    ("speed_measured_entries", "Versions timed", "The same speed tests counted per version (original, quantized file or 8-bit setting) instead of per model.",
     "records with at least one MEASURED speed"),
    ("speed_predicted_only", "Speed estimated only", "Small models with a calculated speed and no timing.",
     "small models with a PREDICTED speed and no MEASURED speed"),
    ("retention_measured", "Compression loss measured", "Small models where we measured how much quality compression costs.",
     "small models with a MEASURED quality_retained_pct"),
    ("commercial_ab", "Commercially usable", "Small models whose license allows commercial use without share-alike terms (license tier A or B). Not legal advice.",
     "small models whose original weights have license_tier A or B"),
    ("license_unreviewed", "License not reviewed yet", "Small models whose license is missing, unclear or not read yet.",
     "small models whose original weights have license_tier E"),
    ("publishers", "Publishers", "Accounts on Hugging Face that published the models.", "distinct account part of model_id"),
    ("tasks", "Tasks", "Things a model can be used for, such as chat or speech recognition. A model can be listed under several.",
     "tasks with at least one small model"),
]

# How a model came about (kinds of site/data/lineage.json, tools/build_lineage.py): id, short name, plain meaning
KINDS = [
    ("original", "Originals", "The publisher names no model it was built on, and we found none."),
    ("finetune", "Fine-tunes", "Another model, trained further."),
    ("merge", "Merges", "Two or more models combined into one."),
    ("adapter", "Add-ons", "Work only together with another model, for example adapters, control networks and helpers that speed up a bigger model."),
    ("copy", "Converted or compressed copies", "The same model in another format or a smaller size."),
    ("reupload", "Re-uploads", "The same model, uploaded again under another name."),
    ("unknown", "Not known yet", "We could not tell, or have not checked yet."),
]


def is_original(r: dict) -> bool:
    return r["variant_repo_id"] == r["model_id"] and r["quant_method"] != "torch_dynamic" and not r.get("variant_file")


def size_band(params) -> str:
    if not params:
        return "Unknown"
    for limit, name in ((1e9, "Up to 1B"), (4e9, "1B to 4B"), (1e10, "4B to 10B"), (1e11, "10B to 100B")):
        if params <= limit:
            return name
    return "Over 100B"


def bits_band(b) -> str:
    if b is None:
        return "Unknown"
    for limit, name in ((2.99, "Under 3 bits"), (3.99, "3 bits"), (4.99, "4 bits"), (5.99, "5 bits"), (6.99, "6 bits")):
        if b <= limit:
            return name
    return "8 bits"


def lineage_counts(models, lineage: dict | None) -> tuple[int | None, dict]:
    """lineage: {"models": {model_id: {"kind": ..., "same_as": model_id or null}}}. A model is dropped from the
    distinct total only when the model it duplicates is listed too (a mirror of an unlisted original stays in).
    Models lineage does not name yet (the catalog grows daily) count as "unknown" and stay in. Never derived from base_model, which does not say
    what the relation is."""
    if not lineage:
        return None, {}
    kinds = Counter((lineage["models"].get(m) or {}).get("kind") or "unknown" for m in models)
    copies = sum((lineage["models"].get(m) or {}).get("same_as") in models for m in models)
    return len(models) - copies, dict(kinds.most_common())


def larger_machine_counts(larger: dict | None) -> dict | None:
    """Models that need more than the 16 GB PC, per bigger machine (site/data/larger.json, tools/larger_machines.py)."""
    if not larger:
        return None
    keys = (("models", "needs_this_machine_class"), ("commercial_ab", "of_these_commercial_ab"), ("scored", "of_these_scored"))
    return {"atlas_generated_at": larger["atlas_generated_at"], "memory_unknown": larger["larger_memory_unknown"],
            "machines": [{"id": t["id"], "name": t["name"], **{k: larger["counts"][t["id"]][src] for k, src in keys}} for t in larger["tiers"]]}


def extra_task_counts(extra: dict | None) -> dict | None:
    """Tasks with their own page and scores, kept outside every total (site/data/extra_tasks.json, tools/extra_tasks.py)."""
    if not extra:
        return None
    return {"atlas_generated_at": extra["atlas_generated_at"], "scored_models": len(extra["models"]),
            "scored_models_not_in_atlas": sum(not m["in_atlas"] for m in extra["models"].values()),
            "tasks": [{"id": t["id"], "name": t["name"], "evidence": t["evidence"], **t["counts"]} for t in extra["tasks"]]}


def compute(atlas: dict, meta: dict, lineage: dict | None = None, larger: dict | None = None, extra: dict | None = None) -> dict:
    by_model: dict[str, list[dict]] = defaultdict(list)
    for r in atlas["records"]:
        by_model[r["model_id"]].append(r)
    orig = {}
    for m, rs in by_model.items():
        o = [r for r in rs if is_original(r)]
        if len(o) != 1:
            raise SystemExit(f"atlas_counts: {m} has {len(o)} original-weights records, expected 1")
        orig[m] = o[0]
    small = {m for m, o in orig.items() if o["role"] == "edge"}
    int8 = [r for r in atlas["records"] if r["quant_method"] == "torch_dynamic"]
    files = [r for r in atlas["records"] if r["quant_method"] != "torch_dynamic" and not is_original(r)]

    # ---- one set of model ids per property (small models only)
    score_ev: dict[str, dict[str, set]] = defaultdict(lambda: defaultdict(set))   # task -> level -> models
    speed_ev: dict[str, set] = defaultdict(set)
    retention = set()
    timed_entries = 0
    for r in atlas["records"]:
        m = r["model_id"]
        if m not in small:
            continue
        for task, n in (r.get("norm_score") or {}).items():
            if n.get("value") is not None:
                score_ev[task][n["evidence_level"]].add(m)
        levels = {s["evidence_level"] for s in (r.get("speed") or {}).values()}
        for lv in levels:
            speed_ev[lv].add(m)
        timed_entries += "MEASURED" in levels
        if (r.get("quality_retained_pct") or {}).get("evidence_level") == "MEASURED":
            retention.add(m)
    published = set().union(*(v["PUBLISHED"] for v in score_ev.values())) if score_ev else set()
    measured = set().union(*(v["MEASURED"] for v in score_ev.values())) if score_ev else set()
    scored = published | measured
    fit: dict[str, set] = defaultdict(set)
    unknown: dict[str, set] = defaultdict(set)
    listed: dict[str, set] = defaultdict(set)
    fit_task: dict[tuple, set] = defaultdict(set)
    fit_scored: dict[str, set] = defaultdict(set)   # the version that fits this device has a score
    for c in atlas["cells"]:
        listed[c["sub_area"]].add(c["model_id"])
        if c["feasibility"] in FITS:
            fit[c["compute_tier"]].add(c["model_id"])
            fit_task[c["sub_area"], c["compute_tier"]].add(c["model_id"])
            if c.get("norm_score") is not None:
                fit_scored[c["compute_tier"]].add(c["model_id"])
        elif c["feasibility"] == "unknown":
            unknown[c["compute_tier"]].add(c["model_id"])
    home = meta["edge"]["fit_tiers"][0]
    lic = {t: {m for m in small if orig[m]["license_tier"] == t} for t in LICENSE_NAMES}
    ab = lic["A"] | lic["B"]
    timed = speed_ev["MEASURED"]

    distinct, kinds = lineage_counts(orig, lineage)
    totals = {
        "models": len(orig), "small_models": len(small), "reference_models": len(orig) - len(small),
        "quantized_files": len(files), "models_with_quantized_files": len({r["model_id"] for r in files}),
        "int8_settings": len(int8), "entries": len(atlas["records"]),
        "fit_pc16": len(fit[home]), "memory_unknown": len(unknown[home] - fit[home]),
        "fit_pc16_scored": len(fit_scored[home]), "fit_pc16_full_size_only": len((fit[home] & scored) - fit_scored[home]),
        "scored": len(scored), "scored_published": len(published), "scored_measured": len(measured),
        "speed_measured": len(timed), "speed_measured_entries": timed_entries,
        "speed_predicted_only": len(speed_ev["PREDICTED"] - timed), "retention_measured": len(retention),
        "commercial_ab": len(ab), "license_unreviewed": len(lic["E"]),
        "publishers": len({m.split("/")[0] for m in orig}), "tasks": len(listed),
        "distinct_models": distinct,   # None until site/data/lineage.json exists
    }

    # ---- each step keeps only models that also passed the steps before it
    steps, left = [], set(small)
    for label, keep in (("Small models", small), ("fit a PC with 16 GB of memory", fit[home]),
                        ("have a commercially usable license (license tier A or B)", ab),
                        ("have a quality score for the version that fits", fit_scored[home]), ("have a speed we measured", timed)):
        left = left & keep
        steps.append({"step": label, "models": len(left)})

    tasks = []
    for area in meta["areas"]:
        for s in area["sub_areas"]:
            t = s["id"]
            if t not in listed:
                continue
            ev = score_ev.get(t, {})
            pub, mea = ev.get("PUBLISHED", set()), ev.get("MEASURED", set())
            tasks.append({"id": t, "name": s["name"], "area": area["name"], "small_models": len(listed[t]),
                          "fit_pc16": len(fit_task[t, home]), "commercial_ab": len(listed[t] & ab),
                          "scored": len(pub | mea), "scored_published": len(pub), "scored_measured": len(mea),
                          # a proxy task borrows another task's score instead of having its own benchmark
                          "score_borrowed_from": s.get("proxy_of"), "speed_measured": len(listed[t] & timed)})
    devices = [{"id": t["id"], "name": t["name"], "fit": len(fit[t["id"]]), "fit_commercial_ab": len(fit[t["id"]] & ab),
                "fit_scored": len(fit_scored[t["id"]]), "fit_full_size_only": len((fit[t["id"]] & scored) - fit_scored[t["id"]]), "memory_unknown": len(unknown[t["id"]] - fit[t["id"]])}
               for t in meta["tiers"] if any(t["id"] in x for x in (fit, unknown))]
    licenses = [{"tier": t, "name": n, "small_models": len(lic[t]), "scored": len(lic[t] & scored),
                 "all_models": sum(o["license_tier"] == t for o in orig.values())} for t, n in LICENSE_NAMES.items()]
    bands = ["Up to 1B", "1B to 4B", "4B to 10B", "10B to 100B", "Over 100B", "Unknown"]
    size_of = {m: size_band(o.get("params_total")) for m, o in orig.items()}
    sizes = [{"size": b, "models": n, "small_models": sum(size_of[m] == b for m in small),
              "scored": sum(size_of[m] == b for m in scored), "speed_measured": sum(size_of[m] == b for m in timed)}
             for b in bands if (n := sum(v == b for v in size_of.values()))]
    year = {m: (o.get("release_date") or "Unknown")[:4] if o.get("release_date") else "Unknown" for m, o in orig.items()}
    years = [{"year": y, "models": n, "small_models": sum(year[m] == y for m in small)} for y, n in sorted(Counter(year.values()).items())]
    fbits = Counter(bits_band(r.get("quant_bits")) for r in files)
    bit_order = ["Under 3 bits", "3 bits", "4 bits", "5 bits", "6 bits", "8 bits", "Unknown"]

    out = {"schema": "atlas-counts/0.1", "atlas_version": atlas["atlas_version"], "generated_at": atlas["generated_at"],
           "definitions": [{"id": i, "name": n, "meaning": p, "rule": r} for i, n, p, r in DEFINITIONS],
           "totals": totals, "funnel": steps, "tasks": tasks, "devices": devices, "licenses": licenses,
           "sizes": sizes, "years": years, 
           "kinds": [{"id": i, "name": n, "meaning": p, "models": kinds[i]} for i, n, p in KINDS if kinds.get(i)],
           # not part of any total above; None when the source file is absent
           "larger_machines": larger_machine_counts(larger), "extra_tasks": extra_task_counts(extra),
           "file_formats": dict(Counter(r["quant_method"] for r in files).most_common()),
           "file_bits": {b: fbits[b] for b in bit_order if fbits[b]}}
    check(out)
    return out


def check(c: dict) -> None:
    """Identities that must hold; a break means a definition and the data no longer agree."""
    t = c["totals"]
    rules = {
        "models = small + reference": t["models"] == t["small_models"] + t["reference_models"],
        "entries = models + files + settings": t["entries"] == t["models"] + t["quantized_files"] + t["int8_settings"],
        "licenses sum to small models": sum(x["small_models"] for x in c["licenses"]) == t["small_models"],
        "sizes sum to models": sum(x["models"] for x in c["sizes"]) == t["models"],
        "years sum to models": sum(x["models"] for x in c["years"]) == t["models"],
        "bits sum to files": sum(c["file_bits"].values()) == t["quantized_files"],
        "fit + unknown <= small": t["fit_pc16"] + t["memory_unknown"] <= t["small_models"],
        "scored <= published + measured": t["scored"] <= t["scored_published"] + t["scored_measured"],
        "bigger machines: parts <= models": all(max(m["commercial_ab"], m["scored"]) <= m["models"] for m in (c["larger_machines"] or {}).get("machines", [])),
        "extra tasks: scored <= sum over tasks": not c["extra_tasks"] or c["extra_tasks"]["scored_models"] <= sum(x["scored"] for x in c["extra_tasks"]["tasks"]),
        "kinds sum to models": not c["kinds"] or sum(x["models"] for x in c["kinds"]) == t["models"],
        "every total is defined": set(t) == {d["id"] for d in c["definitions"]},
    }
    bad = [k for k, ok in rules.items() if not ok]
    if bad:
        raise SystemExit("atlas_counts: failed " + "; ".join(bad))


def table(rows: list[dict], cols: list[tuple[str, str]]) -> list[str]:
    def f(v):
        return f"{v:,}" if isinstance(v, int) else str(v if v is not None else "")
    return ["| " + " | ".join(h for _, h in cols) + " |", "|---" * len(cols) + "|",
            *("| " + " | ".join(f(r[k]) for k, _ in cols) + " |" for r in rows), ""]


def markdown(c: dict) -> str:
    t = c["totals"]
    defs = [{**d, "n": "not available yet" if t[d["id"]] is None else t[d["id"]]} for d in c["definitions"]]
    lines = [f"Data built {c['generated_at'][:10]}.", "", "## Definitions and totals", "",
             *table(defs, [("name", "Count"), ("n", "Number"), ("meaning", "Meaning"), ("rule", "Exact rule"), ("id", "Key in counts.json")]),
             "## Small models, step by step", "", "Each row keeps only models that passed every row above it.", "",
             *table(c["funnel"], [("step", "Models that"), ("models", "Left")]),
             "## By task (small models)", "", "A model can be in several tasks, so rows do not add up to the total.", "",
             *table(c["tasks"], [("name", "Task"), ("id", "Id"), ("small_models", "Listed"), ("fit_pc16", "Fit 16 GB PC"),
                                 ("commercial_ab", "License tier A or B"), ("scored", "Scored"), ("scored_published", "Published"),
                                 ("scored_measured", "Measured by us"), ("score_borrowed_from", "Score borrowed from"), ("speed_measured", "Speed measured")]),
             "## By device (small models)", "",
             *table(c["devices"], [("name", "Device"), ("id", "Id"), ("fit", "Fit"), ("fit_commercial_ab", "Fit, license tier A or B"),
                                   ("fit_scored", "Fit and scored"), ("fit_full_size_only", "Scored at full size, loss not measured"), ("memory_unknown", "Memory unknown")]),
             "## By license", "",
             *table(c["licenses"], [("tier", "Tier"), ("name", "Name"), ("small_models", "Small models"), ("scored", "Small and scored"), ("all_models", "All models")]),
             *(["## By origin", "", *table(c["kinds"], [("name", "Kind"), ("id", "Id"), ("models", "Models"), ("meaning", "Meaning")])] if c["kinds"] else []),
             "## By size", "",
             *table(c["sizes"], [("size", "Parameters"), ("models", "Models"), ("small_models", "Small models"), ("scored", "Small and scored"), ("speed_measured", "Small, speed measured")]),
             "## By year the repository was created", "",
             *table(c["years"], [("year", "Year"), ("models", "Models"), ("small_models", "Small models")]),
             "## Quantized files", "",
             *table([{"b": k, "n": v} for k, v in c["file_bits"].items()], [("b", "Bits per weight"), ("n", "Files")]),
             *table([{"b": k, "n": v} for k, v in c["file_formats"].items()], [("b", "Method"), ("n", "Files")])]
    if big := c["larger_machines"]:
        lines += ["## Models that need more than a 16 GB PC", "", "No version fits the 16 GB PC, and a version of at least 3.5 bits fits the bigger machine. "
                  "A 32 GB machine also runs what a 24 GB machine of the same kind runs, so rows overlap. Not part of the device table above. "
                  f"For {big['memory_unknown']:,} more bigger models the memory need is unknown. Data built {big['atlas_generated_at'][:10]}.", "",
                  *table(big["machines"], [("name", "Machine"), ("id", "Id"), ("models", "Models"), ("commercial_ab", "License tier A or B"), ("scored", "Scored")])]
    if ex := c["extra_tasks"]:
        lines += ["## Extra tasks (outside every total above)", "", f"{ex['scored_models']:,} different models have a published score in these tasks; "
                  f"{ex['scored_models_not_in_atlas']:,} of them are not in the atlas itself. \"Found\" means found on Hugging Face above a minimum of downloads and likes, not listed by the atlas. "
                  f"Data built {ex['atlas_generated_at'][:10]}.", "",
                  *table(ex["tasks"], [("name", "Task"), ("id", "Id"), ("open_models", "Found on Hugging Face"), ("scored", "Scored"), ("scored_not_in_atlas", "Scored, not in the atlas"), ("evidence", "Evidence")])]
    return re.sub(r"\n{3,}", "\n\n", "\n".join(lines))


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("atlas", nargs="?", default=str(ROOT / "site/data/atlas.json"))
    ap.add_argument("out", nargs="?", default=str(ROOT / "site/data/counts.json"))
    ap.add_argument("--meta", default=str(ROOT / "site/data/meta.json"))
    ap.add_argument("--lineage", default=str(ROOT / "site/data/lineage.json"), help="optional; skipped when absent")
    ap.add_argument("--larger", default=str(ROOT / "site/data/larger.json"), help="optional; skipped when absent")
    ap.add_argument("--extra", default=str(ROOT / "site/data/extra_tasks.json"), help="optional; skipped when absent")
    ap.add_argument("--md", help="also write the counts as Markdown tables")
    a = ap.parse_args()
    lineage, larger, extra = (json.loads(Path(p).read_text()) if Path(p).exists() else None for p in (a.lineage, a.larger, a.extra))
    c = compute(json.loads(Path(a.atlas).read_text()), json.loads(Path(a.meta).read_text()), lineage, larger, extra)
    Path(a.out).write_text(json.dumps(c, ensure_ascii=False, indent=1) + "\n")
    if a.md:
        Path(a.md).write_text(markdown(c))
    t = c["totals"]
    print(f"atlas_counts: {t['models']:,} models, {t['quantized_files']:,} quantized files, {t['int8_settings']:,} int8 settings, {t['entries']:,} entries")


if __name__ == "__main__":
    main()
