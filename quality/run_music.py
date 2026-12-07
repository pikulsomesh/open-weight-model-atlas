"""Text-to-music quality: CLAP score on 32 fixed MusicCaps captions (prepare.py music).

Generation: one 10 s clip per caption with a fixed per-caption seed, CPU fp32.
  musicgen      transformers MusicgenForConditionalGeneration, sampling (top-k 250, the model-card
                default), guidance 3.0, 50 audio tokens per second.
  stable_audio  diffusers StableAudioPipeline, the model card's steps / guidance (models.yaml opts).
Score: CLAP score = 100 * max(cos(audio, text), 0) with laion/clap-htsat-unfused (48 kHz input),
mean over captions. It measures how well the clip matches the caption, not audio quality; the
taxonomy's FAD needs a reference audio set the atlas cannot redistribute, so it stays PUBLISHED-only.
"""
from __future__ import annotations

import argparse
import os
import json
import time
from pathlib import Path

from quality.common import Result, env_versions, load_manifest, mean_ci, torch_setup

CLAP = "laion/clap-htsat-unfused"
CANON = "musiccaps_eval_captions;n={n};seed={seed};{seconds}s;clap_htsat_unfused"


def generator(handler: str, model_id: str, opts: dict, seconds: float):
    """Returns fn(prompt, seed) -> (float32 mono numpy, sample_rate)."""
    import numpy as np

    torch = torch_setup()
    if handler == "musicgen":
        from transformers import (AutoConfig, AutoProcessor, MusicgenForConditionalGeneration,
                                  MusicgenMelodyForConditionalGeneration)

        proc = AutoProcessor.from_pretrained(model_id)
        # musicgen-melody is its own architecture: loading it into the plain MusicGen class
        # leaves weights uninitialized and the output is noise (seen in run 47730903715).
        cls = (MusicgenMelodyForConditionalGeneration
               if AutoConfig.from_pretrained(model_id).model_type == "musicgen_melody"
               else MusicgenForConditionalGeneration)
        m = cls.from_pretrained(model_id).eval()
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
    ids = [it["id"] for it in items if it["id"] in clips]
    prompts = {it["id"]: it["prompt"] for it in items}
    w48s = {}
    for i in ids:
        w, sr = clips[i]
        w = np.asarray(w, dtype="float32").reshape(-1)
        w48s[i] = librosa.resample(w, orig_sr=sr, target_sr=48000)
        print("clip", i, json.dumps({"sr": sr, "len_s": round(len(w) / sr, 2), "rms": round(float(np.sqrt(np.mean(w ** 2))), 4),
                                    "peak": round(float(np.abs(w).max()), 4), "nan": bool(np.isnan(w).any())}), flush=True)

    def unit(x):  # get_*_features returns a tensor (transformers 4) or an output object (5)
        x = x if torch.is_tensor(x) else getattr(x, "pooler_output", None)
        return torch.nn.functional.normalize(x.float(), dim=-1)

    def clap_sim(clap_id):
        cm, cp = ClapModel.from_pretrained(clap_id).eval(), ClapProcessor.from_pretrained(clap_id)
        with torch.inference_mode():
            tok = cp.tokenizer([prompts[i] for i in ids], padding=True, return_tensors="pt")
            t_emb = unit(cm.get_text_features(**tok))
            a_emb = torch.cat([unit(cm.get_audio_features(**cp.feature_extractor(
                [w48s[i]], sampling_rate=48000, return_tensors="pt"))) for i in ids])
        aa = (a_emb @ a_emb.T).numpy()
        tt = (t_emb @ t_emb.T).numpy()
        n = len(ids)
        off = lambda m: float((m.sum() - np.trace(m)) / max(n * n - n, 1))  # noqa: E731
        print("CLAP embeds", clap_id, json.dumps({"audio_audio_offdiag": round(off(aa), 4),
                                                   "text_text_offdiag": round(off(tt), 4)}), flush=True)
        return (a_emb @ t_emb.T).numpy()

    if a.limit and os.environ.get("CLAP_ALT"):  # smoke-only diagnostic with a second scorer
        for alt in os.environ["CLAP_ALT"].split(","):
            try:
                m2 = clap_sim(alt)
                print("CLAP alt", alt, json.dumps({"diag": round(float(np.mean(np.diag(m2))), 4),
                                                   "offdiag": round(float((m2.sum() - np.trace(m2)) / max(m2.size - len(m2), 1)), 4),
                                                   "r_at_1": round(float(np.mean(m2.argmax(1) == np.arange(len(m2)))), 4)}), flush=True)
            except Exception as e:  # noqa: BLE001
                print("CLAP alt failed", alt, e, flush=True)
    sim = clap_sim(CLAP) if ids else np.zeros((0, 0))
    cos = {i: float(sim[k, k]) for k, i in enumerate(ids)}
    # Sanity check: a working scorer ranks the matching caption above the other captions.
    # Random weights give diagonal ~ off-diagonal and R@1 ~ 1/n.
    n_ok = len(ids)
    diag = float(np.mean(np.diag(sim))) if n_ok else 0.0
    off = float((sim.sum() - np.trace(sim)) / max(n_ok * n_ok - n_ok, 1)) if n_ok > 1 else 0.0
    r1 = float(np.mean(sim.argmax(axis=1) == np.arange(n_ok))) if n_ok else 0.0
    check = {"diag_mean": round(diag, 4), "offdiag_mean": round(off, 4), "r_at_1": round(r1, 4), "n": n_ok}
    print("CLAP check", json.dumps(check), flush=True)
    if n_ok > 1 and (diag - off < 0.01 or r1 <= 1.0 / n_ok):
        res.error("clap_check", RuntimeError(f"matching captions score no higher than others: {check}"))
        return 1
    scores, per = [], []
    for it in items:
        if it["id"] not in cos:
            scores.append(0.0)  # a failed generation scores 0
            per.append({"id": it["id"], "clap": 0.0, "missing": True})
            continue
        scores.append(100.0 * max(cos[it["id"]], 0.0))
        per.append({"id": it["id"], "clap": round(scores[-1], 3)})
    m, ci = mean_ci(scores)
    lim = f";limit={a.limit}" if a.limit else ""
    gen_tag = ";".join(f"{k}={v}" for k, v in sorted(opts.items()) if k in ("steps", "guidance"))
    res.add(model_id=a.model_id, metric="clap_musiccaps", value=m, unit="clap_score", higher_is_better=True,
            settings=CANON.format(**spec) + (f";{gen_tag}" if gen_tag else "") + ";fp32" + lim,
            n=len(scores), ci95=ci, record_id=rid, precision="fp32",
            extra={"handler": a.handler, "opts": opts, "missing": len(items) - len(clips),
                   "gen_wall_s": round(gen_s, 1), "clap_check": check}, items=per)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
