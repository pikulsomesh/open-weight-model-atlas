"""Download a prebuilt llama.cpp (llama-server) for this machine from the official releases.

Release assets are named like llama-bNNNN-bin-macos-arm64.zip / -ubuntu-x64.zip / -win-cpu-x64.zip
(https://github.com/ggml-org/llama.cpp/releases). On macOS, `brew install llama.cpp` also works.
"""
from __future__ import annotations

import argparse
import io
import os
import platform
import stat
import sys
import zipfile
from pathlib import Path

import requests

API = "https://api.github.com/repos/ggml-org/llama.cpp/releases/latest"


def asset_pattern() -> list[str]:
    sysname, arch = platform.system(), platform.machine().lower()
    arch = {"x86_64": "x64", "amd64": "x64", "aarch64": "arm64"}.get(arch, arch)
    if sysname == "Darwin":
        return [f"bin-macos-{arch}.zip"]
    if sysname == "Linux":
        return [f"bin-ubuntu-{arch}.zip", f"bin-ubuntu-vulkan-{arch}.zip"]
    if sysname == "Windows":
        return [f"bin-win-cpu-{arch}.zip"]
    raise SystemExit(f"no prebuilt llama.cpp for {sysname} {arch}; build it from source")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--dest", required=True)
    a = ap.parse_args()
    dest = Path(a.dest)
    dest.mkdir(parents=True, exist_ok=True)
    rel = requests.get(API, timeout=30).json()
    assets = rel.get("assets", [])
    for pat in asset_pattern():
        hit = [x for x in assets if x["name"].endswith(pat)]
        if hit:
            break
    else:
        raise SystemExit(f"no release asset matching {asset_pattern()} in {rel.get('tag_name')}")
    url = hit[0]["browser_download_url"]
    print(f"Downloading llama.cpp {rel.get('tag_name')} ({hit[0]['name']}, {hit[0]['size'] / 1e6:.0f} MB)")
    z = zipfile.ZipFile(io.BytesIO(requests.get(url, timeout=600).content))
    for info in z.infolist():
        name = Path(info.filename).name
        if not name or info.is_dir():
            continue
        # Keep the server binary and the shared libraries next to it (flatten the archive).
        if name.startswith("llama-server") or name.endswith((".so", ".dylib", ".dll")) or ".so." in name:
            target = dest / name
            target.write_bytes(z.read(info))
            target.chmod(target.stat().st_mode | stat.S_IXUSR | stat.S_IXGRP | stat.S_IXOTH)
    exe = dest / ("llama-server.exe" if os.name == "nt" else "llama-server")
    if not exe.exists():
        raise SystemExit("llama-server not found in the release archive")
    print(f"Installed {exe}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
