"""Check on Hugging Face that every GGUF a kit profile names exists, with its projector for photo
and speech models. Needs network access to huggingface.co, so it runs on a GitHub runner
(kit-check.yml). Downloads nothing.

    python kit/check_files.py kit/profiles/*.yaml --out kit/checked_files.json
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from datetime import date
from pathlib import Path

import yaml


def main() -> int:
    from huggingface_hub import HfApi

    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("profiles", nargs="+")
    ap.add_argument("--out", type=Path)
    a = ap.parse_args()
    api, seen, bad, sizes = HfApi(), set(), {}, {}
    for p in a.profiles:
        for route, chain in yaml.safe_load(Path(p).read_text())["routes"].items():
            for c in chain:
                run, m = c["run"], c["atlas_model_id"]
                if (m, route.split(".")[0]) in seen:
                    continue
                seen.add((m, route.split(".")[0]))
                try:
                    info = api.model_info(run["repo"], files_metadata=True)
                    files = {s.rfilename: s.size or 0 for s in info.siblings}
                except Exception as e:  # noqa: BLE001
                    bad[m] = f"{run['repo']}: {type(e).__name__}"
                    continue
                if run["runner"] != "llama.cpp":
                    continue
                want = run["file"] if isinstance(run["file"], list) else [run["file"]]
                hit = next((f for q in want for f in sorted(files) if re.search(re.escape(q), f, re.I)
                            and f.endswith(".gguf") and "mmproj" not in f.lower()), None)
                if not hit:
                    bad[m] = f"{run['repo']} has no {want}"
                elif route.startswith("vision.") or route == "speech.asr":
                    mm = [f for f in files if "mmproj" in f.lower() and f.endswith(".gguf")]
                    if not mm:
                        bad[m] = f"{run['repo']} has no image or audio projector file"
                if hit:
                    sizes[m] = round(files[hit] / 1e9, 2)
    res = {"checked": str(date.today()), "ok": {k: v for k, v in sorted(sizes.items()) if k not in bad}, "not_usable": dict(sorted(bad.items()))}
    print(json.dumps(res, indent=1))
    if a.out:
        a.out.write_text(json.dumps(res, indent=1) + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
