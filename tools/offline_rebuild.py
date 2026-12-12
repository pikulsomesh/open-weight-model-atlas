"""Offline rebuild check (paper, reproducibility): rebuild atlas.json from an archived raw/ ingest artifact with the
network disabled, and compare it with the committed snapshot. Prints a SHA-256 manifest of every raw input first.

Usage: python tools/offline_rebuild.py --raw raw --committed committed_atlas.json --out manifest.tsv
Exit code 0 when the rebuilt atlas equals the committed one (ignoring generated_at timestamps)."""
import argparse
import hashlib
import json
import os
import subprocess
import sys
from pathlib import Path


def strip_time(x):
    if isinstance(x, dict):
        return {k: strip_time(v) for k, v in x.items() if k not in ("generated_at",)}
    if isinstance(x, list):
        return [strip_time(v) for v in x]
    return x


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--raw", default="raw")
    ap.add_argument("--committed", required=True)
    ap.add_argument("--out", default="raw_manifest.tsv")
    ap.add_argument("--match-only", action="store_true",
                    help="run only pipeline.match_models and print its unmatched leaderboard rows (no compare)")
    a = ap.parse_args()
    raw = Path(a.raw)
    rows = []
    for p in sorted(raw.rglob("*")):
        if p.is_file():
            rows.append((str(p.relative_to(raw)), p.stat().st_size, hashlib.sha256(p.read_bytes()).hexdigest()))
    Path(a.out).write_text("path\tbytes\tsha256\n" + "".join(f"{r[0]}\t{r[1]}\t{r[2]}\n" for r in rows))
    print("RAW_MANIFEST_BEGIN")
    print(Path(a.out).read_text(), end="")
    print("RAW_MANIFEST_END")
    env = dict(os.environ, HTTP_PROXY="http://127.0.0.1:9", HTTPS_PROXY="http://127.0.0.1:9",
               http_proxy="http://127.0.0.1:9", https_proxy="http://127.0.0.1:9", NO_PROXY="", no_proxy="",
               HF_HUB_OFFLINE="1")   # any network call fails, so the build must run from raw/ alone
    # The build stamps derived sources and missing as_of fields with the build date (date.today()), so the
    # rebuild runs with the clock set to the committed build's date (libfaketime), when faketime is installed.
    import shutil
    built = (json.loads(Path(a.committed).read_text()).get("generated_at") or "")[:10]
    wrap = ["faketime", f"{built} 12:00:00"] if built and shutil.which("faketime") else []
    print(f"OFFLINE_REBUILD clock={'faketime ' + built if wrap else 'real'}", flush=True)
    steps = ("match_models",) if a.match_only else ("match_models", "classify", "estimate_speed", "normalize", "build")
    for step in steps:
        print(f"== pipeline.{step} (offline)", flush=True)
        subprocess.run([*wrap, sys.executable, "-m", f"pipeline.{step}"], check=True, env=env)
    um = Path("docs/reports/unmatched_scored.tsv")   # the build's unmatched leaderboard rows (hand resolution reads it)
    if um.exists():
        print("UNMATCHED_SCORED_BEGIN")
        print(um.read_text(), end="")
        print("UNMATCHED_SCORED_END", flush=True)
    if a.match_only:
        return 0
    new = strip_time(json.loads(Path("site/data/atlas.json").read_text()))
    old = strip_time(json.loads(Path(a.committed).read_text()))
    same = new == old
    nr, orr = len(new.get("records", [])), len(old.get("records", []))
    diff_ids = 0
    if not same and nr == orr:
        diff_ids = sum(1 for x, y in zip(new["records"], old["records"]) if x != y)
    print(f"OFFLINE_REBUILD records_new={nr} records_committed={orr} identical={same} differing_records={diff_ids}")
    if not same:   # which fields differ, so a mismatch can be explained (or masked if it is only a timestamp)
        from collections import Counter
        fields, shown = Counter(), 0
        oldby = {r.get("id"): r for r in old.get("records", [])}
        for x in new.get("records", []):
            y = oldby.get(x.get("id"))
            if y is None:
                fields["<missing in committed>"] += 1
                continue
            for k in set(x) | set(y):
                if x.get(k) != y.get(k):
                    fields[k] += 1
                    if shown < 8:
                        shown += 1
                        print(f"DIFF {x.get('id')} {k}: committed={json.dumps(y.get(k))[:300]} rebuilt={json.dumps(x.get(k))[:300]}")
        print("DIFF_FIELDS", json.dumps(fields.most_common(20)))

        def leaves(u, v, path=""):   # leaf paths where two JSON values differ
            if isinstance(u, dict) and isinstance(v, dict):
                for k in set(u) | set(v):
                    yield from leaves(u.get(k), v.get(k), f"{path}.{k}")
            elif isinstance(u, list) and isinstance(v, list) and len(u) == len(v):
                for i, (p_, q_) in enumerate(zip(u, v)):
                    yield from leaves(p_, q_, f"{path}[]")
            elif u != v:
                yield path, u, v
        paths, ex = Counter(), {}
        for x in new.get("records", []):
            y = oldby.get(x.get("id"))
            if y is not None and x != y:
                for pth, u, v in leaves(y, x):
                    paths[pth] += 1
                    ex.setdefault(pth, (x.get("id"), json.dumps(u)[:200], json.dumps(v)[:200]))
        for pth, n in paths.most_common(25):
            print(f"DIFF_PATH {pth} n={n} e.g. {ex[pth][0]}: committed={ex[pth][1]} rebuilt={ex[pth][2]}")
        for k in set(new) | set(old):
            if k != "records" and new.get(k) != old.get(k):
                print("DIFF_TOPLEVEL", k)
    return 0 if same else 1


if __name__ == "__main__":
    sys.exit(main())
