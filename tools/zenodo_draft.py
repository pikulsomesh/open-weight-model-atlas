"""Put a built release package into a Zenodo draft with a reserved DOI. Nothing here can publish it.

    ZENODO_TOKEN=... python tools/zenodo_draft.py --snapshot 2026-12.2 --package dist/atlas-2026-12.2

The token needs the scope deposit:write only. Run it again after a change: the draft with the same title is used again,
so its reserved DOI stays the same and may already be cited. Only its files are replaced; the form on Zenodo keeps what
was typed there. A `doi` in release/snapshots.yaml names the draft to fill, and no other is opened or made. It stops if
the record is already published.
"""
import argparse
import hashlib
import json
import os
import subprocess
import sys
from pathlib import Path

import requests
import yaml
from requests.adapters import HTTPAdapter
from urllib3.util import Retry

TOOLS = Path(__file__).resolve().parent


def say(r) -> str:
    """Status and Zenodo's own message, without titles: the log of a public repository is public."""
    try:
        text = str(r.json().get("message", "")) if isinstance(r.json(), dict) else ""
    except ValueError:
        text = " ".join(r.text.split())[:200]
    return f"HTTP {r.status_code} {text}".strip()


def check_access(session, api: str, doi: str | None) -> int:
    """Read only: can this token see its account, and the draft that holds the reserved DOI?"""
    r = session.get(api, params={"size": 100, "page": 1}, timeout=60)
    ok = r.status_code == 200
    print("token can list its own records:", f"yes, {len(r.json())} of them" if ok else say(r))
    if doi:
        number = doi.rsplit(".", 1)[1]
        if ok:
            print("the reserved draft is in that list:", "yes" if number in {str(d["id"]) for d in r.json()} else "no")
        r = session.get(f"{api}/{number}", timeout=60)
        ok = ok and r.status_code == 200
        print("token can open the reserved draft:", "yes" if r.status_code == 200 else say(r))
    if not ok:
        print("::error::The Zenodo token cannot reach the draft; see the lines above")
    return 0 if ok else 1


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


def open_draft(session, api: str, metadata: dict, doi: str | None = None) -> dict:
    """The draft to fill: the one that holds the reserved DOI if there is one, else by title, else a new one."""
    if doi:
        r = session.get(f"{api}/{doi.rsplit('.', 1)[1]}", timeout=60)
        r.raise_for_status()
        draft = r.json()
        title, got = metadata["metadata"]["title"], draft["metadata"]["prereserve_doi"]["doi"]
        if draft["submitted"] or got != doi or draft["metadata"].get("title") != title:
            raise SystemExit(f"{doi} is published already or is not the draft of '{title}'; nothing was changed")
        return draft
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
    ap.add_argument("--package", type=Path)
    ap.add_argument("--check-access", action="store_true", help="only test the token; changes nothing")
    ap.add_argument("--host", default="zenodo.org", choices=["zenodo.org", "sandbox.zenodo.org"])
    a = ap.parse_args()
    if not a.package and not a.check_access:
        ap.error("--package is needed")
    token = os.environ.get("ZENODO_TOKEN")
    if not token:
        print("::error::The Zenodo token secret is missing")
        return 1
    session = requests.Session()
    # Zenodo refused one good request with 403 and took it minutes later. POST is never repeated: it makes a draft.
    session.mount("https://", HTTPAdapter(max_retries=Retry(
        total=5, backoff_factor=4, status_forcelist=[403, 429, 502, 503, 504], raise_on_status=False,
        allowed_methods=["GET", "PUT", "DELETE"])))
    session.headers["Authorization"] = f"Bearer {token}"
    api = f"https://{a.host}/api/deposit/depositions"
    spec = yaml.safe_load((TOOLS.parent / "release" / "snapshots.yaml").read_text())[a.snapshot]
    reserved = spec.get("doi") if a.host == "zenodo.org" else None
    if a.check_access:
        return check_access(session, api, reserved)
    run = [sys.executable, TOOLS / "zenodo_metadata.py", "--package", a.package, "--snapshot", a.snapshot]
    meta = json.loads(subprocess.run(run, check=True, capture_output=True, text=True).stdout)
    draft = open_draft(session, api, meta, reserved)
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
