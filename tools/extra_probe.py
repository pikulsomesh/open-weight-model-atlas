"""One-off probe for candidate extra tasks (runner only; the Hub is not reachable from the
development container). Writes data/extra_probe/*.json. Not part of the build."""
from __future__ import annotations

import io
import json
import re
from pathlib import Path

import pandas as pd

from pipeline._env import get_key
from pipeline.common import Http, log
from pipeline.ingest_hf import is_adapter, is_quantized_repo, is_reupload

OUT = Path("data/extra_probe")
HF = "https://huggingface.co"
TAGS = []
SEARCH = {"hymt": {"search": "hy-mt"}, "tgemma": {"search": "translategemma"}, "openclip": {"filter": "open_clip"}}
SPACES = []
PAGES = {"hymt2": "https://arxiv.org/html/2605.22064v1"}
CARDS = ["tencent/Hy-MT3-7B", "tencent/Hy-MT3-1.8B", "tencent/Hy-MT3-30B-A3B", "tencent/Hy-MT2-7B", "nvidia/Nemotron-3-Diarization", "OpenMOSS-Team/MOSS-Transcribe-Diarize", "pyannote-community/speaker-diarization-community-1", "google/translategemma-4b-it", "pfnet/plamo-3-translate-2b", "IndexTeam/Index-Translate-9B"]


def slim(m: dict) -> dict:
    st = m.get("safetensors") or {}
    return {"id": m["id"], "dl": m.get("downloads"), "likes": m.get("likes"), "tag": m.get("pipeline_tag"),
            "params": st.get("total"), "created": (m.get("createdAt") or "")[:10], "gated": m.get("gated"),
            "tags": [t for t in m.get("tags", []) if not t.startswith(("region:", "arxiv:", "dataset:"))][:25],
            "derived": is_quantized_repo(m) or ("adapter" if is_adapter(m) else "reupload" if is_reupload(m) else None)}


def main() -> int:
    http = Http(token=get_key("HF_TOKEN"), min_interval_s=0.35)
    OUT.mkdir(parents=True, exist_ok=True)
    exp = [("expand[]", x) for x in ("downloads", "likes", "pipeline_tag", "safetensors", "createdAt", "gated", "tags")]
    lists = {}
    for key, params in [(t, {"pipeline_tag": t}) for t in TAGS] + list(SEARCH.items()):
        q = list({**params, "sort": "downloads", "direction": "-1", "limit": 300}.items()) + exp
        rows = http.get_json(f"{HF}/api/models", params=q) or []
        lists[key] = [slim(m) for m in rows]
        log(f"{key}: {len(rows)} listed, {sum((m.get('downloads') or 0) >= 500 and (m.get('likes') or 0) >= 5 for m in rows)} above 500 downloads and 5 likes")
    (OUT / "lists2.json").write_text(json.dumps(lists, separators=(",", ":")))
    for sp in SPACES:
        info = http.get_json(f"{HF}/api/spaces/{sp}") or {}
        files = [s["rfilename"] for s in info.get("siblings") or []]
        out = {"card": info.get("cardData"), "sha": info.get("sha"), "files": files}
        for f in files:
            if f.startswith("results/") and f.endswith((".csv", "config.json")):
                b = http.get(f"{HF}/spaces/{sp}/resolve/main/{f}", auth=True)
                if b and f.endswith("config.json"):
                    out.setdefault("configs", {})[f] = b.decode("utf-8", "replace")
                elif b and f.count("/") == 1:
                    out.setdefault("grouped", {})[f] = b.decode("utf-8", "replace")
                elif b:
                    df = pd.read_csv(io.BytesIO(b))
                    keep = [c for c in df.columns if c == "dataset" or "MASE" in c or "mean_weighted" in c]
                    out.setdefault("results", {})[f] = df[keep].round(6).to_dict("list")
        (OUT / (sp.replace("/", "__") + ".json")).write_text(json.dumps(out, separators=(",", ":")))
        log(f"{sp}: {len(files)} files, {len(out.get('results', {}))} result files")
    for name, url in PAGES.items():
        b = http.get(url, auth=False)
        if not b:
            log(f"page {name}: missing"); continue
        t = b.decode("utf-8", "replace")
        try:
            tabs = pd.read_html(io.StringIO(t))
        except ValueError:
            tabs = []
        caps = [re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", c)).strip()
                for c in re.findall(r"<figcaption.*?</figcaption>", t, re.S)]
        (OUT / f"page_{name}.txt").write_text(url + "\n\nCAPTIONS\n" + "\n".join(caps) + "\n\n" +
                                              "\n\n".join(x.to_csv(index=False) for x in tabs))
        log(f"page {name}: {len(tabs)} tables")
    for c in CARDS:
        b = http.get(f"{HF}/{c}/raw/main/README.md")
        log(f"card {c}: {len(b or b'')} bytes")
        if b:
            (OUT / ("card_" + c.replace("/", "__") + ".md")).write_bytes(b)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
