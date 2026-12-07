"""Text-to-music quality: CLAP score on 32 fixed MusicCaps captions (prepare.py music).

Generation: one 10 s clip per caption with a fixed per-caption seed, CPU fp32.
  musicgen      transformers MusicgenForConditionalGeneration, sampling (top-k 250, the model-card
                default), guidance 3.0, 50 audio tokens per second.
  stable_audio  diffusers StableAudioPipeline, the model card's steps / guidance (models.yaml opts).
Score: CLAP score = 100 * max(cos(audio, text), 0) with laion/larger_clap_music (48 kHz input),
mean over captions. It measures how well the clip matches the caption, not audio quality; the
taxonomy's FAD needs a reference audio set the atlas cannot redistribute, so it stays PUBLISHED-only.
"""
from __future__ import annotations

import argparse
import json
import time
from pathlib import Path

from quality.common import Result, env_versions, load_manifest, mean_ci, torch_setup

CLAP = "laion/larger_clap_music"
CANON = "musiccaps_eval_captions;n={n};seed={seed};{seconds}s;clap_larger_music"


def generator(handler: str, model_id: str, opts: dict, seconds: float):
    """Returns fn(prompt, seed) -> (float32 mono numpy, sample_rate)."""
    import numpy as np

    torch = torch_setup()
    if handler == "musicgen":
        from transformers import AutoProcessor, MusicgenForConditionalGeneration

        proc = AutoProcessor.from_pretrained(model_id)
        m = MusicgenForConditionalGeneration.from_pretrained(model_id).eval()
        sr = m.config.audio_encoder.sampling_rate
        tokens = int(seconds * m.config.audio_encoder.frame_rate)

        def run(p, seed):
            torch.manual_seed(seed)
            with torch.inference_mode():
                w = m.generate(**proc(text=[p], padding=True, return_tensors="pt"), do_sample=True,
                               guidance_scale=opts.get("guidance", 3.0), max_new_tokens=tokens)
            w = w[0].cpu().numpy().astype("float32")
            return (w.mean(axis=0) if w.ndim > 1 else w), sr
        return run
    if handler == "stable_audio":
        from diffusers import StableAudioPipeline

        pipe = StableAudioPipeline.from_pretrained(model_id, torch_dtype=torch.float32)
        pipe.set_progress_bar_config(disable=True)
        sr = pipe.vae.sampling_rate

        def run(p, seed):
            g = torch.Generator("cpu").manual_seed(seed)
            with torch.inference_mode():
                a = pipe(p, negative_prompt="Low quality.", num_inference_steps=opts.get("steps", 100),
                         guidance_scale=opts.get("guidance", 7.0), audio_end_in_s=seconds, generator=g).audios[0]
            a = a.float().cpu().numpy()
            return a.mean(axis=0).astype("float32"), sr
        return run
    raise ValueError(f"unknown handler {handler}")


def main() -> int:
    import numpy as np

    ap = argparse.ArgumentParser()
    ap.add_argument("--model-id", required=True)
    ap.add_argument("--handler", required=True)
    ap.add_argument("--data", default="qdata")
    ap.add_argument("--out", required=True)
    ap.add_argument("--opts", default="{}")
    ap.add_argument("--record-ids", default="")
    ap.add_argument("--limit", type=int, default=0)
    a = ap.parse_args()
    opts = json.loads(a.opts)
    man = load_manifest(Path(a.data) / "music")
    spec = man["spec"]
    items = man["items"][: a.limit or None]
    res = Result(a.out, "music", a.model_id)
    res.data["env"] = env_versions(["torch", "transformers", "diffusers", "librosa"])
    rid = a.record_ids or f"{a.model_id}::original"
    torch = torch_setup()
    clips, t0 = {}, time.time()
    try:
        fn = generator(a.handler, a.model_id, opts, spec["seconds"])
        res.data["load_s"] = round(time.time() - t0, 1)
        for k, it in enumerate(items):
            try:
                clips[it["id"]] = fn(it["prompt"], it["seed"])
            except Exception as e:  # noqa: BLE001 - one bad caption counts as missing
                res.error(f"gen:{it['id']}", e)
            print(f"gen {k + 1}/{len(items)} {time.time() - t0:.0f}s", flush=True)
        del fn
    except Exception as e:  # noqa: BLE001
        res.error(f"{a.model_id}:load", e)
        return 1
    gen_s = time.time() - t0
    if not clips:
        return 1
    import gc

    import librosa
    from transformers import ClapModel, ClapProcessor

    gc.collect()
    cm, cp = ClapModel.from_pretrained(CLAP).eval(), ClapProcessor.from_pretrained(CLAP)
    scores, per = [], []
    for it in items:
        if it["id"] not in clips:
            scores.append(0.0)  # a failed generation scores 0
            per.append({"id": it["id"], "clap": 0.0, "missing": True})
            continue
        w, sr = clips[it["id"]]
        w48 = librosa.resample(np.asarray(w, dtype="float32"), orig_sr=sr, target_sr=48000)
        try:  # transformers >= 4.5x renamed the processor argument audios -> audio
            inp = cp(text=[it["prompt"]], audio=[w48], sampling_rate=48000, return_tensors="pt", padding=True)
        except (TypeError, ValueError):
            inp = cp(text=[it["prompt"]], audios=[w48], sampling_rate=48000, return_tensors="pt", padding=True)
        with torch.inference_mode():
            o = cm(**inp)
        cos = torch.nn.functional.cosine_similarity(o.audio_embeds, o.text_embeds).item()
        scores.append(100.0 * max(cos, 0.0))
        per.append({"id": it["id"], "clap": round(scores[-1], 3)})
    m, ci = mean_ci(scores)
    lim = f";limit={a.limit}" if a.limit else ""
    gen_tag = ";".join(f"{k}={v}" for k, v in sorted(opts.items()) if k in ("steps", "guidance"))
    res.add(model_id=a.model_id, metric="clap_musiccaps", value=m, unit="clap_score", higher_is_better=True,
            settings=CANON.format(**spec) + (f";{gen_tag}" if gen_tag else "") + ";fp32" + lim,
            n=len(scores), ci95=ci, record_id=rid, precision="fp32",
            extra={"handler": a.handler, "opts": opts, "missing": len(items) - len(clips),
                   "gen_wall_s": round(gen_s, 1)}, items=per)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
