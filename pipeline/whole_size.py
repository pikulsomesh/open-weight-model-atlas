"""How large a model is when everything it needs to run is counted.

Decision (the author, 2026-12-22): a model's size counts every part it needs. The Hub counts only the denoiser
of an image, video or music pipeline, but the text encoder is often larger (Kandinsky 6.0 Lite: 5B denoiser,
8.3B text encoder), and an adapter or a single-file copy leaves its parts in another repository.

Two sources, in this order:
  curated/whole_sizes.csv   repositories whose files do not hold every part (single files, adapters)
  component folders         Diffusers repositories: bytes per folder / bytes per parameter -> PREDICTED
"""
from __future__ import annotations

import csv
import json
import re

from pipeline.common import CURATED

# opens the note of every record whose size was built from parts (R19 looks for it)
NOTE = "Size PREDICTED for everything the model needs to run"

# areas and tasks whose models are assembled from several networks
PIPELINE_TASKS = ("imagegen.", "video.t2v", "video.i2v", "audio.music_gen")

# main networks; everything else in a pipeline is an encoder, a VAE or a small helper
DENOISER = re.compile(r"^(transformer(_2)?|unet|unet_encoder|prior|unconditional_transformer|video_dit(_2)?|audio_dit|dit"
                      r"|dual_tower_bridge)$")
# not needed to run, or a second copy of a part already counted
NOT_NEEDED = re.compile(r"safety_checker|guardrail|merges|_traced|_init$|_ode$|_full$|_diffusers$|complete|^lora$|intermediate"
                        r"|zs2_|prompt_enhancer|upsampler|vae_1_0|^text_encoders$|image_ref|^taming$|^large$|comfyui|^decoder_lite$"
                        r"|^controlnet$|_old$|^experimental$|^diffusion_models$|^vae_large$", re.I)

# parameters (billions) of networks that many pipelines share. A folder of twice or four times this many
# bytes is that network in FP16 or FP32, whatever precision the denoiser is stored in.
SHARED = {"SD 1.x UNet": 0.8595, "SDXL UNet": 2.5675, "T5-XXL encoder": 4.762, "UMT5-XXL encoder": 5.681,
          "Qwen2.5-VL-3B": 3.7546, "Gemma-3-12B": 12.1875, "CLIP-L": 0.1231, "Gemma-2-2B encoder": 2.6143, "CLIP-bigG": 0.6947, "SD VAE": 0.0837, "Wan VAE": 0.1269}


def is_pipeline_task(sub_area: str) -> bool:
    return sub_area.startswith(PIPELINE_TASKS)


def _shared(nbytes: float) -> float | None:
    for p in SHARED.values():
        for bpp in (2, 4):
            if abs(nbytes - p * 1e9 * bpp) <= 0.005 * p * 1e9 * bpp:
                return p * 1e9
    return None


def component_params(components: str | dict | None, hub_params: float | None) -> dict[str, float]:
    """{part: parameters} of a Diffusers repository, or {} when its main network is not identified."""
    comp = json.loads(components) if isinstance(components, str) and components else components
    if not isinstance(comp, dict):
        return {}
    comp = {k: float(v) for k, v in comp.items() if v and not NOT_NEEDED.search(k)}
    den = {k: v for k, v in comp.items() if DENOISER.match(k)}
    if not den:
        return {}
    # bytes per parameter of the denoiser: from the Hub's count (which covers one denoiser), else FP16
    bpp = None
    for r in (1.0, 2.0, 4.0):
        if hub_params and abs(max(den.values()) / r - hub_params) <= 0.08 * hub_params:
            bpp = r
    counted, bpp = bpp is not None, bpp or 2.0
    out = {}
    for k, v in comp.items():
        known = None if counted and k in den else _shared(v)   # the Hub's own count wins
        if known:
            out[k] = known
        elif k in den:
            out[k] = v / bpp
        else:   # a large encoder is stored in FP16/BF16 even beside an FP32 denoiser, but not beside an FP8 one
            out[k] = v / (min(bpp, 2.0) if v > 3.2e9 else bpp)
    return out


def curated_sizes(path=None) -> dict[str, dict]:
    p = path or CURATED / "whole_sizes.csv"
    if not p.exists():
        return {}
    with open(p, encoding="utf-8", newline="") as f:
        return {r["model_id"]: {**r, "params_total": float(r["params_total"] or 0),
                                "added_encoder_gb": float(r["added_encoder_gb"] or 0),
                                "added_other_gb": float(r["added_other_gb"] or 0)} for r in csv.DictReader(f)}


ENCODER = re.compile(r"encoder|^tokenizer|^mllm")
# above this a stage runs in BF16 (bench/hf_bench.py FP32_BUDGET_GB)
FP32_BUDGET_GB = 10.0


def staged_peak_gb(encoders: list[tuple[float, float]], rest: tuple[float, float], encode_oh: float, denoise_oh: float) -> float:
    """Peak memory when the encoders run first, one at a time, and are freed before the denoiser and VAE load.
    Each entry is (GB as stored, parameters); FP32 weights above the budget count as BF16. PREDICTED."""
    def gb(part):
        stored, params = part
        return min(stored, params * 2 / 1e9) if stored > FP32_BUDGET_GB and params else stored
    return max([gb(e) + encode_oh for e in encoders] + [gb(rest) + denoise_oh])


LABEL = {"unet": "denoiser", "transformer": "denoiser", "transformer_2": "second denoiser", "prior": "prior",
         "unconditional_transformer": "second denoiser", "text_encoder": "text encoder", "vae": "VAE",
         "image_encoder": "image encoder", "text_encoder_2": "second text encoder", "text_encoder_3": "third text encoder"}


def b(x: float) -> str:
    return f"{x / 1e9:.2f}B" if x < 1e9 else f"{x / 1e9:.1f}B"


def parts_text(parts: dict[str, float]) -> str:
    return ", ".join(f"{LABEL.get(k, k.replace('_', ' '))} {b(v)}" for k, v in sorted(parts.items(), key=lambda x: -x[1])
                     if v >= 5e6)
