"""Does a quantized repository (or one file in it) really hold a given model?

The Hub's `base_model:quantized:<id>` relation is declared by the uploader and is often wrong: a
quantized fine-tune, a chat model filed under its base model, another size of the family, or a repo
that also ships helper files (draft heads, vision decoders). The atlas used to take the declaration
at face value, so for example meta-llama/Llama-3.2-1B pointed to a Dolphin 3.0 file (record audit,
2026-12-22). `same_model` compares names after removing packaging words; `plausible_size` compares
the file's bits per weight with its label.
"""
from __future__ import annotations

import re
from collections import Counter

from pipeline.common import CURATED, load_yaml

# Packaging: quantization labels, methods, calibration and uploader suffixes. Removed before comparing.
PACKAGING = re.compile(
    r"(?<![a-z0-9])(?:"
    r"i1|i?mat(?:rix)?|ud|(?:i|t)?q\d"
    r"|(?:gguf|ggml|awq|gptq|gptqmodel|mlx|exl[23]|hqq|bnb|autoround|autogptq|safetensors?|marlin|torchao|openvino)"
    r"|(?:u?int|nf|fp|mxfp|nvfp)\d+|bf16|f16|f32|w\d+a\d+|w\d(?:g\d+)?|g\d+|gs\d+|\d+(?:\.\d+)?[-_ ]?(?:bits?|bpw)"
    r"|quantized|quants?|quantization|dynamic|dwq|optiq|a?sym(?:metric)?|vortex|mixed|inc|cpp|crispembed|smashed"
    r"|layerfit|onnx|kvc|litert|mtp|jang|dyn|serve|ptqr|(?:rotor|turbo|circuit)quant|patched|hf|og|orig(?:inal)?|unquantized|auto|round|merged|aio|pt|lmstudio|llamacpp"
    r")(?![a-z0-9])", re.I)
QUANT_LABEL = re.compile(r"(?<![a-z0-9])(?:i|t)?q\d(?:_(?:k|xxs|xs|nl|s|m|l|xl|h|[01]))+(?![a-z0-9])", re.I)
CHAT = {"instruct", "chat", "it"}
# Words that change nothing about which weights these are.
NEUTRAL = {"meta", "v", "the", "model", "version", "latest", "release"}
SIZE = re.compile(r"(?<![a-z0-9.])(\d+(?:\.\d+)?)([bm])(?![a-z0-9])", re.I)
HELPER_FILE = re.compile(
    r"(?<![a-z0-9])(?:mmproj|imatrix|dflash\d?|dspark|dspine\d?|eagle\d?|draft(?:er)?|speculator|medusa"
    r"|decoder|encoder|vocoder|codec|tokenizer|vae|det|detector|cls|classifier|projector|clip|lora|adapter)"
    r"(?![a-z0-9])", re.I)


def _name(repo_or_file: str) -> str:
    n = repo_or_file.split("/")[-1].lower()
    n = re.sub(r"\.(gguf|safetensors)$", "", n)
    n = re.sub(r"-\d{5}-of-\d{5}$", "", n)
    return n


def _norm_size(m: re.Match) -> str:
    v = float(m.group(1)) * (1000 if m.group(2).lower() == "b" else 1)
    return f" {v:g}m "


def tokens(name: str) -> Counter:
    """Identity words of a repo or file name: packaging removed, sizes in millions, letters and
    numbers split (so Qwen2.5 = qwen 2.5, SmolLM2 = smollm 2)."""
    n = _name(name)
    n = QUANT_LABEL.sub(" ", n)                                     # before "_" is read as a separator
    n = re.sub(r"(?<=\d)_(?=\d+(?:[bm])?(?![a-z0-9]))", ".", n)     # InternVL2_5, Qwen-1_8B, v1_1
    n = PACKAGING.sub(" ", n.replace("_", "-"))
    n = SIZE.sub(_norm_size, n)
    t = Counter(re.findall(r"\d+(?:\.\d+)?m(?![a-z0-9])|[a-z]+|\d+(?:\.\d+)?", n))
    for w in NEUTRAL:
        t.pop(w, None)
    return t


def _compact(t: Counter) -> str:
    return "".join(sorted("".join(t.elements())))


def aliases() -> dict[str, set[str]]:
    """curated/variant_aliases.yaml: repos under another name that were checked to hold the model."""
    global _ALIASES
    if _ALIASES is None:
        p = CURATED / "variant_aliases.yaml"
        rows = (load_yaml(p) or {}).get("aliases") or [] if p.exists() else []
        _ALIASES = {r["model_id"]: set(r["repos"]) for r in rows}
    return _ALIASES


_ALIASES: dict[str, set[str]] | None = None


def same_model(model_id: str, candidate: str) -> bool:
    """True when `candidate` (a quantized repo id or a file name) names `model_id` itself."""
    if candidate in aliases().get(model_id, ()):
        return True
    if _same(model_id, candidate):
        return True
    # SirSahOl and mlx-community name some conversions "<model>-chat-mlx-4bit"
    plain = re.sub(r"[-_]chat(?=[-_]mlx)", "", candidate, flags=re.I)
    return plain != candidate and _same(model_id, plain)


def _same(model_id: str, candidate: str) -> bool:
    author, name = model_id.split("/", 1) if "/" in model_id else ("", model_id)
    a = tokens(name)
    b = tokens(candidate)
    if not a:
        return False
    owner = tokens(author) + Counter(re.findall(r"[a-z]+|\d+", author.lower()))
    missing, extra = a - b, b - a
    # uploaders prefix the publisher ("bartowski/google_gemma-3-1b-it"), or drop it when the
    # original repeats it in its name ("nvidia/NVIDIA-Nemotron-..." -> "Nemotron-...")
    for w in list(extra):
        if w in owner:
            del extra[w]
    for w in list(missing):
        if w in owner:
            del missing[w]
    if not missing and not extra:
        return True
    # "<publisher>_<model>" with an older or different publisher name ("THUDM_GLM-4-9B-0414")
    cname = candidate.split("/")[-1]
    if not missing and "_" in cname and not cname.startswith("_"):
        if tokens(cname.split("_", 1)[1]) == a:
            return True
    # spelling only: same characters, split differently ("sea-lionv3" / "SEA-LION-v3")
    if missing and extra and _compact(missing) == _compact(extra):
        return True
    chat_a, chat_b = bool(CHAT & set(a)), bool(CHAT & set(b))
    if set(missing) | set(extra) <= CHAT:   # "it" vs "instruct" is a spelling; chat vs base is not
        return chat_a and chat_b
    return False


def helper_file(path: str, model_id: str) -> bool:
    """A file that is a part or an accelerator (vision projector, draft head, decoder, detector) and
    not the model; words that are in the model's own name do not count ("ettin-encoder-150m")."""
    # "mtp-<model>.gguf" is the draft head alone; "<model>-MTP.gguf" is the full model with the head included
    if re.search(r"(^|/)mtp[-_/]", path, re.I) and not re.match(r"mtp[-_]", model_id.split("/")[-1], re.I):
        return True
    own = {w.lower() for w in HELPER_FILE.findall(model_id.split("/")[-1])}
    return any(w.lower() not in own for w in HELPER_FILE.findall(path.replace("_", "-")))


def plausible_size(bits_per_weight: float | None, label_bits: float | None, text_only: bool) -> bool:
    """A quantized file's real bits per weight against its label. Small models keep some tensors at
    higher precision, so the upper bound is only FP32 plus overhead; vision and audio models ship the language part
    alone (the projector is a separate file), so their lower bound is wide too."""
    if not bits_per_weight or not label_bits:
        return True
    return (0.55 if text_only else 0.2) * label_bits <= bits_per_weight <= 33.0
