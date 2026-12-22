"""Turn an atlas snapshot into plain tables people can download and read from code.

    python tools/build_downloads.py [site/data/atlas.json] [site/data/v1]

Writes seven tables as CSV and JSON, datapackage.json (Frictionless Data Package: every column, row
counts, checksums, sources and their terms), README.txt, SHA256SUMS and one zip with all the CSV files.
The site build runs this on every deploy, so the files always match the published data.

v1 in the address is the version of the columns. Columns may be added to v1; renaming, removing or
changing the meaning of one needs v2 beside it. TABLES below is the only place columns are described.
Scores that the atlas may cite but not hand on are blank and marked (tools/redistribution.py).
"""
from __future__ import annotations

import csv
import hashlib
import io
import json
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from tools.redistribution import leaks, load_sources, redact  # noqa: E402
from tools.split_atlas import REPO_URL  # noqa: E402

SCHEMA_VERSION = "1.0"
LICENSE_NAMES = {"A": "Open, commercial use OK", "B": "Commercial use with conditions", "C": "Share-alike (copyleft)",
                 "D": "Research or non-commercial only", "E": "Not yet reviewed"}
USES = {"internal_tool": "using it inside a company", "saas": "offering it inside an online service",
        "on_device": "shipping it inside an app or device", "finetune_redistribute": "fine-tuning it and sharing the result",
        "api_resale": "selling access to it as an API"}
FIT = "fits, tight (fits with little memory to spare), no, or unknown. Predicted from file size, not tested"
EVIDENCE = "PUBLISHED (reported by others), MEASURED (run by this project) or PREDICTED (calculated)"


def tables(tiers: list[dict]) -> dict[str, dict]:
    """name -> title, description, key and [(column, type, meaning)], in file order."""
    withheld = [("source_name", "string", "Where the score comes from"),
                ("source_url", "string", "Link to that source. An address starting with repo: is a path in the atlas code repository"),
                ("withheld", "boolean", "true when the atlas has this score but the source gives no clear permission to redistribute it. The value is then blank; look it up at source_url")]
    model = ("model_id", "string", "Model repository on Hugging Face. Joins to models.model_id")
    file = ("file_id", "string", "Joins to files.file_id")
    task = ("task_id", "string", "Joins to tasks.task_id")
    return {
        "models": {"title": "Models", "key": ["model_id"], "description": "One row per model.", "columns": [
            ("model_id", "string", "Model repository on Hugging Face (publisher/name). Unique in this table"),
            ("url", "string", "Model page on Hugging Face"),
            ("group", "string", "small (meant for ordinary computers, the focus of the atlas) or comparison (a larger model kept to show how close small ones get)"),
            ("main_task_id", "string", "Main task. Joins to tasks.task_id"),
            ("other_task_ids", "string", "Other tasks the model is listed under, separated by ;"),
            ("family", "string", "Model family, worked out from the repository name"),
            ("base_model", "string", "Model this one was built from, when stated"),
            ("release_date", "date", "Date the repository was created on Hugging Face"),
            ("parameters", "number", "Number of parameters (the learned numbers inside the model)"),
            ("active_parameters", "number", "Parameters used per step. Lower than parameters for mixture-of-experts models"),
            ("parameters_evidence", "string", "Evidence for parameters: " + EVIDENCE),
            ("context_length", "integer", "Longest input the model accepts, in tokens (pieces of words)"),
            ("license_id", "string", "License of the original weights"),
            ("license_tier", "string", "; ".join(f"{k} = {v}" for k, v in LICENSE_NAMES.items()) + ". Guidance, not legal advice"),
            ("license_reviewed", "string", "How the tier was set: curated (license text read), rule (standard license), default_e (not reviewed)"),
            ("license_conditions", "string", "Conditions noted in the license, separated by ;"),
            *[(f"use_{k}", "string", f"Does the license allow {v}? allowed, conditional, prohibited or unclear. Not legal advice") for k, v in USES.items()],
            ("gated", "boolean", "true when you must accept terms on Hugging Face before downloading"),
            ("quantized_files", "integer", "Compressed files listed for this model in the files table"),
            ("last_checked", "date", "When the Hugging Face page was last read")]},
        "files": {"title": "Files and versions", "key": ["file_id"],
                  "description": "One row per version of a model: the original weights, a compressed (quantized) file, or an 8-bit setting applied while loading.", "columns": [
            ("file_id", "string", "Identifier of this version. Unique in this table"), model,
            ("version", "string", "original, quantized_file, or load_time_int8 (a setting, not a separate download)"),
            ("repo_id", "string", "Hugging Face repository that holds the file"),
            ("file_name", "string", "File inside that repository, when it is a single file"),
            ("format", "string", "File format, such as gguf, safetensors or mlx"),
            ("quant_method", "string", "Compression method; none for original weights"),
            ("quant_type", "string", "Compression label, such as Q4_K_M"),
            ("bits_per_weight", "number", "Average bits stored per parameter. Fewer bits mean a smaller file"),
            ("disk_gb", "number", "Download size in gigabytes (10^9 bytes)"),
            ("memory_gb", "number", "Memory needed to run it with a 4,096-token conversation, in gigabytes. PREDICTED"),
            ("license_tier", "string", "License tier of this file. It can be stricter than the original model's"),
            ("quality_kept_pct", "number", "Share of the original's quality this version keeps, in percent"),
            ("quality_kept_evidence", "string", "Evidence for quality_kept_pct: MEASURED on this model, or PREDICTED from similar models"),
            ("quality_kept_versus", "string", "file_id of the version it is compared with. It may be a file that is not listed"),
            *[(f"fit_{t['id']}", "string", f"{t['name']}: {FIT}") for t in tiers]]},
        "speeds": {"title": "Speeds", "key": ["file_id", "device_id"], "description": "One row per version and device.", "columns": [
            file, model,
            ("device_id", "string", "Device: " + "; ".join(f"{t['id']} = {t['name']}" for t in tiers)),
            ("speed", "number", "Speed in the unit given by unit. Higher is faster unless the unit starts with s_per_"),
            ("unit", "string", "gen_tok_s = tokens written per second; images_s, texts_s, pairs_s = items per second; rtfx = seconds of audio handled per second; s_per_image, s_per_video = seconds for one item"),
            ("evidence", "string", "MEASURED (timed by this project) or PREDICTED (calculated). Do not mix the two"),
            ("std", "number", "Standard deviation over repeats, for measured speeds"),
            ("repeats", "integer", "Number of repeats, for measured speeds"),
            ("software", "string", "Program that ran the model"),
            ("hardware", "string", "Machine timed, or the machine the prediction is for")]},
        "benchmark_scores": {"title": "Benchmark scores", "key": ["file_id", "metric"], "description": "One row per version and benchmark, in the benchmark's own unit.", "columns": [
            file, model,
            ("metric", "string", "Benchmark identifier"),
            ("score", "number", "Score in the benchmark's own unit. Blank when withheld"),
            ("ci95_low", "number", "Lower end of the 95% interval of score. Only for scores this project measured itself"),
            ("ci95_high", "number", "Upper end of the 95% interval of score"),
            ("test_items", "integer", "Number of test items behind the interval"),
            ("unit", "string", "Unit of score"),
            ("higher_is_better", "boolean", "false for error rates, where lower is better"),
            ("evidence", "string", "PUBLISHED (reported by others) or MEASURED (run by this project)"),
            ("settings", "string", "How the benchmark was run"),
            ("score_date", "date", "Date of the score, when the source gives one"), *withheld]},
        "task_scores": {"title": "Atlas scores", "key": ["file_id", "task_id"],
                        "description": "One row per version and task: the atlas's own 0 to 100 score, where 100 is the best open model for that task.", "columns": [
            file, model, task,
            ("score", "number", "0 to 100, relative to the best open model of any size. Blank when a withheld score is behind it"),
            ("score_vs_commercial", "number", "The same, relative to the best model whose license allows commercial use (tier A or B)"),
            ("evidence", "string", "Weakest evidence behind the score: " + EVIDENCE),
            ("coverage", "number", "Share of the task's benchmarks available for this model, 0 to 1"),
            ("borrowed_from", "string", "Set when the task has no benchmark of its own and uses another task's score"),
            *withheld]},
        "best_models": {"title": "Best model per benchmark", "key": ["task_id", "metric", "compared_with"],
                        "description": "The model that sets 100 for each task and benchmark.", "columns": [
            task, ("metric", "string", "Benchmark identifier"),
            ("compared_with", "string", "overall (any open model), commercial (license tier A or B) or edge (small models only)"),
            model,
            ("score", "number", "Its score in the benchmark's own unit. Blank when withheld"),
            ("scope", "string", "open_sota = best open model found; measured_edge = best among the small models this project tested, which is a weaker claim"),
            ("as_of", "date", "Date of that score, or the model's release date when the score has none"),
            *withheld]},
        "tasks": {"title": "Tasks", "key": ["task_id"], "description": "The tasks models are sorted into.", "columns": [
            ("task_id", "string", "Identifier. Unique in this table"), ("name", "string", "Task name"),
            ("area", "string", "Group the task belongs to"), ("definition", "string", "What the task covers"),
            ("metrics", "string", "Benchmarks behind the atlas score, separated by ;"),
            ("small_models", "integer", "Small models listed under this task. A model can be in several tasks")]},
    }


def is_original(r: dict) -> bool:
    return r["variant_repo_id"] == r["model_id"] and r["quant_method"] != "torch_dynamic" and not r.get("variant_file")


def num(v):
    return int(v) if isinstance(v, float) and v.is_integer() else v


def rows(atlas: dict, meta: dict) -> dict[str, list[dict]]:
    """Table name -> rows, from an atlas that has been through redact()."""
    out = {k: [] for k in ("models", "files", "speeds", "benchmark_scores", "task_scores", "best_models", "tasks")}
    origin = {}
    quantized, per_task = {}, {}
    for r in atlas["records"]:
        if is_original(r):
            origin[r["model_id"]] = r
            if r["role"] == "edge":
                for t in {r["sub_area"], *r["secondary_sub_areas"]}:
                    per_task[t] = per_task.get(t, 0) + 1
        elif r["quant_method"] != "torch_dynamic":
            quantized[r["model_id"]] = quantized.get(r["model_id"], 0) + 1

    def raw_source(r, s):
        w = s.get("withheld")
        src = {"title": w["source"], "url": w["url"]} if w else next(x for x in r["sources"] if x["id"] == s["source"])
        return {"source_name": src["title"], "source_url": src["url"], "withheld": bool(w)}

    def task_source(r, n):
        """Sources behind an atlas score; a quantized row without its own score rests on the original's.
        For a withheld score, only the sources that caused it."""
        found = {}
        for m in n.get("withheld") or n["components"]:
            rec = r if m in r["raw_scores"] else origin[r["model_id"]]
            s = raw_source(rec, rec["raw_scores"][m])
            found[s["source_name"]] = s["source_url"]
        return {"source_name": "; ".join(found), "source_url": "; ".join(found.values()), "withheld": bool(n.get("withheld"))}

    for r in atlas["records"]:
        ids = {"file_id": r["id"], "model_id": r["model_id"]}
        if is_original(r):
            out["models"].append({
                "model_id": r["model_id"], "url": "https://huggingface.co/" + r["model_id"],
                "group": "small" if r["role"] == "edge" else "comparison",
                "main_task_id": r["sub_area"], "other_task_ids": r["secondary_sub_areas"],
                "family": r["family"], "base_model": r["base_model"], "release_date": r["release_date"],
                "parameters": num(r["params_total"]), "active_parameters": num(r["params_active"]),
                "parameters_evidence": r["evidence"].get("params_total"), "context_length": r["context_length"],
                "license_id": r["license_id"], "license_tier": r["license_tier"], "license_reviewed": r["license_decision"],
                "license_conditions": r["license_conditions"] or [],
                **{f"use_{k}": (r["license_use_cases"] or {}).get(k) for k in USES},
                "gated": r["gated_access"], "quantized_files": quantized.get(r["model_id"], 0), "last_checked": r["last_checked"]})
        kept = r["quality_retained_pct"] or {}
        out["files"].append({
            **ids, "version": "original" if is_original(r) else "load_time_int8" if r["quant_method"] == "torch_dynamic" else "quantized_file",
            "repo_id": r["variant_repo_id"], "file_name": r["variant_file"], "format": r["format"],
            "quant_method": r["quant_method"], "quant_type": r["quant_type"], "bits_per_weight": r["bits_per_weight"],
            "disk_gb": r["disk_gb"], "memory_gb": r["min_mem_gb"], "license_tier": r["license_tier"],
            "quality_kept_pct": kept.get("value"), "quality_kept_evidence": kept.get("evidence_level"), "quality_kept_versus": kept.get("vs"),
            **{f"fit_{t['id']}": r["compute_fit"].get(t["id"]) for t in meta["tiers"]}})
        for device, s in (r["speed"] or {}).items():
            out["speeds"].append({**ids, "device_id": device, "speed": s["value"], "unit": s["metric"], "evidence": s["evidence_level"],
                                  "std": s.get("std"), "repeats": s.get("n_repeats"), "software": s.get("backend"), "hardware": s.get("hardware")})
        for m, s in r["raw_scores"].items():
            out["benchmark_scores"].append({**ids, "metric": m, "score": s["value"],
                                            "ci95_low": (s.get("ci95") or [None])[0], "ci95_high": (s.get("ci95") or [None])[-1], "test_items": s.get("n"), "unit": s["unit"], "higher_is_better": s["higher_is_better"],
                                            "evidence": s["evidence_level"], "settings": s["settings"], "score_date": s["as_of"], **raw_source(r, s)})
        for t, n in r["norm_score"].items():
            if n and (n.get("value") is not None or n.get("withheld")):
                out["task_scores"].append({**ids, "task_id": t, "score": n["value"], "score_vs_commercial": n["value_commercial"],
                                           "evidence": n["evidence_level"], "coverage": n["coverage"], "borrowed_from": n.get("proxy_of"), **task_source(r, n)})
    for x in atlas["references"]:
        rec = origin[x["model_id"]]
        out["best_models"].append({"task_id": x["sub_area"], "metric": x["metric"], "compared_with": x["frontier"], "model_id": x["model_id"],
                                   "score": x["value"], "scope": x["reference_scope"], "as_of": x["as_of"], **raw_source(rec, rec["raw_scores"][x["metric"]])})
    for a in meta["areas"]:
        for s in a["sub_areas"]:
            if s["id"] in per_task:
                out["tasks"].append({"task_id": s["id"], "name": s["name"], "area": a["name"], "definition": s["definition"],
                                     "metrics": [m["id"] for m in s["metrics"]], "small_models": per_task[s["id"]]})
    return out


def to_csv(columns: list[str], data: list[dict]) -> bytes:
    def cell(v):
        return "" if v is None else str(v).lower() if isinstance(v, bool) else ";".join(v) if isinstance(v, list) else v
    f = io.StringIO()
    w = csv.writer(f, lineterminator="\n")
    w.writerow(columns)
    w.writerows([cell(r[c]) for c in columns] for r in data)
    return f.getvalue().encode()


def readme(date: str, version: str, sources: list[dict], spec: dict) -> str:
    credit = [f"- {s.get('attribution') or s['name']}\n  {s['url']}" for s in sources if s.get("redistributable") is True]
    blank = [f"- {s['name']}\n  {s['url']}" for s in sources if s.get("redistributable") is not True]
    return "\n".join([
        "Open-Weight Model Atlas: data tables", f"Data built {date} (atlas version {version}, column version {SCHEMA_VERSION}).", "",
        "TABLES", *[f"- {k}: {v['description']}" for k, v in spec.items()], "",
        "Every column is described in datapackage.json. Blank means unknown, or withheld when the withheld column is true.", "",
        "LICENSE", "The atlas's own data (selection, license tiers, memory and speed figures, its own tests and scores) is under CC BY 4.0:",
        "https://creativecommons.org/licenses/by/4.0/", "Benchmark scores from other projects keep those projects' terms. Credit them as well when you use their scores.",
        "License tiers are guidance, not legal advice. Read a model's own license before you rely on it.", "",
        "HOW TO CITE", f"Name the Open-Weight Model Atlas and the data date, {date}. The Data page of the site has the full citation with author and link.",
        "The files change often, so keep a copy of the ones you used.", "",
        "SCORES INCLUDED, WITH CREDIT TO", *credit, "",
        "SCORES LEFT BLANK (no clear permission to redistribute; follow the link)", *blank, ""])


def build(atlas: dict, meta: dict, config: dict, out: Path) -> dict:
    out.mkdir(parents=True, exist_ok=True)
    sources = config["sources"]
    public = redact(atlas, config)
    if problems := leaks(public, config):
        raise SystemExit(f"build_downloads: withheld scores left in the output: {problems[:5]}")
    spec, data = tables(meta["tiers"]), rows(public, meta)
    date = atlas["generated_at"][:10]
    files: dict[str, bytes] = {}
    resources = []
    for name, t in spec.items():
        cols = [c[0] for c in t["columns"]]
        for r in data[name]:
            if set(r) != set(cols):
                raise SystemExit(f"build_downloads: {name} rows and column list differ: {sorted(set(r) ^ set(cols))}")
        body = {"csv": to_csv(cols, data[name]),
                "json": json.dumps([{c: r[c] for c in cols} for r in data[name]], separators=(",", ":"), ensure_ascii=False).encode()}
        for ext, b in body.items():
            files[f"{name}.{ext}"] = b
        resources.append({
            "name": name.replace("_", "-"), "path": f"{name}.csv", "title": t["title"], "description": t["description"],
            "format": "csv", "mediatype": "text/csv", "encoding": "utf-8", "bytes": len(body["csv"]),
            "hash": "sha256:" + hashlib.sha256(body["csv"]).hexdigest(), "rows": len(data[name]),
            "json": {"path": f"{name}.json", "bytes": len(body["json"])},
            "schema": {"primaryKey": t["key"], "missingValues": [""],
                       "fields": [{"name": c, "type": ty, "description": d} for c, ty, d in t["columns"]]}})
    package = {
        "name": "atlas-data-tables", "title": "Open-Weight Model Atlas", "version": date, "created": atlas["generated_at"],
        "schema_version": SCHEMA_VERSION, "atlas_version": atlas["atlas_version"],
        "licenses": [{"name": "CC-BY-4.0", "path": "https://creativecommons.org/licenses/by/4.0/",
                      "title": "Creative Commons Attribution 4.0, for the atlas's own data. Benchmark scores from others keep their sources' terms"}],
        "sources": [{"title": s["name"], "path": REPO_URL.sub("repo:", s["url"]), "scores_included": s.get("redistributable") is True,
                     "terms": s.get("terms"), "credit": s.get("attribution")} for s in sources],
        "resources": resources}
    files["README.txt"] = REPO_URL.sub("repo:", readme(date, atlas["atlas_version"], sources, spec)).encode()
    stamp = (*map(int, date.split("-")), 0, 0, 0)      # fixed time, so the same data gives the same zip
    z = io.BytesIO()
    with zipfile.ZipFile(z, "w", zipfile.ZIP_DEFLATED) as f:
        for n in [*(f"{k}.csv" for k in spec), "README.txt"]:
            f.writestr(zipfile.ZipInfo(n, stamp), files[n], zipfile.ZIP_DEFLATED)
        f.writestr(zipfile.ZipInfo("datapackage.json", stamp), json.dumps(package, indent=1, ensure_ascii=False), zipfile.ZIP_DEFLATED)
    files["atlas-csv.zip"] = z.getvalue()
    package["bundle"] = {"path": "atlas-csv.zip", "bytes": len(files["atlas-csv.zip"])}
    files["datapackage.json"] = json.dumps(package, indent=1, ensure_ascii=False).encode()
    files["SHA256SUMS"] = "".join(f"{hashlib.sha256(b).hexdigest()}  {n}\n" for n, b in sorted(files.items())).encode()
    for n, b in files.items():
        (out / n).write_bytes(b)
    return package


def main(src: str = "site/data/atlas.json", out: str = "site/data/v1") -> None:
    atlas = json.loads(REPO_URL.sub("repo:", Path(src).read_text()))
    meta = json.loads((ROOT / "site/data/meta.json").read_text())
    p = build(atlas, meta, load_sources(), Path(out))
    print(f"downloads {out}: " + ", ".join(f"{r['name']} {r['rows']} rows {r['bytes'] / 1e6:.1f} MB" for r in p["resources"])
          + f"; zip {p['bundle']['bytes'] / 1e6:.1f} MB")


if __name__ == "__main__":
    main(*sys.argv[1:])
