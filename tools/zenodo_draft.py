"""Put a built release package into a Zenodo draft with a reserved DOI. Nothing here can publish it.

    ZENODO_TOKEN=... python tools/zenodo_draft.py --snapshot 2026-12.2 --package dist/atlas-2026-12.2

The token needs the scope deposit:write only. Run it again after a change: the draft with the same title is used again,
so its reserved DOI stays the same and may already be cited. Only its files are replaced; the form on Zenodo keeps what
was typed there. It stops if the record is already published.
"""
import argparse
import hashlib
import json
import os
import subprocess
import sys
from pathlib import Path

import requests

TOOLS = Path(__file__).resolve().parent


def find_draft(session, api: str, title: str) -> dict | None:
    """The unpublished record with this title, or None. Stops if it is published or there are several."""
    found, page = [], 1
    while True:
        r = session.get(api, params={"size": 100, "page": page}, timeout=60)
        r.raise_for_status()
        rows = r.json()
        found += [d for d in rows if (d.get("title") or d["metadata"].get("title")) == title]
        if len(rows) < 100:
            break
        page += 1
    if any(d["submitted"] for d in found):
        raise SystemExit(f"'{title}' is already published on Zenodo and is not changed")
    if len(found) > 1:
        raise SystemExit(f"{len(found)} drafts are called '{title}'; delete all but one on Zenodo")
    return found[0] if found else None


def open_draft(session, api: str, metadata: dict) -> dict:
    old = find_draft(session, api, metadata["metadata"]["title"])
    r = session.get(f"{api}/{old['id']}", timeout=60) if old else session.post(api, json=metadata, timeout=60)
    r.raise_for_status()
    return r.json()


def fill_draft(session, api: str, draft: dict, package: Path) -> None:
    files = sorted(p for p in package.iterdir() if p.is_file())
    r = session.get(f"{api}/{draft['id']}/files", timeout=60)
    r.raise_for_status()
    for f in r.json():
        if f["filename"] not in {p.name for p in files}:
            session.delete(f"{api}/{draft['id']}/files/{f['id']}", timeout=60).raise_for_status()
            print("removed", f["filename"])
    for p in files:
        body = p.read_bytes()
        r = session.put(f"{draft['links']['bucket']}/{p.name}", data=body, timeout=600)
        r.raise_for_status()
        if r.json()["checksum"] != "md5:" + hashlib.md5(body).hexdigest():
            raise SystemExit(f"{p.name}: Zenodo received something else")
        print("uploaded and verified", p.name)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--snapshot", required=True)
    ap.add_argument("--package", type=Path, required=True)
    ap.add_argument("--host", default="zenodo.org", choices=["zenodo.org", "sandbox.zenodo.org"])
    a = ap.parse_args()
    token = os.environ.get("ZENODO_TOKEN")
    if not token:
        print("::error::The Zenodo token secret is missing")
        return 1
    session = requests.Session()
    session.headers["Authorization"] = f"Bearer {token}"
    api = f"https://{a.host}/api/deposit/depositions"
    run = [sys.executable, TOOLS / "zenodo_metadata.py", "--package", a.package, "--snapshot", a.snapshot]
    draft = open_draft(session, api, json.loads(subprocess.run(run, check=True, capture_output=True, text=True).stdout))
    doi = draft["metadata"]["prereserve_doi"]["doi"]
    subprocess.run([sys.executable, TOOLS / "build_release.py", "--snapshot", a.snapshot, "--out", a.package,
                    "--set-doi", doi], check=True)
    fill_draft(session, api, draft, a.package)
    text = f"Reserved DOI: {doi}\n\nZenodo draft (not public until you press Publish): {draft['links']['html']}"
    print(text)
    if os.environ.get("GITHUB_STEP_SUMMARY"):
        with open(os.environ["GITHUB_STEP_SUMMARY"], "a") as fh:
            fh.write(text + "\n\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
