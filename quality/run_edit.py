"""Instruction-based image editing quality on 32 fixed MagicBrush dev edits (prepare.py edit).

Each item: a source photo, a natural-language instruction, and the human-made target image
(MagicBrush turn 1). Generation at 512 px with a fixed per-item seed, CPU.
  ip2p      diffusers StableDiffusionInstructPix2PixPipeline, 20 steps, guidance 7.5, image guidance 1.5
  diffusers DiffusionPipeline.from_pretrained(...)(prompt=instruction, image=source) with the model
            card's steps / guidance (models.yaml opts), e.g. FLUX.2 klein.
Score: DINO similarity = cosine of the CLS embeddings (facebook/dino-vits16) of the edited image and
the ground-truth target, mean over items (the MagicBrush "DINO" metric). The "copy the source"
baseline is reported as an anchor: an editor must beat it to show it made the requested change.
"""
from __future__ import annotations

import argparse
import json
import time
from pathlib import Path

from quality.common import Result, env_versions, load_manifest, mean_ci, quant_extra, torch_setup
from quality.shards import finish, item_shard

DINO = "facebook/dino-vits16"
CANON = "magicbrush_dev_turn1;n={n};seed={seed};512px;dino_vits16_to_target"


def editor(handler: str, model_id: str, opts: dict, prompts: list[str] | None = None):
    if handler == "sdcpp":
        from quality.gguf import sd_generator

        sd = sd_generator(opts)

        def run(src, instr, seed):
            return sd(instr, seed, 512, ref=src)
        run.files = sd.files
        return run
    torch = torch_setup()
    dtype = torch.bfloat16 if opts.get("dtype") == "bf16" else torch.float32
    if handler == "ip2p":
        from diffusers import EulerAncestralDiscreteScheduler, StableDiffusionInstructPix2PixPipeline

        pipe = StableDiffusionInstructPix2PixPipeline.from_pretrained(model_id, torch_dtype=dtype, safety_checker=None)
        pipe.scheduler = EulerAncestralDiscreteScheduler.from_config(pipe.scheduler.config)
        pipe.set_progress_bar_config(disable=True)

        def run(src, instr, seed):
            g = torch.Generator("cpu").manual_seed(seed)
            with torch.inference_mode():
                return pipe(instr, image=src, num_inference_steps=opts.get("steps", 20),
                            guidance_scale=opts.get("guidance", 7.5),
                            image_guidance_scale=opts.get("image_guidance", 1.5), generator=g).images[0]
        return run
    if handler == "diffusers":
        from diffusers import DiffusionPipeline

        pipe = DiffusionPipeline.from_pretrained(model_id, torch_dtype=dtype)
        pipe.set_progress_bar_config(disable=True)
        embeds = {}
        if opts.get("encode_first") and prompts:
            # Text encoder and transformer together exceed 16 GB in bf16 (FLUX.2 klein: Qwen3-4B +
            # 4B transformer) and the runner swaps (3.4 h for one edit in run 47756859666). Encode
            # every instruction first, then drop the text encoder before denoising.
            import gc

            with torch.inference_mode():
                for p in dict.fromkeys(prompts):
                    embeds[p] = pipe.encode_prompt(prompt=p)[0]
            pipe.text_encoder = None
            gc.collect()

        def run(src, instr, seed):
            g = torch.Generator("cpu").manual_seed(seed)
            kw = {"prompt_embeds": embeds[instr]} if instr in embeds else {"prompt": instr}
            with torch.inference_mode():
                return pipe(image=src, num_inference_steps=opts.get("steps", 4),
                            guidance_scale=opts.get("guidance", 1.0), height=512, width=512, generator=g,
                            **kw).images[0]
        return run
    raise ValueError(f"unknown handler {handler}")


def main() -> int:
    from PIL import Image

    ap = argparse.ArgumentParser()
    ap.add_argument("--model-id", required=True)
    ap.add_argument("--handler", required=True)
    ap.add_argument("--data", default="qdata")
    ap.add_argument("--out", required=True)
    ap.add_argument("--opts", default="{}")
    ap.add_argument("--record-ids", default="")
    ap.add_argument("--limit", type=int, default=0)
    ap.add_argument("--keep-images", default="")
    ap.add_argument("--item-shard", default="", help="k/n: edit only every n-th item from k-1")
    a = ap.parse_args()
    shard = item_shard(a.item_shard)
    opts = json.loads(a.opts)
    d = Path(a.data) / "edit"
    man = load_manifest(d)
    every = list(enumerate(man["items"][: a.limit or None]))
    items = every[shard[0] - 1::shard[1]]   # (list position, item): the position sets the seed
    res = Result(a.out, "edit", a.model_id)
    res.data["env"] = env_versions(["torch", "diffusers", "transformers"])
    rid = a.record_ids or f"{a.model_id}::original"
    torch = torch_setup()

    def load(p):
        return Image.open(d / p).convert("RGB").resize((512, 512))

    outs, t0 = {}, time.time()
    copy_baseline = a.handler == "copy_source"
    try:
        fn = None if copy_baseline else editor(a.handler, a.model_id, opts, [it["instruction"] for _, it in items])
        files = quant_extra(fn, opts.get("precision", ""))
        for done, (k, it) in enumerate(items, 1):
            src = load(it["source"])
            try:
                outs[it["id"]] = src if copy_baseline else fn(src, it["instruction"], 1000 + k).convert("RGB")
            except Exception as e:  # noqa: BLE001 - one failed edit scores 0
                res.error(f"edit:{it['id']}", e)
            print(f"edit {done}/{len(items)} {time.time() - t0:.0f}s", flush=True)
            if a.keep_images and it["id"] in outs:
                Path(a.keep_images).mkdir(parents=True, exist_ok=True)
                im = outs[it["id"]].copy()
                im.thumbnail((256, 256))
                im.save(Path(a.keep_images) / f"{it['id']}.jpg", quality=85)
        del fn
    except Exception as e:  # noqa: BLE001
        res.error(f"{a.model_id}:load", e)
        return 1
    gen_s = time.time() - t0
    import gc

    from transformers import AutoImageProcessor, ViTModel

    gc.collect()
    proc, dm = AutoImageProcessor.from_pretrained(DINO), ViTModel.from_pretrained(DINO, add_pooling_layer=False).eval()

    def cls(im):
        with torch.inference_mode():
            h = dm(**proc(images=im, return_tensors="pt")).last_hidden_state[:, 0]
        return torch.nn.functional.normalize(h, dim=-1)[0]

    scores, per = [], []
    for k, it in items:
        if it["id"] not in outs:
            scores.append(0.0)
            per.append({"id": it["id"], "idx": k, "dino": 0.0, "missing": True})
            continue
        s = float(cls(outs[it["id"]]) @ cls(load(it["target"])))
        scores.append(s)
        per.append({"id": it["id"], "idx": k, "dino": s})
    lim = f";limit={a.limit}" if a.limit else ""
    base = CANON.format(**man["spec"])
    if copy_baseline:
        m, ci = mean_ci(scores)
        settings = base + lim
        res.anchor(name="copy_source", metric="magicbrush_dino", value=m, ci95=ci, n=len(scores), settings=settings)
        res.data["items"]["_copy_source"] = {"per_item": per}
        res.flush()
        return 0
    gen_tag = ";".join(f"{k}={v}" for k, v in sorted(opts.items()) if k in ("steps", "guidance", "image_guidance"))
    prec = opts.get("precision") or opts.get("dtype", "fp32")
    row = dict(
            model_id=a.model_id, metric="magicbrush_dino", unit="cosine", higher_is_better=True,
            settings=base + (f";{gen_tag}" if gen_tag else "") + f";{prec}" + lim, record_id=rid, precision=prec,
            extra={"handler": a.handler, "opts": opts, "missing": len(items) - len(outs), "gen_wall_s": round(gen_s, 1)} | files)
    finish(res, agg="mean:dino", per_item=per, n_total=len(every), shard=shard, row=row)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
