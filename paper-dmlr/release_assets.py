"""Build the files attached to the GitHub release of a snapshot (and later to its Zenodo record).

Usage: python3 release_assets.py OUTDIR  (after build_generated.sh; needs git, pandoc)
Writes atlas-<v>.json (from the pinned snapshot commit), croissant-<v>.json (named author, release URLs),
datasheet-<v>.md (datasheet answers with this snapshot's numbers) and SHA256SUMS."""
import hashlib
import json
import pathlib
import re
import subprocess
import sys

SNAP_COMMIT = "cd2fa04"
REPO = "https://github.com/pikulsomesh/open-weight-model-atlas"
here = pathlib.Path(__file__).resolve().parent
root = here.parent
out = pathlib.Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=True)

vals = {}
for f in ("numbers.tex", "numbers_dmlr.tex"):
    for m in re.finditer(r"\\AtlasSet\{([^}]*)\}\{(.*)\}\s*$", (here / "generated" / f).read_text(), re.M):
        vals[m.group(1)] = m.group(2)
v = vals["atlas.version"]
tag = f"atlas-{v}"
base = f"{REPO}/releases/download/{tag}"

import os
snap_file = os.environ.get("SNAPSHOT_FILE")  # e.g. snapshots/2026-12.1/atlas-2026-12.1.json (corrected snapshot)
if snap_file:
    data = (root / snap_file).read_bytes()
else:
    data = subprocess.run(["git", "-C", str(root), "show", f"{SNAP_COMMIT}:site/data/atlas.json"],
                          check=True, capture_output=True).stdout
(out / f"atlas-{v}.json").write_bytes(data)
sha = hashlib.sha256(data).hexdigest()
assert sha.startswith(vals["atlas.sha"]), "snapshot checksum differs from the paper"

cr = json.loads((root / "paper/metadata/croissant.json").read_text())
cr["creator"] = {"@type": "sc:Person", "name": "Somesh Mohapatra"}
cr["version"] = v
cr["isLiveDataset"] = False  # a release is a frozen snapshot
cr["citeAs"] = (f"@misc{{atlas{v.replace('-', '')}, title={{Open-Weight Model Atlas, snapshot {v}}}, "
                f"author={{Mohapatra, Somesh}}, year={{{v[:4]}}}, howpublished={{\\url{{{REPO}/releases/tag/{tag}}}}}}}")
hit = 0
code_ref = os.environ.get("CODE_REF") or subprocess.run(["git", "-C", str(root), "rev-parse", "HEAD"],
                                                         check=True, capture_output=True, text=True).stdout.strip()
for d in cr.get("distribution", []):
    url = str(d.get("contentUrl", ""))
    if url.endswith("site/data/atlas.json"):
        d["contentUrl"] = f"{base}/atlas-{v}.json"
        if d.get("name") == "atlas.json":
            d["name"] = f"atlas-{v}.json"
            d["sha256"] = sha
            hit += 1
    elif "/raw/main/" in url:  # pin every other file to the code commit of the release
        rel = url.split("/raw/main/", 1)[1]
        d["contentUrl"] = url.replace("/raw/main/", f"/raw/{code_ref}/")
        blob = subprocess.run(["git", "-C", str(root), "show", f"{code_ref}:{rel}"], check=True, capture_output=True).stdout
        d["sha256"] = hashlib.sha256(blob).hexdigest()
assert hit == 1, f"expected one atlas.json distribution entry, found {hit}"
snap = json.loads(data)
for d in cr.get("distribution", []):
    d["description"] = re.sub(r"Snapshot \S+ \(schema ([^,]*), generated [^)]*\)",
                              f"Snapshot {snap.get('atlas_version', v)} (schema {snap.get('schema_version', '?')}, "
                              f"generated {snap.get('generated_at', '?')})", d.get("description", ""))
# A5: the hand-resolved leaderboard rows, released as a versioned layer next to the snapshot
# the rows the paper used: the file at the pinned code commit, filtered by rule R7 (paper_inputs.py)
sys.path.insert(0, str(here))
import paper_inputs  # noqa: E402
src = out / "_overrides_all.csv"
src.write_bytes(subprocess.run(["git", "-C", str(root), "show", "3998dd9:curated/headline_match_overrides.csv"],
                               check=True, capture_output=True).stdout)
n_all, n_keep = paper_inputs.filter_overrides(src, out / f"references-hand-resolved-{v}.csv")
src.unlink()
print(f"hand-resolved rows: {n_all} in the curated file, {n_keep} with a Hub repository (shipped)")
hand = (out / f"references-hand-resolved-{v}.csv").read_bytes()
cr.setdefault("distribution", []).append({
    "@type": "cr:FileObject", "@id": f"references-hand-resolved-{v}.csv", "name": f"references-hand-resolved-{v}.csv",
    "description": ("Leaderboard rows (text arena, GPQA Diamond) that the automatic name match left unmatched, resolved "
                    "by hand to a Hub repository: decision large/edge/excluded, parameter count and its source. Only rows "
                    "that name a repository are shipped and used (rule R7). The paper joins them to the "
                    "snapshot (paper/figures.py, apply_hand_resolution) before any table or figure; the snapshot JSON itself "
                    "does not contain them."),
    "contentUrl": f"{base}/references-hand-resolved-{v}.csv", "encodingFormat": "text/csv",
    "sha256": hashlib.sha256(hand).hexdigest()})
(out / f"croissant-{v}.json").write_text(json.dumps(cr, indent=1, ensure_ascii=False) + "\n")

tex = (here / "sections/datasheet_items.tex").read_text()
tex = re.sub(r"\\AV\{([^}]*)\}", lambda m: vals[m.group(1)], tex)
tex = re.sub(r"\$\\kappa=([^$]*)\$", r"Cohen's kappa = \1", tex)
tex = re.sub(r"\\lev\{([^}]*)\}", lambda m: m.group(1).upper(), tex)
tex = re.sub(r"\\path\{([^}]*)\}", lambda m: "\\texttt{" + m.group(1).replace("_", "\\_") + "}", tex)
tex = re.sub(r"Appendix~\\ref\{app:license\}", "the license appendix of the paper", tex)
tex = re.sub(r"Appendix Table~\\ref\{tab:x-recall\}", "the recall table of the paper", tex)
tex = re.sub(r"~?\\citep?\{[^}]*\}", "", tex).replace("\\citet{gebru2021datasheets}", "Gebru et al. (2021)")
tex = tex.replace("\\anonurl", REPO).replace("\\anondata", "https://pikulsomesh.github.io/open-weight-model-atlas/")
tex = tex.replace("[nosep,leftmargin=1em,font=\\normalfont\\itshape]", "")
md = subprocess.run(["pandoc", "-f", "latex", "-t", "gfm", "--wrap=none"], input=tex.encode(),
                    check=True, capture_output=True).stdout.decode()
head = (f"# Datasheet: Open-Weight Model Atlas, snapshot {v}\n\n"
        f"Answers to the question list of Gebru et al. (2021), \"Datasheets for Datasets\". "
        f"Creator: Somesh Mohapatra (independent researcher). No external funding; no competing interests. "
        f"Release: {REPO}/releases/tag/{tag}.\n\n")
(out / f"datasheet-{v}.md").write_text(head + md)

lines = []
for f in sorted(out.iterdir()):
    if f.name != "SHA256SUMS":
        lines.append(f"{hashlib.sha256(f.read_bytes()).hexdigest()}  {f.name}")
(out / "SHA256SUMS").write_text("\n".join(lines) + "\n")
print("\n".join(lines))
