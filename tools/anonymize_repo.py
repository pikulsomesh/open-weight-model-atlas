"""Write an anonymized copy of the repository for double-blind review.

Copies every tracked file (git ls-files) except the excluded ones, applies the
ordered replacements in submission/anonymize.yaml to text files, swaps
site/config.js for the anonymous config, then scans the whole copy (text and
binary) for anything on the forbid list. Exits non-zero if anything is left.

    python tools/anonymize_repo.py --out /tmp/anon
    ANON_REPO_URL=https://anonymous.4open.science/r/abc123 \
    ANON_SITE_URL=https://example.pages.dev \
    ANON_EXTRA_TERMS="$(printf 'term one\\nterm two')" python tools/anonymize_repo.py --out /tmp/anon

ANON_EXTRA_TERMS holds private terms (one per line) that must never be written
into the repository; in CI it comes from a repository secret.
"""
from __future__ import annotations

import argparse
import fnmatch
import gzip
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
RULES = ROOT / "submission" / "anonymize.yaml"
REDACTED = "[redacted]"


def load_rules(path: Path = RULES) -> dict:
    rules = yaml.safe_load(path.read_text())
    extra = [t.strip() for t in os.environ.get("ANON_EXTRA_TERMS", "").splitlines() if t.strip()]
    rules["extra_terms"] = extra
    urls = {
        "repo": (os.environ.get("ANON_REPO_URL") or rules["placeholders"]["repo"]).rstrip("/"),
        "site": (os.environ.get("ANON_SITE_URL") or rules["placeholders"]["site"]).rstrip("/"),
    }
    rules["compiled_replace"] = [
        (re.compile(pat), rep.replace("{repo}", urls["repo"]).replace("{site}", urls["site"]))
        for pat, rep in rules.get("replace", [])
    ] + [(re.compile(re.escape(t), re.I), REDACTED) for t in extra]
    rules["compiled_forbid"] = [re.compile(p) for p in rules.get("forbid", [])] + [
        re.compile(re.escape(t), re.I) for t in extra
    ]
    rules["urls"] = urls
    return rules


def tracked_files(src: Path) -> list[str]:
    out = subprocess.run(["git", "ls-files", "-z"], cwd=src, check=True, capture_output=True).stdout
    return [f for f in out.decode().split("\0") if f]


def excluded(path: str, globs: list[str]) -> bool:
    return any(fnmatch.fnmatch(path, g) for g in globs)


def relocated(rel: str, moves: dict) -> str:
    for old, new in moves.items():
        if rel.startswith(old):
            return new + rel[len(old):]
    return rel


def as_text(data: bytes) -> str | None:
    if b"\0" in data[:8192]:
        return None
    try:
        return data.decode("utf-8")
    except UnicodeDecodeError:
        return None


def scrub(text: str, rules: dict) -> str:
    for pat, rep in rules["compiled_replace"]:
        text = pat.sub(rep, text)
    return text


def anon_config(rules: dict) -> str:
    src = (ROOT / "site" / "config.anonymous.js").read_text()
    repo = rules["urls"]["repo"]
    if repo.startswith("https://anonymous.4open.science/") and os.environ.get("ANON_REPO_URL"):
        src = re.sub(r'repoUrl:\s*""', f"repoUrl: {json.dumps(repo)}", src)
    return src


def find_forbidden(out: Path, rules: dict) -> list[str]:
    bad = []
    for p in sorted(out.rglob("*")):
        if not p.is_file() or ".git" in p.relative_to(out).parts:
            continue
        data = p.read_bytes()
        if p.suffix == ".gz":
            data = gzip.decompress(data)
        text = as_text(data)
        hay = text if text is not None else data.decode("latin-1")
        for pat in rules["compiled_forbid"]:
            for m in pat.finditer(hay):
                line = hay.count("\n", 0, m.start()) + 1
                bad.append(f"{p.relative_to(out)}:{line}: {m.group(0)!r}")
    return bad


def anonymize(src: Path, out: Path, rules: dict) -> dict:
    if out.exists():
        shutil.rmtree(out)
    out.mkdir(parents=True)
    stats = {"copied": 0, "rewritten": 0, "excluded": 0}
    for rel in tracked_files(src):
        if excluded(rel, rules.get("exclude", [])):
            stats["excluded"] += 1
            continue
        s = src / rel
        if not s.is_file():  # deleted in the working tree, or a submodule
            continue
        d = out / relocated(rel, rules.get("relocate") or {})
        d.parent.mkdir(parents=True, exist_ok=True)
        if rel == "site/config.js":
            d.write_text(anon_config(rules))
            stats["rewritten"] += 1
            stats["copied"] += 1
            continue
        data = s.read_bytes()
        gz = rel.endswith(".json.gz")   # site/data/atlas.json.gz: rewrite what is inside
        text = as_text(gzip.decompress(data) if gz else data)
        if text is not None:
            new = scrub(text, rules)
            if rel == "README.md" and rules.get("readme_note"):
                new = "> " + rules["readme_note"].strip() + "\n\n" + new
            if new != text:
                stats["rewritten"] += 1
            d.write_bytes(gzip.compress(new.encode(), 9, mtime=0) if gz else new.encode())
            os.chmod(d, s.stat().st_mode)
        else:
            shutil.copy2(s, d)
        stats["copied"] += 1
    return stats


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--src", default=str(ROOT), help="repository root (default: this repo)")
    ap.add_argument("--out", required=True, help="output directory (replaced)")
    ap.add_argument("--rules", default=str(RULES))
    args = ap.parse_args(argv)
    rules = load_rules(Path(args.rules))
    stats = anonymize(Path(args.src), Path(args.out), rules)
    bad = find_forbidden(Path(args.out), rules)
    for b in bad[:200]:
        print(b)
    print(f"anonymized copy: {stats['copied']} files ({stats['rewritten']} rewritten, "
          f"{stats['excluded']} left out); {len(bad)} forbidden match(es)")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
