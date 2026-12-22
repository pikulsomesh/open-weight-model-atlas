"""Rebuild the atlas from the released files alone and compare it with the released snapshot.

    tar -xzf pipeline-<snapshot>.tar.gz && tar -xzf raw-inputs-<snapshot>.tar.gz && pip install -e .
    python tools/check_release_rebuild.py --atlas atlas-<snapshot>.json --date <build date>

Runs with the network blocked. The speed estimate takes about an hour and is skipped, so speeds are not compared.
Must match for every model and file: identity, size, memory, license, task and the shared scores. Normalized scores
that use only shared sources are compared too. Fields that depend on withheld scores are listed, not required.
Exit code 0 when everything that must match does.
"""
import argparse
import collections
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

CORE = ["model_id", "variant_repo_id", "variant_file", "family", "base_model", "area", "sub_area", "release_date",
        "params_total", "params_active", "quant_method", "quant_type", "quant_bits", "bits_per_weight", "format",
        "disk_gb", "min_mem_gb", "context_length", "license_id", "license_tier", "license_conditions",
        "license_use_cases", "gated_access"]
SOFT = ["role", "size_band", "secondary_sub_areas", "compute_fit", "quality_retained_pct"]


def drop(d, *keys):
    return {k: v for k, v in (d or {}).items() if k not in keys}


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--atlas", required=True)
    ap.add_argument("--date", required=True, help="build date of the snapshot (missing dates are stamped with it)")
    a = ap.parse_args()
    block = "http://127.0.0.1:9"
    env = {**os.environ, **{k: block for k in ("HTTP_PROXY", "HTTPS_PROXY", "http_proxy", "https_proxy")},
           "NO_PROXY": "", "no_proxy": "", "HF_HUB_OFFLINE": "1"}
    clock = ["faketime", f"{a.date} 12:00:00"] if shutil.which("faketime") else []
    for step in ("match_models", "classify", "normalize", "build"):
        print(f"== pipeline.{step}", flush=True)
        subprocess.run([*clock, sys.executable, "-m", f"pipeline.{step}"], check=True, env=env)
    old = {r["id"]: r for r in json.loads(Path(a.atlas).read_text())["records"]}
    new = {r["id"]: r for r in json.loads(Path("site/data/atlas.json").read_text())["records"]}
    hard, soft, example = collections.Counter(), collections.Counter(), {}
    seen = collections.Counter()

    def note(counter, field, rid, was, now):
        counter[field] += 1
        example.setdefault(field, f"{rid}: released {json.dumps(was)[:160]}, rebuilt {json.dumps(now)[:160]}")

    for rid in old.keys() ^ new.keys():
        note(hard, "missing or extra record", rid, rid in old, rid in new)
    for rid in old.keys() & new.keys():
        o, n = old[rid], new[rid]
        for f in CORE + SOFT:
            x, y = o.get(f), n.get(f)
            if f == "quality_retained_pct":
                x, y = drop(x, "source"), drop(y, "source")
            if x != y:
                note(hard if f in CORE else soft, f, rid, x, y)
        for m, sc in o["raw_scores"].items():
            if "withheld" in sc:
                continue
            seen["shared scores"] += 1
            if (n["raw_scores"].get(m) or {}).get("value") != sc["value"]:
                note(hard, f"score {m}", rid, sc["value"], (n["raw_scores"].get(m) or {}).get("value"))
        for task, ns in o["norm_score"].items():
            if ns.get("withheld") or ns["value"] is None:
                continue
            seen["shared normalized scores"] += 1
            if (n["norm_score"].get(task) or {}).get("value") != ns["value"]:
                note(soft, f"normalized {task}", rid, ns["value"], (n["norm_score"].get(task) or {}).get("value"))
    print(f"REBUILD released={len(old)} rebuilt={len(new)} {dict(seen)}")
    print(f"REBUILD must_match_differences={dict(hard)}")
    print(f"REBUILD other_differences={dict(soft)}")
    for f, e in example.items():
        print(f"  {f}: {e}")
    return 1 if hard else 0


if __name__ == "__main__":
    sys.exit(main())
