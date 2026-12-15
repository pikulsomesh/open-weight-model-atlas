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

data = subprocess.run(["git", "-C", str(root), "show", f"{SNAP_COMMIT}:site/data/atlas.json"],
                      check=True, capture_output=True).stdout
(out / f"atlas-{v}.json").write_bytes(data)
sha = hashlib.sha256(data).hexdigest()
assert sha.startswith(vals["atlas.sha"]), "snapshot checksum differs from the paper"

cr = json.loads((root / "paper/metadata/croissant.json").read_text())
cr["creator"] = {"@type": "sc:Person", "name": "Somesh Mohapatra"}
cr["version"] = v
cr["citeAs"] = (f"@misc{{atlas{v.replace('-', '')}, title={{Open-Weight Model Atlas, snapshot {v}}}, "
                f"author={{Mohapatra, Somesh}}, year={{{v[:4]}}}, howpublished={{\\url{{{REPO}/releases/tag/{tag}}}}}}}")
for d in cr.get("distribution", []):
    if d.get("sha256") == sha:
        d["contentUrl"] = f"{base}/atlas-{v}.json"
        d["name"] = d["name"] if d["name"] != "atlas.json" else f"atlas-{v}.json"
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
