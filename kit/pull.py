"""Download kit models ahead of time, so their first use skips the download.

    python kit/pull.py --profile kit/profiles/edge-16gb.yaml --models-dir ~/.cache/atlas-local/models Qwen/Qwen3-4B
    python kit/pull.py --profile ... --models-dir ... first      # the first choice for every task

Without a model, lists what the profile can use.
"""
from __future__ import annotations

import argparse
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--profile", required=True)
    ap.add_argument("--models-dir", required=True)
    ap.add_argument("model", nargs="?", help="model id as listed in the profile, or `first`")
    a = ap.parse_args()
    os.environ["ROUTER_MODELS_DIR"] = str(Path(a.models_dir).expanduser())
    from router.hotswap.errors import explain
    from router.hotswap.kit import load_profile
    from router.hotswap.workers import make_launcher

    kit = load_profile(a.profile)
    entries: dict[str, list[str]] = {}               # model id -> tasks, first choices first
    first = {kit.stages(c[0])[0].hf_id for c in kit.routes.values() if c}
    for route, chain in kit.routes.items():
        for e in chain:
            entries.setdefault(kit.stages(e)[0].hf_id, []).append(route)
    if not a.model or a.model != "first" and a.model not in entries:
        if a.model:
            print(f"{a.model} is not in {Path(a.profile).name}.")
        print("Models this kit can use (* = first choice for a task):")
        for m, routes in entries.items():
            spec = next(s for s in kit.models.values() if s.hf_id == m)
            print(f"  {'*' if m in first else ' '} {m}  ({spec.opts.get('disk_gb', '?')} GB)  {', '.join(routes)}")
        return 1 if a.model else 0
    launch = make_launcher("real")
    want = first if a.model == "first" else {a.model}
    bad = 0
    for spec in [s for s in kit.models.values() if s.hf_id in want]:
        print(f"Downloading {spec.name} ...", flush=True)
        try:
            launch(spec).download()
            print(f"Ready: {spec.name}")
        except Exception as e:  # noqa: BLE001
            print(explain(e, spec), file=sys.stderr)
            bad = 1
    return bad


if __name__ == "__main__":
    sys.exit(main())
