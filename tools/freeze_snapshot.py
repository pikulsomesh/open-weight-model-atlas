"""Freeze the month's snapshot: the first full rebuild of a month that reached main, copied to snapshots/YYYY-MM/.

    python tools/freeze_snapshot.py due                              # which snapshot is missing, if any
    python tools/freeze_snapshot.py freeze --snapshot 2027-01 --commit SHA --run ID --raw raw
    python tools/freeze_snapshot.py packages                         # start a missing citable package

.github/workflows/freeze-snapshot.yml runs both once a day and after every update, so a rebuild that was held and
merged late is still found. A snapshot folder that exists is never touched. Rules: docs/live_updates.md.
"""
from __future__ import annotations

import argparse
import gzip
import hashlib
import json
import os
import re
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE = "data/live/raw_source.json"     # names the build that main's atlas came from
FIRST = "2027-01"                        # earlier snapshots were made by hand
FROZEN = ("site/data/licenses.json", "config/atlas.schema.json", "config/taxonomy.yaml", "config/compute_tiers.yaml")


def due(builds: list[dict], have: set[str]) -> dict | None:
    """builds: oldest first, {'commit', 'mode', 'date', 'run_id'}. The oldest month without a snapshot, or None."""
    for b in builds:
        month = b["date"][:7]
        if b["mode"] == "full" and month >= FIRST and month not in have:
            return {"snapshot": month, "commit": b["commit"], "run": str(b["run_id"]), "date": b["date"]}
    return None


def git(*args: str) -> bytes:
    return subprocess.run(["git", "-C", str(ROOT), *args], check=True, capture_output=True).stdout


def builds() -> list[dict]:
    shas = git("log", "--first-parent", "--reverse", "--format=%H", "--", SOURCE).decode().split()
    return [{"commit": s, **json.loads(git("show", f"{s}:{SOURCE}"))} for s in shas]


def gh(path: str, *args: str):
    p = subprocess.run(["gh", "api", f"repos/{os.environ['GITHUB_REPOSITORY']}/{path}", *args],
                       check=True, capture_output=True, text=True)
    return json.loads(p.stdout) if p.stdout.strip() else None


def built_commit(merged: str, date: str, run: str) -> str:
    """The commit the rebuild was made from: the head of its pull request, which holds the code, settings and
    measurements the build used. Main may have moved on before the merge. Falls back to the merged commit."""
    owner = os.environ["GITHUB_REPOSITORY"].split("/")[0]
    prs = gh(f"pulls?state=all&head={owner}:data-refresh/{date}-{run}")
    if not prs:
        return merged
    head = prs[0]["head"]["sha"]
    git("fetch", "-q", "origin", head)
    if atlas_at(head) != atlas_at(merged):
        raise SystemExit(f"the atlas of {merged[:10]} is not the one its rebuild {head[:10]} made")
    return head


def unpackaged(specs: list[str], releases: set[str]) -> list[str]:
    """Snapshots from FIRST on that have neither a draft nor a published release."""
    return sorted(s for s in map(str, specs) if s >= FIRST and f"atlas-{s}" not in releases)


def packages() -> str:
    """Start the package build of a snapshot that has none. Returns a warning if one stays missing."""
    import yaml

    specs = yaml.safe_load((ROOT / "release" / "snapshots.yaml").read_text())
    missing = unpackaged(list(specs), {r["tag_name"] for r in gh("releases?per_page=100")})   # drafts included
    runs = gh("actions/workflows/release-snapshot.yml/runs?branch=main&per_page=20")["workflow_runs"]
    print(f"without a package: {missing or 'none'}")
    if not missing:
        return ""
    if all(r["status"] == "completed" for r in runs):   # a second start would cancel the first
        gh("actions/workflows/release-snapshot.yml/dispatches", "-X", "POST", "-f", "ref=main",
           "-f", f"inputs[snapshot]={missing[0]}", "-f", "inputs[github_draft]=true")
        print(f"started the package of {missing[0]}")
    frozen = int(git("log", "-1", "--format=%ct", "--", f"snapshots/{missing[0]}") or time.time())
    if time.time() - frozen > 2 * 86400:
        return (f"Snapshot {missing[0]} is frozen, but its citable package is still missing after two days. "
                "See the runs of release-snapshot.yml.")
    return ""


def existing(folder: Path) -> set[str]:
    return {p.name for p in folder.iterdir() if p.is_dir()}


def atlas_at(commit: str) -> bytes:
    names = git("ls-tree", "--name-only", commit, "site/data/").decode().split()
    if "site/data/atlas.json.gz" in names:
        return gzip.decompress(git("show", f"{commit}:site/data/atlas.json.gz"))
    return git("show", f"{commit}:site/data/atlas.json")


def read(path: Path) -> bytes:
    return gzip.decompress(path.read_bytes()) if path.suffix == ".gz" else path.read_bytes()


def manifest(raw: Path) -> str:
    rows = [(p.relative_to(raw).as_posix(), p.stat().st_size, hashlib.sha256(p.read_bytes()).hexdigest())
            for p in sorted(raw.rglob("*")) if p.is_file()]
    missing = {"models.parquet", "variants.parquet", "benchmarks.parquet"} - {r[0] for r in rows}
    if missing:
        raise SystemExit(f"raw inputs incomplete: {sorted(missing)} not in {raw}")
    return "path\tbytes\tsha256\n" + "".join(f"{a}\t{b}\t{c}\n" for a, b, c in rows)


def entry(snap: str, digest: str, commit: str, run: str, date: str) -> str:
    d = f"snapshots/{snap}"
    return (f"{snap}:\n  file: {d}/atlas-{snap}.json.gz\n  sha256: {digest}\n  frozen: {d}/frozen\n"
            f"  documents: [CHANGELOG.md, rules_after.txt, rules_after.json]\n  raw_manifest: {d}/raw_manifest.tsv\n"
            f'  build_run: "{run}"\n  build_commit: {commit}\n  build_date: {date}\n  raw_artifact: snapshot-raw\n')


def freeze(snap: str, commit: str, run: str, raw: Path) -> Path:
    import yaml

    out, spec_file = ROOT / "snapshots" / snap, ROOT / "release" / "snapshots.yaml"
    specs = yaml.safe_load(spec_file.read_text())
    if out.exists() or snap in specs:
        raise SystemExit(f"snapshot {snap} exists; a snapshot never changes")
    data = atlas_at(commit)
    atlas = json.loads(data)
    if atlas["atlas_version"] != snap:
        raise SystemExit(f"the build of {commit[:10]} says {atlas['atlas_version']}, not {snap}")
    listing = manifest(raw)
    old = ROOT / specs[max(specs, key=lambda k: str(specs[k]["build_date"]))]["file"]

    (out / "frozen").mkdir(parents=True)
    for f in FROZEN:
        (out / "frozen" / Path(f).name).write_bytes(git("show", f"{commit}:{f}"))
    packed = out / f"atlas-{snap}.json.gz"
    packed.write_bytes(gzip.compress(data, 9, mtime=0))
    digest = hashlib.sha256(packed.read_bytes()).hexdigest()
    (out / f"{packed.name}.sha256").write_text(f"{digest}  {packed.name}\n")
    (out / "raw_manifest.tsv").write_text(listing)

    tmp = Path(os.environ.get("RUNNER_TEMP", "/tmp"))
    new_json, old_json = tmp / "snapshot_new.json", tmp / "snapshot_old.json"
    new_json.write_bytes(data)
    old_json.write_bytes(read(old))
    run_py = lambda *a: subprocess.run([sys.executable, *map(str, a)], cwd=ROOT, capture_output=True, text=True)  # noqa: E731
    log = run_py("tools/snapshot_changelog.py", old_json, new_json)
    rules = run_py("tools/check_snapshot_rules.py", new_json, "--json", out / "rules_after.json")
    if log.returncode or rules.returncode not in (0, 1) or not (out / "rules_after.json").exists():
        raise SystemExit(f"changelog or rule check stopped: {(log.stderr + rules.stderr)[-600:]}")
    (out / "CHANGELOG.md").write_text(log.stdout)
    (out / "rules_after.txt").write_text(rules.stdout)      # broken rules are listed there, not hidden

    with spec_file.open("a") as fh:
        fh.write(entry(snap, digest, commit, run, atlas["generated_at"][:10]))
    readme = ROOT / "snapshots" / "README.md"
    head = "|---|---|\n"
    readme.write_text(re.sub(re.escape(head), f"{head}| `{snap}` | Monthly copy of the rebuild of {atlas['generated_at'][:10]} |\n",
                             readme.read_text(), count=1))
    return out


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("due")
    sub.add_parser("packages")
    f = sub.add_parser("freeze")
    for name in ("snapshot", "commit", "run"):
        f.add_argument(f"--{name}", required=True)
    f.add_argument("--raw", type=Path, required=True)
    a = ap.parse_args(argv)
    if a.cmd == "freeze":
        print(f"frozen: {freeze(a.snapshot, a.commit, a.run, a.raw)}")
        return 0
    if a.cmd == "packages":
        why = packages()
        if os.environ.get("GITHUB_OUTPUT"):
            with open(os.environ["GITHUB_OUTPUT"], "a") as fh:
                fh.write(f"why={why}\n")
        return 0
    d = due(builds(), existing(ROOT / "snapshots")) or {"snapshot": "", "commit": "", "run": ""}
    if d["snapshot"]:
        d["commit"] = built_commit(d["commit"], d.pop("date"), d["run"])
    print(f"due: {d['snapshot'] or 'nothing'}")
    if os.environ.get("GITHUB_OUTPUT"):
        with open(os.environ["GITHUB_OUTPUT"], "a") as fh:
            fh.writelines(f"{k}={v}\n" for k, v in d.items())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
