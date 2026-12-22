"""Build record skeletons: area/sub-area, family, license tier, memory and compute fit.

Inputs : raw/models.parquet, raw/variants.parquet, config/{taxonomy,license_rules,
         compute_tiers,pipeline}.yaml, curated/{license_audit,model_overrides}.yaml
Output : raw/records_base.json (one dict per model x variant, not yet scored)

License precedence (03_license_tiers.md): curated/license_audit.yaml (by family, always
wins) > config/license_rules.yaml > defaults (tier E). Strict policy edge cases add a
license_treatment_note (shown as an asterisk on the site).
Memory (02_schema.md) is PREDICTED; fit uses compute_tiers.yaml usable_mem_gb when set,
else the ASSUMPTION fallback in config/pipeline.yaml.
"""
from __future__ import annotations

import fnmatch
import gzip
import json
import re
from collections import Counter

import pandas as pd

from pipeline.common import (CURATED, RAW, edge_cfg, load_config, load_yaml, log, none_nan, size_band, slug,
                             sub_areas, write_json)
from pipeline.license_lineage import Lineage
from pipeline import whole_size
from pipeline.variant_match import helper_file, plausible_size, same_model

# Model types (a Hub tag) that always read images. Their cards often carry the text-generation task
# tag, which listed LLaVA, VILA and Idefics as chat models, where their image scores do not count.
VISION_TYPES = {"llava", "llava_qwen2", "llava-qwen2", "llava_llama", "idefics", "h2ovl_chat", "cogvlm2",
                "maira2", "hyperclovax_vlm", "detikzify", "penguinvl_qwen3", "qwen2_vl", "qwen2_5_vl",
                "qwen3_vl", "mllama", "internvl_chat"}

PRIMARY_BY_TAG = {
    "text-generation": "text.chat", "text2text-generation": "text.chat",
    "summarization": "text.summarization",
    "image-text-to-text": "vision.vqa", "visual-question-answering": "vision.vqa",
    "image-to-text": "vision.ocr_document", "document-question-answering": "vision.ocr_document",
    "automatic-speech-recognition": "speech.asr", "text-to-speech": "speech.tts",
    "audio-to-audio": "speech.s2s", "any-to-any": "multimodal.generalist",
    "video-text-to-text": "video.understanding",
    "text-to-video": "video.t2v", "image-to-video": "video.i2v",
    "audio-text-to-text": "audio.understanding", "audio-classification": "audio.understanding",
    "text-to-audio": "audio.music_gen",
    "text-to-image": "imagegen.t2i", "image-to-image": "imagegen.editing",
    "feature-extraction": "retrieval.embeddings", "sentence-similarity": "retrieval.embeddings",
    "text-ranking": "retrieval.reranking", "text-classification": "retrieval.reranking",
    "image-classification": "vision.classification_detection",
    "object-detection": "vision.classification_detection",
    "zero-shot-object-detection": "vision.classification_detection",
    "image-segmentation": "vision.segmentation", "mask-generation": "vision.segmentation",
}
SPEED_UNIT = {"text": "gen_tok_s", "vision": "gen_tok_s", "speech": "rtfx",
              "image_generation": "s_per_image", "retrieval": None, "multimodal": None,
              "video": "s_per_video", "audio": None}
# sub-area overrides of SPEED_UNIT (text-out models in otherwise non-text areas)
SPEED_UNIT_BY_SA = {"video.understanding": "gen_tok_s", "multimodal.generalist": "gen_tok_s",
                    "audio.understanding": None, "audio.music_gen": None,
                    "vision.classification_detection": None, "vision.segmentation": None}
# areas whose safetensors models the speed harness also runs with torch dynamic INT8
INT8_DYNAMIC_AREAS = {"retrieval", "speech", "vision"}
KV_TAGS = {"text-generation", "text2text-generation", "summarization", "image-text-to-text",
           "visual-question-answering", "any-to-any", "video-text-to-text", "audio-text-to-text"}
TEXT_EMBED_HINTS = ("sentence-transformers", "text-embeddings-inference", "mteb", "embed",
                    "bge", "e5", "gte", "minilm", "mpnet", "nomic", "jina", "arctic")
SIZE_STOP = re.compile(r"^(\d+(\.\d+)?[bmk]|a\d+(\.\d+)?b|\d+x\d+(\.\d+)?b)$", re.I)
VARIANT_WORDS = {"instruct", "chat", "it", "base", "hf", "sft", "dpo", "preview", "thinking",
                 "reasoning", "fp8", "bf16", "gguf", "awq", "gptq", "mlx", "pt", "v0", "latest"}


NAME_SIZE = re.compile(r"(?<![A-Za-z0-9.])(\d+(?:\.\d+)?)([BbMm])(?![A-Za-z0-9])")


RESTRICTED_PARENT = re.compile(r"(^|[^a-z])(llama|gemma)|functiongemma", re.I)   # not TinyLlama / VideoLLaMA
NEW_GEMMA = re.compile(r"gemma-?4", re.I)   # Gemma 4 is Apache-2.0


def name_params(model_id: str) -> float | None:
    """Largest size token in the repo name ("Hermes-4-14B" -> 1.4e10, "SmolLM2-360M" -> 3.6e8);
    MoE active-size tokens ("A3B") and "8x7B"-style products are ignored (None)."""
    name = model_id.split("/")[-1]
    name = re.sub(r"(?<![A-Za-z0-9.])([01])_(\d+[BbMm])(?![A-Za-z0-9])", r"\1.\2", name)   # Qwen-1_8B = 1.8B
    if re.search(r"\d+x\d+(\.\d+)?[Bb]", name):
        return None
    vals = [float(n) * (1e9 if u in "Bb" else 1e6) for n, u in NAME_SIZE.findall(name)]
    return max(vals) if vals else None


MAX_BYTES_PER_PARAM = 8.0   # fp32 is 4; twice that allows a second copy or a bundled encoder


PACKED = re.compile(r"(?<![a-z0-9])exl[23](?![a-z0-9])", re.I)


def hub_params(total: float | None, by_dtype: dict) -> float | None:
    """The Hub's parameter count: `total`, or the sum over tensor types when `total` covers a fraction of it
    (NousResearch/Hermes-4-14B: total 0.0004B, tensors 14.8B; 17 such models on 2026-12-22)."""
    n = sum(v for v in by_dtype.values() if v) if by_dtype else 0
    return n if n and (not total or total < 0.5 * n) else total


def settle_params(mid: str, published: float | None, wbytes: float | None, pipeline: bool = False) -> tuple[float | None, bool, str | None]:
    """(parameters, predicted?, note). The Hub's safetensors count, unless the weight files or the name
    contradict it; without a count, weight bytes / 2 (fp16), or the size in the name.

    Hub counts can cover one small file of a repo (InternVL3_5-GPT-OSS-20B: 0.39B for 42 GB) or a packed
    tensor format; file sizes are twice as large in FP32. The name breaks the
    tie only where it explains the files better; a name larger than the files is not trusted, because
    drafts, adapters and distilled models carry the size of their base model. EXL2/EXL3 files are the
    exception: their tensors are packed, so the count is far too low and the name is right. `pipeline`: an
    image or video pipeline, whose files rightly hold much more than the counted denoiser."""
    nb = name_params(mid)
    if published:
        if nb and nb > 1.3 * published and PACKED.search(mid):
            return nb, True, "Parameter count PREDICTED from the size in the model name (the file packs several weights per number)."
        if wbytes and wbytes / published > MAX_BYTES_PER_PARAM:
            named = nb if nb and nb > 2 * published and 0.3 <= wbytes / nb <= MAX_BYTES_PER_PARAM else None
            if named or wbytes / published > (1000 if pipeline else 20):
                return (named or wbytes / 2, True,
                        f"Hub metadata reported {published:,.0f} parameters (implausible); PREDICTED from "
                        + ("the size in the model name." if named else "weight-file bytes."))
        elif not wbytes and nb and nb > 100 * published:
            return nb, True, (f"Hub metadata reported {published:,.0f} parameters (implausible); "
                              "PREDICTED from the size in the model name.")
        return published, False, None
    if wbytes:
        est = wbytes / 2
        # one fp32 copy is 2x the fp16 estimate. Other ratios are left alone: a name can give the active
        # parameters only (MolmoE-1B: 7.2B in total)
        if nb and 1.7 * nb < est <= 2.6 * nb:
            return nb, True, ("Parameter count PREDICTED from the size in the model name "
                              "(the weight files are twice as large, as FP32 files are).")
        return est, True, None
    if nb:
        return nb, True, ("Parameter count PREDICTED from the size in the model name "
                          "(no Hub count, no weight files).")
    return None, False, None


# The Hub stamped every repository that existed before it recorded creation times with this date.
HUB_PLACEHOLDER_DATE = "2022-03-02"


def release_date(created_at: str | None) -> str | None:
    return None if created_at == HUB_PLACEHOLDER_DATE else created_at


def family_of(model_id: str) -> str:
    """Family slug: author + name up to the first size/variant token, e.g.
    meta-llama/Llama-3.1-8B-Instruct -> meta-llama/llama-3.1; Qwen/Qwen2.5-7B -> qwen/qwen2.5."""
    author, name = model_id.split("/", 1)
    parts = re.split(r"[-_]", name)
    keep = []
    for p in parts:
        if keep and (SIZE_STOP.match(p) or p.lower() in VARIANT_WORDS):
            break
        keep.append(p)
    return f"{slug(author)}/{slug('-'.join(keep) or name)}"


def is_native_low_bit(mid: str, tags: list[str]) -> tuple[str | None, float | None]:
    t = " ".join(tags).lower() + " " + mid.lower()
    if "bitnet" in t or "1.58" in t or "b1.58" in t or "ternary" in t:
        return "ternary", 1.58
    if re.search(r"\bbinary\b|1-bit|1bit", t):
        return "binary", 1.0
    return None, None


class Licenser:
    def __init__(self) -> None:
        lr = load_config("license_rules.yaml")
        self.defaults = lr["defaults"]
        self.use_cases = lr["tier_use_case_defaults"]
        self.rules = {r["id"].lower(): r for r in lr["rules"]}
        self.edge = lr.get("edge_cases", {})
        audit = load_yaml(CURATED / "license_audit.yaml") or {}
        self.curated = {f["family"]: f for f in audit.get("families") or []}
        self.texts = audit.get("licenses") or {}
        # Custom licenses the Hub tags "other": the card's license_name says which one (exact spelling).
        self.names = {str(n).lower(): lid for lid, ns in (lr.get("license_names") or {}).items() for n in ns}
        # Optional per-entry repo patterns (fnmatch, case-insensitive), e.g. "meta-llama/llama-3.1-*",
        # so third-party fine-tunes/re-uploads can be tied to an audited family explicitly.
        self.patterns = [(p.lower(), f) for f in audit.get("families") or []
                         for p in (f.get("repo_id_patterns") or [])]

    def lookup(self, family: str, model_id: str | None) -> dict | None:
        """repo_id_patterns first (longest matching pattern wins), so a size-specific entry such
        as "Qwen/Qwen2.5-3B*" beats the family-level entry; then the exact family key."""
        if model_id:
            mid = model_id.lower()
            hits = [(len(pat), pat, f) for pat, f in self.patterns if fnmatch.fnmatch(mid, pat)]
            if hits:
                return max(hits, key=lambda h: (h[0], h[1]))[2]
        return self.curated.get(family)

    def audited(self, lid: str, decision: str, note: str | None = None) -> dict:
        """License fields from an audited license text (curated/license_audit/licenses.yaml)."""
        t = self.texts[lid]
        return {"license_id": t["license_id"], "license_name": t["license_name"], "license_tier": t["tier"],
                "license_conditions": sorted({c["type"] for c in t.get("conditions") or []}),
                "license_use_cases": t["use_cases"], "license_decision": decision,
                "license_treatment_note": note or t.get("treatment_note"), "license_url": t["license_url"]}

    def classify(self, family: str, tag: str | None, model_id: str | None = None, name: str | None = None) -> dict:
        c = self.lookup(family, model_id)
        if c:
            conds = [x["type"] if isinstance(x, dict) else x for x in c.get("conditions", [])]
            return {"license_id": c.get("license_id") or tag or f"LicenseRef-{slug(c['license_name'])}",
                    "license_name": c.get("license_name"), "license_tier": c["tier"], "license_conditions": sorted(set(conds)),
                    "license_use_cases": c.get("use_cases") or self.use_cases[c["tier"]],
                    "license_decision": "curated",
                    "license_treatment_note": c.get("treatment_note") or (
                        f"* Open question: {c['open_question']}" if c.get("open_question") else None),
                    "license_url": c.get("license_url")}
        lid = self.names.get((name or "").strip().lower()) if (tag or "other").lower() == "other" else None
        if lid:
            return self.audited(lid, "rule")
        rule = self.rules.get((tag or "").lower()) if tag else None
        if rule and rule.get("audited_license"):
            return self.audited(rule["audited_license"], "rule")
        if rule:
            tier = rule["tier"]
            note = rule.get("treatment_note")
            if tier == "E" and rule.get("expected_tier"):
                note = (f"* Held at E until the curated audit quotes the clauses "
                        f"(expected {rule['expected_tier']}).")
            return {"license_id": rule.get("spdx") or tag, "license_tier": tier,
                    "license_conditions": sorted(set(rule.get("conditions", []))),
                    "license_use_cases": self.use_cases[tier], "license_decision": "rule",
                    "license_treatment_note": note, "license_url": None}
        d = self.defaults["missing" if not tag else "unknown"]
        return {"license_id": tag or "LicenseRef-unknown", "license_tier": d["tier"],
                "license_conditions": d.get("conditions", []),
                "license_use_cases": self.use_cases[d["tier"]], "license_decision": "default_e",
                "license_treatment_note": None, "license_url": None}


PARENT_RELATIONS = ("finetune", "merge", "adapter", "quantized")


def known_licenses(mdf: pd.DataFrame, overrides: dict) -> dict[str, dict]:
    """License tag, license name and declared base models of every ingested model, and of the parents outside
    the catalog that tools/license_scan.py read."""
    out = {}
    for path in [CURATED.parent / "data" / "license_scan" / "scan.jsonl.gz"]:
        if path.exists():
            with gzip.open(path, "rt") as f:
                for r in map(json.loads, f):
                    tag = r.get("license")
                    out[r["model_id"]] = {"family": family_of(r["model_id"]), "name": r.get("license_name"),
                                          "tag": (tag[0] if isinstance(tag, list) and tag else tag) or None,
                                          "bases": [b for b in r.get("base_model") or [] if "/" in b]}
    for _, m in mdf.iterrows():
        mid = m["model_id"]
        ov = overrides.get(mid, {}).get("set", {})
        bm = json.loads(m["base_models"] or "{}")
        bases = [ov["base_model"]] if ov.get("base_model") else []
        bases += [b for rel in PARENT_RELATIONS for b in bm.get(rel, []) if b not in bases and "/" in b]
        out[mid] = {"family": ov.get("family") or family_of(mid), "tag": m["license"], "name": m.get("license_name"),
                    "bases": bases}
    return out


# ---- tasks the Hub's pipeline tag gets wrong or can not express (2026-12-22). Names only, and only
# patterns that name the task or a family documented to do it; one-offs go to model_overrides.yaml.
TTS_NAME = re.compile(r"tts|voxcpm|fastspeech", re.I)
ASR_NAME = re.compile(r"-asr\b|transcribe", re.I)
RERANK_NAME = re.compile(r"rerank", re.I)
CODER_NAME = re.compile(r"(?<!en)(?<!de)coder(?!-?decoder)|opencoder|codestral|codellama|codegen|codegemma|codegeex|codeninja|stable-?code"
                        r"|opencodereasoning|(?:^|[-_.])code(?:$|[-_.])", re.I)
CLONE_NAME = re.compile(r"xtts|\bf5\b|f5-?tts|indicf5|cosyvoice[23]|voxcpm|zonos|chatterbox|index-?tts|fish-speech"
                        r"|spark-tts|higgs-(?:audio|tts)|\bdia\d?-|llasa|neutts|vibevoice-(?:1\.5b|7b|large)"
                        r"|qwen3-tts-12hz-[\d.]+b-base", re.I)


def task_from_name(mid: str, sa: str) -> str:
    """Primary task when the repo's own name contradicts the one its Hub tag maps to."""
    name = mid.split("/")[-1]
    if sa == "audio.music_gen" and TTS_NAME.search(name):
        return "speech.tts"               # speech synthesizers tagged text-to-audio
    if sa == "audio.understanding" and ASR_NAME.search(name):
        return "speech.asr"
    if sa in ("vision.vqa", "retrieval.embeddings") and RERANK_NAME.search(name):
        return "retrieval.reranking"
    return sa


def extra_tasks(mid: str, sa: str) -> list[str]:
    """Second tasks the Hub has no tag for: coding, voice cloning."""
    name = mid.split("/")[-1]
    out = []
    if sa in ("text.chat", "vision.vqa") and CODER_NAME.search(name):
        out.append("text.coding")
    if sa == "speech.tts" and CLONE_NAME.search(name):
        out.append("speech.voice_cloning")
    return out


def usable_mem(tier: dict, fb: dict) -> float | None:
    v = (tier.get("usable_mem_gb") or {}).get("value")
    if v is not None:
        return float(v)
    c = fb["by_class"].get(tier["class"], {})
    if "share" in c:
        return tier["memory_gb"] * c["share"]
    return tier["memory_gb"] - c.get("reserve_gb", 0)


def kv_gb(kv: dict, ctx: int, bpe: int) -> float | None:
    L = kv.get("n_layers")
    if not L:
        return None
    if kv.get("kv_lora_rank"):
        per_tok = L * (kv["kv_lora_rank"] + (kv.get("qk_rope_head_dim") or 0)) * bpe
    else:
        h, d = kv.get("n_kv_heads"), kv.get("head_dim")
        if not h or not d:
            return None
        per_tok = 2 * L * h * d * bpe
    return per_tok * ctx / 1e9


MID_NOTE = ("Above the full-ladder bound: only the quantized variants that fit the 16 GB / 4-core CPU tier "
            "are in the primary set; the original weights are listed for reference.")
STAGED_NOTE = ("Above the full-ladder bound: in the primary set because it runs on the 16 GB / 4-core CPU tier when its "
               "text encoder and its denoiser are loaded one after the other (PREDICTED).")
DEMOTED_NOTE = ("Reference ceiling: no variant of this model fits the 16 GB / 4-core CPU tier at 4k context, "
                "so it gets published scores only, no variants, speed or cells.")


def prune_mid_band(records: list[dict], orig_idx: int, fit_tiers: list[str], edge_max_note: str, runs: bool = False) -> None:
    """For a 4-10B model (records[orig_idx] and the variants appended after it): keep only
    the variants that fit a fit_tiers tier. If none fits (the original included), demote the
    model to a reference ceiling: original record only, role reference, no size band."""
    orig = records[orig_idx]
    tail = records[orig_idx + 1:]
    fits = lambda r: any(r["compute_fit"].get(t) == "fits" for t in fit_tiers)
    keep = [r for r in tail if fits(r)]
    del records[orig_idx + 1:]
    if runs and not keep and not fits(orig):
        edge_max_note = STAGED_NOTE
    if keep or fits(orig) or runs:
        records.extend(keep)
        orig["notes"] = "; ".join(x for x in (orig.get("notes"), edge_max_note) if x)
        return
    orig.update(role="reference", size_band=None,
                notes="; ".join(x for x in (orig.get("notes"), DEMOTED_NOTE) if x))


ENCODER_DIRS = ("text_encoder", "image_encoder", "tokenizer")


def staged_video_mem(m, mem: dict) -> dict | None:
    """Video generation pipelines (Diffusers) run their encoders once per prompt, before denoising,
    and the speed harness loads them in two stages (encode, free, then denoiser + VAE). Peak memory is
    then the larger stage, not the sum of all components. PREDICTED like every min_mem_gb.

    The harness keeps a stage in FP32 only if its FP32 weights fit video_fp32_budget_gb and runs it
    in BF16 otherwise (bench/hf_bench.py FP32_BUDGET_GB). A stage stored in FP32 above that budget is
    therefore counted at half its bytes. Encoders that large on edge repos are T5-XXL / umT5-XXL
    checkpoints stored in FP32; the denoiser stage is halved only if its bytes per parameter say FP32."""
    raw = m.get("weights_bytes_components")
    comp = json.loads(raw) if isinstance(raw, str) and raw else {}
    if not comp:
        return None
    enc = sum(v for k, v in comp.items() if k.startswith(ENCODER_DIRS)) / 1e9
    rest = sum(v for k, v in comp.items() if not k.startswith(ENCODER_DIRS)) / 1e9
    budget = float(mem.get("video_fp32_budget_gb", 10.0))
    params_b = float(m.get("params_total") or 0) / 1e9
    cast = []
    if enc > budget:
        enc /= 2
        cast.append("encoders")
    if rest > budget and params_b and rest / params_b >= 3.5:
        rest /= 2
        cast.append("denoiser + VAE")
    oh = mem["overhead_gb"]
    peak = max(enc + oh.get("video_encode", 0.5), rest + oh.get("video", 2.0))
    note = (f"Memory PREDICTED for staged loading: encoders {enc:.1f} GB, then denoiser + VAE {rest:.1f} GB; "
            "peak is the larger stage plus overhead.")
    if cast:
        note += f" {' and '.join(cast).capitalize()} counted in BF16 (FP32 weights above {budget:g} GB, as the speed harness runs them)."
    return {"min_mem_gb": round(peak, 2), "note": note}


def main() -> int:
    tax = sub_areas()
    v1 = {k for k, v in tax.items() if v["scope"] == "v1"}
    pipe = load_config("pipeline.yaml")
    mem = pipe["memory_model"]
    ct = load_config("compute_tiers.yaml")
    tiers = [t for t in ct["tiers"] if t.get("status") != "retired"]
    ecfg = edge_cfg()
    edge_max = float(ecfg["max_params"])
    ladder_max = float(ecfg.get("full_ladder_max_params") or edge_max)
    fit_tiers = list(ecfg.get("fit_tiers") or [])
    cuda_classes = set(pipe.get("cuda_classes") or ["gpu", "gpu_node"])
    fit_frac = ct["fit_rule"]["fits_fraction"]
    fmt_ok = pipe["format_support"]
    gpu_only = set(pipe["gpu_only_quant"])
    whole = whole_size.curated_sizes()
    overrides = {o["model_id"]: o for o in (load_yaml(CURATED / "model_overrides.yaml") or {}).get("overrides") or []}
    lic = Licenser()

    mdf = none_nan(pd.read_parquet(RAW / "models.parquet"))
    vpath = RAW / "variants.parquet"
    vdf = none_nan(pd.read_parquet(vpath)) if vpath.exists() else pd.DataFrame()
    records, dropped, rejected = [], {}, []
    # repos pinned by hand hold the model whatever they are called
    pinned_repo = set((load_config("sources.yaml")["hf_inventory"]["variants"].get("gguf_repo_overrides") or {}))

    def fit_for(rec_area: str, mem_gb: float | None, fmt: str, qm: str, phone_ready: bool = False) -> dict:
        out = {}
        for t in tiers:
            cls = t["class"]
            if (fmt not in fmt_ok.get(cls, []) and not (cls == "mobile" and phone_ready)) or (qm in gpu_only and cls not in cuda_classes) \
                    or (fmt == "mlx" and cls != "apple"):
                out[t["id"]] = "no"
                continue
            if mem_gb is None:
                out[t["id"]] = "unknown"
                continue
            u = usable_mem(t, pipe["fit_fallback"])
            out[t["id"]] = "fits" if mem_gb <= fit_frac * u else ("tight" if mem_gb <= u else "no")
        return out

    lineage = Lineage(lic, family_of, known_licenses(mdf, overrides),
                      (load_yaml(CURATED / "license_lineage.yaml") or {}).get("models"),
                      (load_yaml(CURATED / "license_files.yaml") or {}).get("models"))
    for _, m in mdf.iterrows():
        mid = m["model_id"]
        tags = json.loads(m["tags"] or "[]")
        tag = m["pipeline_tag"]
        sa = PRIMARY_BY_TAG.get(tag)
        if sa == "text.chat" and VISION_TYPES & {t.lower() for t in tags}:
            sa = "vision.vqa"
        ov = overrides.get(mid, {}).get("set", {})
        sa = ov.get("sub_area", task_from_name(mid, sa) if sa else sa)
        if not sa or sa not in v1:
            dropped[mid] = f"pipeline_tag {tag} not in a v1 sub-area"
            continue
        if sa == "retrieval.embeddings" and "sub_area" not in ov:
            hay = (" ".join(tags) + " " + mid + " " + str(m["library_name"])).lower()
            if not any(h in hay for h in TEXT_EMBED_HINTS):
                dropped[mid] = "feature-extraction model without text-embedding signals"
                continue
        area = tax[sa]["area"]
        fam = ov.get("family") or family_of(mid)
        bm = json.loads(m["base_models"] or "{}")
        base = ov.get("base_model") or next((ids[0] for rel in ("finetune", "merge", "adapter")
                                             for ids in [bm.get(rel, [])] if ids), None)
        kv = json.loads(m["kv"] or "{}")
        chat_capable = bool(m["conversational"]) or bool(re.search(r"(instruct|chat|-it\b|-it-)", mid, re.I))
        is_base_ckpt = area == "text" and not chat_capable
        params = float(m["params_total"]) if pd.notna(m["params_total"]) else None
        wbytes = m["weights_bytes_files"] if pd.notna(m["weights_bytes_files"]) else m["weights_bytes_dtype"]
        params, params_est, params_fix = settle_params(
            mid, hub_params(params, json.loads(m["params_by_dtype"] or "{}")),
            float(wbytes) if pd.notna(wbytes) and wbytes else None, bool(m.get("weights_bytes_components")))
        if not params and not ov.get("params_total"):
            # 2026-12.1 fix: an unknown size can neither default to "reference" nor define a reference value
            dropped[mid] = "unknown size: no parameter count, no weight files and no size in the name"
            continue
        if ov.get("params_total"):
            # curated/model_overrides.yaml: a count taken from the model card (with its source)
            # replaces Hub metadata or a file-size estimate (e.g. repos holding fp32 + fp16 copies)
            params, params_est = float(ov["params_total"]), False
            params_fix = f"params_total from curated/model_overrides.yaml: {overrides[mid].get('reason', '')}"
        if ov.get("base_weight_bytes"):
            wbytes = (float(wbytes) if pd.notna(wbytes) and wbytes else 0.0) + float(ov["base_weight_bytes"])
        # image, video and music models: count every part the model needs (whole_size.py). `main_params` stays
        # the main network, which is what a separately published quantized file holds.
        main_params, main_est, whole_note, added, parts = params, params_est, None, (0.0, 0.0), {}
        cur = whole.get(mid)
        parts = {} if area == "text" else whole_size.component_params(
            m.get("weights_bytes_components"), float(m["params_total"]) if pd.notna(m["params_total"]) else None)
        if cur and cur["params_total"]:
            params, params_est, added = cur["params_total"], True, (cur["added_encoder_gb"], cur["added_other_gb"])
            whole_note = f"{whole_size.NOTE}: {cur['parts']}."
        elif not cur and len(parts) > 1:
            params, params_est = sum(parts.values()), True
            whole_note = f"{whole_size.NOTE}: {whole_size.parts_text(parts)}."
        params_fix = whole_note or params_fix
        role = "edge" if params and params <= edge_max else "reference"
        # above the full-ladder bound a model is edge only through a variant that fits a
        # fit_tiers tier (decided after its variants are built, below)
        mid_band = role == "edge" and params > ladder_max
        band = size_band(params) if role == "edge" else None
        act = None
        mm = re.search(r"-A(\d+(?:\.\d+)?)B\b", mid)
        if mm:
            act = float(mm.group(1)) * 1e9
        elif params and not kv.get("n_experts"):
            act = params
        low_bit, low_bits = is_native_low_bit(mid, tags)
        secondary = []
        if area == "text" and not is_base_ckpt:
            if sa != "text.summarization":
                secondary.append("text.summarization")
        if sa == "vision.vqa":
            secondary += ["vision.reasoning", "vision.ocr_document"]
        secondary += extra_tasks(mid, sa)
        secondary = [s for s in secondary if s in v1 and s != sa]
        l = dict(lineage.resolve(mid))
        license_from = l.pop("license_from", None)
        l.pop("license_name", None)
        if (not base and mid not in lineage.reviewed and l["license_decision"] == "rule" and l["license_tier"] == "A"
                and RESTRICTED_PARENT.search(mid.split("/")[-1]) and not NEW_GEMMA.search(mid.split("/")[-1])):
            # 2026-12.1 fix: the name says Llama or Gemma (both carry their own licenses) but no base
            # model is declared, so the permissive Hub tag may not be the governing license. Hold at E
            # with an asterisk until the parent license is checked (license rules: stricter reading).
            l = {**l, "license_tier": "E", "license_use_cases": lic.use_cases["E"], "license_decision": "rule",
                 "license_treatment_note": "* Name indicates a Llama or Gemma derivative but no base model is "
                                           "declared; held at E until the parent license is checked."}
        gated = str(m["gated"]).lower() not in ("false", "none", "")

        base_rec = {
            "model_id": mid, "family": fam, "base_model": base, "area": area, "sub_area": sa,
            "secondary_sub_areas": secondary, "release_date": release_date(m["created_at"]),
            "params_total": params, "params_active": act, "role": role, "size_band": band,
            "context_length": int(kv["context_length"]) if kv.get("context_length") else None,
            **{k: v for k, v in l.items() if k != "license_url"}, "license_from": license_from,
            "license_url": l["license_url"] or m["license_link"],
            "gated_access": gated,
            "speed_unit": SPEED_UNIT_BY_SA[sa] if sa in SPEED_UNIT_BY_SA else SPEED_UNIT.get(area),
            "is_base_checkpoint": is_base_ckpt, "downloads": int(m["downloads"] or 0),
            "likes": int(m["likes"] or 0), "hf_license_tag": m["license"], "kv": kv,
            "accessed": m["accessed"], "listed_under": json.loads(m["listed_under"] or "[]"),
        }

        def memory(weights_gb: float | None) -> float | None:
            if weights_gb is None:
                return None
            oh = mem["overhead_gb"].get(area, 0.5)
            if tag in KV_TAGS:
                k = kv_gb(kv, mem["kv_context_tokens"], mem["kv_bytes_per_elem"])
                if k is None:
                    return None
                return round(weights_gb + k + oh, 2)
            return round(weights_gb + oh, 2)

        # original weights
        wgb = float(wbytes) / 1e9 if pd.notna(wbytes) and wbytes else None
        oh = mem["overhead_gb"]
        stages = None   # ([(GB, parameters) per encoder], (GB, parameters) of denoiser + VAE)
        if any(added) and wgb:   # parts that another repository holds, or that the file rules left out
            stages = ([(added[0], 0)], (wgb + added[1], (main_params or 0) + added[1] / 2 * 1e9))
            wgb += sum(added)
            wbytes = wgb * 1e9
        elif parts:
            comp = json.loads(m["weights_bytes_components"])
            enc = [k for k in parts if whole_size.ENCODER.search(k)]
            stages = ([(comp[k] / 1e9, parts[k]) for k in enc],
                      (sum(comp[k] for k in parts if k not in enc) / 1e9, sum(v for k, v in parts.items() if k not in enc)))
        staged = staged_video_mem(m, mem) if area == "video" else None
        if area == "video" and any(added) and stages:
            peak = whole_size.staged_peak_gb(*stages, oh.get("video_encode", 0.5), oh.get("video", 2.0))
            staged = {"min_mem_gb": round(peak, 2),
                      "note": "Memory PREDICTED for staged loading, with the parts that other files or repositories hold."}
        # a 4-10B pipeline is edge if it runs on a fit_tiers tier in stages: FLUX.2-klein-4B, Wan2.1-T2V-1.3B
        # and LTX-Video ran this way on the 16 GB runner, although their parts do not fit together
        pipeline_runs = bool(mid_band and stages and whole_size.staged_peak_gb(
            *stages, oh.get("video_encode", 0.5), oh.get(area, 1.5)) <= max(
            (usable_mem(t, pipe["fit_fallback"]) or 0 for t in tiers if t["id"] in fit_tiers), default=0))
        st = json.loads(m["params_by_dtype"] or "{}")
        dom = max(st, key=st.get) if st else None
        bits = {"F32": 32, "F16": 16, "BF16": 16, "F8_E4M3": 8, "F8_E5M2": 8, "I8": 8, "U8": 8}.get(dom, 16)
        qm, qtype, fmt = "none", (dom or "").lower() or None, "safetensors"
        if dom and dom.startswith("F8"):
            qm = "fp8"
        if low_bit:
            qm, bits, qtype = low_bit, low_bits, f"{low_bit} (native)"
        if not st:
            fmt = "pytorch_bin" if wgb else "safetensors"
        orig_slug = slug(qtype.replace(" (native)", "") if qtype else "original").replace("(", "").replace(")", "")
        mgb = staged["min_mem_gb"] if staged else memory(wgb)
        # the Hub tags a repository that also holds converted files (ONNX, Core ML, LiteRT/TFLite, ExecuTorch)
        phone_files = sorted(set(pipe["phone_file_tags"]) & {t.lower() for t in tags})
        records.append({**base_rec,
                        "id": f"{mid}::{orig_slug}", "variant_repo_id": mid, "variant_file": None,
                        "quant_method": qm, "native_low_bit": bool(low_bit), "quant_type": qtype,
                        "quant_bits": bits,
                        # a pipeline's bytes include text encoders and VAE, its parameter count only the denoiser
                        "bits_per_weight": round(wbytes * 8 / params, 2)
                        if params and wbytes and not params_est and not m.get("weights_bytes_components") else None,
                        "format": fmt, "disk_gb": round(wgb, 3) if wgb else None, "min_mem_gb": mgb,
                        "compute_fit": fit_for(area, mgb, fmt, qm, bool(phone_files)),
                        "evidence": {k: v for k, v in {
                            "params_total": ("PREDICTED" if params_est else "PUBLISHED") if params else None,
                            "params_active": ("PREDICTED" if mm or params_est else "PUBLISHED") if act else None,
                            "disk_gb": "PUBLISHED" if wgb else None,
                            "min_mem_gb": "PREDICTED" if mgb else None,
                            "context_length": "PUBLISHED" if kv.get("context_length") else None,
                            "release_date": "PUBLISHED" if release_date(m["created_at"]) else None,
                            "license_tier": "PUBLISHED"}.items() if v},
                        "is_variant": False, "variant_license": None,
                        "notes": "; ".join(x for x in (
                            "Base (pretrained) checkpoint: listed, not scored for chat." if is_base_ckpt else None,
                            params_fix or ("Parameter count PREDICTED from weight-file bytes at 2 bytes/parameter."
                                           if params_est else None),
                            staged["note"] if staged else None,
                            "On the Hub since before March 2022; the Hub does not record the exact date."
                            if m["created_at"] == HUB_PLACEHOLDER_DATE else None,
                            f"The repository also holds phone-ready files ({', '.join(phone_files)}); phone fit assumes "
                            "they need no more memory than the original weights." if phone_files and mgb else None,
                            "Reference ceiling (above the edge bound): published scores only, no variants, speed or cells."
                            if role == "reference" else None) if x) or None})
        orig_idx = len(records) - 1
        if role == "reference":
            continue   # larger models: original weights only
        if area in INT8_DYNAMIC_AREAS and fmt == "safetensors" and qm == "none" and params:
            # PyTorch dynamic INT8 (applied at load time; measured by the speed harness).
            igb = params / 1e9  # 1 byte per weight (linear layers; PREDICTED upper bound for the rest)
            im = memory(igb)
            records.append({**records[-1], "id": f"{mid}::torch-int8-dynamic", "quant_method": "torch_dynamic",
                            "quant_type": "INT8", "quant_bits": 8, "bits_per_weight": None,
                            "disk_gb": round(wgb, 3) if wgb else None, "min_mem_gb": im,
                            # 2026-12.1 fix: int8 is applied at load time, so the original must fit first
                            "compute_fit": {t: (f if records[orig_idx]["compute_fit"].get(t) in ("fits", "tight") else "no")
                                            for t, f in fit_for(area, im, "safetensors", "torch_dynamic").items()},
                            "evidence": {**records[-1]["evidence"], "min_mem_gb": "PREDICTED"},
                            "is_variant": True, "variant_license": None,
                            "notes": "PyTorch dynamic INT8 quantization of the original weights at load time "
                                     "(torch.ao.quantization.quantize_dynamic); no separate repo."})

        if vdf.empty:
            if mid_band:
                prune_mid_band(records, orig_idx, fit_tiers, edge_max_note=MID_NOTE, runs=pipeline_runs)
            continue
        for _, v in vdf[vdf["model_id"] == mid].iterrows():
            vb = float(v["bytes"]) if pd.notna(v["bytes"]) and v["bytes"] else None
            vgb = vb / 1e9 if vb else None
            qm_v = v["quant_method"]
            qt = v["quant_type"]
            if qm_v == "gguf" and qt in ("TQ1_0", "TQ2_0"):
                qm_v = "ternary"
            vfmt = v["format"]
            vslug = slug(f"{qm_v}-{qt}")
            vm = memory(vgb)
            vl = l.copy()
            vlic = v.get("variant_license")
            if vlic and m["license"] and vlic != m["license"] and l["license_decision"] != "curated":
                note = lic.edge.get("community_repackage_license_mismatch", {}).get("treatment_note")
                vl = {**vl, "license_tier": "E", "license_use_cases": lic.use_cases["E"],
                      "license_treatment_note": note, "license_decision": "rule"}
            qb = float(v["quant_bits"]) if pd.notna(v["quant_bits"]) else None
            if not qb:
                continue
            vfile = v["variant_file"] if pd.notna(v["variant_file"]) else None
            bpw = vb * 8 / main_params if vb else None
            why = ("another model" if mid not in pinned_repo and not same_model(mid, v["variant_repo_id"])
                   else "helper file" if vfile and helper_file(vfile, mid)
                   else "size does not match its label" if not main_est
                   and not plausible_size(bpw, qb, area == "text") else None)
            if why:
                rejected.append({"model_id": mid, "variant_repo_id": v["variant_repo_id"], "file": vfile,
                                 "quant_type": qt, "bits_per_weight": bpw and round(bpw, 2), "reason": why})
                continue
            records.append({**base_rec, **{k: val for k, val in vl.items() if k != "license_url"},
                            "id": f"{mid}::{vslug}", "variant_repo_id": v["variant_repo_id"],
                            "variant_file": vfile,
                            "quant_method": qm_v, "native_low_bit": False, "quant_type": qt,
                            "quant_bits": qb,
                            "bits_per_weight": round(bpw, 2) if bpw and not main_est else None,
                            "format": vfmt, "disk_gb": round(vgb, 3) if vgb else None, "min_mem_gb": vm,
                            "compute_fit": fit_for(area, vm, vfmt, qm_v),
                            "evidence": {k: val for k, val in {
                                "params_total": "PREDICTED" if params_est else "PUBLISHED",
                                "params_active": ("PREDICTED" if mm or params_est else "PUBLISHED") if act else None,
                                "disk_gb": "PUBLISHED" if vgb else None,
                                "min_mem_gb": "PREDICTED" if vm else None,
                                "context_length": "PUBLISHED" if kv.get("context_length") else None,
                                "release_date": "PUBLISHED" if release_date(m["created_at"]) else None,
                                "license_tier": "PUBLISHED"}.items() if val},
                            "is_variant": True, "variant_license": vlic, "variant_accessed": v["accessed"],
                            "notes": None})
        if mid_band:
            prune_mid_band(records, orig_idx, fit_tiers, edge_max_note=MID_NOTE, runs=pipeline_runs)

    # de-duplicate ids (two repos can yield the same quant label; keep the first = most downloaded)
    seen, uniq = set(), []
    for r in records:
        if r["id"] in seen:
            continue
        seen.add(r["id"])
        uniq.append(r)
    write_json(RAW / "records_base.json", uniq)
    write_json(RAW / "dropped_models.json", dropped)
    write_json(RAW / "rejected_variants.json", rejected)
    log(f"classify: left out {len(rejected)} quantized files: {dict(Counter(x['reason'] for x in rejected))}")
    by_area: dict[str, int] = {}
    for r in uniq:
        if not r["is_variant"]:
            by_area[r["area"]] = by_area.get(r["area"], 0) + 1
    n_edge = sum(1 for r in uniq if not r["is_variant"] and r["role"] == "edge")
    log(f"classify: {len(uniq)} records ({sum(by_area.values())} models: {by_area}); "
        f"{n_edge} edge models (<= {edge_max:.0e} params); dropped {len(dropped)} models")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
