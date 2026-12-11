"""Hub facts for a few repos, from a runner (cloud sessions cannot reach the Hub).

    python tools/hub_probe.py org/a org/b ... > docs/reports/hub_probe.md

Per repo: gated, license, pipeline tag, safetensors params by dtype, weight files and sizes
(safetensors / bin / pt / gguf incl. mmproj), config.json architectures, and quantized GGUF
children (with their mmproj files) so an audio/vision projector can be checked.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from pipeline._env import get_key  # noqa: E402
from pipeline.common import Http  # noqa: E402

HF = "https://huggingface.co"
EXT = (".safetensors", ".bin", ".pt", ".pth", ".gguf", ".ckpt", ".nemo")


def files(http: Http, mid: str) -> list[tuple[str, int]]:
    tree = http.get_json(f"{HF}/api/models/{mid}/tree/main", params={"recursive": "true"}) or []
    out = []
    for t in tree:
        if t.get("type") == "file" and t["path"].lower().endswith(EXT):
            out.append((t["path"], (t.get("lfs") or {}).get("size") or t.get("size") or 0))
    return out


def main(ids: list[str]) -> int:
    http = Http(token=get_key("HF_TOKEN"), min_interval_s=0.3, max_age_s=0)
    for mid in ids:
        if mid.startswith("datasets/"):
            tree = http.get_json(f"{HF}/api/{mid}/tree/main", params={"recursive": "true"}) or []
            print(f"\n## {mid}\n")
            for t in tree[:80]:
                print(f"- {t.get('type')} {t['path']} {((t.get('lfs') or {}).get('size') or t.get('size') or 0) / 1e6:.1f} MB")
            continue
        d = http.get_json(f"{HF}/api/models/{mid}")
        print(f"\n## {mid}\n")
        if not d:
            print("- no detail (missing, private or gated without access)")
            continue
        card = d.get("cardData") or {}
        st = d.get("safetensors") or {}
        cfg = http.get_json(f"{HF}/{mid}/resolve/main/config.json") or {}
        print(f"- gated: {d.get('gated')}; license: {card.get('license')} {card.get('license_name') or ''}; "
              f"pipeline_tag: {d.get('pipeline_tag')}; library: {d.get('library_name')}; created {d.get('createdAt', '')[:10]}; "
              f"downloads {d.get('downloads')}; likes {d.get('likes')}")
        print(f"- safetensors params: {st.get('parameters')} total {st.get('total')}")
        print(f"- config: architectures {cfg.get('architectures')} model_type {cfg.get('model_type')}")
        fs = files(http, mid)
        tot = sum(s for _, s in fs if not _.lower().endswith(".gguf"))
        print(f"- weight files: {len(fs)}, non-GGUF total {tot / 1e9:.2f} GB")
        for p, s in fs[:40]:
            print(f"  - {p}: {s / 1e9:.2f} GB")
        kids = http.get_json(f"{HF}/api/models", params={"filter": f"base_model:quantized:{mid}", "search": "gguf",
                                                         "sort": "downloads", "direction": "-1", "limit": "6"}) or []
        for k in kids:
            kf = files(http, k["id"])
            print(f"- GGUF child {k['id']} (downloads {k.get('downloads')}):")
            for p, s in kf[:30]:
                print(f"  - {p}: {s / 1e9:.2f} GB")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
