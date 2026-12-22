"""The published atlas is committed compressed, as site/data/atlas.json.gz.

    python -m pipeline.atlas_file unpack      # atlas.json.gz -> atlas.json (after a checkout or pull)
    python -m pipeline.atlas_file pack        # atlas.json -> atlas.json.gz (pipeline/build.py does this itself)

GitHub refuses files over 104.86 MB and the plain file was at 85 MB in 2026-12; compressed it is about 3 MB.
Every reader still opens site/data/atlas.json, which git ignores. A reader that can work without an atlas
asks present() first, so that a forgotten unpack stops it instead of looking like an empty atlas.

Standard library only: the pages and anon-sync workflows run it without installing the package.
"""
from __future__ import annotations

import gzip
import json
import os
import sys
from pathlib import Path

ATLAS = Path(__file__).resolve().parent.parent / "site" / "data" / "atlas.json"


def packed(path: Path) -> Path:
    return path.with_name(path.name + ".gz")


def _write(path: Path, data: bytes) -> None:
    """Write beside the file, then rename, so an interrupted run leaves no half-written atlas."""
    tmp = path.with_name(path.name + ".tmp")
    tmp.write_bytes(data)
    os.replace(tmp, path)


def pack(path: Path = ATLAS) -> Path:
    # no timestamp or file name inside, so the same data always gives the same bytes
    _write(packed(path), gzip.compress(path.read_bytes(), 9, mtime=0))
    return packed(path)


def unpack(path: Path = ATLAS, force: bool = False) -> bool:
    """Write path from its .gz. True if the file was written, False if it was already the same."""
    data = gzip.decompress(packed(path).read_bytes())
    if path.exists() and not force:
        if path.read_bytes() == data:
            return False
        if path.stat().st_mtime > packed(path).stat().st_mtime:
            raise SystemExit(f"{path} is newer than {packed(path).name} and differs from it. Run "
                             "'python -m pipeline.atlas_file pack' to keep it, or 'unpack --force' to replace it.")
    _write(path, data)
    return True


def present(path: Path) -> bool:
    """True if the atlas is there, False if there is none. Stops if only the compressed file is there."""
    if path.exists():
        return True
    if packed(path).exists():
        raise SystemExit(f"{path} is missing but {packed(path).name} is there. "
                         "Run 'python -m pipeline.atlas_file unpack' first.")
    return False


def load(path: Path = ATLAS) -> dict:
    """The atlas, straight from the .gz if it is not unpacked. For the kit and router, which people run from a clone."""
    data = path.read_bytes() if path.exists() or not packed(path).exists() else gzip.decompress(packed(path).read_bytes())
    return json.loads(data)


def main(argv: list[str]) -> int:
    if argv == ["pack"]:
        out = pack()
        print(f"packed {ATLAS.stat().st_size / 1e6:.1f} MB into {out.name} ({out.stat().st_size / 1e6:.1f} MB)")
    elif argv in (["unpack"], ["unpack", "--force"]):
        if not packed(ATLAS).exists():
            print(f"{packed(ATLAS)} not found", file=sys.stderr)
            return 1
        print("unpacked atlas.json" if unpack(force="--force" in argv) else "atlas.json is up to date")
    else:
        print(__doc__, file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
