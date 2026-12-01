"""ASR quality: corpus WER on the fixed LibriSpeech test-clean subset (prepare.py asr).

Greedy decoding, English, no LM, CPU fp32 (and the torch INT8-dynamic variant when the
model's catalog record has one). Whisper English normalizer on both sides.
  python -m quality.run_asr --model-id openai/whisper-tiny --handler hf_whisper --data qdata --out r.json
"""
from __future__ import annotations

import argparse
import time
from pathlib import Path

from quality.common import Result, bootstrap_ci, env_versions, int8_dynamic, load_manifest, torch_setup
from quality.textnorm import corpus_wer, word_errors

CANON = "librispeech_test_clean;n={n};seed={seed};greedy;whisper_en_norm"


def load_audio(p: Path):
    import numpy as np
    import soundfile as sf

    a, sr = sf.read(p, dtype="float32")
    if a.ndim > 1:
        a = a.mean(axis=1)
    assert sr == 16000, f"{p}: {sr} Hz"
    return np.ascontiguousarray(a)


def transcriber(handler: str, model_id: str, int8: bool, english_only: bool):
    torch = torch_setup()
    if handler in ("hf_whisper", "hf_ctc"):
        from transformers import pipeline

        pipe = pipeline("automatic-speech-recognition", model=model_id, device="cpu", torch_dtype=torch.float32)
        if int8:
            pipe.model = int8_dynamic(pipe.model)
        gk = {}
        if handler == "hf_whisper":
            gk = {"num_beams": 1, "do_sample": False}
            if not english_only:
                gk |= {"language": "en", "task": "transcribe"}

        def run(a):
            with torch.inference_mode():
                kw = {"chunk_length_s": 30} if len(a) > 30 * 16000 else {}  # only the few >30 s utterances
                out = pipe({"raw": a, "sampling_rate": 16000}, **kw, **({"generate_kwargs": gk} if gk else {}))
            return out["text"]
        return run
    if handler == "faster_whisper":
        from faster_whisper import WhisperModel

        m = WhisperModel(model_id, device="cpu", compute_type="int8" if int8 else "float32")

        def run(a):
            segs, _ = m.transcribe(a, language="en", beam_size=1, best_of=1, temperature=0.0,
                                   condition_on_previous_text=False, vad_filter=False, without_timestamps=True)
            return " ".join(s.text for s in segs)
        return run
    if handler == "qwen_asr":
        from qwen_asr import Qwen3ASRModel

        m = Qwen3ASRModel.from_pretrained(model_id, dtype=torch.float32, device_map="cpu")

        def run(a):
            r = m.transcribe(audio=[(a, 16000)], language="English")
            return r[0].text if hasattr(r[0], "text") else str(r[0])
        return run
    if handler == "nemo":
        import tempfile

        import soundfile as sf
        from nemo.collections.asr.models import ASRModel

        m = ASRModel.from_pretrained(model_id, map_location="cpu").eval()
        if int8:
            m = int8_dynamic(m)
        tmp = Path(tempfile.mkdtemp())

        def run(a):
            f = tmp / "u.wav"
            sf.write(f, a, 16000)
            with torch.inference_mode():
                r = m.transcribe([str(f)], batch_size=1, verbose=False)
            r = r[0] if isinstance(r, tuple) else r
            x = r[0]
            return x.text if hasattr(x, "text") else str(x)
        return run
    if handler == "voxtral":
        from transformers import AutoProcessor, VoxtralForConditionalGeneration

        proc = AutoProcessor.from_pretrained(model_id)
        m = VoxtralForConditionalGeneration.from_pretrained(model_id, torch_dtype=torch.bfloat16).eval()

        def run(a):
            inp = proc.apply_transcription_request(language="en", audio=a, model_id=model_id, sampling_rate=16000,
                                                   format=["wav"], return_tensors="pt")
            inp = inp.to(dtype=torch.bfloat16) if hasattr(inp, "to") else inp
            with torch.inference_mode():
                out = m.generate(**inp, max_new_tokens=400, do_sample=False)
            return proc.batch_decode(out[:, inp.input_ids.shape[1]:], skip_special_tokens=True)[0]
        return run
    if handler == "granite_speech":
        from transformers import AutoModelForSpeechSeq2Seq, AutoProcessor

        proc = AutoProcessor.from_pretrained(model_id)
        tok = proc.tokenizer
        m = AutoModelForSpeechSeq2Seq.from_pretrained(model_id, torch_dtype=torch.bfloat16).eval()
        chat = [{"role": "system", "content": "Knowledge Cutoff Date: April 2024.\nToday's Date: April 9, 2025.\n"
                 "You are Granite, developed by IBM. You are a helpful AI assistant"},
                {"role": "user", "content": "<|audio|>can you transcribe the speech into a written format?"}]
        prompt = tok.apply_chat_template(chat, tokenize=False, add_generation_prompt=True)

        def run(a):
            inp = proc(prompt, torch.from_numpy(a)[None], device="cpu", return_tensors="pt")
            with torch.inference_mode():
                out = m.generate(**inp, max_new_tokens=400, do_sample=False, num_beams=1)
            return tok.batch_decode(out[:, inp["input_ids"].shape[1]:], skip_special_tokens=True)[0]
        return run
    raise ValueError(f"unknown handler {handler}")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--model-id", required=True)
    ap.add_argument("--handler", required=True)
    ap.add_argument("--data", default="qdata")
    ap.add_argument("--out", required=True)
    ap.add_argument("--variants", default="original", help="comma list: original,int8dyn")
    ap.add_argument("--record-ids", default="", help="comma list matching --variants")
    ap.add_argument("--english-only", action="store_true")
    ap.add_argument("--limit", type=int, default=0, help="smoke test: first N items only (not a valid row)")
    a = ap.parse_args()
    man = load_manifest(Path(a.data) / "asr")
    items = man["items"][: a.limit or None]
    canon = CANON.format(**man["spec"])
    res = Result(a.out, "asr", a.model_id)
    res.data["env"] = env_versions(["torch", "transformers", "faster-whisper", "ctranslate2", "qwen-asr"])
    variants = a.variants.split(",")
    rids = a.record_ids.split(",") if a.record_ids else [f"{a.model_id}::{v}" for v in variants]
    audio = {it["id"]: load_audio(Path(a.data) / "asr" / it["audio"]) for it in items}
    for v, rid in zip(variants, rids):
        try:
            t0 = time.time()
            fn = transcriber(a.handler, a.model_id, v == "int8dyn", a.english_only)
            load_s = time.time() - t0
            pairs, hyps, t1 = [], [], time.time()
            for k, it in enumerate(items):
                h = fn(audio[it["id"]])
                hyps.append(h)
                pairs.append(word_errors(it["text"], h))
                if k % 50 == 0:
                    print(f"[{v}] {k}/{len(items)} running WER={corpus_wer(pairs):.4f}", flush=True)
            wall = time.time() - t1
            wer = corpus_wer(pairs)
            ci = bootstrap_ci(len(pairs), lambda idx: corpus_wer(pairs, idx))
            prec = "int8dyn" if v == "int8dyn" else "fp32"
            res.add(model_id=a.model_id, metric="librispeech_clean_wer", value=wer, unit="fraction",
                    higher_is_better=False, settings=f"{canon};{prec}" + (f";limit={a.limit}" if a.limit else ""),
                    n=len(pairs), ci95=ci, record_id=rid, precision=prec,
                    extra={"handler": a.handler, "load_s": round(load_s, 1), "eval_wall_s": round(wall, 1),
                           "ref_words": sum(p[1] for p in pairs)},
                    items=[{"id": it["id"], "errors": p[0], "words": p[1], "hyp": h}
                           for it, p, h in zip(items, pairs, hyps)])
            del fn
            import gc

            gc.collect()
        except Exception as e:  # noqa: BLE001 - record and continue with the next variant
            res.error(f"{a.model_id}:{v}", e)
    return 0 if res.data["rows"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
