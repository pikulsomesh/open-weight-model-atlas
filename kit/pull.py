"""Download one profile model ahead of time, so its first use skips the download.

    python kit/pull.py --profile kit/profiles/edge-16gb.yaml --models-dir ~/.cache/atlas-local/models Qwen/Qwen3-4B
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

import yaml


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--profile", required=True)
    ap.add_argument("--models-dir", required=True)
    ap.add_argument("model", help="atlas_model_id as listed in the profile")
    a = ap.parse_args()
    from huggingface_hub import hf_hub_download, snapshot_download

    prof = yaml.safe_load(Path(a.profile).read_text())
    picks = [c for chain in prof["routes"].values() for c in chain if c["atlas_model_id"] == a.model]
    if not picks:
        names = sorted({c["atlas_model_id"] for chain in prof["routes"].values() for c in chain})
        print(f"{a.model} is not in {a.profile}. Models in it:\n  " + "\n  ".join(names))
        return 1
    run = picks[0]["run"]
    root = Path(a.models_dir).expanduser() / run["repo"]
    if run.get("file"):
        p = hf_hub_download(run["repo"], run["file"], local_dir=root)
    else:
        p = snapshot_download(run["repo"], local_dir=root, allow_patterns=["*.json", "*.safetensors", "*.txt", "*.model", "*.py"])
    print(f"Ready: {p}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
