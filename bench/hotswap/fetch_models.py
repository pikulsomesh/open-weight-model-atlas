"""Download every model of the kit before a timed run (downloads are never part of a load time).

    python -m bench.hotswap.fetch_models [--kit router/hotswap/kit.yaml] [--prepared /mnt/models]

LTX-Video's T5-XXL text encoder ships in FP32 (19 GB). It is converted once to BF16 (9.5 GB)
in a prepared local copy so the 14 GB runner disk and 16 GB RAM can hold it; the FP32 files are
deleted afterwards. Prints ROUTER_HF_OVERRIDES for the engine.
"""
from __future__ import annotations

import argparse
import json
import os
import shutil
import time
from pathlib import Path

from router.hotswap.kit import load_kit
from router.hotswap.workers.py import _patterns


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--kit")
    ap.add_argument("--prepared", type=Path, default=Path(os.environ.get("RUNNER_TEMP", "/tmp")) / "prepared")
    ap.add_argument("--skip", nargs="*", default=[])
    a = ap.parse_args()
    from huggingface_hub import snapshot_download

    from router.serve import resolve_gguf
    kit = load_kit(a.kit)
    tok = os.environ.get("HF_TOKEN")
    overrides = {}
    from router.serve import MODELS_DIR
    resolved_path = MODELS_DIR / "resolved.json"
    resolved = json.loads(resolved_path.read_text()) if resolved_path.exists() else {}
    for key, m in kit.models.items():
        if key in a.skip:
            continue
        t0 = time.time()
        if m.runtime == "llama":
            p = resolve_gguf(m.gguf, tok)
            mm = resolve_gguf(m.gguf, tok, mmproj=True) if m.gguf.get("mmproj") else None
            resolved[key] = {"model": str(p), "mmproj": str(mm) if mm else None}
            resolved_path.parent.mkdir(parents=True, exist_ok=True)
            resolved_path.write_text(json.dumps(resolved, indent=1))
            print(f"{key}: {p} ({p.stat().st_size / 1e9:.2f} GB) in {time.time() - t0:.0f} s", flush=True)
            continue
        if m.kind in ("video_encode", "video_generate"):
            dst = a.prepared / m.hf.replace("/", "__")
            pats = sorted(set(_patterns("video_encode") + _patterns("video_generate")))
            if not (dst / ".prepared").exists():
                snapshot_download(m.hf, local_dir=dst, allow_patterns=pats, token=tok)
                import torch
                from transformers import T5EncoderModel
                te = T5EncoderModel.from_pretrained(dst / "text_encoder", torch_dtype=torch.bfloat16)
                tmp = dst / "text_encoder_bf16"
                te.save_pretrained(tmp, safe_serialization=True)
                del te
                shutil.rmtree(dst / "text_encoder")
                tmp.rename(dst / "text_encoder")
                (dst / ".prepared").write_text("text_encoder converted to bf16\n")
            overrides[m.hf] = str(dst)
            print(f"{key}: prepared {dst} in {time.time() - t0:.0f} s", flush=True)
            continue
        d = snapshot_download(m.hf, allow_patterns=_patterns(m.kind), token=tok)
        if m.kind == "tts_kokoro":          # first use also fetches its voice + G2P data
            from kokoro import KPipeline
            for _ in KPipeline(lang_code="a", repo_id=m.hf)("Hello there.", voice=m.opts.get("voice", "af_heart")):
                pass
        print(f"{key}: {d} in {time.time() - t0:.0f} s", flush=True)
    from sentence_transformers import SentenceTransformer
    SentenceTransformer(kit.embedder.get("hf", "sentence-transformers/all-MiniLM-L6-v2"), device="cpu")
    print("ROUTER_HF_OVERRIDES=" + json.dumps(overrides))
    if os.environ.get("GITHUB_ENV"):
        with open(os.environ["GITHUB_ENV"], "a") as f:
            f.write("ROUTER_HF_OVERRIDES=" + json.dumps(overrides) + "\n")


if __name__ == "__main__":
    main()
