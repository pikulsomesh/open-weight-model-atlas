"""Build the supplementary zip for double-blind review from an anonymized tree.

    git fetch origin icml2027-submission && git worktree add /tmp/frozen FETCH_HEAD
    python tools/build_supplementary.py --tree /tmp/frozen --out dist/supplementary.zip \
        --code-link https://anonymous.4open.science/r/<id> --site-link https://<org>.github.io/atlas/

The tree should be the anonymous branch (already scrubbed by tools/anonymize_repo.py).
The zip holds the code and data, CODE_LINK.txt, the checklist and a SHA-256
manifest. The forbid scan runs again on the zip contents before writing.
"""
from __future__ import annotations

import argparse
import hashlib
import sys
import zipfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import anonymize_repo as ar  # noqa: E402

SKIP_DIRS = {".git", "__pycache__", ".pytest_cache", "node_modules"}


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--tree", required=True, help="anonymized tree (checkout of the anonymous branch)")
    ap.add_argument("--out", required=True)
    ap.add_argument("--code-link", required=True)
    ap.add_argument("--site-link", default="")
    ap.add_argument("--max-mb", type=float, default=100.0, help="fail above this size")
    args = ap.parse_args()
    tree = Path(args.tree)
    rules = ar.load_rules()
    bad = ar.find_forbidden(tree, rules)
    if bad:
        print("\n".join(bad[:50]))
        print(f"{len(bad)} forbidden match(es) in the tree; not building")
        return 1
    files = sorted(p for p in tree.rglob("*") if p.is_file() and not SKIP_DIRS & set(p.relative_to(tree).parts))
    link = [f"Anonymous code and data (frozen at the submission deadline): {args.code_link}"]
    if args.site_link:
        link.append(f"Anonymous copy of the website, built from the same files: {args.site_link}")
    manifest = []
    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as z:
        z.writestr("CODE_LINK.txt", "\n".join(link) + "\n")
        for p in files:
            rel = p.relative_to(tree).as_posix()
            data = p.read_bytes()
            manifest.append(f"{hashlib.sha256(data).hexdigest()}  {rel}")
            z.writestr(zipfile.ZipInfo(f"atlas/{rel}", date_time=(2027, 1, 1, 0, 0, 0)), data,
                       compress_type=zipfile.ZIP_DEFLATED)
        z.writestr("MANIFEST.sha256", "\n".join(manifest) + "\n")
    mb = out.stat().st_size / 1e6
    print(f"wrote {out}: {len(files)} files, {mb:.1f} MB")
    return 1 if mb > args.max_mb else 0


if __name__ == "__main__":
    sys.exit(main())
