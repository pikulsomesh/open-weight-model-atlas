"""Audit the atlas's records against the Hugging Face Hub.

    python tools/record_audit.py fetch  --atlas site/data/atlas.json --out hub_facts.jsonl.gz [--limit N]
    python tools/record_audit.py report --atlas site/data/atlas.json --facts hub_facts.jsonl.gz [--md OUT] [--json OUT]

`fetch` needs the Hub (cloud sessions cannot reach it; .github/workflows/record-audit.yml runs it).
It makes one detail call per cataloged model and per quantized-file repository and keeps the facts a
record is built from: whether the repository still exists and under which id, creation date, task tag,
declared base models, parameter count, weight files with sizes, adapter / Diffusers markers and the
architecture. `report` compares those facts with the published records.
"""
from __future__ import annotations

import argparse
import gzip
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

HF = "https://huggingface.co"
EXT = (".safetensors", ".bin", ".pt", ".pth", ".ckpt", ".gguf", ".onnx", ".npz", ".nemo", ".msgpack", ".h5")
MARKERS = ("adapter_config.json", "model_index.json", "config.json", "modules.json")
BASE = "base_model:"


def facts(d: dict | None, asked: str) -> dict:
    """The compact row kept for one Hub detail response (None = deleted, private or not visible)."""
    if not d:
        return {"id": asked, "found": False}
    sib = d.get("siblings") or []
    cfg = d.get("config") or {}
    card = d.get("cardData") or {}
    st = d.get("safetensors") or {}
    files = [[s["rfilename"], s.get("size") or 0] for s in sib if s["rfilename"].lower().endswith(EXT)]
    tags = d.get("tags") or []
    return {
        "id": asked, "found": True, "hub_id": d.get("id"), "sha": d.get("sha"),
        "created": (d.get("createdAt") or "")[:10], "modified": (d.get("lastModified") or "")[:10],
        "tag": d.get("pipeline_tag"), "library": d.get("library_name"), "gated": bool(d.get("gated")),
        "disabled": bool(d.get("disabled")), "downloads": d.get("downloads"), "likes": d.get("likes"),
        "license": card.get("license"), "params": st.get("total"), "dtypes": st.get("parameters"),
        "gguf": {k: (d.get("gguf") or {}).get(k) for k in ("total", "architecture")} if d.get("gguf") else None,
        "arch": cfg.get("architectures"), "model_type": cfg.get("model_type"),
        "quant_cfg": (cfg.get("quantization_config") or {}).get("quant_method"),
        "base": [t[len(BASE):] for t in tags if t.startswith(BASE)], "card_base": card.get("base_model"),
        "tags": [t for t in tags if ":" not in t][:40],
        "markers": [s["rfilename"] for s in sib if s["rfilename"].split("/")[-1] in MARKERS][:12],
        "n_files": len(files), "files": sorted(files, key=lambda f: -f[1])[:120],
    }


def fetch(a) -> int:
    from pipeline._env import get_key
    from pipeline.common import Http, load_config, log

    recs = json.loads(Path(a.atlas).read_text())["records"]
    models = list(dict.fromkeys(r["model_id"] for r in recs))
    ids = models + sorted({r["variant_repo_id"] for r in recs} - set(models))
    if a.limit:
        ids = ids[: a.limit]
    http = Http(token=get_key("HF_TOKEN"), max_age_s=0,
                min_interval_s=load_config("sources.yaml")["hf_inventory"].get("min_interval_s", 0.35))
    missing = 0
    with gzip.open(a.out, "wt") as f:
        for i, mid in enumerate(ids):
            row = facts(http.get_json(f"{HF}/api/models/{mid}", params={"blobs": "true"}), mid)
            missing += not row["found"]
            f.write(json.dumps(row, ensure_ascii=False, separators=(",", ":")) + "\n")
            if i % 250 == 0:
                log(f"record_audit: {i}/{len(ids)} repositories, {missing} not found")
    log(f"record_audit: {len(ids)} repositories, {missing} not found")
    return 0


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    f = sub.add_parser("fetch")
    f.add_argument("--atlas", default="site/data/atlas.json")
    f.add_argument("--out", default="hub_facts.jsonl.gz")
    f.add_argument("--limit", type=int, default=0)
    a = ap.parse_args(argv)
    return fetch(a)


if __name__ == "__main__":
    raise SystemExit(main())
