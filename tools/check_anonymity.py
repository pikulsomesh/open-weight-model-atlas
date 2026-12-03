"""Fail if the static site contains identifying strings outside config.js.

The anonymous deploy (double-blind review) swaps site/config.js for
site/config.anonymous.js. For that to be enough, no other file under site/
may name the owner, their accounts or the repository. Usage:
    python tools/check_anonymity.py site
"""
import re
import sys
from pathlib import Path

PATTERNS = [
    r"pikulsomesh",
    r"\bsomesh\b",
    r"pikulsomesh\.github\.io",     # the named Pages URL
    r"(?<![/\w])[\w.+-]+@[A-Za-z0-9-]+\.[A-Za-z]{2,}\b",  # e-mail addresses
    r"googletagmanager|google-analytics|plausible\.io",  # tracking
]
SKIP = {"config.js"}
# The raw snapshot is not deployed: the pages build splits it (rewriting repo links) and
# removes it, then runs this check on the built site, where the split files are covered.
SKIP_PATHS = {"data/atlas.json"}
TEXT = {".html", ".js", ".mjs", ".css", ".json", ".md", ".txt", ".svg"}


def main(root: str) -> int:
    bad = []
    for p in sorted(Path(root).rglob("*")):
        if not p.is_file() or p.name in SKIP or p.suffix not in TEXT or p.relative_to(root).as_posix() in SKIP_PATHS:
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
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else "site"))
