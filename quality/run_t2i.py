"""Text-to-image quality: CLIPScore on 32 fixed PartiPrompts (prepare.py t2i).

Generation: diffusers AutoPipelineForText2Image, fp32 CPU, the model's native resolution capped at
768 px (SDXL-class models run at 768 to fit the 6-hour job limit on 4 vCPU),
DPM-Solver++ (multistep) 15 steps, guidance 7.5, one image per prompt with a fixed per-prompt
seed. Distilled few-step models use their model-card settings (models.yaml opts). The
pipeline's own safety checker stays as shipped; flagged images are counted.
Score: CLIPScore = 100 * max(cos(image, text), 0) with openai/clip-vit-large-patch14
(torchmetrics convention), mean over prompts.
"""
from __future__ import annotations

import argparse
import json
import time
from pathlib import Path

from quality.common import Result, env_versions, load_manifest, mean_ci, torch_setup

CLIP = "openai/clip-vit-large-patch14"
CANON = "partiprompts;n={n};seed={seed};clipscore_vitl14"


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--model-id", required=True)
    ap.add_argument("--handler", default="diffusers")
    ap.add_argument("--data", default="qdata")
    ap.add_argument("--out", required=True)
    ap.add_argument("--opts", default="{}", help='JSON: {"steps":20,"guidance":7.5,"scheduler":"dpmpp","size":null}')
    ap.add_argument("--record-ids", default="")
    ap.add_argument("--limit", type=int, default=0)
    ap.add_argument("--keep-images", default="")
    a = ap.parse_args()
    opts = {"steps": 15, "guidance": 7.5, "scheduler": "dpmpp", "size": None, "max_size": 768} | json.loads(a.opts)
    man = load_manifest(Path(a.data) / "t2i")
    items = man["items"][: a.limit or None]
    res = Result(a.out, "t2i", a.model_id)
    res.data["env"] = env_versions(["torch", "diffusers", "transformers"])
    rid = a.record_ids or f"{a.model_id}::original"
    torch = torch_setup()
    images, flagged, t0 = {}, 0, time.time()
    try:
        from diffusers import AutoPipelineForText2Image, DPMSolverMultistepScheduler

        dtype = torch.bfloat16 if opts.get("dtype") == "bf16" else torch.float32
        pipe = AutoPipelineForText2Image.from_pretrained(a.model_id, torch_dtype=dtype)
        pipe.set_progress_bar_config(disable=True)
        if opts["scheduler"] == "dpmpp" and "unet" in pipe.components:  # flow-matching pipelines keep their own
            pipe.scheduler = DPMSolverMultistepScheduler.from_config(pipe.scheduler.config)
        den = pipe.unet if hasattr(pipe, "unet") and pipe.unet is not None else pipe.transformer
        size = opts["size"] or min(opts["max_size"], den.config.sample_size * pipe.vae_scale_factor)
        res.data["gen"] = {**opts, "size": size, "pipeline": pipe.__class__.__name__}
        load_s = time.time() - t0
        for k, it in enumerate(items):
            g = torch.Generator("cpu").manual_seed(it["seed"])
            with torch.inference_mode():
                out = pipe(it["prompt"], num_inference_steps=opts["steps"], guidance_scale=opts["guidance"],
                           height=size, width=size, generator=g)
            images[it["id"]] = out.images[0].convert("RGB")
            nsfw = getattr(out, "nsfw_content_detected", None)
            flagged += int(bool(nsfw and nsfw[0]))
            print(f"gen {k + 1}/{len(items)} {time.time() - t0:.0f}s", flush=True)
            if a.keep_images:
                Path(a.keep_images).mkdir(parents=True, exist_ok=True)
                im = out.images[0].copy()
                im.thumbnail((384, 384))
                im.save(Path(a.keep_images) / f"{it['id']}.jpg", quality=85)
        del pipe
    except Exception as e:  # noqa: BLE001
        res.error(f"{a.model_id}:generate", e)
        if not images:
            return 1
    gen_s = time.time() - t0
    import gc

    gc.collect()
    from transformers import CLIPModel, CLIPProcessor

    cm, cp = CLIPModel.from_pretrained(CLIP).eval(), CLIPProcessor.from_pretrained(CLIP)
    scores = []
    done = [it for it in items if it["id"] in images]
    for it in done:
        inp = cp(text=[it["prompt"]], images=images[it["id"]], return_tensors="pt", padding=True, truncation=True,
                 max_length=77)
        with torch.inference_mode():
            o = cm(**inp)
        cos = torch.nn.functional.cosine_similarity(o.image_embeds, o.text_embeds).item()
        scores.append(100.0 * max(cos, 0.0))
    m, ci = mean_ci(scores)
    lim = f";limit={a.limit}" if a.limit else ""
    res.add(model_id=a.model_id, metric="clipscore_parti", value=m, unit="clipscore", higher_is_better=True,
            settings=CANON.format(**man["spec"]) + f";steps={opts['steps']};cfg={opts['guidance']};{opts.get('dtype', 'fp32')}" + lim,
            n=len(scores), ci95=ci, record_id=rid, precision=opts.get("dtype", "fp32"),
            extra={"handler": a.handler, "gen": res.data.get("gen"), "flagged_by_safety_checker": flagged,
                   "missing": len(items) - len(done), "gen_wall_s": round(gen_s, 1),
                   "load_s": round(locals().get("load_s", 0), 1)},
            items=[{"id": it["id"], "clipscore": round(s, 3), "category": it["category"]} for it, s in zip(done, scores)])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
