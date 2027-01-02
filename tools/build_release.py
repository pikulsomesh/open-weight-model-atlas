"""Build the citable release package of a frozen snapshot (files, checksums, metadata). Publishes nothing.

    python tools/build_release.py --snapshot 2026-12.2 --raw raw --out dist/atlas-2026-12.2
    python tools/build_release.py --snapshot 2026-12.2 --out dist/atlas-2026-12.2 --set-doi 10.5281/zenodo.123

--raw is the unpacked raw-<run> artifact of the build. Only the inputs that may be shared go into the package
(see RAW_KEEP and tools/redistribution.py); without --raw the package has no raw inputs and says so.
--set-doi writes a reserved DOI into the citation files of an existing package and refreshes the checksums.
"""
from __future__ import annotations

import argparse
import collections
import csv
import datetime as dt
import gzip
import hashlib
import io
import json
import re
import shutil
import subprocess
import sys
import tarfile
import tempfile
import zipfile
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / "tools")]  # build_croissant imports its sibling atlas_counts by name
from tools import build_croissant, build_downloads  # noqa: E402
from tools.redistribution import leaks, load_sources, redact  # noqa: E402

AUTHOR = {"family": "Mohapatra", "given": "Somesh", "orcid": "0000-0001-9498-3834"}
SITE = "https://pikulsomesh.github.io/open-weight-model-atlas/"
DOI_PENDING = "DOI not assigned yet"

# Raw inputs that may be shared: file -> columns. An unknown column stops the build, so a new field is
# never published without someone looking at its terms. Everything else in raw/ is rebuilt from these.
RAW_KEEP = {
    "models.parquet": {
        "model_id", "author", "pipeline_tag", "listed_under", "library_name", "tags", "license", "license_name",
        "license_link", "gated", "downloads", "likes", "created_at", "last_modified", "params_total",
        "params_by_dtype", "weights_bytes_files", "weights_bytes_components", "weights_bytes_dtype",
        "base_model_card", "base_models", "conversational", "kv", "has_license_file", "license_files", "sha",
        "weight_files", "accessed"},
    "variants.parquet": {
        "model_id", "variant_repo_id", "quant_method", "variant_license", "quant_type", "quant_bits", "format",
        "variant_file", "bytes", "downloads", "accessed"},
    "benchmarks.parquet": {
        "source", "source_model", "match_hint", "metric", "value", "unit", "higher_is_better", "settings", "as_of",
        "url", "evidence_level", "extra", "license_hint"},
}
RAW_DROP = {"models.parquet": {"model_index"}}   # model-card score tables: each card's own terms apply

# The code that built the snapshot. Left out: papers, the site, third-party texts and score tables, planning notes.
CODE_PATHS = ["pipeline", "config", "curated", "bench/calibration", "bench/lib", "bench/results",
              "bench/half_precision_runs.csv", "bench/unlogged_precision_models.csv", "data/measured", "data/license_scan",
              "pyproject.toml", "LICENSE", "DATA_LICENSE"]
LICENSE_SCAN = "data/license_scan/scan.jsonl.gz"
CODE_EXCLUDE = re.compile(r"^(curated/license_batches/|curated/lit_triage|data/measured/quality/(items|anchors)/"
                          r"|data/license_scan/texts)")

RESTORE_NOTE = """You can fetch them yourself. This reads each left-out value from its own source, at the version the snapshot used where the source keeps versions, recomputes the values that depend on it, and writes the complete file only if its checksum (SHA-256) is `SHA`:

```
mkdir -p rebuild && cd rebuild
tar -xzf ../pipeline-SNAP.tar.gz && pip install -e .
python tools/restore_scores.py restore --public ../atlas-SNAP.json --out ../atlas-SNAP-full.json
```

If a source is gone or has changed, the script names it and writes nothing. The fetched scores are for your own checks: each source's terms apply to them, not the license of this package."""


def sha256(path: Path) -> str:
    return build_croissant.sha256(path)


def load_snapshot(path: Path) -> dict:
    """A snapshot from .json or .json.gz, with the empty cell fields that newer builds leave out written back.
    Croissant can only describe fields that every row has."""
    atlas = json.loads(gzip.decompress(path.read_bytes()) if path.suffix == ".gz" else path.read_bytes())
    keys = list(dict.fromkeys(k for c in atlas["cells"] for k in c))
    keys += [k for k in ("quant_label", "norm_score", "norm_score_commercial") if k not in keys]
    atlas["cells"] = [{k: c.get(k, [] if k == "alternatives" else None) for k in keys} for c in atlas["cells"]]
    return atlas


def write_json(path: Path, data, **kw) -> None:
    path.write_text(json.dumps(data, ensure_ascii=False, **kw) + "\n")


def tar_gz(out: Path, files: dict[str, bytes], stamp: int) -> None:
    """A .tar.gz that is byte-identical for identical content."""
    with out.open("wb") as fh, gzip.GzipFile(filename="", fileobj=fh, mode="wb", mtime=stamp) as gz, \
            tarfile.open(fileobj=gz, mode="w", format=tarfile.PAX_FORMAT) as tar:
        for name in sorted(files):
            info = tarfile.TarInfo(name)
            info.size, info.mtime, info.mode = len(files[name]), stamp, 0o644
            tar.addfile(info, io.BytesIO(files[name]))


def public_raw(raw: Path, sources: dict, manifest: Path) -> tuple[dict[str, bytes], list[dict]]:
    """The shareable part of raw/, plus one row per input file saying what was left out."""
    import pandas as pd
    want = {r["path"]: r["sha256"] for r in csv.DictReader(manifest.open(), delimiter="\t")}
    clear = {s["id"] for s in sources["sources"] if s.get("redistributable") is True}
    files, report = {}, []
    for name, cols in RAW_KEEP.items():
        p = raw / name
        got = sha256(p)
        if got != want.get(name):
            raise SystemExit(f"raw/{name}: sha256 {got} is not the archived input ({want.get(name)})")
        df = pd.read_parquet(p)
        drop = RAW_DROP.get(name, set())
        unknown = set(df.columns) - cols - drop
        if unknown:
            raise SystemExit(f"raw/{name}: columns without a sharing decision: {sorted(unknown)}")
        rows, note = len(df), []
        if drop & set(df.columns):
            df = df.drop(columns=sorted(drop & set(df.columns)))
            note.append("without column " + ", ".join(sorted(drop)))
        if name == "benchmarks.parquet":
            out = df[~df["source"].isin(clear)]["source"].value_counts()
            df = df[df["source"].isin(clear)]
            note.append("without the rows of " + ", ".join(f"{k} ({v:,})" for k, v in sorted(out.items())))
        buf = io.BytesIO()
        df.to_parquet(buf, index=False)
        files[f"raw/{name}"] = buf.getvalue()
        report.append({"file": name, "original_sha256": got, "original_rows": rows, "shared_rows": len(df),
                       "shared_sha256": hashlib.sha256(buf.getvalue()).hexdigest(), "left_out": "; ".join(note)})
    return files, report


def current_files(spec: dict) -> dict[str, bytes]:
    """Files of the pipeline archive taken from today's repository, not from the build commit: the license text, the
    rebuild check and, if recorded, the script and addresses that fetch the left-out scores."""
    names = ["DATA_LICENSE", "tools/check_release_rebuild.py"]
    if spec.get("restore"):
        names += ["tools/restore_scores.py", spec["restore"]]
    return {n: (ROOT / n).read_bytes() for n in names}


def restore_note(snap: str, spec: dict) -> str:
    if not spec.get("restore"):
        return "Look the values up at the links; this version has no script that fetches them."
    pins = json.loads((ROOT / spec["restore"]).read_text())
    return RESTORE_NOTE.replace("SNAP", snap).replace("`SHA`", f"`{pins['restored_sha256']}`")


def scan_fields(packed: bytes) -> bytes:
    """data/license_scan/scan.jsonl.gz with only what classify.py reads. The rest quotes model cards and licenses."""
    keep = ("model_id", "license", "license_name", "base_model")
    rows = [json.loads(line) for line in gzip.decompress(packed).splitlines() if line]
    text = "".join(json.dumps({k: r[k] for k in keep if k in r}, ensure_ascii=False) + "\n" for r in rows)
    return gzip.compress(text.encode(), 9, mtime=0)


def snapshot_code(spec: dict, sources: dict, atlas: dict) -> dict[str, bytes]:
    """The pipeline as it was when it built the snapshot (build commit + the snapshot's patch)."""
    with tempfile.TemporaryDirectory() as tmp:
        t = Path(tmp)
        listed = subprocess.run(["git", "ls-tree", "-r", "--name-only", spec["build_commit"]], cwd=ROOT, check=True,
                                capture_output=True, text=True).stdout.split("\n")
        have = [p for p in CODE_PATHS if any(f == p or f.startswith(p + "/") for f in listed)]
        tarball = subprocess.run(["git", "archive", spec["build_commit"], *have], cwd=ROOT, check=True,
                                 capture_output=True).stdout
        tarfile.open(fileobj=io.BytesIO(tarball)).extractall(t, filter="data")
        if spec.get("patch"):
            subprocess.run(["git", "apply", str(ROOT / spec["patch"])], cwd=t, check=True,
                           env={"PATH": "/usr/bin:/bin", "GIT_CEILING_DIRECTORIES": str(t.parent)})
        files = {f.relative_to(t).as_posix(): f.read_bytes() for f in t.rglob("*") if f.is_file()}
    files = {k: v for k, v in files.items() if not CODE_EXCLUDE.search(k)}
    if LICENSE_SCAN in files:
        files[LICENSE_SCAN] = scan_fields(files[LICENSE_SCAN])
    files.update(current_files(spec))
    # normalize reads the previous reference models from here; it needs their ids, not their scores
    prev = [{**r, "model_id": r["previous_model_id"], "value": None} for r in atlas["references"]
            if r.get("previous_model_id")]
    files["site/data/atlas.json"] = json.dumps({"references": prev}).encode()
    return files


def csv_tables(out: Path, atlas: dict, sources: dict) -> None:
    """The same CSV tables as the site's Data page, made from the snapshot."""
    meta = json.loads((ROOT / "site" / "data" / "meta.json").read_text())   # display names of tasks and devices
    with tempfile.TemporaryDirectory() as tmp:
        build_downloads.build(atlas, meta, sources, Path(tmp))
        with zipfile.ZipFile(Path(tmp) / "atlas-csv.zip") as src, zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as dst:
            for i in src.infolist():
                if i.filename != "README.txt":     # it describes the changing files of the live site
                    dst.writestr(zipfile.ZipInfo(i.filename, i.date_time), src.read(i), zipfile.ZIP_DEFLATED)


def score_counts(public: dict) -> dict[str, dict]:
    out: dict[str, dict] = collections.defaultdict(lambda: {"shared": 0, "withheld": 0})
    for r in public["records"]:
        src = {s["id"]: s["title"] for s in r["sources"]}
        for sc in r["raw_scores"].values():
            out[src[sc["source"]]]["withheld" if "withheld" in sc else "shared"] += 1
    return out


def write_sources(path: Path, sources: dict, counts: dict) -> None:
    with path.open("w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["source", "url", "scores_shared", "scores_withheld", "reuse_terms", "attribution"])
        for s in sources["sources"]:
            c = counts.get(s["name"], {"shared": 0, "withheld": 0})
            terms = s.get("terms") or "No reuse terms found; values withheld, see the link."
            w.writerow([s["name"], s["url"], c["shared"], c["withheld"], terms, s.get("attribution") or ""])


def release_schema(schema: dict) -> dict:
    """The atlas schema, with null allowed where this release withholds a value."""
    d = schema["$defs"]
    link = {"type": "object", "required": ["source", "url"], "properties": {
        "source": {"type": "string"}, "url": {"type": ["string", "null"]}},
        "description": "Value withheld: the source has not confirmed reuse terms. Read it at this link."}
    for k in ("score", "reference"):
        d[k]["properties"]["value"] = {"type": ["number", "null"]}
        d[k]["properties"]["withheld"] = link
    d["cell"]["properties"]["withheld"] = {"type": "boolean", "description": "Normalized score withheld."}
    for name, prop in d["cell"]["properties"].items():   # load_snapshot() writes a left-out field as null
        if "enum" in prop and None not in prop["enum"] and name not in d["cell"].get("required", []):
            prop["enum"] = [*prop["enum"], None]
    ns = d["norm_score"]
    ns = ns if "properties" in ns else ns["additionalProperties"]
    ns["properties"]["withheld"] = {"type": "array", "items": {"type": "string"},
                                    "description": "Metrics whose source blocks this normalized score."}
    comp = ns["properties"].get("components")
    if comp and isinstance(comp.get("additionalProperties"), dict):
        comp["additionalProperties"] = {"anyOf": [comp["additionalProperties"], {"type": "null"}]}
    schema["description"] = (schema.get("description") or "") + " Release copy: withheld scores are null."
    return schema


def without_earlier_counts(changelog: str) -> str:
    """The changelog with its first table cut down to the counts of this version."""
    head, sep, rest = changelog.partition("\n## ")
    head = re.sub(r"^\| ([^|\n]+) \| [^|\n]+ \| ([^|\n]+) \| [^|\n]+ \|$", r"| \1 | \2 |", head, flags=re.M)
    head = head.replace("| Count | After |\n|---|---:|---:|---:|", "| Count | This version |\n|---|---:|")
    return head + sep + rest


def citation_cff(snap: str, date: str, doi: str | None) -> str:
    return "\n".join([
        "cff-version: 1.2.0",
        'message: "If you use this dataset, please cite this snapshot."',
        f'title: "Open-Weight Model Atlas, snapshot {snap}"',
        "type: dataset", "authors:", f"  - family-names: {AUTHOR['family']}", f"    given-names: {AUTHOR['given']}",
        "    affiliation: Independent Researcher", f"    orcid: \"https://orcid.org/{AUTHOR['orcid']}\"",
        f'repository-code: "{build_croissant.REPO}"', f'url: "{SITE}"', "license: CC-BY-4.0",
        f'version: "{snap}"', f"date-released: {date}", *([f"doi: {doi}"] if doi else []), ""])


def cite_text(snap: str, year: str, doi: str | None) -> str:
    return (f"{AUTHOR['family']}, {AUTHOR['given'][0]}. Open-Weight Model Atlas, snapshot {snap} [Data set]. Zenodo "
            f"({year}). " + (f"https://doi.org/{doi}" if doi else f"({DOI_PENDING})"))


def build_metadata(out: Path, snap: str, stats: dict, doi: str | None) -> None:
    """Everything that names the DOI, so --set-doi can write it again."""
    date, year = stats["release_date"], stats["release_date"][:4]
    (out / "CITATION.cff").write_text(citation_cff(snap, date, doi))
    cr = json.loads((out / f"croissant-{snap}.json").read_text())
    cr["citeAs"] = (f"@misc{{atlas_{snap.replace('-', '_').replace('.', '_')}, author={{{AUTHOR['family']}, {AUTHOR['given']}}}, "
                    f"title={{Open-Weight Model Atlas, snapshot {snap}}}, year={{{year}}}, publisher={{Zenodo}}"
                    + (f", doi={{{doi}}}" if doi else "") + "}")
    if doi:
        cr["url"] = f"https://doi.org/{doi}"
        cr["identifier"] = f"https://doi.org/{doi}"
    write_json(out / f"croissant-{snap}.json", cr, indent=1)
    fill = {**stats, "snapshot": snap, "citation": cite_text(snap, year, doi)}
    for name in ("README", "datasheet"):
        text = (ROOT / "release" / f"{name}.template.md").read_text()
        (out / f"{name}.md").write_text(re.sub(
            r"\{\{(\w+)\}\}", lambda m: f"{fill[m[1]]:,}" if isinstance(fill[m[1]], int) else str(fill[m[1]]), text))
    sums = [f"{sha256(p)}  {p.name}" for p in sorted(out.iterdir()) if p.name != "SHA256SUMS"]
    (out / "SHA256SUMS").write_text("\n".join(sums) + "\n")


def croissant(out: Path, snap: str, public: dict) -> dict:
    """Reuse the site's Croissant record; point every file at this package and state what is withheld."""
    rec = build_croissant.build(out / f"atlas-{snap}.json", snap, tax_path=out / "taxonomy.yaml")
    for f in rec["distribution"]:   # atlas.json is listed once per record set, always the same file
        name = f"atlas-{snap}.json" if f["name"].startswith("atlas") and f["name"] != "atlas.schema.json" else f["name"]
        f["contentUrl"], f["sha256"] = name, sha256(out / name)
    rec["isLiveDataset"] = False
    rec["creator"] = {"@type": "sc:Person", "name": f"{AUTHOR['given']} {AUTHOR['family']}"}
    rec["description"] = rec["description"].replace("A versioned atlas, rebuilt weekly,", "A frozen snapshot of an atlas")
    held = sum("withheld" in sc for r in public["records"] for sc in r["raw_scores"].values())
    rec["description"] += (f" {held:,} of the PUBLISHED benchmark values, whose source has not confirmed reuse terms, are null and marked `withheld`, with a "
                           "link to the source; normalized scores built on them are null too.")
    rec["rai:dataCollectionRawData"] = (
        "raw-inputs holds the shareable raw inputs, pipeline holds the code that built the snapshot and the raw "
        "measurement rows (bench/results, data/measured).")
    rec["rai:dataReleaseMaintenancePlan"] = (
        "This version does not change. Corrections and later snapshots are published as new versions with their own DOI.")
    return rec


def build(snap: str, raw: Path | None, out: Path, release_date: str) -> dict:
    spec = yaml.safe_load((ROOT / "release" / "snapshots.yaml").read_text())[snap]
    src = ROOT / spec["file"]
    if sha256(src) != spec["sha256"]:
        raise SystemExit(f"{spec['file']} is not the cited snapshot: sha256 {sha256(src)}, expected {spec['sha256']}")
    if out.exists() and any(out.iterdir()):
        raise SystemExit(f"{out} is not empty")
    out.mkdir(parents=True, exist_ok=True)
    sources, atlas = load_sources(), load_snapshot(src)
    public = redact(atlas, sources)
    if bad := leaks(public, sources):
        raise SystemExit(f"withheld values would be published: {bad[:5]} ({len(bad)})")
    write_json(out / f"atlas-{snap}.json", public, separators=(",", ":"))
    csv_tables(out / f"atlas-{snap}-csv.zip", atlas, sources)
    for f in sorted((ROOT / spec["frozen"]).iterdir()):
        shutil.copy(f, out / f.name)
    schema = release_schema(json.loads((out / "atlas.schema.json").read_text()))
    write_json(out / "atlas.schema.json", schema, indent=1)
    import jsonschema
    errs = [e.message[:200] for _, e in zip(range(5), jsonschema.Draft202012Validator(schema).iter_errors(public))]
    if errs:
        raise SystemExit(f"release JSON does not match its schema: {errs}")
    for f in spec["documents"]:
        text = (ROOT / Path(spec["file"]).parent / f).read_text()
        if f == "CHANGELOG.md":   # the reference changes quote scores, some from withheld sources
            head, sep, tail = text.partition("## Reference changes")
            body, nxt, rest = tail.partition("\n## ")
            text = head + sep + re.sub(r" \(-?\d+(?:\.\d+)?(?:e-?\d+)?\)", "", body) + nxt + rest
            if spec.get("counts_of_this_version_only"):
                text = without_earlier_counts(text)
        (out / f).write_text(text)
    shutil.copy(ROOT / spec["raw_manifest"], out / "raw_manifest.tsv")
    extra_rows = ""
    for name, about in (spec.get("extras") or {}).items():   # tables added to the package, next to the snapshot
        shutil.copy(ROOT / Path(spec["file"]).parent / name, out / name)
        extra_rows += f"| `{name}` | {about} |\n"
    counts = score_counts(public)
    write_sources(out / "SOURCES.csv", sources, counts)
    stamp = int(dt.datetime.fromisoformat(f"{spec['build_date']}T12:00:00+00:00").timestamp())
    tar_gz(out / f"pipeline-{snap}.tar.gz", snapshot_code(spec, sources, atlas), stamp)
    raw_note = "This build of the package has no raw inputs."
    if raw:
        files, report = public_raw(raw, sources, ROOT / spec["raw_manifest"])
        files["raw/LEFT_OUT.json"] = json.dumps(report, indent=1).encode()
        tar_gz(out / f"raw-inputs-{snap}.tar.gz", files, stamp)
        raw_note = " ".join(f"`{r['file']}`: {r['shared_rows']:,} of {r['original_rows']:,} rows"
                            + (f" ({r['left_out']})" if r["left_out"] else "") + "." for r in report)
    write_json(out / f"croissant-{snap}.json", croissant(out, snap, public), indent=1)
    n = build_croissant.summarize(public)
    stats = {"release_date": release_date, "build_date": str(spec["build_date"]), "raw_note": raw_note, "restore_note": restore_note(snap, spec), "extra_rows": extra_rows,
             "full_sha256": spec["sha256"], **{k: v for k, v in n.items() if isinstance(v, int)},
             "scores_shared": sum(c["shared"] for c in counts.values()),
             "scores_withheld": sum(c["withheld"] for c in counts.values()),
             "norm_shared": sum(1 for r in public["records"] for v in r["norm_score"].values() if v["value"] is not None),
             "norm_withheld": sum(1 for r in public["records"] for v in r["norm_score"].values() if v.get("withheld")),
             "refs_withheld": sum(1 for r in public["references"] if r.get("withheld"))}
    write_json(out / "release_stats.json", stats, indent=1)
    build_metadata(out, snap, stats, None)
    return stats


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--snapshot", required=True)
    ap.add_argument("--raw", type=Path)
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--date", default=dt.date.today().isoformat(), help="release date written into the citation")
    ap.add_argument("--set-doi", help="write this DOI into an existing package")
    a = ap.parse_args()
    if a.set_doi:
        if not re.fullmatch(r"10\.\d{4,9}/\S+", a.set_doi):
            raise SystemExit(f"not a DOI: {a.set_doi}")
        build_metadata(a.out, a.snapshot, json.loads((a.out / "release_stats.json").read_text()), a.set_doi)
    else:
        print(json.dumps(build(a.snapshot, a.raw, a.out, a.date), indent=1))
    for p in sorted(a.out.iterdir()):
        print(f"{p.stat().st_size:>12,}  {p.name}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
