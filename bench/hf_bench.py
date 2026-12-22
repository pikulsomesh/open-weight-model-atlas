"""Generic CPU benchmarks for models published only as PyTorch/safetensors checkpoints.

One model per call. Variants: FP32 (weights converted to FP32 whatever the checkpoint stores),
AS-STORED (the checkpoint's own dtype, which transformers >= 5 loads by default; a diagnosis variant
that never feeds an atlas speed), and INT8-DYNAMIC (torch dynamic quantization of
nn.Linear layers, which is what a CPU user gets with one line of code). Every speed
number follows the warm-up + 3 timed repeats rule of 06_speed_protocol.md.

  --task embed    sentence-transformers: texts/s at batch 32 and ms at batch 1 (128-token texts);
                  quality: nDCG@10 on the SciFact subset (models.yaml embed_quality)
  --task rerank   sentence-transformers CrossEncoder: pairs/s at batch 32 (~256-token pairs)
  --task vision   transformers image classification / detection / segmentation / depth:
                  images/s at batch 1, random input at the processor's size
  --task asr      transformers ASR pipeline (30 s chunks): RTFx on the 600 s clip; WER on 200 utterances
  --task tts      transformers text-to-speech pipeline: RTF on the fixed paragraph
  --task image    diffusers text-to-image: s/image at 512x512 and 4 steps (and s/step)
  --task music    transformers text-to-audio (e.g. MusicGen): RTF for ~10 s of audio
  --task video    diffusers text-to-video / image-to-video: s/video at 256x256, 17 frames, 4 steps
                  (and s/step); encoders run first and are freed (staged loading), see run_video
"""
from __future__ import annotations

import argparse
import json
import os
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from lib.common import BENCH_DIR, CsvSink, add_common_args, base_row, stats, sysinfo  # noqa: E402

TEXT = ("Open-weight models can run on small devices when they are quantized carefully. "
        "This sentence is repeated to reach a fixed length for the speed benchmark. ")


def timed(fn, repeats: int, warmup: int = 1) -> list[float]:
    for _ in range(warmup):
        fn()
    out = []
    for _ in range(repeats):
        t0 = time.perf_counter()
        fn()
        out.append(time.perf_counter() - t0)
    return out


LOADED: dict[str, str] = {}   # dtypes of the model that was timed; main() writes them into the notes column


def dtypes(model) -> str:
    by: dict[str, int] = {}
    for p in model.parameters():
        k = str(p.dtype).split(".")[-1]
        by[k] = by.get(k, 0) + p.numel()
    n = sum(by.values()) or 1
    return ", ".join(f"{k} {100 * v / n:.0f}%" for k, v in sorted(by.items(), key=lambda z: -z[1]))


def precision(model, variant: str):
    """transformers >= 5 loads a checkpoint in its stored dtype, so a half-precision checkpoint timed as
    "FP32" really ran in FP16/BF16 (up to 40x slower on CPUs without AMX). FP32 now converts explicitly.
    The dtype before conversion is noted too: it tells whether an older FP32 row of the model was affected."""
    LOADED["dtype"] = dtypes(model)
    if variant == "FP32":
        before = LOADED["dtype"]
        model.float()
        LOADED["dtype"] = dtypes(model) + (f" (converted from {before})" if dtypes(model) != before else "")
    return model


def int8(model):
    import torch

    # BF16/FP16 checkpoints: dynamic INT8 needs FP32 Linear layers
    model.float()
    # in place: some wrappers (e.g. sentence-transformers CrossEncoder.model) have no setter
    return torch.ao.quantization.quantize_dynamic(model, {torch.nn.Linear}, dtype=torch.qint8, inplace=True)


def w4_rtn(model, block: int = 32):
    """Simulated 4-bit weights: every nn.Linear weight is rounded to nearest the way llama.cpp's Q4_0 does
    (blocks of 32 along the input dimension, one scale per block, d = signed absmax / -8, q = 0..15) and
    stored dequantized in FP32. A quality-retention probe only: compute stays FP32, so no speed rows."""
    import torch

    model.float()
    with torch.no_grad():
        for mod in model.modules():
            if isinstance(mod, torch.nn.Linear):
                w = mod.weight.data
                o, i = w.shape
                x = torch.nn.functional.pad(w, (0, (-i) % block)).view(o, -1, block)
                amax = x.gather(-1, x.abs().argmax(-1, keepdim=True))
                d = amax / -8
                inv = torch.where(d != 0, 1 / d, torch.zeros_like(d))
                q = (x * inv + 8.5).floor().clamp(0, 15)
                mod.weight.data.copy_(((q - 8) * d).view(o, -1)[:, :i])
    return model


def run_embed(model_id: str, variant: str, repeats: int, quality: bool, threads: int) -> list[dict]:
    from sentence_transformers import SentenceTransformer

    try:
        m = SentenceTransformer(model_id, device="cpu", trust_remote_code=True)
    except AssertionError as e:  # stella / arctic-embed-v2 / new gte remote code: xformers path is GPU-only
        if "xformers" not in str(e):
            raise
        m = SentenceTransformer(model_id, device="cpu", trust_remote_code=True,
                                config_kwargs={"use_memory_efficient_attention": False, "unpad_inputs": False})
    precision(m, variant)
    if variant == "INT8-DYNAMIC":
        m = int8(m)
    rows = []
    if variant == "W4-RTN":
        m = w4_rtn(m)
        quality = True
    else:
        rows = timed_embed(m, repeats)
    if quality:  # a quality failure must not discard the speed rows above
        try:
            import yaml

            from embed_quality import load_scifact, ndcg10

            cfg = yaml.safe_load(open(BENCH_DIR / "models.yaml"))["embed_quality"]
            corpus, queries, qrels = load_scifact(cfg["repo"], cfg["corpus_size"], cfg["max_chars"])
            dids, qids = list(corpus), list(queries)
            d = m.encode([corpus[x] for x in dids], batch_size=32, normalize_embeddings=True)
            q = m.encode([queries[x] for x in qids], batch_size=32, normalize_embeddings=True,
                         prompt_name="query" if "query" in (getattr(m, "prompts", {}) or {}) else None)
            rows.append({"test": "ndcg10_scifact_subset", "metric": "ndcg10",
                         "vals": [ndcg10(q, d, qids, dids, qrels)], "note": "quality row, not speed"
                         + ("; simulated Q4_0-style 4-bit weights (round-to-nearest, block 32), FP32 compute"
                            if variant == "W4-RTN" else "")})
        except Exception as e:  # noqa: BLE001
            rows.append({"test": "ndcg10_scifact_subset", "metric": "ndcg10",
                         "error": f"{type(e).__name__}: {str(e)[:250]}"})
    return rows


def timed_embed(m, repeats: int) -> list[dict]:
    tok = m.tokenizer
    ids = tok(TEXT * 20, add_special_tokens=False)["input_ids"][:126]
    text = tok.decode(ids)
    b32 = [text] * 32
    t32 = timed(lambda: m.encode(b32, batch_size=32), repeats)
    t1 = timed(lambda: m.encode([text], batch_size=1), repeats * 5, warmup=3)
    rows = [{"test": "b32_128tok", "metric": "texts_s", "vals": [32 / t for t in t32]},
            {"test": "b1_128tok_latency", "metric": "ms", "vals": [1000 * t for t in t1]}]
    return rows


def run_rerank(model_id: str, variant: str, repeats: int, threads: int) -> list[dict]:
    from sentence_transformers import CrossEncoder

    m = CrossEncoder(model_id, device="cpu", trust_remote_code=True, max_length=512)
    precision(m.model, variant)
    if variant == "INT8-DYNAMIC":
        int8(m.model)
    q = "how do small language models run on edge devices"
    doc = (TEXT * 8)[:1100]
    pairs = [(q, doc)] * 32
    t = timed(lambda: m.predict(pairs, batch_size=32), repeats)
    return [{"test": "b32_pairs_256tok", "metric": "pairs_s", "vals": [32 / x for x in t]}]


def run_vision(model_id: str, variant: str, repeats: int, threads: int) -> list[dict]:
    import torch
    import transformers
    from huggingface_hub import hf_hub_download
    from transformers import AutoConfig

    cfg = AutoConfig.from_pretrained(model_id, trust_remote_code=True)
    arch = (cfg.architectures or [""])[0]
    cls = getattr(transformers, arch, None) or transformers.AutoModel
    if arch.endswith("VideoModel"):  # SAM2 / EdgeTAM video wrappers need a tracking session: time the image model
        cls = getattr(transformers, arch[: -len("VideoModel")] + "Model", None) or cls
    model = cls.from_pretrained(model_id, trust_remote_code=True).eval()
    precision(model, variant)
    if variant == "INT8-DYNAMIC":
        model = int8(model)
    try:  # read the input size straight from the processor config (no torchvision needed)
        pcfg = json.load(open(hf_hub_download(model_id, "preprocessor_config.json")))
    except Exception:  # noqa: BLE001
        pcfg = {}
    size = pcfg.get("size") or {}
    if isinstance(size, int):
        size = {"height": size, "width": size}
    h = size.get("height") or size.get("shortest_edge") or 224
    w = size.get("width") or size.get("shortest_edge") or h
    if isinstance(size, dict) and "longest_edge" in size and "height" not in size:
        h = w = min(int(size["longest_edge"]), 800)
    msz = getattr(cfg, "image_size", None) or getattr(getattr(cfg, "vision_config", None), "image_size", None)
    pre = getattr(cfg, "pretrained_cfg", None) or {}  # timm checkpoints: pretrained_cfg.input_size = [3, H, W]
    if not msz and isinstance(pre, dict) and len(pre.get("input_size") or []) == 3:
        msz = list(pre["input_size"][1:])
    if isinstance(msz, int):  # the model's own input size wins over the processor's resize target
        h = w = msz
    elif isinstance(msz, (list, tuple)) and len(msz) == 2:
        h, w = msz
    x = torch.randn(1, 3, int(h), int(w))
    test, note = f"{arch or 'model'}_{int(h)}x{int(w)}_b1", ""
    with torch.inference_mode():
        f = lambda: model(pixel_values=x)  # noqa: E731
        if hasattr(model, "get_image_embeddings"):  # promptable segmenters (SAM family): the image encoder is the per-image cost
            f = lambda: model.get_image_embeddings(x)  # noqa: E731
            test, note = f"{arch or 'model'}_image_encoder_{int(h)}x{int(w)}_b1", "image encoder only (prompt decoder excluded)"
        else:
            try:
                f()
            except (TypeError, ValueError) as e:  # text-conditioned detectors/segmenters need a prompt
                if not any(k in str(e) for k in ("input_ids", "task_inputs", "conditional", "text_embeds", "classes_")):
                    raise
                f, test, note = text_conditioned(model_id, model, int(h), int(w), arch)
        t = []
        for _ in range(5):
            f()
        for _ in range(repeats):
            t0 = time.perf_counter()
            for _ in range(10):
                f()
            t.append((time.perf_counter() - t0) / 10)
    row = {"test": test, "metric": "images_s", "vals": [1 / v for v in t]}
    return [{**row, "note": note} if note else row]


def text_conditioned(model_id: str, model, h: int, w: int, arch: str):
    """Inputs for open-vocabulary detectors (OWL-ViT/OWLv2, Grounding DINO, OmDet) and prompted
    segmenters (OneFormer, CLIPSeg): one fixed prompt on a random image, built by the model's processor."""
    import numpy as np
    from PIL import Image
    from transformers import AutoProcessor

    proc = AutoProcessor.from_pretrained(model_id, trust_remote_code=True)
    img = Image.fromarray(np.random.default_rng(0).integers(0, 255, (h, w, 3), dtype=np.uint8))
    tries = [
        ("text-prompted: 'a photo of a cat'", dict(text=[["a photo of a cat"]], images=img)),       # OWL-ViT / OWLv2
        ("text-prompted: 'a cat.'", dict(images=img, text="a cat.")),                               # Grounding DINO family
        ("text-prompted: classes cat, dog", dict(images=img, text=["cat", "dog"], task="Detect cat, dog.")),  # OmDet
        ("task input: semantic", dict(images=img, task_inputs=["semantic"])),                        # OneFormer
        ("text-prompted: 'a cat'", dict(text=["a cat"], images=[img], padding=True)),               # CLIPSeg
    ]
    last = None
    for note, kw in tries:
        try:
            inputs = proc(**kw, return_tensors="pt")
            model(**inputs)
        except Exception as e:  # noqa: BLE001 - try the next processor signature
            last = e
            continue
        pv = inputs.get("pixel_values")
        size = f"{pv.shape[-2]}x{pv.shape[-1]}" if pv is not None else f"{h}x{w}"
        return (lambda: model(**inputs)), f"{arch or 'model'}_{size}_b1_prompted", note
    raise RuntimeError(f"no processor signature worked for a text-conditioned model: {last}")


def run_asr(model_id: str, variant: str, repeats: int, threads: int, audio: str, refs: str) -> list[dict]:
    import numpy as np
    import soundfile as sf
    from transformers import pipeline

    p = pipeline("automatic-speech-recognition", model=model_id, device="cpu", trust_remote_code=True,
                 chunk_length_s=30)
    precision(p.model, variant)
    if variant == "INT8-DYNAMIC":
        p.model = int8(p.model)
    if variant == "W4-RTN":
        p.model = w4_rtn(p.model)
    gen = {"language": "en", "task": "transcribe"} if "whisper" in p.model.config.model_type else {}
    kw = {"generate_kwargs": gen} if gen else {}
    rows = []
    if variant != "W4-RTN":  # simulated 4-bit computes in FP32: WER only, no speed rows
        clip, sr = sf.read(audio, dtype="float32")
        warm = clip[: sr * 30]
        p({"raw": warm, "sampling_rate": sr}, **kw)
        t = []
        for _ in range(repeats):
            t0 = time.perf_counter()
            p({"raw": clip, "sampling_rate": sr}, **kw)
            t.append(time.perf_counter() - t0)
        rows = [{"test": "rtfx_600s_en", "metric": "rtfx", "vals": [len(clip) / sr / v for v in t]}]
    if refs:
        from asr_bench import wer

        rp = Path(refs)
        items = [l.split("\t", 1) for l in rp.read_text().splitlines() if l]
        hyps = []
        for f, _ in items:
            a, s = sf.read(rp.parent / f, dtype="float32")
            hyps.append(p({"raw": a, "sampling_rate": s}, **kw)["text"])
        rows.append({"test": f"wer_librispeech_test_clean_{len(items)}", "metric": "wer_pct",
                     "vals": [wer([r for _, r in items], hyps)], "note": "quality row, not speed"
                     + ("; simulated Q4_0-style 4-bit weights (round-to-nearest, block 32), FP32 compute"
                        if variant == "W4-RTN" else "")})
    return rows


def run_tts(model_id: str, variant: str, repeats: int, threads: int) -> list[dict]:
    from transformers import pipeline

    text = (BENCH_DIR / "assets" / "tts_paragraph.txt").read_text().strip()
    p = pipeline("text-to-speech", model=model_id, device="cpu", trust_remote_code=True)
    precision(p.model, variant)
    if variant == "INT8-DYNAMIC":
        p.model = int8(p.model)
    res = {}

    def f():
        res["o"] = p(text)

    t = timed(f, repeats)
    o = res["o"]
    secs = o["audio"].shape[-1] / o["sampling_rate"]
    return [{"test": f"rtf_{len(text)}char_en", "metric": "rtf", "vals": [v / secs for v in t],
             "note": f"audio {secs:.1f} s"}]


def run_music(model_id: str, variant: str, repeats: int, threads: int) -> list[dict]:
    from transformers import pipeline

    p = pipeline("text-to-audio", model=model_id, device="cpu", trust_remote_code=True)
    precision(p.model, variant)
    if variant == "INT8-DYNAMIC":
        int8(p.model)
    res = {}

    def f():  # ~10 s at MusicGen's 50 Hz token rate; other models use their own default length
        res["o"] = p("calm piano melody with soft strings", forward_params={"max_new_tokens": 500})

    try:
        t = timed(f, repeats)
    except (TypeError, ValueError):
        def f():  # noqa: F811 - models without max_new_tokens
            res["o"] = p("calm piano melody with soft strings")
        t = timed(f, repeats)
    o = res["o"]
    secs = o["audio"].shape[-1] / o["sampling_rate"]
    return [{"test": "rtf_text_to_audio", "metric": "rtf", "vals": [v / secs for v in t], "note": f"audio {secs:.1f} s"}]


def run_image(model_id: str, variant: str, repeats: int, threads: int) -> list[dict]:
    import torch
    from diffusers import AutoPipelineForInpainting, AutoPipelineForText2Image

    inpaint = "inpaint" in model_id.lower()  # 9-channel UNets need an image and a mask
    p = (AutoPipelineForInpainting if inpaint else AutoPipelineForText2Image).from_pretrained(model_id, torch_dtype=torch.float32)
    p.set_progress_bar_config(disable=True)
    if variant == "INT8-DYNAMIC":
        for name in ("unet", "transformer", "text_encoder", "text_encoder_2"):
            if getattr(p, name, None) is not None:
                setattr(p, name, int8(getattr(p, name)))
    steps = 4
    kw = dict(prompt="a red bicycle leaning against a stone wall, morning light", num_inference_steps=steps,
              height=512, width=512, guidance_scale=0.0 if "turbo" in model_id.lower() else 5.0,
              generator=torch.Generator().manual_seed(42))
    if inpaint:
        from PIL import Image

        kw |= {"image": Image.new("RGB", (512, 512), (128, 128, 128)), "mask_image": Image.new("L", (512, 512), 255),
               "strength": 1.0}
    t = timed(lambda: p(**kw), repeats)
    return [{"test": f"512x512_{steps}step", "metric": "s_per_image", "vals": t},
            {"test": "512x512_per_step", "metric": "s_per_step", "vals": [v / steps for v in t]}]


VIDEO_H = VIDEO_W = 256
VIDEO_FRAMES = 17          # 4k+1 and 8k+1: valid for Wan, CogVideoX, LTX-Video; SVD/ModelScope take any count
VIDEO_STEPS = 4
VIDEO_PROMPT = "a red bicycle leaning against a stone wall, leaves blowing in the wind, morning light"
FP32_BUDGET_GB = 10.0      # 16 GB runner: FP32 weights of one stage must stay under this


def _retry(fn, tries: int = 5, base: float = 30.0):
    """Hub calls with backoff: the shared token hits the 1000 requests / 5 min limit under load."""
    for k in range(tries):
        try:
            return fn()
        except Exception as e:  # noqa: BLE001
            msg = str(e)
            if k == tries - 1 or not any(s in msg for s in ("429", "Too Many Requests", "503", "502", "timed out", "Connection")):
                raise
            time.sleep(base * 2 ** k)


def _component_gb(model_id: str) -> tuple[dict, dict[str, float]]:
    """model_index.json and the safetensors bytes per pipeline component (one serialization)."""
    from huggingface_hub import HfApi, hf_hub_download

    idx = json.load(open(_retry(lambda: hf_hub_download(model_id, "model_index.json"))))
    info = _retry(lambda: HfApi().model_info(model_id, files_metadata=True))
    by: dict[str, list[tuple[str, int]]] = {}
    for s in info.siblings or []:
        f = s.rfilename
        if "/" in f and f.endswith((".safetensors", ".bin")):
            by.setdefault(f.split("/")[0], []).append((f, s.size or 0))
    out = {}
    for comp, fl in by.items():
        st = [x for x in fl if x[0].endswith(".safetensors")] or fl
        plain = [x for x in st if ".fp16." not in x[0] and ".fp32." not in x[0] and ".bf16." not in x[0]] or st
        out[comp] = sum(sz for _, sz in plain) / 1e9
    return idx, out


def _bytes_per_param(model_id: str, comp: str) -> float:
    """2 for half-precision checkpoints, 4 for FP32 (from the component's config torch_dtype if any)."""
    from huggingface_hub import hf_hub_download

    try:
        cfg = json.load(open(hf_hub_download(model_id, f"{comp}/config.json")))
        return 4.0 if str(cfg.get("torch_dtype", "")).lower() in ("float32", "fp32") else 2.0
    except Exception:  # noqa: BLE001
        return 2.0


def run_video(model_id: str, variant: str, repeats: int, threads: int) -> list[dict]:
    """Staged first; if the pipeline cannot be driven from precomputed embeddings (encode_prompt
    needs call-time state, or __call__ rejects the embeddings), retry in one stage."""
    import gc

    try:
        return _run_video(model_id, variant, repeats, threads, staged_ok=True)
    except Exception as e:  # noqa: BLE001
        print(f"video: staged run failed ({type(e).__name__}: {str(e)[:200]}); retrying in one stage", flush=True)
        gc.collect()
        rows = _run_video(model_id, variant, repeats, threads, staged_ok=False)
        for r in rows:
            r["note"] += f"; staged run failed ({type(e).__name__})"
        return rows


def _run_video(model_id: str, variant: str, repeats: int, threads: int, staged_ok: bool) -> list[dict]:
    """Diffusers video pipelines on CPU in two stages, so a 16 GB machine can hold models whose text
    encoder (e.g. T5-XXL / umT5-XXL) and denoiser do not fit together: (1) load only the encoders,
    encode the prompt once, free them; (2) load denoiser + VAE and time the generation from the
    embeddings. Precision per stage: FP32 when the stage's FP32 weights fit FP32_BUDGET_GB, else
    BF16 (recorded in the row). Pipelines without encode_prompt (e.g. Stable Video Diffusion,
    which encodes the input image inside __call__) load in one stage."""
    import gc
    import inspect

    import torch
    from diffusers import DiffusionPipeline
    from PIL import Image

    idx, gb = _component_gb(model_id)
    comps = [k for k, v in idx.items() if isinstance(v, list) and len(v) == 2 and v[0] is not None]
    enc = [k for k in comps if k.startswith(("text_encoder", "tokenizer"))]
    den = [k for k in comps if k not in enc]

    def fp32_gb(names):
        return sum(gb.get(c, 0) * 4 / _bytes_per_param(model_id, c) for c in names if c in gb)

    def dtype_for(names):
        return torch.float32 if fp32_gb(names) <= FP32_BUDGET_GB else torch.bfloat16

    enc_dt, den_dt = dtype_for(enc), dtype_for(den)
    gen = lambda: torch.Generator().manual_seed(42)  # noqa: E731
    image = Image.new("RGB", (VIDEO_W, VIDEO_H))
    image.putdata([(x % 256, (x // VIDEO_W) % 256, 128) for x in range(VIDEO_W * VIDEO_H)])
    notes = [f"encoders {sum(gb.get(c, 0) for c in enc):.1f} GB on disk, denoiser+VAE {sum(gb.get(c, 0) for c in den):.1f} GB"]

    kw_embeds, t_enc, staged = {}, None, False
    if enc and staged_ok:
        p1 = _retry(lambda: DiffusionPipeline.from_pretrained(model_id, torch_dtype=enc_dt, **{c: None for c in den}))
        sig = inspect.signature(p1.encode_prompt).parameters if hasattr(p1, "encode_prompt") else {}
        if sig:
            args = {"prompt": VIDEO_PROMPT, "negative_prompt": "", "do_classifier_free_guidance": True,
                    "device": torch.device("cpu"), "num_videos_per_prompt": 1, "num_images_per_prompt": 1}
            args = {k: v for k, v in args.items() if k in sig}
            t0 = time.perf_counter()
            with torch.no_grad():
                out = p1.encode_prompt(**args)
            t_enc = time.perf_counter() - t0
            out = out if isinstance(out, tuple) else (out,)
            names = (["prompt_embeds", "negative_prompt_embeds"] if len(out) == 2 else
                     ["prompt_embeds", "prompt_attention_mask", "negative_prompt_embeds",
                      "negative_prompt_attention_mask"] if len(out) == 4 else [])
            kw_embeds = {n: o for n, o in zip(names, out) if o is not None}
            staged = bool(kw_embeds)
        del p1
        gc.collect()
    if staged:
        p = _retry(lambda: DiffusionPipeline.from_pretrained(model_id, torch_dtype=den_dt, **{c: None for c in enc}))
        call = inspect.signature(p.__call__).parameters
        if not all(k in call for k in kw_embeds):
            raise RuntimeError(f"pipeline {type(p).__name__} does not take {sorted(kw_embeds)}")
        kw_embeds = {k: v.to(den_dt) if v.is_floating_point() else v for k, v in kw_embeds.items()}
        kw = dict(kw_embeds)
        # some pipelines default negative_prompt to "" and refuse it next to negative_prompt_embeds
        kw |= {k: None for k in ("prompt", "negative_prompt") if k in call}
        notes.append(f"staged: encode {t_enc:.1f} s ({str(enc_dt).split('.')[-1]}), not in s/video")
    else:
        dt = torch.float32 if fp32_gb(comps) <= FP32_BUDGET_GB else torch.bfloat16
        enc_dt = den_dt = dt
        p = _retry(lambda: DiffusionPipeline.from_pretrained(model_id, torch_dtype=dt))
        call = inspect.signature(p.__call__).parameters
        kw = {"prompt": VIDEO_PROMPT} if "prompt" in call else {}
        notes.append("one stage")
    p.set_progress_bar_config(disable=True)
    if "image" in call:
        kw["image"] = image
    kw |= {k: v for k, v in dict(height=VIDEO_H, width=VIDEO_W, num_frames=VIDEO_FRAMES,
                                  num_inference_steps=VIDEO_STEPS, output_type="np").items() if k in call}
    if "decode_chunk_size" in call:
        kw["decode_chunk_size"] = 4
    if variant == "INT8-DYNAMIC":
        for name in ("unet", "transformer"):
            if getattr(p, name, None) is not None:
                setattr(p, name, int8(getattr(p, name)))
    prec = "FP32" if den_dt == torch.float32 else "BF16"
    with torch.no_grad():
        # warm-up at 2 steps (1 step leaves some flow-matching schedulers with an empty sigma list)
        p(**(kw | {"num_inference_steps": 2}), generator=gen())
        t = timed(lambda: p(**kw, generator=gen()), repeats, warmup=0)
    test = f"{VIDEO_H}x{VIDEO_W}x{VIDEO_FRAMES}f_{VIDEO_STEPS}step"
    note = "; ".join(notes + [f"denoiser+VAE {prec}"])
    return [{"test": test, "metric": "s_per_video", "vals": t, "note": note, "quant": prec},
            {"test": f"{VIDEO_H}x{VIDEO_W}x{VIDEO_FRAMES}f_per_step", "metric": "s_per_step",
             "vals": [v / VIDEO_STEPS for v in t], "note": note, "quant": prec}]


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    add_common_args(ap)
    ap.add_argument("--task", required=True, choices=["embed", "rerank", "vision", "asr", "tts", "image", "music", "video"])
    ap.add_argument("--model-id", required=True, help="HF repo of the original weights")
    ap.add_argument("--variants", default="FP32,INT8-DYNAMIC")
    ap.add_argument("--quality", action="store_true")
    ap.add_argument("--audio", default="")
    ap.add_argument("--quality-refs", default="")
    ap.add_argument("--params-b", type=float, default=0.0)
    a = ap.parse_args()

    import torch
    from importlib import metadata

    threads = os.cpu_count() or 1
    torch.set_num_threads(threads)
    info = sysinfo()
    print("sysinfo", json.dumps(info), flush=True)
    lib = {"embed": "sentence-transformers", "rerank": "sentence-transformers", "image": "diffusers", "video": "diffusers"}.get(a.task, "transformers")
    sink = CsvSink(a.out)
    base = base_row(a, info, None) | {
        "task": a.task, "backend": f"pytorch_cpu ({lib})",
        "backend_version": f"torch {torch.__version__}, {lib} {metadata.version(lib)}",
        "threads": threads, "n_gpu_layers": 0, "model_id": a.model_id, "variant_repo": a.model_id,
        "variant_file": "", "params_b": a.params_b, "context_depth": ""}
    for v in a.variants.split(","):
        row = base | {"quant": v}
        if a.task != "video" and a.params_b * 4 > 11:  # video: run_video picks precision per loading stage; FP32 weights (INT8-dynamic also loads FP32 first) vs 16 GB RAM / 14 GB disk
            sink.write(row | {"test": "all", "status": "skipped",
                              "notes": f"{a.params_b} B params = {a.params_b * 4:.0f} GB in FP32, over the 11 GB budget of a 16 GB runner"})
            continue
        LOADED.clear()
        try:
            if a.task == "embed":
                rows = run_embed(a.model_id, v, a.repeats, a.quality and v != "AS-STORED", threads)
            elif a.task == "rerank":
                rows = run_rerank(a.model_id, v, a.repeats, threads)
            elif a.task == "vision":
                rows = run_vision(a.model_id, v, a.repeats, threads)
            elif a.task == "asr":
                rows = run_asr(a.model_id, v, a.repeats, threads, a.audio, a.quality_refs if a.quality and v != "AS-STORED" else "")
            elif a.task == "tts":
                rows = run_tts(a.model_id, v, a.repeats, threads)
            elif a.task == "music":
                rows = run_music(a.model_id, v, a.repeats, threads)
            elif a.task == "video":
                rows = run_video(a.model_id, v, a.repeats, threads)
            else:
                rows = run_image(a.model_id, v, a.repeats, threads)
            for r in rows:
                if "error" in r:
                    sink.write(row | {"test": r["test"], "metric": r["metric"], "status": "failed",
                                      "notes": r["error"].replace("\n", " ")})
                    continue
                mean, std = stats(r["vals"])
                sink.write(row | ({"quant": r["quant"]} if r.get("quant") else {}) | {"test": r["test"], "metric": r["metric"], "value_mean": round(mean, 4),
                                  "value_std": round(std, 4), "n_repeats": len(r["vals"]),
                                  "values_raw": ";".join(f"{x:.4f}" for x in r["vals"]), "status": "ok",
                                  "notes": "; ".join(x for x in (r.get("note", ""), f"loaded dtype {LOADED['dtype']}" if LOADED else "") if x)})
        except Exception as e:  # noqa: BLE001
            cause = e.__cause__ or e.__context__  # transformers' lazy-import errors hide the real one here
            why = f"{type(e).__name__}: {str(e)[:200]}" + (f" | cause {type(cause).__name__}: {str(cause)[:200]}" if cause else "")
            sink.write(row | {"test": "all", "status": "failed", "notes": why.replace("\n", " ")})
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
