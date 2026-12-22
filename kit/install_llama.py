"""Download a prebuilt llama.cpp (llama-server) for this machine from the official releases.

    python kit/install_llama.py --dest ~/.cache/atlas-local/bin

Release files are named like llama-b1234-bin-macos-arm64.tar.gz, -ubuntu-x64.tar.gz or
-win-cpu-x64.zip (https://github.com/ggml-org/llama.cpp/releases). The archive type and the
newest tag that carries a build for a platform change over time, so this looks through recent
releases and accepts either type. On macOS, `brew install llama.cpp` also works.
"""
from __future__ import annotations

import argparse
import io
import os
import platform
import re
import shutil
import sys
import tarfile
import zipfile
from pathlib import Path

RELEASES = "https://api.github.com/repos/ggml-org/llama.cpp/releases?per_page=30"
HELP = ("Install it yourself instead: `brew install llama.cpp` on macOS, or a build from "
        "https://github.com/ggml-org/llama.cpp/releases with llama-server on your PATH. Then run this again.")


def fail(msg: str) -> SystemExit:
    return SystemExit(f"Could not install llama.cpp: {msg}\n{HELP}")


def asset_pattern(system: str | None = None, machine: str | None = None) -> re.Pattern:
    """Matches the plain CPU build for this machine (Metal is included in the macOS build)."""
    system, arch = system or platform.system(), (machine or platform.machine()).lower()
    arch = {"x86_64": "x64", "amd64": "x64", "aarch64": "arm64"}.get(arch, arch)
    name = {"Darwin": "macos", "Linux": "ubuntu", "Windows": "win-cpu"}.get(system)
    if not name or arch not in ("x64", "arm64"):
        raise fail(f"there is no prebuilt version for {system} on {arch}.")
    return re.compile(rf"-bin-{name}-{arch}\.(?:zip|tar\.gz|tgz)$")


def find_asset(releases: list[dict], pat: re.Pattern) -> tuple[str, dict] | None:
    for rel in releases:
        for a in rel.get("assets") or []:
            if pat.search(a["name"]):
                return rel["tag_name"], a
    return None


def unpack(name: str, data: bytes, into: Path) -> Path:
    """Extract the archive (links between library versions included); returns llama-server."""
    if into.exists():
        shutil.rmtree(into)
    into.mkdir(parents=True)
    if name.endswith(".zip"):
        with zipfile.ZipFile(io.BytesIO(data)) as z:
            z.extractall(into)
    else:
        with tarfile.open(fileobj=io.BytesIO(data), mode="r:gz") as t:
            if hasattr(tarfile, "data_filter"):
                t.extractall(into, filter="data")
            else:
                t.extractall(into)  # noqa: S202 - Python 3.10/3.11 builds without the filter
    exe = next((p for p in sorted(into.rglob("llama-server*")) if p.name in ("llama-server", "llama-server.exe")), None)
    if exe is None:
        raise fail(f"{name} does not contain llama-server.")
    exe.chmod(exe.stat().st_mode | 0o755)
    return exe


def main() -> int:
    import requests

    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--dest", required=True)
    dest = Path(ap.parse_args().dest).expanduser()
    pat = asset_pattern()
    head = {"Accept": "application/vnd.github+json"}
    if os.environ.get("GITHUB_TOKEN"):
        head["Authorization"] = f"Bearer {os.environ['GITHUB_TOKEN']}"
    try:
        r = requests.get(RELEASES, headers=head, timeout=30)
    except requests.RequestException as e:
        raise fail(f"github.com cannot be reached ({type(e).__name__}). Check your internet connection.") from None
    if r.status_code in (403, 429):
        raise fail("GitHub refused the request (often a limit of 60 per hour for each address). Try again in an hour.")
    if r.status_code != 200:
        raise fail(f"GitHub answered with status {r.status_code}.")
    hit = find_asset(r.json(), pat)
    if hit is None:
        raise fail("none of the last 30 releases has a build for this machine.")
    tag, a = hit
    print(f"Downloading llama.cpp {tag} ({a['name']}, {a['size'] / 1e6:.0f} MB)")
    try:
        d = requests.get(a["browser_download_url"], timeout=600)
        d.raise_for_status()
    except requests.RequestException as e:
        raise fail(f"the download stopped ({type(e).__name__}).") from None
    exe = unpack(a["name"], d.content, dest / f"llama-{tag}")
    (dest / "server-path").write_text(str(exe.resolve()))
    print(f"Installed {exe}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
