"""Recover Hugging Face revisions and file SHA-256 for measured runs that never logged them (ACL RQ2 pinning table).

Runs on a CI runner (the Hub is not reachable from the analysis sandbox). For every lookup from
paper-acl/analyses/rq2_pin.queries():
  * date lookups: the repository's last commit at or before the run date (UTC day), from its commit history;
    the file's LFS SHA-256 and size at that commit; whether the file is byte-identical at the current head
    (unchanged_since = yes/no); same_day_later = commits made later on the run day (the run may predate them).
  * pinned lookups (revision logged by the run): the file's SHA-256 at that revision, and unchanged_since.
File specs: an exact filename; "<quant:Q>" = the GGUF reference file of that quant in the repo; "<weights file in
repo>" = model.safetensors (else the largest root .safetensors, else pytorch_model.bin). GitHub repos (dataset
source on GitHub) are resolved with the commits API (until=<date>).
With --heads, also writes docs/reports/run_heads.json: GitHub run id -> {sha, date} of the harness checkout.

  python tools/hf_pin_recover.py --out docs/reports/hf_pin_run<id>.csv [--heads docs/reports/run_heads.json]
"""
from __future__ import annotations

import argparse
import csv
import datetime as dt
import json
import os
import sys
import time
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "paper-acl/analyses"))
import rq2_pin  # noqa: E402

COLS = ["repo", "repo_type", "spec", "date", "revision_in", "revision", "revision_date", "same_day_later", "file",
        "sha256", "size", "unchanged_since", "status", "error"]


def gh_json(url):
    req = urllib.request.Request(url, headers={"Accept": "application/vnd.github+json",
                                               **({"Authorization": f"Bearer {os.environ['GITHUB_TOKEN']}"}
                                                  if os.environ.get("GITHUB_TOKEN") else {})})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.loads(r.read())


def retry(fn, tries=6):
    for i in range(tries):
        try:
            return fn()
        except Exception as e:  # noqa: BLE001
            if i == tries - 1 or "404" in str(e) or "RepositoryNotFound" in type(e).__name__:
                raise
            time.sleep(min(60, 5 * 2 ** i) if "429" in str(e) else 2 * (i + 1))


_COMMITS, _TREES = {}, {}


def commits_of(api, repo, rtype):
    if (repo, rtype) not in _COMMITS:
        _COMMITS[(repo, rtype)] = retry(lambda: list(api.list_repo_commits(repo, repo_type=rtype)))
    return _COMMITS[(repo, rtype)]


def pick_file(files, spec):
    """files: [(path, size, sha256)] at a revision."""
    if not spec.startswith("<"):
        return next((f for f in files if f[0] == spec), None)
    if spec.startswith("<quant:"):
        q = spec[7:-1].lower()
        c = [f for f in files if f[0].lower().endswith(".gguf") and "/" not in f[0] and
             (f"-{q}." in f[0].lower() or f"_{q}." in f[0].lower() or f".{q}." in f[0].lower())]
        return min(c, key=lambda f: len(f[0])) if c else None
    st = [f for f in files if f[0] == "model.safetensors"]
    if st:
        return st[0]
    st = [f for f in files if f[0].endswith(".safetensors") and "/" not in f[0]]
    if st:
        return max(st, key=lambda f: f[1] or 0)
    pt = [f for f in files if f[0] == "pytorch_model.bin"]
    return pt[0] if pt else None


def tree(api, repo, rtype, rev):
    if (repo, rev) in _TREES:
        return _TREES[(repo, rev)]
    out = []
    for e in api.list_repo_tree(repo, repo_type=rtype, revision=rev, recursive=True):
        lfs = getattr(e, "lfs", None)
        if getattr(e, "size", None) is None and lfs is None:
            continue   # folder
        out.append((e.path, getattr(e, "size", None), (lfs.sha256 if lfs else "") or ""))
    _TREES[(repo, rev)] = out
    return out


def resolve(api, q):
    row = {k: "" for k in COLS} | {"repo": q["repo"], "repo_type": q["repo_type"], "spec": q["spec"],
                                    "date": q.get("date", ""), "revision_in": q.get("revision", "")}
    try:
        if q["repo_type"] == "github":
            c = gh_json(f"https://api.github.com/repos/{q['repo']}/commits?until={q['date']}T23:59:59Z&per_page=1")
            if c:
                row.update(revision=c[0]["sha"], revision_date=c[0]["commit"]["committer"]["date"], status="ok")
            else:
                row.update(status="no commit before date")
            return row
        rtype = q["repo_type"]
        commits = commits_of(api, q["repo"], rtype)
        head = commits[0].commit_id if commits else None
        if q.get("revision"):
            rev = q["revision"]
            row.update(revision=rev, revision_date=next((str(c.created_at) for c in commits if c.commit_id == rev), ""))
        else:
            end = dt.datetime.fromisoformat(q["date"] + "T23:59:59+00:00")
            start = dt.datetime.fromisoformat(q["date"] + "T00:00:00+00:00")
            before = [c for c in commits if c.created_at <= end]
            if not before:
                row.update(status="no commit before date")
                return row
            c0 = max(before, key=lambda c: c.created_at)
            # commits on the run day itself: the run may have used the previous one; flag it
            same_day = [c for c in before if c.created_at >= start]
            rev = c0.commit_id
            row.update(revision=rev, revision_date=str(c0.created_at), same_day_later=str(max(0, len(same_day) - 1)))
        if rtype == "model" and q["spec"]:
            files = retry(lambda: tree(api, q["repo"], rtype, rev))
            f = pick_file(files, q["spec"])
            if not f:
                row.update(status="file not found at revision")
                return row
            row.update(file=f[0], size=f[1] or "", sha256=f[2])
            if head and head != rev:
                fh = pick_file(retry(lambda: tree(api, q["repo"], rtype, head)), f[0])
                row["unchanged_since"] = "yes" if fh and fh[2] and fh[2] == f[2] else "no"
            else:
                row["unchanged_since"] = "yes"
        row["status"] = "ok"
    except Exception as e:  # noqa: BLE001
        row.update(status="error", error=f"{type(e).__name__}: {str(e)[:160]}")
    return row


def heads(path):
    ids = sorted({a["run"] for a in rq2_pin.artifacts(ROOT) if a.get("run")})
    repo = os.environ.get("GITHUB_REPOSITORY", "")
    out = json.loads(Path(path).read_text()) if Path(path).exists() else {}
    for i in ids:
        if i in out:
            continue
        try:
            r = gh_json(f"https://api.github.com/repos/{repo}/actions/runs/{i}")
            out[i] = {"sha": r["head_sha"], "date": r["run_started_at"] or r["created_at"]}
        except Exception as e:  # noqa: BLE001
            out[i] = {"sha": "", "date": "", "error": str(e)[:120]}
    Path(path).write_text(json.dumps(out, indent=1, sort_keys=True))
    print(f"run heads: {len(out)}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    ap.add_argument("--heads", default="")
    ap.add_argument("--limit", type=int, default=0)
    a = ap.parse_args()
    from huggingface_hub import HfApi

    api = HfApi(token=os.environ.get("HF_TOKEN") or None)
    qs = rq2_pin.queries(ROOT)[: a.limit or None]
    print(f"{len(qs)} lookups", flush=True)
    rows = []
    for k, q in enumerate(qs):
        rows.append(resolve(api, q))
        if k % 50 == 0:
            print(k, rows[-1]["repo"], rows[-1]["status"], flush=True)
    with open(a.out, "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=COLS)
        w.writeheader()
        w.writerows(rows)
    print({s: sum(1 for r in rows if r["status"] == s) for s in {r["status"] for r in rows}})
    if a.heads:
        heads(a.heads)


if __name__ == "__main__":
    main()
