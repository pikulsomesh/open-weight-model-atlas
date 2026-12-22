#!/usr/bin/env python3
"""First build in which each small model and outside source appeared together -> results/first_seen.json.

Walks the builds of the public site's atlas file on main since all 24 tasks were in place, keeps a small state per
build in states/ (a rerun reads only new builds), and brackets the date each score first existed:
  upper end   the first build that shows the pair
  lower end   the last build that read the source without it. Set only if the model was already in the catalog, the
              source was already read, and the code and lists that read and match scores were the same in both builds.
              Otherwise it stays empty, because the atlas may simply have caught up.
Daily builds do not read the leaderboards, so only weekly and manual builds count as a reading.

Usage: python3 ledger.py --repo <clone of the public repo> [--ref origin/main]"""
import argparse, gzip, hashlib, json, subprocess
from pathlib import Path

import gap as G

HERE = Path(__file__).resolve().parent
START = "2026-12-07"                 # first build with all 24 tasks (PR 57)
FILES = ("site/data/atlas.json", "site/data/atlas.json.gz")
READERS = ("pipeline/ingest_benchmarks.py", "pipeline/match_models.py", "pipeline/normalize.py", "config/sources.yaml", "config/taxonomy.yaml",
           "curated/match_review.csv", "curated/model_overrides.yaml")


def git(repo, *a, text=True):
    return subprocess.run(["git", "-C", str(repo), *a], check=True, capture_output=True, text=text).stdout


def reader(repo, sha):
    """Fingerprint of everything that decides which scores are read and to which model they are joined."""
    return hashlib.sha256(git(repo, "ls-tree", sha, "--", *READERS).encode()).hexdigest()[:12]


def state(atlas):
    """What the measure needs from one atlas file: small models and their outside scores."""
    D = G.read(atlas)
    return dict(generated=atlas["generated_at"], sources=sorted(map(list, D["sources"])),
                small={m["id"]: dict(area=m["area"], task=m["task"], rel=G.iso(m["rel"]), scores=[[s["metric"], s["source"], s["as_of"], s["norm"]] for s in m["scores"]]) for m in D["small"]})


def kind(subject):
    s = subject.lower()
    return "daily" if "live atlas update" in s else "weekly" if "atlas refresh" in s else "manual"


def builds(repo, ref):
    """States in time order; a merge that brings an older file is skipped."""
    out = []
    (HERE / "states").mkdir(exist_ok=True)
    for line in git(repo, "log", "--first-parent", "--reverse", "--format=%H%x09%cI%x09%s", f"--since={START}T00:00:00Z", ref, "--", *FILES).splitlines():
        sha, when, subj = line.split("\t", 2)
        p = HERE / "states" / f"{sha[:12]}.json.gz"
        if not p.exists():
            f = next((f for f in FILES if git(repo, "ls-tree", sha, "--", f)), None)
            if not f:
                continue
            raw = git(repo, "show", f"{sha}:{f}", text=False)
            st = state(json.loads(gzip.decompress(raw) if f.endswith(".gz") else raw)) | dict(reader=reader(repo, sha))
            p.write_bytes(gzip.compress(json.dumps(st).encode(), mtime=0))
        st = json.loads(gzip.decompress(p.read_bytes())) | dict(sha=sha[:9], kind=kind(subj), subject=subj[:90])
        if not out or st["generated"] > out[-1]["generated"]:
            out.append(st)
    return out


def pairs(bs):
    """{model: {source: [last reading without the pair or None, first build with it]}}"""
    out, prev = {}, None                      # prev: the last build that read the sources
    for b in bs:
        d = b["generated"][:10]
        known = {s for s, _ in prev["sources"]} if prev else set()
        for m, x in b["small"].items():
            for src in {s[1] for s in x["scores"]}:
                if src in out.setdefault(m, {}):
                    continue
                sound = prev and b["kind"] != "daily" and m in prev["small"] and src in known and prev["reader"] == b["reader"]
                out[m][src] = [prev["generated"][:10] if sound else None, d]
        if b["kind"] != "daily" or prev is None:
            prev = b
    return {m: v for m, v in out.items() if v}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo", required=True)
    ap.add_argument("--ref", default="origin/main")
    a = ap.parse_args()
    bs = builds(a.repo, a.ref)
    P = pairs(bs)
    (HERE / "results").mkdir(exist_ok=True)
    (HERE / "results/first_seen.json").write_text(json.dumps(dict(first=bs[0]["generated"], last=bs[-1]["generated"], builds=[[b["sha"], b["generated"][:10], b["kind"], b["reader"], len(b["small"])] for b in bs], pairs=P), indent=0))
    print(len(bs), "builds,", sum(map(len, P.values())), "pairs, bracketed on both sides:", sum(v[0] is not None for x in P.values() for v in x.values()))


if __name__ == "__main__":
    main()
