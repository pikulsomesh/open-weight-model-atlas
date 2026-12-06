"""TTS quality on 100 fixed LibriSpeech test-clean sentences (prepare.py tts):

  tts_intel_wer  intelligibility: corpus WER of a fixed ASR judge (openai/whisper-large-v3-turbo,
                 fp32, greedy, English) on the synthesized audio vs the input text.
  tts_utmos      naturalness proxy: mean UTMOS22-strong predicted MOS (SpeechMOS v1.2.0), 16 kHz.

One default voice per model (named in models.yaml); zero-shot cloning models get the same
LibriSpeech reference clip. Failed or empty syntheses count as all-deletion (WER) and MOS 1.0.
handler=human scores the original recordings: the human anchor, not an atlas row.

--mode clone (task "clone", prepare.py clone): zero-shot voice cloning, cross-sentence. Each of
40 LibriSpeech test-clean sentences is spoken in the voice of a 3-8 s prompt by the same speaker
(another utterance), as in the VALL-E / F5-TTS LibriSpeech test-clean evaluations:
  clone_wer    corpus WER of the same ASR judge on the cloned speech.
  speaker_sim  mean cosine similarity of speaker embeddings (microsoft/wavlm-base-plus-sv x-vectors)
               between the cloned speech and the prompt; the human anchor is the real recording.
"""
from __future__ import annotations

import argparse
import os
import time
from pathlib import Path

from quality.common import Result, env_versions, load_manifest, torch_setup
from quality.textnorm import word_errors

JUDGE = "openai/whisper-large-v3-turbo"
UTMOS = ("tarepan/SpeechMOS", "v1.2.0", "utmos22_strong")


def load_utmos():
    """torch.hub's GitHub-API path is rate limited (60 requests/hour per runner IP), so fetch
    the tagged source archive directly and load it as a local hub repo."""
    import tarfile
    import urllib.request

    import torch

    root = Path.home() / ".cache" / "speechmos"
    src = root / f"SpeechMOS-{UTMOS[1].lstrip('v')}"
    if not (src / "hubconf.py").exists():
        root.mkdir(parents=True, exist_ok=True)
        tgz = root / "src.tar.gz"
        urllib.request.urlretrieve(f"https://github.com/{UTMOS[0]}/archive/refs/tags/{UTMOS[1]}.tar.gz", tgz)
        with tarfile.open(tgz) as tf:
            tf.extractall(root, filter="data")
    return torch.hub.load(str(src), UTMOS[2], source="local", trust_repo=True)
CANON_WER = "librispeech_tc_sentences;n={n};seed={seed};judge=whisper-large-v3-turbo;greedy;whisper_en_norm"
TEXT_TAG = ";input=sentence_case"   # protocol v2 (2026-12-04); v1 rows fed the upper-case transcripts
CANON_MOS = "librispeech_tc_sentences;n={n};seed={seed};utmos22_strong;16k"
SV = "microsoft/wavlm-base-plus-sv"
CANON_CLONE_WER = "librispeech_tc_cross_sentence;n={n};seed={seed};judge=whisper-large-v3-turbo;greedy;whisper_en_norm"
CANON_SIM = "librispeech_tc_cross_sentence;n={n};seed={seed};wavlm-base-plus-sv;cosine_to_prompt;16k"


def synthesizer(handler: str, model_id: str, opts: dict, ref: dict):
    """Returns fn(text) -> (float32 numpy mono, sample_rate)."""
    import numpy as np

    torch = torch_setup()
    if handler == "kokoro":
        from kokoro import KPipeline

        p = KPipeline(lang_code="a", repo_id=model_id)
        voice = opts.get("voice", "af_heart")

        def run(t):
            chunks = [np.asarray(r.audio if hasattr(r, "audio") else r[2], dtype="float32") for r in p(t, voice=voice)]
            return np.concatenate(chunks), 24000
        return run
    if handler == "speecht5":
        import soundfile as sf
        from speechbrain.inference.speaker import EncoderClassifier
        from transformers import SpeechT5ForTextToSpeech, SpeechT5HifiGan, SpeechT5Processor

        proc = SpeechT5Processor.from_pretrained(model_id)
        m = SpeechT5ForTextToSpeech.from_pretrained(model_id).eval()
        voc = SpeechT5HifiGan.from_pretrained("microsoft/speecht5_hifigan").eval()
        enc = EncoderClassifier.from_hparams(source="speechbrain/spkrec-xvect-voxceleb", run_opts={"device": "cpu"})
        wav, sr = sf.read(ref["path"], dtype="float32")
        with torch.inference_mode():
            emb = torch.nn.functional.normalize(enc.encode_batch(torch.tensor(wav)[None]), dim=2).squeeze(1)

        def run(t):
            ids = proc(text=t, return_tensors="pt")["input_ids"][:, :600]
            with torch.inference_mode():
                return m.generate_speech(ids, emb, vocoder=voc).numpy(), 16000
        return run
    if handler == "kitten":
        from kittentts import KittenTTS

        m = KittenTTS(model_id)
        voice = opts.get("voice") or (getattr(m, "available_voices", None) or [None])[0]
        return lambda t: (np.asarray(m.generate(t, voice=voice) if voice else m.generate(t), dtype="float32"), 24000)
    if handler == "parler":
        from parler_tts import ParlerTTSForConditionalGeneration
        from transformers import AutoTokenizer

        # model card recipe: one tokenizer (the repo's) for description and prompt, no attention masks
        m = ParlerTTSForConditionalGeneration.from_pretrained(
            model_id, attn_implementation=opts.get("attn", "eager")).eval()
        tok = AutoTokenizer.from_pretrained(model_id)
        desc = tok(opts.get("description", "A female speaker delivers a slightly expressive and animated speech with a "
                                           "moderate speed and pitch. The recording is of very high quality, with the "
                                           "speaker's voice sounding clear and very close up."), return_tensors="pt")

        def run(t):
            torch.manual_seed(0)
            with torch.inference_mode():
                g = m.generate(input_ids=desc.input_ids, prompt_input_ids=tok(t, return_tensors="pt").input_ids)
            return g.cpu().numpy().squeeze().astype("float32"), m.config.sampling_rate
        return run
    if handler == "f5tts":
        from f5_tts.api import F5TTS

        m = F5TTS(model=opts.get("model", "F5TTS_v1_Base"), device="cpu")

        def run(t):
            wav, sr, _ = m.infer(ref_file=ref["path"], ref_text=ref["text"], gen_text=t, seed=0, show_info=lambda *x: None)
            return np.asarray(wav, dtype="float32"), sr
        return run
    if handler == "xtts":
        os.environ["COQUI_TOS_AGREED"] = "1"
        from TTS.api import TTS

        m = TTS("tts_models/multilingual/multi-dataset/xtts_v2").to("cpu")

        def run(t):
            torch.manual_seed(0)
            return np.asarray(m.tts(text=t, speaker_wav=ref["path"], language="en"), dtype="float32"), 24000
        return run
    if handler == "qwen3_tts":
        from qwen_tts import Qwen3TTSModel

        m = Qwen3TTSModel.from_pretrained(model_id, device_map="cpu", dtype=torch.float32)
        mode = opts.get("mode", "custom_voice")

        def run(t):
            torch.manual_seed(0)
            if mode == "voice_clone":
                w, sr = m.generate_voice_clone(text=t, language="English", ref_audio=ref["path"], ref_text=ref["text"])
            elif mode == "voice_design":
                w, sr = m.generate_voice_design(text=t, language="English",
                                                instruct=opts.get("instruct", "A clear, neutral adult voice at a moderate pace."))
            else:
                w, sr = m.generate_custom_voice(text=t, language="English", speaker=opts.get("speaker", "Ryan"))
            return np.asarray(w[0], dtype="float32"), sr
        return run
    if handler == "voxcpm":
        from voxcpm import VoxCPM

        m = VoxCPM.from_pretrained(model_id)
        sr = getattr(getattr(m, "tts_model", None), "sample_rate", None) or opts.get("sr", 16000)

        def run(t):
            torch.manual_seed(0)
            kw = {"prompt_wav_path": ref["path"], "prompt_text": ref["text"]} if opts.get("clone") else {}
            return np.asarray(m.generate(text=t, cfg_value=2.0, inference_timesteps=10, **kw), dtype="float32"), sr
        return run
    if handler == "chatterbox":
        from chatterbox.tts import ChatterboxTTS

        m = ChatterboxTTS.from_pretrained(device="cpu")

        def run(t):
            torch.manual_seed(0)
            kw = {"audio_prompt_path": ref["path"]} if opts.get("clone") else {}
            return m.generate(t, **kw).squeeze().numpy().astype("float32"), m.sr
        return run
    if handler == "bark":
        from transformers import AutoProcessor, BarkModel

        proc, m = AutoProcessor.from_pretrained(model_id), BarkModel.from_pretrained(model_id).eval()
        preset = opts.get("voice", "v2/en_speaker_6")

        def run(t):
            torch.manual_seed(0)
            with torch.inference_mode():
                w = m.generate(**proc(t, voice_preset=preset), do_sample=True)
            return w.squeeze().numpy().astype("float32"), m.generation_config.sample_rate
        return run
    if handler == "vits":
        from transformers import AutoTokenizer, VitsModel

        tok, m = AutoTokenizer.from_pretrained(model_id), VitsModel.from_pretrained(model_id).eval()

        def run(t):
            torch.manual_seed(0)
            with torch.inference_mode():
                w = m(**tok(t, return_tensors="pt")).waveform
            return w.squeeze().numpy().astype("float32"), m.config.sampling_rate
        return run
    if handler == "dia":
        from transformers import AutoProcessor, DiaForConditionalGeneration

        proc, m = AutoProcessor.from_pretrained(model_id), DiaForConditionalGeneration.from_pretrained(model_id).eval()

        def run(t):
            torch.manual_seed(0)
            inp = proc(text=[f"[S1] {t}"], padding=True, return_tensors="pt")
            with torch.inference_mode():
                out = m.generate(**inp, max_new_tokens=3072, guidance_scale=3.0, temperature=1.8, top_p=0.90, top_k=45)
            return np.asarray(proc.batch_decode(out)[0], dtype="float32").reshape(-1), 44100
        return run
    if handler == "kittenml":
        from kittenml import KittenTTS

        m = KittenTTS(model_id, **{k: opts[k] for k in ("backend", "weights", "device") if k in opts})
        voice = opts.get("voice")
        sr = int(getattr(m, "sample_rate", 24000))

        def run(t):
            w = m.generate(t, voice=voice) if voice else m.generate(t)
            return np.asarray(w.detach().cpu() if hasattr(w, "detach") else w, dtype="float32"), sr
        return run
    if handler == "pocket_tts":
        from pocket_tts import TTSModel

        m = TTSModel.load_model(**({"language": opts["language"]} if opts.get("language") else {}))
        state = m.get_state_for_audio_prompt(opts.get("voice", "alba"))

        def run(t):
            torch.manual_seed(0)
            return m.generate_audio(state, t).detach().cpu().numpy().astype("float32"), m.sample_rate
        return run
    if handler == "neutts":
        from neutts import NeuTTS

        m = NeuTTS(backbone_repo=model_id, backbone_device="cpu", codec_repo=opts.get("codec", "neuphonic/neucodec"),
                   codec_device="cpu", seed=0)
        codes = m.encode_reference(ref["path"])

        def run(t):
            torch.manual_seed(0)
            return np.asarray(m.infer(t, codes, ref["text"].strip()), dtype="float32"), m.sample_rate
        return run
    if handler == "soprano":
        from soprano import SopranoTTS

        m = SopranoTTS(backend="transformers", device="cpu", model_path=opts.get("model_path"))

        def run(t):
            torch.manual_seed(0)
            return m.infer(t).detach().cpu().numpy().astype("float32").reshape(-1), 32000
        return run
    raise ValueError(f"unknown handler {handler}")


def to16k(wav, sr):
    import numpy as np

    wav = np.asarray(wav, dtype="float32").reshape(-1)
    if sr == 16000 or wav.size == 0:
        return wav
    import librosa

    return librosa.resample(wav, orig_sr=sr, target_sr=16000).astype("float32")


def sentence_case(t: str) -> str:
    """LibriSpeech transcripts are upper case without punctuation. Character-level models (F5, E2, Parler,
    Bark, Dia) read that as shouting or spell it out, so every model gets the sentence in ordinary case
    with a final period (proper nouns stay lower case). The judge's normalizer ignores case and punctuation."""
    t = " ".join(t.lower().split())
    return (t[:1].upper() + t[1:] + ".") if t else t


def item_shard(spec: str) -> tuple[int, int]:
    """"k/n" -> (k, n); "" -> (1, 1). Shard k of n holds items k-1, k-1+n, ... of the fixed list."""
    if not spec:
        return 1, 1
    k, n = (int(x) for x in spec.split("/"))
    if not 1 <= k <= n:
        raise ValueError(f"bad item shard {spec}")
    return k, n


def tts_metrics(per_item: list[dict]) -> dict:
    """Corpus WER and mean UTMOS with 95% percentile-bootstrap CIs over sentences. Items must be in
    the manifest order, so a merged set of shards gives the same numbers as one unsharded job."""
    from quality.common import bootstrap_ci, mean_ci
    from quality.textnorm import corpus_wer

    pairs = [(x["errors"], x["words"]) for x in per_item]
    m_mos, mos_ci = mean_ci([x["utmos"] for x in per_item])
    return {"wer": corpus_wer(pairs), "wer_ci": bootstrap_ci(len(pairs), lambda idx: corpus_wer(pairs, idx)),
            "mos": m_mos, "mos_ci": mos_ci, "n": len(per_item)}


def tts_row_args(*, model_id: str, record_id: str, per_item: list[dict], settings_wer: str, settings_mos: str,
                 precision: str, extra: dict) -> list[dict]:
    """Keyword arguments for the two rows (Result.add / common.make_row) of one model."""
    k = tts_metrics(per_item)
    base = {"model_id": model_id, "n": k["n"], "record_id": record_id, "precision": precision, "extra": extra}
    return [base | {"metric": "tts_intel_wer", "value": k["wer"], "unit": "fraction", "higher_is_better": False,
                    "settings": settings_wer, "ci95": k["wer_ci"]},
            base | {"metric": "tts_utmos", "value": k["mos"], "unit": "mos_1_5", "higher_is_better": True,
                    "settings": settings_mos, "ci95": k["mos_ci"]}]


def clone_metrics(per_item: list[dict]) -> dict:
    from quality.common import bootstrap_ci, mean_ci
    from quality.textnorm import corpus_wer

    pairs = [(x["errors"], x["words"]) for x in per_item]
    m_sim, sim_ci = mean_ci([x["sim"] for x in per_item])
    return {"wer": corpus_wer(pairs), "wer_ci": bootstrap_ci(len(pairs), lambda idx: corpus_wer(pairs, idx)),
            "sim": m_sim, "sim_ci": sim_ci, "n": len(per_item)}


def clone_row_args(*, model_id: str, record_id: str, per_item: list[dict], settings_wer: str, settings_mos: str,
                   precision: str, extra: dict) -> list[dict]:
    """Same call shape as tts_row_args (merge.py joins shards of either); settings_mos holds the SIM string."""
    k = clone_metrics(per_item)
    base = {"model_id": model_id, "n": k["n"], "record_id": record_id, "precision": precision, "extra": extra}
    return [base | {"metric": "clone_wer", "value": k["wer"], "unit": "fraction", "higher_is_better": False,
                    "settings": settings_wer, "ci95": k["wer_ci"]},
            base | {"metric": "speaker_sim", "value": k["sim"], "unit": "cosine", "higher_is_better": True,
                    "settings": settings_mos, "ci95": k["sim_ci"]}]


def speaker_embedder():
    """x-vector speaker embeddings (WavLM base plus, fine-tuned for speaker verification)."""
    import torch
    from transformers import AutoFeatureExtractor, WavLMForXVector

    fe = AutoFeatureExtractor.from_pretrained(SV)
    m = WavLMForXVector.from_pretrained(SV).eval()

    def emb(w):
        with torch.inference_mode():
            x = fe(w, sampling_rate=16000, return_tensors="pt", padding=True)
            return torch.nn.functional.normalize(m(**x).embeddings, dim=-1)[0]
    return emb


def main() -> int:
    import numpy as np
    import soundfile as sf

    ap = argparse.ArgumentParser()
    ap.add_argument("--model-id", required=True)
    ap.add_argument("--handler", required=True)
    ap.add_argument("--data", default="qdata")
    ap.add_argument("--out", required=True)
    ap.add_argument("--opts", default="{}", help="JSON handler options (voice, speaker, mode, ...)")
    ap.add_argument("--record-ids", default="")
    ap.add_argument("--limit", type=int, default=0)
    ap.add_argument("--item-shard", default="", help="k/n: score only every n-th sentence from k-1 (slow models)")
    ap.add_argument("--keep-audio", default="", help="directory to save the 16 kHz syntheses")
    ap.add_argument("--mode", default="tts", choices=["tts", "clone"])
    a = ap.parse_args()
    import json

    clone = a.mode == "clone"
    d = Path(a.data) / a.mode
    man = load_manifest(d)
    all_items = man["items"][: a.limit or None]
    shard_k, shard_n = item_shard(a.item_shard)
    idxs = [i for i in range(len(all_items)) if i % shard_n == shard_k - 1]
    items = [all_items[i] for i in idxs]
    # LibriSpeech transcripts are upper case without punctuation; cloning models expect normal text.
    if clone:  # per-item prompt, set before each synthesis (handlers read ref at call time)
        ref = {"path": "", "text": ""}
    else:
        rt = man["reference_voice"]["text"].lower().strip()
        ref = {"path": str(d / man["reference_voice"]["audio"]), "text": rt[:1].upper() + rt[1:] + ". "}
    res = Result(a.out, a.mode, a.model_id)
    res.data["env"] = env_versions(["torch", "transformers", "kokoro", "kittentts", "kittenml", "parler-tts", "f5-tts",
                                    "coqui-tts", "qwen-tts", "voxcpm", "pocket-tts", "neutts", "soprano-tts", "librosa"])
    opts = json.loads(a.opts)
    if clone:
        opts["clone"] = True
    rid = a.record_ids or f"{a.model_id}::original"
    precision = opts.get("precision", "fp32")
    torch = torch_setup()

    # 1) synthesize
    audio, fails, t0 = {}, 0, time.time()
    try:
        if a.handler == "human":
            for it in items:
                w, sr = sf.read(d / it["human_audio"], dtype="float32")
                audio[it["id"]] = to16k(w, sr)
        else:
            fn = synthesizer(a.handler, a.model_id, opts, ref)
            load_s = time.time() - t0
            res.data["load_s"] = round(load_s, 1)
            for k, it in enumerate(items):
                if clone:
                    ref["path"] = str(d / it["prompt_audio"])
                    ref["text"] = sentence_case(it["prompt_text"]) + " "
                try:
                    w, sr = fn(sentence_case(it["text"]))
                    audio[it["id"]] = to16k(w, sr)
                except Exception as e:  # noqa: BLE001 - one bad sentence counts as a failure
                    fails += 1
                    audio[it["id"]] = np.zeros(0, dtype="float32")
                    if fails <= 3:
                        res.error(f"synth:{it['id']}", e)
                if k % 10 == 0:
                    print(f"synth {k}/{len(items)} ({time.time() - t0:.0f}s) last dur={audio[it['id']].size / 16000:.1f}s",
                          flush=True)
            del fn
    except Exception as e:  # noqa: BLE001
        res.error(f"{a.model_id}:load", e)
        return 1
    synth_s = time.time() - t0
    if fails == len(items):
        res.error(f"{a.model_id}:synth", RuntimeError("every sentence failed"))
        return 1
    if a.keep_audio:
        Path(a.keep_audio).mkdir(parents=True, exist_ok=True)
        for k, w in audio.items():
            sf.write(Path(a.keep_audio) / f"{k}.wav", w, 16000)
    import gc

    gc.collect()

    # 2) judge ASR
    from transformers import pipeline

    asr = pipeline("automatic-speech-recognition", model=JUDGE, device="cpu", torch_dtype=torch.float32)
    pairs, hyps = [], []
    for it in items:
        w = audio[it["id"]]
        h = ""
        if w.size > 1600:
            with torch.inference_mode():
                h = asr({"raw": w, "sampling_rate": 16000}, chunk_length_s=30,
                        generate_kwargs={"language": "en", "task": "transcribe", "num_beams": 1})["text"]
        hyps.append(h)
        pairs.append(word_errors(it["text"], h))
        if len(hyps) <= 3:
            print(f"judge sample {it['id']} dur={w.size / 16000:.1f}s ref={it['text'][:80]!r} hyp={h[:80]!r}", flush=True)
    del asr
    gc.collect()

    # 3) UTMOS (tts) or speaker similarity to the prompt (clone)
    mos = []
    if clone:
        emb = speaker_embedder()
        for it in items:
            w = audio[it["id"]]
            if w.size < 1600:
                mos.append(0.0)  # failed synthesis: no similarity
                continue
            pw, psr = sf.read(d / it["prompt_audio"], dtype="float32")
            mos.append(float(emb(w) @ emb(to16k(pw, psr))))
    else:
        pred = load_utmos()
        for it in items:
            w = audio[it["id"]]
            if w.size < 1600:
                mos.append(1.0)
                continue
            with torch.inference_mode():
                mos.append(float(pred(torch.from_numpy(w)[None], 16000).item()))

    spec = man["spec"]
    lim = f";limit={a.limit}" if a.limit else ""
    score_key = "sim" if clone else "utmos"
    per_item = [{"id": it["id"], "idx": i, "errors": p[0], "words": p[1], "hyp": h, score_key: round(s, 4),
                 "dur_s": round(audio[it["id"]].size / 16000, 2)}
                for i, it, p, h, s in zip(idxs, items, pairs, hyps, mos)]
    extra = {"handler": a.handler, "opts": opts, "failed_sentences": fails,
             "synth_wall_s": round(synth_s, 1), "audio_s": round(sum(x["dur_s"] for x in per_item), 1)}
    if clone:
        settings_wer = CANON_CLONE_WER.format(**spec) + TEXT_TAG + f";{precision}" + lim
        settings_mos = CANON_SIM.format(**spec) + f";{precision}" + lim
    else:
        settings_wer = CANON_WER.format(**spec) + TEXT_TAG + f";{precision}" + lim
        settings_mos = CANON_MOS.format(**spec) + TEXT_TAG + f";{precision}" + lim
    row_args = clone_row_args if clone else tts_row_args
    if a.handler == "human" and clone:
        k = clone_metrics(per_item)
        res.anchor(name="human_recordings", metric="clone_wer", value=k["wer"], ci95=k["wer_ci"], n=k["n"])
        res.anchor(name="human_recordings", metric="speaker_sim", value=k["sim"], ci95=k["sim_ci"], n=k["n"])
        res.data["items"]["_human"] = {"per_item": per_item}
        res.flush()
        return 0
    if a.handler == "human":
        k = tts_metrics(per_item)
        res.anchor(name="human_recordings", metric="tts_intel_wer", value=k["wer"], ci95=k["wer_ci"], n=k["n"])
        res.anchor(name="human_recordings", metric="tts_utmos", value=k["mos"], ci95=k["mos_ci"], n=k["n"])
        res.data["items"]["_human"] = {"per_item": per_item}
        res.flush()
        return 0
    if shard_n > 1:
        # rows only once every shard is in: quality/merge.py joins them (same CIs as one job)
        res.partial(model_id=a.model_id, record_id=rid, shard=shard_k, n_shards=shard_n, n_total=len(all_items), mode=a.mode,
                    settings_wer=settings_wer, settings_mos=settings_mos, precision=precision, extra=extra,
                    per_item=per_item, machine_id=res.data["machine_id"], run_url=res.data["run_url"],
                    measured_by="project" if os.environ.get("GITHUB_ACTIONS") == "true" else "community")
        print(f"shard {shard_k}/{shard_n}: n={len(per_item)}", flush=True)
        return 0
    for kw in row_args(model_id=a.model_id, record_id=rid, per_item=per_item, settings_wer=settings_wer,
                       settings_mos=settings_mos, precision=precision, extra=extra):
        res.add(**kw, items=per_item if kw["metric"] in ("tts_intel_wer", "clone_wer") else None)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
