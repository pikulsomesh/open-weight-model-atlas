"""Turn bench/catalog.json entries into quality jobs with name/metadata rules, so new catalog
models get measured without hand curation. quality/models.yaml entries always win (same
model_id); anything a rule cannot place is skipped and listed in the plan log.

Rules are deliberately conservative: an unknown architecture is skipped, never guessed.
Language filter: a model whose Hub card lists languages without English is skipped for the
English test sets (ASR, TTS, reranking)."""
from __future__ import annotations

import json
import re
import time
from pathlib import Path

SUB = {"speech.asr": "asr", "speech.tts": "tts", "retrieval.reranking": "rerank",
       "vision.segmentation": "seg", "imagegen.t2i": "t2i"}
INT8_OK = {"hf_whisper", "hf_ctc", "crossencoder", "qwen3_reranker", "semantic", "mask2former", "sam", "sam2", "samhq"}
FEW_STEP = re.compile(r"turbo|lightning|lcm|schnell|hyper|flash", re.I)


def hub_meta(ids: list[str]) -> dict:
    """language list + library per repo, best effort (rate-limit aware)."""
    from huggingface_hub import HfApi

    api, out = HfApi(), {}
    for mid in ids:
        for i in range(4):
            try:
                info = api.model_info(mid)
                card = info.card_data.to_dict() if info.card_data else {}
                lang = card.get("language") or []
                out[mid] = {"lang": [lang] if isinstance(lang, str) else list(lang), "library": info.library_name,
                            "tags": list(info.tags or [])}
                break
            except Exception as e:  # noqa: BLE001
                if "429" in str(e):
                    time.sleep(60 * (i + 1))
                    continue
                out[mid] = {"error": str(e)[:120]}
                break
    return out


def english_ok(meta: dict) -> bool:
    lang = [str(x).lower() for x in meta.get("lang") or []]
    return not lang or "en" in lang or "english" in lang or "multilingual" in lang


def rule(task: str, mid: str, params: float, meta: dict) -> tuple[str | None, dict, str]:
    """-> (handler or None, opts, reason)."""
    n, lib = mid.lower(), (meta.get("library") or "").lower()
    if task == "asr":
        if not english_ok(meta):
            return None, {}, "card languages exclude English"
        if "faster-whisper" in n or lib == "ctranslate2":
            return "faster_whisper", {}, ""
        if "whisper" in n and lib in ("transformers", ""):
            return "hf_whisper", {}, ""
        if lib == "nemo" and re.search(r"parakeet|canary|fastconformer|conformer", n):
            return "nemo", {}, ""
        if re.search(r"wav2vec2|hubert|data2vec|wavlm", n) and re.search(r"960h|librispeech|-en\b|english", n):
            return "hf_ctc", {}, ""
        return None, {}, "no ASR rule"
    if task == "rerank":
        if not english_ok(meta):
            return None, {}, "card languages exclude English"
        bf = {"dtype": "bf16"} if params and params > 2e9 else {}
        if re.search(r"-vl-|vision|multimodal|m0\b", n):
            return None, {}, "multimodal reranker"
        if "qwen3-reranker" in n:
            return "qwen3_reranker", bf, ""
        if re.search(r"mxbai-rerank-.*-v2", n):
            return "mxbai_v2", {}, ""
        if "jina-reranker-v3" in n:
            return "jina_listwise", {}, ""
        if "gemma" in n or "minicpm" in n:
            return ("bge_llm", {"dtype": "bf16"}, "") if "layerwise" not in n else (None, {}, "layerwise LLM reranker")
        if re.search(r"retriever|embedding", n) and "rerank" not in n:
            return None, {}, "embedding model without a ranking head"
        if params and params > 1.2e9:
            return None, {}, "large reranker without a known recipe"
        return "crossencoder", {}, ""
    if task == "seg":
        if re.search(r"(?<![a-z])ade", n) and re.search(r"segformer|upernet|beit|dpt|data2vec-vision", n):
            return "semantic", {}, ""
        if re.search(r"(?<![a-z])ade", n) and re.search(r"mask2former|maskformer", n):
            return "mask2former", {}, ""
        if re.search(r"sam-?hq", n):
            return "samhq", {}, ""
        if re.search(r"sam2", n):
            return "sam2", {}, ""
        if re.search(r"/sam3(?!-?lite)", n):
            return "sam3_tracker", {}, ""
        if re.search(r"/(sam-vit|slimsam)", n):
            return "sam", {}, ""
        return None, {}, "no segmentation rule (label set or prompt type not covered)"
    if task == "t2i":
        if lib and lib != "diffusers":
            return None, {}, f"library {lib}"
        if params and params > 9e9:
            return None, {}, "over 9B"
        o = {"dtype": "bf16"} if params and params > 2.0e9 and not re.search(r"xl|sdxl", n) else {}
        if FEW_STEP.search(n):
            o |= {"steps": 4, "guidance": 0.0, "scheduler": "default"}
        return "diffusers", o, ""
    if task == "tts":
        if "parler-tts" in n and english_ok(meta):
            return "parler", {}, ""
        if n.endswith("mms-tts-eng"):
            return "vits", {}, ""
        if n.startswith("suno/bark"):
            return "bark", {}, ""
        return None, {}, "TTS needs a curated handler"
    return None, {}, "task"


def slug(mid: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", mid.lower()).strip("-")[:60]


def expand(catalog: Path, curated: dict, online: bool = True) -> tuple[dict[str, list], list[dict]]:
    cat = json.loads(Path(catalog).read_text())
    have = {m["model_id"] for t in SUB.values() for m in curated.get(t) or []}
    excluded = {e["model_id"] for v in (curated.get("excluded") or {}).values() for e in v}
    cands = [m for m in cat["models"] if m["sub_area"] in SUB and m["model_id"] not in have
             and m["model_id"] not in excluded]
    meta = hub_meta([m["model_id"] for m in cands]) if online else {}
    add, skipped, used = {t: [] for t in SUB.values()}, [], {m["id"] for t in SUB.values() for m in curated.get(t) or []}
    caps = (curated.get("defaults") or {}).get("auto_cap", {})
    for m in sorted(cands, key=lambda x: -(x.get("hf_downloads") or 0)):
        task = SUB[m["sub_area"]]
        if len(add[task]) >= int(caps.get(task, 10**6)):
            skipped.append({"model_id": m["model_id"], "task": task, "reason": "over the auto cap for this task"})
            continue
        h, opts, why = rule(task, m["model_id"], m.get("params_total") or 0, meta.get(m["model_id"], {}))
        if not h:
            skipped.append({"model_id": m["model_id"], "task": task, "reason": why})
            continue
        orig = [v for v in m["variants"] if v.get("quant_method") == "none"]
        i8 = [v for v in m["variants"] if v.get("quant_method") == "torch_dynamic"]
        sid = slug(m["model_id"])
        while sid in used:
            sid += "-x"
        used.add(sid)
        e = {"id": sid, "model_id": m["model_id"], "handler": h,
             "record_id": orig[0]["record_id"] if orig else f"{m['model_id']}::original", "auto": True}
        if i8 and h in INT8_OK and not opts.get("dtype"):
            e["int8_record_id"] = i8[0]["record_id"]
        if opts:
            e["opts"] = opts
        add[task].append(e)
    return add, skipped
