"""Fail if the static site contains identifying strings outside config.js.

The anonymous deploy (double-blind review) swaps site/config.js for
site/config.anonymous.js. For that to be enough, no other file under site/
may name the owner, their accounts or the repository. Usage:
    python tools/check_anonymity.py site
    python tools/check_anonymity.py _site --strict   # built anonymous site, config.js included
"""
import os
import re
import sys
from pathlib import Path

GENERIC = [
    r"(?<![/\w])[\w.+-]+@[A-Za-z0-9-]+\.[A-Za-z]{2,}\b",  # e-mail addresses
    r"googletagmanager|google-analytics|plausible\.io",  # tracking
]
RULES = Path(__file__).resolve().parent.parent / "submission" / "anonymize.yaml"


def owner_patterns() -> list[str]:
    """Owner, account and repo names come from submission/anonymize.yaml (forbid),
    so this file names nobody and can ship in the anonymized copy, where that
    rules file is left out. ANON_EXTRA_TERMS (newline-separated) adds private terms."""
    pats = []
    if RULES.exists():
        import yaml
        pats += (yaml.safe_load(RULES.read_text()) or {}).get("forbid", [])
    pats += [re.escape(t.strip()) for t in os.environ.get("ANON_EXTRA_TERMS", "").splitlines() if t.strip()]
    return pats


PATTERNS = GENERIC + owner_patterns()
SKIP = {"config.js", "counter.js"}
# The raw snapshot is not deployed: the pages build splits it (rewriting repo links) and
# removes it, then runs this check on the built site, where the split files are covered.
SKIP_PATHS = {"data/atlas.json"}
TEXT = {".html", ".js", ".mjs", ".css", ".json", ".md", ".txt", ".svg", ".csv"}


def main(root: str, strict: bool = False) -> int:
    """strict: also check config.js and counter.js (use on a built anonymous site, where both are replaced)."""
    bad = []
    skip = set() if strict else SKIP
    for p in sorted(Path(root).rglob("*")):
        if not p.is_file() or p.name in skip or p.suffix not in TEXT or p.relative_to(root).as_posix() in SKIP_PATHS:
            continue
        text = p.read_text(encoding="utf-8", errors="replace")
        for pat in PATTERNS:
            for m in re.finditer(pat, text, re.I):
                line = text.count("\n", 0, m.start()) + 1
                bad.append(f"{p}:{line}: {m.group(0)!r}")
    anon = Path(root) / "config.anonymous.js"
    if anon.exists() and re.search(r'(repoUrl|issueUrl):\s*"(?!https://anonymous\.4open\.science/)[^"]', anon.read_text()):
        bad.append(f"{anon}: repoUrl/issueUrl must be empty (or an anonymous mirror)")
    for b in bad:
        print(b)
    print(f"anonymity check: {len(bad)} problem(s)")
    return 1 if bad else 0


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if a != "--strict"]
    sys.exit(main(args[0] if args else "site", strict="--strict" in sys.argv[1:]))
